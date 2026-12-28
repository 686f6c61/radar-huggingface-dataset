# litert-community/NVIDIA-Nemotron-Labs-Dory2.0-4B

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B es un modelo de generacion de texto de 4.000 millones de parametros desarrollado por NVIDIA Labs, distribuido en formato LiteRT-LM por la comunidad `litert-community` para su ejecucion con el runtime LiteRT-LM de Google. Esta ficha corresponde a la variante cuantizada a int4 del modelo base `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, empaquetada en un unico archivo `.litertlm` de 2,3 GB con soporte para backend GPU y CPU.

El modelo resuelve la necesidad de ejecutar un LLM de 4B con modo razonamiento (thinking) en portatiles con Apple silicon y dispositivos moviles Android, sin depender de CUDA ni de infraestructura en la nube. La variante LiteRT-LM limita la ventana de contexto a 4.096 tokens compartidos entre pregunta, pensamiento y respuesta, y reduce el alcance idiomatico a ingles. Es relevante ahora porque LiteRT-LM 0.21.0 permite inferencia local con aceleracion GPU en Apple M5 Max a 1.351 tokens/s de prefill y 112,1 tokens/s de decodificacion, con 3,5 GB de memoria.

El modelo implementa una innovacion destacable: repetir sus capas intermedias dos veces por cada token, un mecanismo de profundidad recurrente que NVIDIA recomienda como configuracion inicial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se confirma repeticion de capas intermedias dos veces por token) |
| Parametros totales | 4B (4.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens en la variante LiteRT-LM (el original admite hasta 256K con vLLM) |
| Tipos de cuantizacion | int4 (archivo `.litertlm`) |
| Idiomas soportados | ingles |
| Licencia | openmdw-1.1 |
| Formato de pesos | LiteRT-LM (`.litertlm`), archivo int4 de 2,3 GB |

## Arquitectura y entrenamiento

El modelo es una variante de NVIDIA Nemotron Labs Dory2.0 de 4.000 millones de parametros. La model card confirma una innovacion concreta: el archivo LiteRT-LM ejecuta las capas intermedias del modelo dos veces por cada token, siguiendo la recomendacion de NVIDIA como punto de partida. No se especifica en la informacion disponible si la arquitectura base es transformer denso, MoE, SSM hibrida u otra, ni el numero de capas o dimensiones.

No se han publicado en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF, DPO u otras tecnicas de alineamiento. La model card tampoco describe metodos de decodificacion especulativa, atencion lineal u otras optimizaciones aparte de la repeticion de capas.

## Capacidades

- Generacion de texto en ingles con modo razonamiento activable o desactivable mediante control de tipo switch.
- Modo thinking: el modelo piensa antes de responder por defecto, con presupuesto configurable de tokens de pensamiento (por ejemplo, 1.024 tokens en el script de ejemplo para reservar espacio a la respuesta).
- Decodificacion greedy configurada por defecto (`top_k=1`) en el manifiesto.
- Ejecucion en backend GPU y CPU segun la plataforma.
- No soporta vision.
- No soporta audio.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso mas alla del modo thinking.
- Capacidades multilingues limitadas al ingles: la model card advierte que en arabe, coreano y aleman el archivo es menos preciso que el original de NVIDIA, especialmente en arabe.

## Casos de uso

- Asistente local en portatil Apple silicon: el modelo corre en GPU de un Mac con Apple M5 Max y 64 GB, con 1.351 tokens/s de lectura de prompt y 112,1 tokens/s de escritura, adecuado para chat interactivo sin envio de datos a la nube.
- Aplicaciones Android on-device: funciona en las GPU de un Galaxy S26 (Snapdragon SM8850, Android 16) y un Pixel 9 Pro (Android 15) usando el programa C++ `litert_lm_advanced_main` con thinking desactivado, para asistentes embebidos en movilidad.
- Procesamiento local de preguntas con razonamiento: el modo thinking con presupuesto de 1.024 tokens permite tareas que requieren cadena de pensamiento en un formato compacto de 4.096 tokens totales.
- Prototipado rapido en Linux x86-64 sin GPU: la variante funciona en CPU en Linux, util para pruebas de integracion y validacion de pipelines LiteRT-LM antes de desplegar en dispositivo.
- Educacion y demos offline: el archivo int4 de 2,3 GB se distribuye por `hf download` y se ejecuta con un script de unas decenas de lineas, apto para talleres y demostraciones sin conectividad.
- Evaluacion de cuantizacion: util como referencia para medir perdida de calidad int4 frente al modelo BF16 original de NVIDIA en tareas en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

Los unicos datos de rendimiento son de latencia y memoria en hardware concreto:

| Metrica | Valor | Condiciones |
|---|---|---|
| Lectura de prompt | 1351 tokens/s | Apple M5 Max 64 GB, GPU, prompt de 1024 tokens |
| Escritura de respuesta | 112,1 tokens/s | Apple M5 Max 64 GB, GPU |
| Memoria usada | 3,5 GB | Apple M5 Max 64 GB, GPU |
| Tiempo por token | aproximadamente 8,9 ms | derivado de 112,1 tokens/s |

## Requisitos de hardware

- VRAM o memoria estimada: 3,5 GB en el arranque medido en Apple M5 Max con backend GPU; el archivo pesa 2,3 GB en disco.
- GPU recomendadas: Apple silicon de la clase M5 Max con 64 GB (unica configuracion Apple probada y recomendada por el autor); GPU Snapdragon SM8850 (Galaxy S26) y Pixel 9 Pro (Android 15) probadas con `litert_lm_advanced_main` para dos preguntas cortas sin thinking.
- CPU: funciona en CPU de Apple M5 Max y en CPU de Linux x86-64.
- Cabe en GPU consumer: si, en Apple silicon de gama alta; no se han probado otras Macs, otros telefonos, GPU Linux ni Windows.
- Opciones de despliegue: LiteRT-LM 0.21.0 o superior con `pip install litert-lm==0.21.0 huggingface_hub`; ejecucion mediante `litert-lm run --from-huggingface-repo` o carga del archivo en cache de Hugging Face. La model card recomienda usar el original de NVIDIA con vLLM en GPU NVIDIA para contextos mayores de 4.096 tokens o para idiomas distintos del ingles.
- Latencia y throughput: 1.351 tokens/s de prefill y 112,1 tokens/s de decodificacion en Apple M5 Max (GPU); el autor indica que la velocidad aun se esta ajustando.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-Labs-Dory2.0-4B (LiteRT-LM int4) | 4B | 4096 (en esta variante) | ingles | openmdw-1.1 | Hugging Face, litert-community |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (original) | 4B | hasta 256K con vLLM | no disponible | openmdw-1.1 (segun el modelo base) | Hugging Face, nvidia |
| Otros modelos de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de terceros no esta disponible en la informacion proporcionada. Frente al BF16 original de NVIDIA, la variante LiteRT-LM reduce el tamano a 2,3 GB en int4, restringe el contexto a 4.096 tokens y muestra peor precision en arabe, coreano y aleman.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos en la informacion disponible.
- Alucinacion: el modo thinking esta activo por defecto y consume tokens del presupuesto compartido de 4.096; LiteRT-LM no informa cuando trunca un pensamiento, por lo que el script de ejemplo recontabiliza tokens manualmente.
- Contexto limitado: pregunta, pensamiento y respuesta comparten 4.096 tokens; para textos mas largos hay que recurrir al modelo original con vLLM en GPU NVIDIA.
- Idioma: solo ingles declarado; la model card advierte perdida de precision en arabe, coreano y aleman respecto al original.
- Versionado del archivo: el 26 de diciembre de 2026 se reemplazo el archivo bajo el mismo nombre por una version mejorada; la primera version (sha256 `416d715d...`) puede perder el hilo en chino, japones o codigo C. La version actual tiene sha256 `606c0722...`. Si se descargo la anterior, hay que volver a ejecutar `hf download`, borrar `~/.litert-lm/cache/huggingface/` antes de relanzar `litert-lm run --from-huggingface-repo`, o eliminar descargas parciales para evitar mezclas de archivos.
- Licencia: openmdw-1.1; revisar los terminos en https://openmdw.ai/license/1-1/ antes de uso comercial.
- Plataformas no validadas: otras Macs, otros telefonos, GPU Linux y Windows no fueron probados; el autor indica que la velocidad aun esta en ajuste.
- Uso de la cache GPU: el script de ejemplo desactiva la cache (`cache_dir=":nocache"`) porque reutilizarla no fue probado en Mac; las pruebas en Android se hicieron con thinking desactivado en dos preguntas cortas.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/NVIDIA-Nemotron-Labs-Dory2.0-4B
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
