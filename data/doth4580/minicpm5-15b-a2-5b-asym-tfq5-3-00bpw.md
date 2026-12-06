# doth4580/MiniCPM5-15B-A2.5B-Asym-TFQ5-3.00bpw

## Resumen

MiniCPM5-15B-A2.5B-Asym-TFQ5-3.00bpw es una cuantizacion asimetrica y calibrada por Hessiano del modelo MoE openbmb/MiniCPM5-15B-A2.5B, publicada por el usuario doth4580. El modelo base es un transformer de mezcla de expertos con 15.000 millones de parametros totales y 2.500 millones activos, compuesto por 28 capas (una densa SwiGLU y 27 capas MoE de 160 expertos con top-16) y una ventana de contexto de 512K tokens. La cuantizacion comprime el modelo original de 30,01 GB en BF16 hasta 8,01 GB en un contenedor propietario denominado TFP5 v5 / PWV5-2048 v5, lo que supone una reduccion de 3,75 veces manteniendo una fidelidad cercana al original.

El interes de esta ficha reside en que no es una cuantizacion generica: aplica una asignacion de bits distinta a cada una de las tres matrices del bloque SwiGLU (gate_proj a 2,50 bpw, up_proj a 3,00 bpw y down_proj a 3,50 bpw) segun la sensibilidad no lineal de cada una, y deja intactos en BF16/FP32 los 309 tensores criticos no enrutados (embeddings, lm_head, atencion, routers y shared experts). Ademas, incorpora un perfil de enrutamiento de expertos caliente y co-diseno con SealKV para la compresion de la cache KV.

La relevancia actual es doble: por un lado demuestra que es posible servir un MoE de 15B con contexto de 512K en hardware Blackwell de consumo profesional (GB10) con perdida de perplejidad del 0,50 por ciento; por otro, el formato de pesos es propietario y requiere una libreria custom, lo que limita su adopcion fuera del ecosistema del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con SwiGLU y atencion con compuerta sigmoide por cabeza (gated attention) |
| Parametros totales | 15.000 millones (segun model card); 1.413.011.680 en el tensor safetensors del repo |
| Parametros activos | 2.500 millones (top-16 sobre 160 expertos por capa MoE) |
| Longitud de contexto | 512K tokens |
| Tipos de cuantizacion | Cuantizacion trellis asimetrica de 16 estados (L=16), 2,50/3,00/3,50 bpw segun matriz SwiGLU; media de 3,00 bpw en MoE |
| Idiomas soportados | Ingles, chino y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en contenedor TFP5 v5 / PWV5-2048 v5 (libreria custom) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 28 capas: una capa densa SwiGLU inicial y 27 capas MoE con 160 expertos cada una y enrutamiento top-16, con un factor de escalado de router de 3,66. Cada capa MoE incluye tambien un shared expert sin compuerta. La atencion es de tipo gated attention con 32 cabezas de consulta y 2 de clave/valor, con head_dim de 128, y usa compuerta sigmoide por cabeza. La ventana de contexto nativa es de 512K tokens.

El proceso de cuantizacion, que es la aportacion original de esta publicacion, aplica una asignacion asimetrica de bits guiada por la sensibilidad de cada matriz: gate_proj recibe 2,50 bpw porque su salida pasa por SiLU, que amortigua exponencialmente las preactivaciones negativas; up_proj recibe 3,00 bpw por su entrada lineal; y down_proj recibe 3,50 bpw por proyectar productos bilineales de cola pesada al flujo residual. La calibracion usa un conjunto de 384 secuencias de 1.024 tokens (393.216 tokens) sin solapamiento de 32-gramas con el conjunto de evaluacion, y aplica refinamiento de escalas por minimos cuadrados en dos pasadas y calibracion Hessiana (Hessian-LDLQ). Los 309 tensores no enrutados criticos se mantienen en BF16/FP32 sin perdida. No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico y modo de pensamiento (etiquetas think), con evaluacion especifica en GSM8K.
- Generacion de codigo y soporte de tool calling mediante XML de funciones (formato `<function>` de MiniCPM5).
- Razonamiento multi-paso y uso en agentes, segun los dominios de evaluacion code_tools y math_think.
- Contexto largo de hasta 512K tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Capacidades multilingues limitadas a ingles, chino y codigo.
- Inferencia con perfil de enrutamiento de expertos caliente para despliegue en GB10 (ordenacion de expertos por frecuencia y fijacion en cache L2 de 24 MiB).
- Compatibilidad con decodificacion especulativa mediante el drafter DotH-DWarp-v1 (paridad de taps con coseno medio de 0,99299, sin reentrenamiento).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial muy largo gracias a su ventana de 512K tokens, lo que permite mantener el contexto completo de un cliente sin truncar.
- Generacion de codigo en produccion: soporta tool calling en formato XML y puede integrarse en pipelines de CI/CD para generar parches, completar funciones o invocar herramientas externas, con una fidelidad de top-1 del 94,70 por ciento en el dominio code_tools.
- Asistente de razonamiento matematico: el modo de pensamiento con etiquetas think y su rendimiento en GSM8K lo hacen adecuado para tutoria o resolucion paso a paso de problemas, con un KL de 0,05063 nats en math_think.
- Analisis de documentos extensos: con 512K tokens de contexto puede procesar informes, expedientes o bases de codigo completas en una sola pasada, sin necesidad de fragmentacion.
- Despliegue en estaciones de trabajo con GPU Blackwell GB10: el formato TFP5 y el perfil de expertos calientes permiten servir el modelo en 8,01 GB con velocidades de decodificacion de 526,9 GWeights/s en sm_121a.
- Investigacion en cuantizacion: sirve como referencia reproducible de cuantizacion asimetrica por sensibilidad en MoE, con metricas detalladas de KL, perplejidad y SNR de pesos y activaciones.
- Prototipado de agentes con contexto largo: la combinacion de tool calling, razonamiento multi-paso y contexto de 512K permite construir agentes que mantienen memoria de trabajo extensa entre pasos.

