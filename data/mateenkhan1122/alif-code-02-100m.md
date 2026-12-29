# Mateenkhan1122/alif-code-02-100m

## Resumen

MSSE-100M-Code-2 es un modelo de generacion de texto para codigo de la familia MSSE (Multi-scale Sparse Expert), desarrollado desde cero por Abdul Mateen (usuario Mateenkhan1122 en Hugging Face). Se trata de un modelo base causal con arquitectura de mezcla de expertos (MoE) dispersa de aproximadamente 98,55 millones de parametros totales y unos 61 millones activos por token, pensado para investigacion y experimentacion en modelos MoE pequenos.

El modelo emplea atencion con ventana deslizante de 4096 tokens en la mayoria de capas y atencion global en las capas 3, 7 y 11, pero se entreno con secuencias de 2048 tokens. No incluye fase de instruccion ni alineamiento de seguridad: es un modelo base puro orientado exclusivamente al dominio del codigo en ingles, con un vocabulario de 48.000 tokens.

Su relevancia actual radica en ser un ejemplo reproducible y abierto (licencia CC-BY-4.0) de arquitectura MoE dispersa con ruteo top-2 y experto compartido, util como punto de partida para fine-tuning o para estudiar el comportamiento de modelos MoE de escala reducida. Las descargas son muy bajas (152) y no cuenta con evaluaciones publicadas mas alla de una perdida aproximada de 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE dispersa (top-2 de 6 expertos enrutados + 1 experto compartido por capa), GQA, atencion multi-escala |
| Parametros totales | 98.550.272 |
| Parametros activos | Aproximadamente 61 millones por token |
| Longitud de contexto | 2048 tokens entrenados; maximo configurado 8192 (no entrenado mas alla de 2048); ventana deslizante local de 4096 en capas locales |
| Tipos de cuantizacion | No disponible (pesos liberados en FP16 safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo tiene 12 capas con dimension oculta de 512, atencion con 8 cabezas de consulta y 2 cabezas clave-valor (grouped-query attention), embeddings rotatorios con theta 500.000, RMSNorm en pre-norm, embeddings de entrada y salida compartidos (tied) y capas lineales sin terminos de sesgo. La atencion es multi-escala: las capas locales usan ventana deslizante de 4096 tokens y las capas 3, 7 y 11 usan atencion global. Cada capa contiene un experto compartido que siempre se ejecuta y 6 expertos enrutados, de los cuales se activan los 2 mejores por token; el bloque experto es SwiGLU con tamano intermedio 512. El enrutador usa una perdida auxiliar de balanceo de carga con coeficiente 0,01. El desglose de parametros es: 66.060.288 en expertos, 24.576.000 en el embedding (compartido), 7.864.320 en atencion, 36.864 en enrutadores y 12.800 en normalizacion.

El entrenamiento se hizo desde cero (sin modelo base) con AdamW (betas 0,9 y 0,95), tasa de aprendizaje pico de 6e-4 con warmup de 200 pasos y decaimiento coseno hasta el 10 % del pico, weight decay de 0,1, recorte de gradiente de 1,0, 131.072 tokens por paso de optimizador y unas 3.815 pasos planificados, con un objetivo de 500 millones de tokens en precision mixta (bfloat16 o float16). Los datos provienen del dataset MSSE-Dataset-Code, donde los campos de instruccion y respuesta se concatenan con saltos de linea, cada documento se termina con `</s>` y se empaqueta en secuencias de longitud fija. No hay RLHF, DPO ni instruccion.

## Capacidades

- Generacion de texto en el dominio del codigo en ingles (completar funciones, continuar lineas, generar fragmentos de codigo).
- Modelo base puro: no tiene modo de instrucciones ni ajuste de conversacion.
- No soporta tool calling ni function calling segun la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilinguismo limitado: solo ingles.
- Sin capacidades de vision, audio ni modo de razonamiento explicito.
- Tokenizador propio de la familia (MSSE-Tokenizer) con vocabulario de 48.000 tokens y token de fin de secuencia `</s>`.

## Casos de uso

- Investigacion sobre modelos MoE pequenos: el modelo sirve como referencia abierta para estudiar el enrutamiento top-2, el equilibrio de carga y el impacto de la atencion multi-escala en un modelo de 100 millones de parametros.
- Fine-tuning en tareas de completado de codigo: como base preentrenada en codigo, se puede adaptar con datos especificos de un dominio (por ejemplo, scripts de automatizacion o consultas SQL) partiendo de sus pesos FP16.
- Educacion en arquitecturas de lenguaje: su codigo (`model.py`) y su tamano reducido (0,2 GB de repositorio) permiten ejecutarlo y analizarlo en un portatil o una GPU consumer sin infraestructura pesada.
- Prototipado de asistentes de autocompletado en editores: con 2048 tokens de contexto y generacion autoregresiva, puede integrarse como experimento en plugins de autocompletado restringidos a fragmentos cortos.
- Generacion de datos sinteticos de codigo: como modelo de completado, puede producir continuaciones para construir conjuntos de datos o pruebas de carga en pipelines de entrenamiento.
- Demostraciones de inferencia en local: su tamano permite ejecutarlo en CPU o en GPUs de gama media para validar el comportamiento de la tokenizacion y del muestreo (temperatura, top-p) en entornos de ensenanza.
- Comparativas de familias de modelos: al compartir inicializacion (semilla 1234) y arquitectura con el resto de la familia MSSE, permite analizar diferencias entre dominios (urdu frente a codigo) bajo el mismo diseno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica una perdida aproximada de 2 durante el entrenamiento, sin evaluaciones independientes de MMLU, HumanEval, GSM8K ni otras pruebas, y advierte que la perdida por si sola no mide la utilidad ni la exactitud de la salida.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: unos 0,2 GB para los pesos (98,55 millones de parametros), mas el overhead de activaciones y KV cache, que depende de la longitud de secuencia (hasta 2048 tokens entrenados).
- Cabe en cualquier GPU consumer (RTX 3060, 4060, 4090), en GPUs de datacenter (A100, H100) con un uso minimo de memoria, y en CPU con llama.cpp si se convierte a GGUF, aunque la model card no documenta dicha conversion.
- El modelo usa codigo propio (`model.py`), por lo que `AutoModelForCausalLM` no lo carga; la ejecucion requiere el repositorio y las dependencias `torch`, `safetensors`, `tokenizers` y `huggingface_hub`.
- Opciones de despliegue: inferencia mediante PyTorch con el script de la model card; no hay soporte documentado en vLLM, Ollama, TGI ni llama.cpp.
- Latencia y throughput estimados: no disponibles; al ser un modelo de ~61 millones de parametros activos y 2048 tokens de contexto, la inferencia en local es viable en tiempo interactivo para fragmentos cortos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia |
|---|---|---|---|---|
| MSSE-100M-Code-2 | ~98,6 M (MoE, ~61 M activos) | 2048 entrenados / 8192 configurados | No disponibles | CC-BY-4.0 |
| Otros modelos de ~100 M de la familia MSSE (Urdu) | ~100 M (misma arquitectura) | 2048 entrenados | No disponibles | CC-BY-4.0 |
| Alternativas de codigo de tamano similar (CodeGen-350M, StarCoder-1B) | 350 M / 1 B | 2K / 8K | Publicados por sus autores | Distintas licencias |

No se dispone de resultados de benchmarks del modelo ni de comparativas directas publicadas frente a alternativas de la misma categoria; los modelos de codigo citados se incluyen solo como referencia de categoria y escala, sin datos de rendimiento comparados en esta informacion.

## Limitaciones y advertencias

- Modelo base muy pequeno: puede producir texto falso, repetitivo o incoherente.
- No sigue instrucciones ni tiene alineamiento de seguridad; las salidas pueden no adecuarse a la intencion del usuario.
- Puede reflejar sesgos, errores o contenido ofensivo presente en los datos de entrenamiento.
- Entrenado exclusivamente para la categoria de codigo y solo en ingles; se esperan resultados debiles fuera del codigo o en otros idiomas.
- Aunque la configuracion permite hasta 8192 tokens, solo se entreno con 2048; no usar longitudes mayores sin validacion previa.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; las recomendaciones de uso responsable de la model card no anaden condiciones legales.
- Uso fuera de alcance: decisiones medicas, legales, financieras o de seguridad y cualquier escenario donde un error pueda causar dano.
- No apto para produccion sin evaluacion y ajuste previos: no hay benchmarks ni alineamiento.
- El script de carga requiere el repositorio local y el tokenizador MSSE-Tokenizer; `AutoModelForCausalLM` no es compatible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-code-02-100m
- Tokenizador: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset de entrenamiento: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Code
- Modelo hermano de la familia: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
