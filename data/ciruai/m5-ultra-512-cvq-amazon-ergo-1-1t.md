# ciruai/M5-Ultra-512-CVQ-Amazon-Ergo-1.1T

## Resumen

M5 Ultra 512 - CVQ - Amazon Ergo 1.1T es una cuantizacion del modelo Amazon Ergo 1.1T-A55B (desarrollado por Amazon-FMR), empaquetada por el usuario ciruai en el formato propietario CVQ (Ciru Vector Quantization). El modelo base es un transformer de tipo mixture-of-experts (MoE) con 1,1 billones de parametros, 64 capas y 256 expertos por capa, de los cuales 8 se activan por token. Esta version cuantizada reduce los pesos de los expertos a 3,252 bits por peso (frente a los 4,25 bits de la release nativa MXFP4 y los 16 bits del BF16 original), manteniendo atencion, expertos compartidos, embeddings y cabeza de salida en BF16/W8 sin perdida.

La motivacion principal de este empaquetado es ejecutar el modelo completo en una sola maquina Apple M5 Ultra con 512 GiB de memoria unificada, o repartirlo entre dos M5 Ultra de 256 GiB mediante Thunderbolt 5. El modelo, su contexto de 288K tokens y el drafter especulativo caben en 454,15 GiB de memoria residente, dejando 53,3 GiB para macOS. Es relevante porque demuestra que un MoE de escala billonaria puede servirse en hardware de escritorio de gama alta con una perdida de perplejidad de solo +0,37 % respecto al BF16 de referencia.

La contrapartida es que CVQ es un formato cerrado, ligado al motor Ciru RCS y al hardware Apple Silicon M5 Ultra. Los pesos no cargan en Transformers, MLX ni llama.cpp, lo que limita drasticamente su portabilidad y su uso en infraestructura convencional de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), 64 capas, 256 expertos por capa, 8 activos por token |
| Parametros totales | 311.114.105.600 (311,1 mil millones) segun safetensors; la model card declara 1,1 billones |
| Parametros activos | 8 de 256 expertos por token (el numero exacto de parametros activos no esta disponible) |
| Longitud de contexto | 262.144 tokens (Balanced); 524.288 tokens en Long Context con 2x512; 196.608 tokens en 2x256 |
| Tipos de cuantizacion | CVQ a 3,252 bits por peso en expertos; BF16/W8 sin perdida en atencion, expertos compartidos, embeddings y cabeza de salida; KV cache INT8 (FlashDecoding-NAX) |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license (licencia de pesos abiertos de Amazon, terminos en LICENSE.md) |
| Formato de pesos | safetensors (65 shards, 453,74 GiB / 487,2 GB), formato CVQ propietario |

## Arquitectura y entrenamiento

El modelo base Amazon-FMR/Ergo-bf16 es un transformer de tipo mixture-of-experts con 64 capas y 256 expertos por capa, de los que se activan 8 por token. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion no esta disponible en el material proporcionado. La innovacion tecnica principal de esta release no esta en el entrenamiento, sino en la cuantizacion: CVQ emplea un codebook 4D de 256 entradas calibrado directamente sobre los pesos BF16, lo que elimina la doble cuantizacion del empaquetado anterior (que partia de MXFP4). El resultado es una precision de 3,252 bits por peso en los expertos con una divergencia KL media de 0,02883 frente al BF16 de referencia.

