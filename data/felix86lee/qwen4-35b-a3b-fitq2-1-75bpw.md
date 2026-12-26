# felix86lee/Qwen4-35B-A3B-FITQ2-1.75bpw

## Resumen

Qwen4-35B-A3B-FITQ2-1.75bpw es una cuantizacion de 1,75 bits por peso (bpw) del modelo base Qwen/Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros totales y 3.000 millones de parametros activos con capacidad multimodal de entrada imagen y texto. La cuantizacion la publica el usuario felix86lee en Hugging Face y utiliza el formato FITQ 2.0 desarrollado por Morrowmake, disenado para inferencia directa en una unica GPU de consumo con arquitectura sm_86 (familia RTX 30xx, 12 GB).

El objetivo de esta publicacion es comprimir el modelo para que el conjunto completo, incluyendo un drafter DFlash2 para decodificacion especulativa y una cache KV INT8 de 128K tokens, quepa en menos de 11,2 GiB de VRAM sin descargar capas a la CPU. Segun la model card, el modelo se ejecuta con Dolsoe Engine (DS_SM86), un motor de inferencia propio que detecta automaticamente la arquitectura y el formato de cuantizacion y selecciona kernels INT8 especializados para Tensor Cores SM86.

En el momento de redactar esta ficha, el repositorio esta inicializado pero los pesos, las verificaciones de calidad (`fitq verify`, `fitq eval`) y los benchmarks de Dolsoe Engine y SpeedBench figuran como pendientes de subida. La relevancia practica de esta ficha es limitada hasta que el autor publique los artefactos, por lo que los datos de rendimiento y las mediciones de VRAM deben tratarse como afirmaciones del autor no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Qwen4), 40 capas; multimodal imagen-texto |
| Parametros totales | 35.000 millones (modelo base) |
| Parametros activos | 3.000 millones (MoE, segun denominacion A3B) |
| Longitud de contexto | 128K tokens (cache KV INT8 en el objetivo de despliegue) |
| Tipos de cuantizacion | FITQ 2.0 a 1,75 bpw, mezcla de tipos `fq1p5`/`fq2`/`fq6`, `a8_block_size=128`, `tile_order=input_major` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors + `fitq_manifest.json` (formato FITQ 2.0) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts de 40 capas que activa 3.000 millones de parametros por token sobre un total de 35.000 millones. La publicacion conserva intacta la arquitectura del modelo base y solo modifica la representacion de los pesos; no se ha reentrenado ningun componente. La model card no describe la composicion del dataset de entrenamiento del modelo base, el volumen de tokens utilizados, ni si se aplicaron fases de RLHF o DPO.

La innovacion de esta publicacion reside en la cuantizacion y en el motor de ejecucion. FITQ 2.0 usa bloques de cuantizacion de 128 elementos y una mezcla de precisiones por bloque para alcanzar 1,75 bpw de media, una tasa muy agresiva que solo es viable con kernels INT8 especializados en tiempo de compilacion para Tensor Cores SM86. El autor indica que Dolsoe Engine v3.0 o superior detecta automaticamente la arquitectura Qwen4 y el formato FITQ para seleccionar los kernels adecuados. Ademas, se emplea decodificacion especulativa mediante un drafter DFlash2 cuantizado a 8,00 bpw (repositorio separado, `Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw`), activada con la variable de entorno `DS_SPEC_DECODE=1`. El autor afirma que la capacidad de vision no consume VRAM residente adicional (+0 MiB), aunque esta afirmacion no esta respaldada por mediciones publicadas.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B, sin cambios funcionales respecto al original mas alla del efecto de la cuantizacion.
- Comprension multimodal de imagenes: el pipeline declarado es `image-text-to-text`, con entrada de imagen y texto y salida de texto.
- Procesamiento de contexto largo de hasta 128K tokens con cache KV INT8.
- Decodificacion especulativa opcional con un drafter DFlash2 separado para reducir la latencia de generacion autorregresiva.
- Servidor compatible con la API de OpenAI (`/v1`), con interfaz web integrada en el puerto 8096 y endpoint `/health` para verificacion de estado.
- Soporte de tool calling, function calling y flujos de agentes: no confirmado en la informacion disponible (depende del modelo base, no documentado en esta ficha).

## Casos de uso

