# geoffsym/huihui-ai_Huihui-gemma-4-26B-A4B-it-abliterated-basalt

## Resumen

Huihui Gemma 4 26B A4B Abliterated para Basalt es un empaquetado cuantizado del modelo `huihui-ai/Huihui-gemma-4-26B-A4B-it-abliterated`, una variante "abliterated" (con las direcciones de rechazo eliminadas del espacio de activaciones) del Gemma 4 26B A4B de Google. El pack lo publica el usuario geoffsym y está construido con la herramienta Basalt, un runtime de inferencia centrado en GPUs NVIDIA con soporte para cuantización de precisión mixta y decodificación especulativa nativa.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 26 mil millones de parámetros totales y aproximadamente 4 mil millones activos por token, de ahí la denominación A4B. La cuantización del pack es NVFP4 para los expertos enrutados, FP8 para atención, MLP y cabeza de salida, y BF16 para la torre de visión, lo que reduce el peso a 17,2 GB. Incluye además un drafter (modelo borrador) de Google para decodificación especulativa.

Es relevante porque demuestra un flujo de despliegue de un MoE multimodal de 26B en una GPU de consumo de 16 GB (RTX 5060 Ti) con contexto de hasta 262 144 tokens, gracias a la combinación de cuantización agresiva de expertos y decodificación especulativa. El pack solo funciona con Basalt 0.6.0 o superior sobre arquitectura NVIDIA Blackwell (sm_120).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal con torre de vision |
| Parametros totales | 26B (aproximado, segun denominacion del modelo) |
| Parametros activos | ~4B por token (segun denominacion A4B) |
| Longitud de contexto | Hasta 262 144 tokens (verificado con `--max-context 262144`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 (atencion, MLP, cabeza), BF16 (torre de vision), KV cache FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack propietario del runtime Basalt), 17,2 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 26B de parámetros totales y ~4B activos, con capacidad multimodal (torre de visión en BF16 dentro del pack). La variante "abliterated" del modelo original ha sido modificada por huihui-ai para eliminar las direcciones de activación asociadas al rechazo, lo que cambia el comportamiento del modelo en dominios sensibles pero no altera la arquitectura ni el entrenamiento original de Google.

El pack de Basalt aplica una cuantización de precisión mixta: los expertos enrutados (la mayor parte del peso) se comprimen a NVFP4, mientras que atención, MLP y cabeza de salida se mantienen en FP8 y la torre de visión en BF16. Se integra el drafter `google/gemma-4-26B-A4B-it-assistant` para decodificación especulativa, con una tasa de aceptación medida del 51,3 %. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de RLHF/DPO del modelo original en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal (el pack incluye torre de visión en BF16).
- Procesamiento de imágenes mediante la torre de visión, con modo `--vision dynamic` en Basalt.
- Contexto largo de hasta 262 144 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Decodificación especulativa con drafter dedicado, que acelera la generación.
- Comportamiento "abliterated": menor tendencia al rechazo en peticiones que el modelo original rechazaría.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: el pack está verificado en una RTX 5060 Ti de 16 GB con 11,27 GiB de VRAM, lo que permite ejecutar un MoE de 26B en hardware de gama media-alta doméstica.
- Procesamiento de documentos largos: con 262 144 tokens de contexto se pueden analizar contratos, informes o bases de código completas en una sola pasada.
- Análisis de imágenes con contexto textual: la torre de visión en BF16 permite tareas de descripción, extracción de datos de capturas o documentos escaneados combinadas con razonamiento sobre texto extenso.
- Generación asistida de texto en local con baja latencia: los 105,9 t/s de generación medidos con decodificación especulativa lo hacen viable para asistentes interactivos en escritorio.
- Investigación sobre alineación y comportamiento: la variante abliterated permite estudiar diferencias de respuesta frente al modelo original en dominios sensibles.
- Prototipado de pipelines multimodales sin infraestructura cloud: al caber en 16 GB de VRAM, se puede iterar en estación de trabajo sin depender de APIs externas.
- Evaluación de cuantización NVFP4: sirve como referencia para medir la pérdida de calidad de NVFP4 frente a FP8/BF16 en un MoE de 26B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son métricas de inferencia medidas por el autor del pack:

| Metrica | Valor | Condiciones |
|---|---|---|
| Prompt processing (PP) | 1721,5 t/s | RTX 5060 Ti 16 GB, contexto 262144, KV FP16, vision dynamic |
| Token generation (TG) | 105,9 t/s | Mismas condiciones |
| Aceptacion del drafter | 51,3 % | Decodificacion especulativa |
| VRAM utilizada | 11,27 GiB | Mismas condiciones |
| RAM utilizada | 12,24 GiB | Mismas condiciones |

## Requisitos de hardware

- VRAM estimada: 11,27 GiB medidos en la configuración verificada (contexto máximo, KV FP16, visión dinámica). El pack pesa 17,2 GB en disco, pero la carga en VRAM es menor gracias a la gestión del runtime.
- GPU recomendadas: NVIDIA Blackwell con `sm_120` (RTX 50xx, B100/B200). El runtime Basalt 0.6.0+ requiere esta arquitectura; no funciona en GPUs anteriores (Ampere, Ada).
- Cabe en GPU de consumo: sí, verificado en RTX 5060 Ti de 16 GB. GPUs Blackwell con menos de 16 GB no están verificadas.
- Opciones de despliegue: exclusivamente el runtime Basalt (versión 0.6.0 o superior). No hay soporte para vLLM, llama.cpp, Ollama ni TGI con este formato `.basalt`.
- Latencia y throughput: 1721,5 t/s en prompt processing y 105,9 t/s en generación en la RTX 5060 Ti 16 GB de referencia.
- RAM del sistema: 12,24 GiB en la configuración verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (Huihui Gemma 4 26B A4B Abliterated Basalt) | 26B totales, ~4B activos | 262 144 | Apache 2.0 | `.basalt`, Basalt 0.6.0+ | Hugging Face, 0 descargas |
| huihui-ai/Huihui-gemma-4-26B-A4B-it-abliterated | 26B totales, ~4B activos | no disponible | Apache 2.0 (segun pack) | safetensors (presumible) | Hugging Face |
| jesdga/Gemma-4-Basalt (26B-A4B) | 26B totales, ~4B activos | no disponible | no disponible | `.basalt`, Basalt 0.6.0+ | Hugging Face |
| google/gemma-4-26B-A4B-it | 26B totales, ~4B activos | no disponible | Gemma (no Apache) | no disponible | Hugging Face |

## Limitaciones y advertencias

- La variante abliterated elimina los mecanismos de rechazo, lo que puede producir respuestas inapropiadas, inseguras o dañinas en dominios sensibles; no es recomendable para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni benchmarks de calidad para esta cuantización.
- El pack solo funciona en GPUs NVIDIA Blackwell (`sm_120`) con Basalt 0.6.0+; no es portable a otros runtimes ni a GPUs anteriores.
- La cuantización NVFP4 de los expertos puede degradar la calidad frente al modelo en BF16; no se han publicado comparativas de calidad.
- El modelo base es una modificación no oficial de Gemma 4; la licencia Apache 2.0 aplicada al pack debe verificarse frente a los términos originales de Gemma.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento multilingüe específico.
- Sin descargas ni likes en el momento de la consulta: no hay validación comunitaria del pack.
- El repositorio ocupa 18,4 GB; se requiere espacio en disco suficiente además de la VRAM.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/geoffsym/huihui-ai_Huihui-gemma-4-26B-A4B-it-abliterated-basalt
- Modelo base: https://huggingface.co/huihui-ai/Huihui-gemma-4-26B-A4B-it-abliterated
- Pack de referencia oficial: https://huggingface.co/jesdga/Gemma-4-Basalt
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Documentación de Gemma 4 en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
- Drafter: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