## Benchmarks y rendimiento

Los datos publicados son de fidelidad respecto al modelo BF16 original, no de tareas estandar como MMLU o HumanEval. Se presentan a continuacion:

| Metrica | Valor |
|---|---|
| KL(p_BF16 ‖ q) a T=1,0 (global) | 0,05976 nats |
| KL a T=1,0 en math_think | 0,05063 nats |
| KL a T=1,0 en code_tools | 0,05335 nats |
| KL a T=1,0 en prose | 0,06158 nats |
| KL a T=1,0 en chat | 0,07349 nats |
| KL a T=0,7 (global) | 0,08216 nats |
| Concordancia top-1 global | 91,815 por ciento |
| Concordancia top-1 en code_tools | 94,70 por ciento |
| Concordancia top-1 en math_think | 93,81 por ciento |
| Perplejidad FP64 en held-out | 7,72269 (frente a 7,68414 en BF16, +0,50 por ciento) |
| Coseno medio de taps DWarp-v1 | 0,99299 |
| SNR de pesos (W_SNR) | 19,37 dB |
| SNR de activaciones (H_SNR) | 21,76 dB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,01 GB para los pesos cuantizados, mas la cache KV. Con contexto de 512K y cache BF16 el consumo adicional es considerable; el modo SealKV K4V2 reduce la cache a 4 bits para claves y 2 bits para valores.
- GPU recomendadas: NVIDIA GB10 (sm_121a) es el objetivo explicito del formato PWV5-2048. Tambien es compatible con GPUs Blackwell en general; no se confirma compatibilidad con arquitecturas anteriores.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-10 GB de VRAM para pesos, aunque el contexto largo exige mas memoria o compresion de cache.
- Opciones de despliegue: libreria custom del autor (formato TFP5/TFP5 v5), con soporte de decodificacion especulativa mediante DotH-DWarp-v1. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 526,9 GWeights/s en GB10 para gate_proj a 2,50 bpw, un 12,6 por ciento mas rapido que a 3,0 bpw. No se proporcionan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Asym-TFQ5-3.00bpw | 15B / 2,5B | 512K | Apache 2.0 | safetensors TFP5 custom | Cuantizacion asimetrica, 8,01 GB |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B / 2,5B | 512K | Apache 2.0 | safetensors BF16 | Referencia sin cuantizar, 30,01 GB |
| doth4580/MiniCPM5-15B-A2.5B-DotH-DWarp-v1 | 15B / 2,5B | 512K | Apache 2.0 | safetensors | Drafter especulativo, paridad de taps 0,99299 |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El formato de pesos es propietario (TFP5 v5 / PWV5-2048 v5) y requiere la libreria custom del autor; no es compatible con herramientas estandar como llama.cpp, Ollama o vLLM.
- La cuantizacion introduce una perdida de fidelidad medible: KL de 0,05976 nats a T=1,0 y caida de perplejidad del 0,50 por ciento, con mayor degradacion en el dominio chat (KL 0,07349).
- El rendimiento esta optimizado para NVIDIA GB10 (sm_121a); en otras arquitecturas el throughput puede ser inferior o no estar soportado.
- Idiomas limitados a ingles, chino y codigo; el rendimiento en castellano no esta evaluado ni garantizado.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion puede amplificarlo en dominios de cola larga no representados en calibracion.
- El conjunto de calibracion tiene 393.216 tokens y cubre cuatro dominios (prose, code_tools, math_think, chat); dominios fuera de esa distribucion pueden degradarse mas.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de una libreria custom debe verificarse antes de desplegar en produccion.
- El numero de parametros del tensor safetensors (1.413.011.680) no coincide con los 15B declarados en la model card; conviene verificar la integridad del repo antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doth4580/MiniCPM5-15B-A2.5B-Asym-TFQ5-3.00bpw
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Drafter especulativo DotH-DWarp-v1: https://huggingface.co/doth4580/MiniCPM5-15B-A2.5B-DotH-DWarp-v1
- Paper SealKV (arXiv:2612.02036): https://arxiv.org/abs/2612.02036
