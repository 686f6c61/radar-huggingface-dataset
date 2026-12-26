# karwin7664/Muse-Glimmer-1.5-30B-FITQ2-16G-32k

## Resumen

Muse-Glimmer-1.5-30B-FITQ2-16G-32k es un checkpoint cuantizado del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario karwin7664 el 26 de diciembre de 2026. Se trata de una version en formato FITQ 2.0 (cuantizacion trellis) disenada especificamente para caber en GPU de 16 GB de VRAM, manteniendo una ventana de contexto nominal de 32 000 tokens segun la nomenclatura del repositorio. La tarea declarada en el Hub es image-text-to-text, es decir, entrada de imagen y texto con salida de texto.

El checkpoint ocupa 14,0 GB en el repositorio y declara en los metadatos del Hub 4 510 993 808 parametros de pesos, aunque el nombre del modelo hace referencia a un modelo base de 30B: esta discrepancia no se explica en la informacion disponible. La cuantizacion se ha realizado con la herramienta Morrowmake/fitq v2.0.1 mediante redondeo trellis de dos lados sobre `H_out` con verificacion de escalas de fila (`--heal`), segun la model card.

Su relevancia practica radica en que permite ejecutar un modelo multimodal de gran tamano en tarjetas consumer de 16 GB (RTX 4080, RTX 4060 Ti 16 GB, RTX 5070 Ti, etc.) usando el ecosistema CUDAXceed, siempre que se use una version que incluya soporte FITQ 2.0 nativo. La licencia Apache-2.0 se conserva del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 4 510 993 808 segun metadatos del Hub (el nombre indica modelo base de 30B; discrepancia no resuelta en la documentacion) |
| Parametros activos | No disponible |
| Longitud de contexto | 32 000 tokens segun la nomenclatura del modelo (32k); la model card menciona KV cache para 32K-128K |
| Tipos de cuantizacion | FITQ 2.0 (trellis, ~3,24 bits por peso); vision en fq6 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (cuantizados FITQ 2.0), libreria `trellis` |

Datos adicionales de la model card: peso total en GPU de 13,04 GiB (incluyendo 1,35 GiB del modulo de vision fq6) y 11,69 GiB en modo solo texto. El KV cache ocupa 0,48 GiB en FP16 o 0,24 GiB en INT8 a 32K de contexto.

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (tipo de atencion, composicion de capas, encoder de vision, etc.). Lo que si documenta es el proceso de cuantizacion de este checkpoint: se ha generado con Morrowmake/fitq v2.0.1 aplicando redondeo trellis de dos lados sobre `H_out` con una comprobacion de cura de escalas de fila (`--heal`, descrita como "+0 B"), y se ha evaluado directamente contra el modelo original en BF16 mediante el comando `fitq eval`. El ratio de compresion resultante es de aproximadamente 3,24 bits por peso (bpw), con 14,0 GB de repositorio y 13,04 GiB de pesos en GPU.

No se proporciona informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni sobre etapas de RLHF o DPO del modelo base. Tampoco se documentan innovaciones tecnicas del modelo original; la unica aportacion tecnica de este repositorio es la cuantizacion FITQ 2.0 y su integracion prevista en los motores de inferencia CUDAXceed (y sus forks por arquitectura: VoltaXceed-Dense, TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense y BlackwellXceed-Dense) a partir de la version v1.1.

## Capacidades