- Inferencia local en estacion de trabajo con RTX 3060 o 3080 de 12 GB: el modelo completo cabe en una unica GPU de consumo sin descarga de capas a la CPU, lo que permite ejecutar un MoE de 35B en hardware asequible para prototipado, investigacion y pruebas de concepto.
- Asistentes sobre documentos extensos: la ventana de 128K tokens con cache KV INT8 permite cargar contratos, informes tecnicos o bases de codigo medianas en una sola pasada sin tecnicas de recuperacion.
- Analisis de imagenes con descripcion textual: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o documentacion escaneada dentro del mismo presupuesto de VRAM.
- Servidor local compatible con OpenAI: el binario `ds-server` expone `/v1`, de modo que se pueden conectar clientes, harness de programacion o frameworks de agentes ya existentes sin adaptadores adicionales.
- Evaluacion de tecnicas de cuantizacion extrema: con 1,75 bpw y verificacion `fitq eval` frente a BF16 en siete dominios de PPL y KLD, el checkpoint sirve como banco de pruebas para medir la degradacion de calidad de MoE a baja precision (resultados aun no publicados).
- Despliegue en entornos con restricciones de memoria y sin conectividad de red: la inferencia local con pesos safetensors y motor propio evita depender de servicios en la nube en laboratorios o entornos aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de verificacion con las filas de `fitq verify` (SHA-256 byte a byte), `fitq eval` frente a BF16 (KLD y PPL en siete dominios), prefill en frio para 2K, 16K y 32K tokens, decodificacion autorregresiva y especulativa con los 8 workloads de SpeedBench, NIAH con 3 agujas y vision multimodal con VRAM pico. Todas ellas figuran como "Pending upload" en el momento de crear esta ficha, por lo que no existe ningun numero verificable que comparar con modelos de referencia.

## Requisitos de hardware

- VRAM estimada: el autor afirma un pico de 11,2 GiB para el modelo de 40 capas, el drafter DFlash2 y una cache KV INT8 de 128K tokens, con cero capas descargadas a la CPU. Esta cifra no esta verificada con mediciones publicadas.
- GPU objetivo: NVIDIA sm_86, es decir, RTX 3060 12 GB y RTX 3080 12 GB. Los kernels INT8 compilados estan especializados para SM86, por lo que no se garantiza el funcionamiento en otras arquitecturas.
- Compatibilidad con otras GPU: no disponible. El motor Dolsoe Engine documenta el camino SM86; no hay informacion sobre Ampere, Ada o Hopper.
- Opciones de despliegue: Dolsoe Engine (`Felix-lee86/DS_SM86`), servidor `ds-server` con API compatible con OpenAI. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato FITQ 2.0 es propietario del autor, por lo que no cabe esperar compatibilidad con esos motores.
- Compilacion: requisitos de Linux, Rust y Cartera/CUDA para generar los cubins SM86 con `scripts/build_sm86_cubins.sh`.
- Latencia y throughput: no disponibles. La model card anuncia mediciones de SpeedBench y prefill en frio, pero no las aporta todavia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ2-1.75bpw | 35B totales / 3B activos | 128K (cache KV INT8) | FITQ 2.0 a 1,75 bpw, safetensors, solo Dolsoe Engine | Apache-2.0 | Pesos pendientes de subida |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No especificado en esta ficha | BF16, safetensors | Apache-2.0 | Publicado en Hugging Face |
| Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw | Drafter complementario | No aplicable | FITQ 8,00 bpw | No disponible | Publicado (referenciado en la model card) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa util y documentada es frente al modelo base sin cuantizar: esta version reduce drásticamente el peso del checkpoint en memoria y permite ejecucion en 12 GB con cache KV INT8, a cambio de una precision de 1,75 bpw cuyos efectos sobre la calidad siguen sin medirse. No se dispone de datos de benchmarks para comparar con otros modelos MoE de tamano similar.

## Limitaciones y advertencias

- Estado del repositorio: los pesos, las verificaciones de integridad y los benchmarks estan pendientes de publicacion. El checkpoint no esta listo para uso en produccion.
- Cuantizacion extrema: 1,75 bpw es una tasa muy agresiva, incluso sobre un MoE; la degradacion en razonamiento, codigo y tareas largas debe medirse con `fitq eval` antes de considerar el modelo para uso real.
- Bloqueo de proveedor: el formato FITQ 2.0 no es estándar y solo lo interpreta Dolsoe Engine, un motor del propio autor del checkpoint; no se puede usar con vLLM, llama.cpp, Ollama, TGI ni transformers de forma directa.
- Restriccion de hardware: los kernels estan compilados para SM86; el autor no documenta el comportamiento en otras arquitecturas CUDA ni en roca.
- Afirmaciones sin verificar: el pico de 11,2 GiB, la ventana de 128K INT8 y la vision con +0 MiB residente son afirmaciones del autor sin mediciones publicadas.
- Idiomas: no se especifican los idiomas soportados. No conviene asumir cobertura multilingue completa mas alla de la del modelo base.
- Sesgos y alucinacion: el autor no aporta evaluaciones de sesgo, toxicidad ni tasas de alucinacion; la cuantizacion a 1,75 bpw puede agravar la generacion de texto incoherente.
- Licencia: Apache-2.0 permite uso comercial del modelo y del formato, pero no se documentan las condiciones de uso del motor Dolsoe Engine ni del drafter DFlash2.
- Rendimiento de la decodificacion especulativa: depende de un segundo checkpoint de 8,00 bpw que consume VRAM adicional, cuyo impacto real no se ha medido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/felix86lee/Qwen4-35B-A3B-FITQ2-1.75bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia Dolsoe Engine (DS_SM86): https://github.com/Felix-lee86/DS_SM86
- Formato y cuantizador FITQ 2.0: https://github.com/Morrowmake/fitq
- Guia en coreano del autor: ./README_KO.md (referenciada en la model card)