La inferencia se apoya en decodificacion especulativa mediante el drafter Amazon-FMR/Ergo-dspark, que Ciru RCS descarga junto con los pesos, mas una copia de contexto de 128 filas. Segun la model card, la salida especulativa mantiene paridad exacta token a token con la salida sin especulacion, verificado con SHA-256 sobre ContextCopy. El motor Ciru RCS (version 0.2.0-beta.24, kernels Wave A/B/C) implementa ademas FlashDecoding-NAX con KV cache INT8 para atencion de contexto largo.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 262.144 tokens (524.288 en configuracion 2x512).
- Razonamiento y matematicas: la model card reporta pruebas especificas de `eval_math` con coincidencia top-1 del 100 % frente al oraculo BF16.
- Generacion y evaluacion de codigo: prueba `eval_code` con coincidencia top-1 del 100 %.
- Tool calling / function calling: prueba `eval_tool` con coincidencia top-1 del 100 %.
- Recuperacion en contexto largo: prueba `eval_needle_2k` con coincidencia top-1 del 100 %; en la configuracion 2x512 se recuperaron 2 de 2 needles en prompts de 265K tokens.
- Decodificacion especulativa integrada con el drafter Ergo-dspark, activada por defecto.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local para equipos con estaciones Apple: el modelo soporta tool calling y generacion de codigo con 30,6 tok/s en decodificacion especulativa sobre un M5 Ultra, suficiente para autocompletado interactivo y refactorizaciones sin enviar codigo a la nube.
- Analisis de repositorios completos: con 262.144 tokens de contexto y una cache de prefijo que reutiliza el 98,5 % en sesiones intercaladas, se puede indexar y consultar un monorepo grande manteniendo el contexto caliente entre preguntas.
- Procesamiento de documentos largos y auditoria contractual: la ventana de 524.288 tokens en 2x512 permite ingerir contratos, expedientes o informes extensos y hacer preguntas de recuperacion precisa, con latencia de prefill de 768 a 814 tok/s en prompts de 265K.
- Razonamiento matematico y verificacion de calculos: las pruebas `eval_math` muestran paridad top-1 con el BF16, lo que lo hace apto para asistencia en analisis cuantitativo donde la fidelidad numerica importa.
- Agentes multi-paso en local: el soporte de tool calling verificado y la decodificacion especulativa a 38,8 tok/s en tareas de herramientas permiten orquestar agentes que llaman APIs sin salir del equipo.
- Servicio de inferencia para un equipo pequeno: con 4 streams a 47,73 tok/s y 8 streams a 59,21 tok/s en un solo M5 Ultra, puede atender a varios desarrolladores simultaneamente mediante el motor Ciru RCS.
- Escenarios de privacidad estricta: al ejecutarse integramente en hardware local con memoria unificada, es adecuado para datos que no pueden salir de la organizacion (sanitario, legal, defensa).

## Benchmarks y rendimiento

Rendimiento de decodificacion y prefill medido en Apple M5 Ultra (GPU de 80 nucleos, Metal 4.1) con Ciru RCS 0.2.0-beta.24:

| Medicion | 1x512 GiB (288K ctx) | 2x512 GiB (512K ctx) | 2x256 GiB (192K ctx, W8) |
|---|---|---|---|
| Decodificacion, 1 stream, especulativa | 23,1 a 38,8 tok/s | 28,1 a 43,8 tok/s | no disponible |
| Decodificacion, 1 stream, sin especulacion | 23,4 a 24,8 tok/s | 24,8 a 25,5 tok/s | 25,1 a 25,8 tok/s |
| Decodificacion, 4 streams | 47,73 tok/s | 61,73 tok/s | 61,71 tok/s |
| Decodificacion, 8 streams | 59,21 tok/s | 83,05 tok/s | no disponible |
| Prefill, prompt de 32K | no disponible | 1.317,8 tok/s (24,87 s TTFT) | no disponible |
| Prefill, prompt de 265K | no disponible | 768,0 a 813,9 tok/s | no disponible |
| Cache de prefijo, 3 sesiones | 98,5 % cacheado | 98,54 % cacheado | 98,5 % cacheado |
| Memoria residente | 454,15 GiB | 236,36 / 231,27 GiB por nodo | 220,03 GiB por nodo |

Fidelidad frente al oraculo BF16 (100 posiciones con teacher forcing, PPL de referencia 3,3913):