- Generacion de texto a partir de entradas multimodales (imagen y texto), segun la etiqueta de pipeline image-text-to-text.
- Conversacion multi-turno (tag `conversational`).
- Ventana de contexto de 32K tokens segun la nomenclatura del modelo.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible; los idiomas no estan declarados.
- Vision: si; el checkpoint incluye un modulo de vision cuantizado en fq6 de 1,35 GiB.
- Otras capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Inferencia multimodal en GPU consumer de 16 GB: con 13,04 GiB de pesos totales y 0,48 GiB de KV cache FP16 a 32K, el modelo cabe en tarjetas como RTX 4080 o RTX 4060 Ti 16 GB, permitiendo prototipar aplicaciones de vision-lenguaje en estaciones de trabajo locales sin GPU de datacenter.
- Descripcion y etiquetado automatico de imagenes a gran escala: el modelo puede procesar lotes de imagenes y generar descripciones o etiquetas textuales; la cuantizacion a ~3,24 bpw reduce el coste de despliegue frente al BF16 y la ventana de 32K permite incluir contextos largos de instrucciones o ejemplos few-shot.
- Asistentes conversacionales con soporte de imagenes: integrado en un motor compatible con FITQ 2.0 (CUDAXceed v1.1 o versiones posteriores), puede gestionar conversaciones multi-turno donde el usuario adjunta capturas o fotografias, con el historial completo dentro de la ventana de contexto.
- Analisis de documentos con imagenes (capturas, diagramas, graficos): el modelo recibe la imagen junto con una instruccion textual y devuelve la interpretacion; util para extraccion de informacion de paneles o figuras en entornos con requisitos de privacidad, al ejecutarse en local.
- Evaluacion y comparacion de esquemas de cuantizacion: el repositorio incluye resultados de `fitq eval` frente al BF16, por lo que sirve como referencia reproducible para investigadores que miden la degradacion de calidad de tecnicas trellis de dos bits y medio por peso.
- Despliegue en entornos edge o con GPU legacy: los forks por arquitectura de CUDAXceed cubren desde Volta (V100, sm_70) y Turing (T4, sm_75) hasta Blackwell (sm_120a/121a), lo que permite ejecutar este checkpoint en hardware mas antiguo con la misma pila de inferencia.
- Servidor de inferencia solo texto: la model card indica 11,69 GiB de VRAM en modo solo texto, lo que deja mas margen para KV cache extendido (hasta 128K segun la documentacion) en tareas puramente textuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el checkpoint fue evaluado con `fitq eval` contra el modelo original en BF16, pero no se incluyen cifras concretas (MMLU, HumanEval, GSM8K, etc.) en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: 13,04 GiB de pesos en GPU con vision incluida; 11,69 GiB en modo solo texto. KV cache de 0,48 GiB (FP16) o 0,24 GiB (INT8) para 32K tokens, segun la model card.
- GPUs objetivo: tarjetas NVIDIA consumer de 16 GB (RTX 4080, RTX 4060 Ti 16 GB, RTX 5070 Ti y similares). El ecosistema CUDAXceed declara soporte para `sm_61` a `sm_121a`, incluyendo forks especificos para Volta (V100, Titan V), Turing (Quadro RTX 6000/8000, 2080 Ti, T4), Ampere (A100, CMP 170HX, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada) y Blackwell (RTX PRO 6000, RTX 50, DGX Spark).
- Cabe en GPU consumer: si, en modelos de 16 GB (o superiores). No cabe en GPUs de 8-12 GB con los pesos completos.
- Opciones de despliegue: motores del ecosistema CUDAXceed (CUDAXceed y sus forks) con soporte FITQ 2.0 nativo previsto para la version v1.1; herramienta de verificacion y evaluacion Morrowmake/fitq v2.0.1 disponible hoy. No se menciona soporte de llama.cpp, vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ2-16G-32k (este) | 4,51B segun metadatos Hub (nombre indica base 30B) | 32K | FITQ 2.0 safetensors | Apache-2.0 | Cuantizacion ~3,24 bpw para GPU de 16 GB |
| meta-models/Muse-Glimmer-1.5-30B | 30B segun el nombre del modelo | No disponible | BF16 (presumiblemente) | Apache-2.0 | Modelo base; requiere mucha mas VRAM que 16 GB |
| Otras cuantizaciones del mismo modelo base | No disponible | No disponible | No disponible | Apache-2.0 (heredada) | No se han identificado en la informacion proporcionada |

No se dispone de datos de rendimiento ni de otras alternativas comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la discrepancia de parametros entre el nombre (30B) y los metadatos del Hub (4,51B).

## Limitaciones y advertencias

- Discrepancia de parametros: el nombre del modelo indica 30B, pero los metadatos del Hub declaran 4 510 993 808 parametros de pesos. No se explica en la documentacion; conviene verificar el modelo antes de usarlo en produccion.
- Degradacion por cuantizacion: la cuantizacion trellis a ~3,24 bpw puede introducir perdidas de calidad frente al BF16 original. La model card afirma que se evaluo con `fitq eval`, pero no publica cifras de comparacion.
- Dependencia del ecosistema CUDAXceed: el soporte de inferencia FITQ 2.0 nativo en CUDAXceed y sus forks esta previsto para la version v1.1, no disponible en el momento de la publicacion. Hoy solo se ofrece la herramienta de verificacion y evaluacion Morrowmake/fitq v2.0.1.
- Sin soporte documentado en motores estandar: no se menciona compatibilidad con llama.cpp, vLLM, Ollama ni TGI, lo que limita su integracion fuera del ecosistema Xceed.
- Idiomas no declarados: no consta que el modelo base soporte espanol u otros idiomas; el comportamiento multilingue no esta documentado.
- Sesgos y alucinacion: no hay informacion especifica del modelo base ni del checkpoint cuantizado; aplican las limitaciones habituales de los modelos de vision-lenguaje (alucinacion en descripciones, sesgos en los datos de entrenamiento, errores de lectura de texto en imagenes).
- Licencia: Apache-2.0, permisiva para uso comercial, heredada del modelo base; no se documentan restricciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, publicado el mismo dia de la ficha: se trata de un artefacto muy reciente sin validacion externa conocida.
- El modulo de vision en fq6 anade 1,35 GiB de VRAM; en modo multimodal el margen de memoria para KV cache se reduce respecto al modo solo texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ2-16G-32k
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- CUDAXceed (hub de inferencia): https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta de X: https://x.com/CudaXceed
- Patrocinio del proyecto: https://github.com/sponsors/wjsghk7664
- VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Morrowmake/fitq (cuantizador y verificador FITQ 2.0): https://github.com/Morrowmake/fitq