| Checkpoint | Huella | KL media | Top-1 | Top-10 | PPL |
|---|---|---|---|---|---|
| Amazon-FMR/Ergo oficial (MXFP4, 4,25 bpw) | ~590 GiB | 0,01278 | 92,0 % | 100,0 % | 3,281 (dato truncado en la fuente) |
| Esta release CVQ (1x512) | 453,74 GiB | 0,02883 | 95,0 % | 100,0 % | 3,4040 (+0,37 %) |
| Esta release CVQ (2x512 y 2x256, W8 sin perdida) | 453,74 GiB | 0,02974 | no disponible | 100,0 % | 3,3845 (-0,20 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son mediciones internas de fidelidad y velocidad.

## Requisitos de hardware

- Memoria: minimo 1x Apple M5 Ultra con 512 GiB de memoria unificada, o 2x Apple M5 Ultra de 256 GiB conectados por Thunderbolt 5. La memoria residente con contexto de 288K y drafter cargado es de 454,15 GiB.
- GPU: exclusivamente Apple Silicon M5 Ultra (GPU de 80 nucleos). No hay soporte para A100, H100, RTX 4090 ni otras GPU discretas.
- Consumer GPU: no cabe en ninguna GPU de consumo convencional; el modelo depende de memoria unificada de 512 GiB.
- Despliegue: unicamente mediante el motor Ciru RCS (guia de instalacion en downloads.ciru.ai). No carga en vLLM, llama.cpp, Ollama, TGI, Transformers ni MLX.
- Interconexion: Thunderbolt 5 con RDMA para la configuracion de dos nodos (TP=2/EP=2).
- Latencia y throughput: 23,1 a 38,8 tok/s en un stream con especulacion en 1x512; 18,8 tok/s en contexto largo de 265K; TTFT de 0,62 a 0,66 s con cache de prefijo al 98,5 %; prefill de 1.317,8 tok/s en prompts de 32K en 2x512.
- Almacenamiento: 487,2 GB de descarga en 65 shards safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Despliegue |
|---|---|---|---|---|---|
| Esta release (Ergo 1.1T CVQ) | 311,1 mil millones (declarado 1,1 T) | 262.144 a 524.288 | 3,252 bpw expertos, BF16/W8 resto | amazon-ergo-open-weight-license | Solo Ciru RCS en Apple M5 Ultra |
| Amazon-FMR/Ergo (MXFP4) | 1,1 T | no disponible | 4,25 bpw | amazon-ergo-open-weight-license | Ecosistema estandar (no disponible en detalle) |
| Amazon-FMR/Ergo-bf16 | 1,1 T | no disponible | 16 bpw | amazon-ergo-open-weight-license | Requiere hardware de gran memoria |
| M5 Ultra 256 - CVQ - Inkling 2 Mini (hermano menor) | no disponible | no disponible | CVQ | no disponible | Ciru RCS en Apple M5 Ultra 256 GiB |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Portabilidad nula: los pesos solo cargan en Ciru RCS sobre Apple M5 Ultra; no funcionan en Transformers, MLX, llama.cpp, vLLM ni Ollama.
- Dependencia de hardware propietario: requiere un M5 Ultra de 512 GiB o dos de 256 GiB con Thunderbolt 5, un coste de infraestructura muy elevado y sin alternativa en GPU convencional.
- Licencia restrictiva: la amazon-ergo-open-weight-license no es una licencia de codigo abierto estandar; es imprescindible revisar LICENSE.md antes de cualquier uso comercial.
- Perdida de fidelidad medible: frente al BF16 de referencia, la perplejidad sube un 0,37 % en la configuracion 1x512 y la coincidencia top-1 es del 95 %, no del 100 %.
- Riesgo de alucinacion: no se han publicado evaluaciones de sesgo, toxicidad o tasas de alucinacion en la informacion disponible; debe validarse en el dominio de uso antes de produccion.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar calidad multilingue.
- Inconsistencia de parametros: la model card declara 1,1 billones de parametros, pero los safetensors reportan 311,1 mil millones; conviene verificar la cifra real antes de dimensionar recursos.
- Discrepancia en la tabla de benchmarks: el valor de PPL del checkpoint oficial MXFP4 aparece truncado en la fuente (3,281), por lo que la comparacion de perplejidad con esa release no puede completarse.
- Madurez del ecosistema: el motor Ciru RCS esta en version beta (0.2.0-beta.24) y el formato CVQ es de primera generacion, con soporte y documentacion limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ciruai/M5-Ultra-512-CVQ-Amazon-Ergo-1.1T
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Drafter especulativo: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Modelo hermano menor: https://huggingface.co/jcbtc/M5-Ultra-256-CVQ-Inkling-2-Mini
- Pagina de lanzamiento de CVQ: https://downloads.ciru.ai/cvq
- Guia de instalacion de Ciru RCS: https://downloads.ciru.ai/share/c562af68d9434b33e3139f2950ce0dc0/guide.html
