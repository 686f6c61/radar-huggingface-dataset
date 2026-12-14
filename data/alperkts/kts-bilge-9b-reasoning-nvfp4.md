# AlperKTS/KTS-Bilge-9B-Reasoning-NVFP4

## Resumen

KTS-Bilge-9B-Reasoning-NVFP4 es una cuantizacion en formato NVFP4 del modelo experimental de razonamiento en turco e ingles KTS-Bilge-9B-Reasoning, desarrollado por el autor independiente AlperKTS (KTS) sobre el modelo base BILGEM-AI/Bilge-9B-base. No es una publicacion oficial de TUBITAK ni de TUBITAK BILGEM: se trata de una version comunitaria construida sobre esa base, segun indica el propio autor en la model card.

El modelo resuelve el problema de desplegar un modelo de 9B con capacidad de razonamiento multi-paso en hardware NVIDIA Blackwell con un consumo de memoria muy reducido. Los pesos se almacenan en FP4 (E2M1) con escalas de bloque de 16 elementos en FP8, usando el formato compressed-tensors y manteniendo la cabeza de salida (`lm_head`) en BF16. Esta pensado especificamente para GPUs SM100/SM120 (RTX 5090, RTX 5080, B200); para Hopper o Ada el autor remite a la variante FP8, y para uso local general a la GGUF.

La relevancia actual radica en que es una de las primeras variantes NVFP4 publicadas para un modelo de razonamiento en turco, un idioma con relativamente pocos modelos abiertos de calidad. El modelo expone modos de pensamiento configurables (low, medium, off, high) mediante parametros de plantilla de chat, lo que permite ajustar el coste computacional segun la tarea. La licencia es `bilge-community-1.0`, de tipo comunitario y no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (tag `qwen3` en el repo); detalles de capas y atencion no disponibles |
| Parametros totales | 9B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor usado en los ejemplos de despliegue de vLLM y TensorRT-LLM) |
| Tipos de cuantizacion | NVFP4: pesos FP4 E2M1 con escalas de bloque-16 en FP8, `lm_head` en BF16; variantes adicionales del mismo autor en BF16, GGUF, MLX 4-bit, MLX 8-bit y FP8 |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (licencia `other`, enlace a LICENSE en el repo) |
| Formato de pesos | safetensors con compressed-tensors; compatible con transformers, vLLM y TensorRT-LLM |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como `qwen3`, por lo que la arquitectura subyacente es un transformer decoder-only de la familia Qwen3, aunque no se detallan numero de capas, dimensiones ocultas ni mecanismo de atencion. El modelo base es BILGEM-AI/Bilge-9B-base, sobre el que el autor aplico un proceso de ajuste fino y de razonamiento para producir KTS-Bilge-9B-Reasoning, y posteriormente una cuantizacion NVFP4 calibrada con datos en turco.

El entrenamiento del modelo original combina una mezcla amplia de datasets en turco, entre ellos MarulAI/Marul-SFT-TR, cisimcik/turkish-chat-max-25k, serhatkagans/turkish-chat-sft-v3, los conjuntos de AlicanKiraz0 (Turkish-SFT-Dataset-v1.0, Turkce-Atlas-Instruct, Turkish-CoT-Instruct-Dataset), erythropygia/ThinkingData-200K-Turkish, yeniguno/turkish-university-entrance-exam-questions y husnu/tquad2. Tambien incluye datos de preferencia y DPO: cbarkinozer/LFM3-1.7B-Turkish-DPO-Constraint-Following-Dataset, malhajar/distilabel-intel-orca-dpo-pairs-tr, veripazari/Turkish-STEM-DPO-Dataset y malhajar/orca_dpo_pairs-tr. No se especifica el numero de tokens de entrenamiento ni la composicion exacta de la mezcla.

La innovacion tecnica principal de esta variante es la cuantizacion NVFP4 con calibracion en turco y escalas de bloque de 16, disenada para aprovechar los kernels FP4 nativos de Blackwell. El modelo expone ademas modos de razonamiento controlables mediante `reasoning_effort` (low, medium, high) y `enable_thinking` en la plantilla de chat, lo que permite desactivar el razonamiento para respuestas rapidas.

## Capacidades

- Generacion de texto conversacional en turco e ingles, con enfasis en turco.
- Razonamiento multi-paso con modos de pensamiento configurables: `low` (recomendado para conocimiento general y preguntas tecnicas), `medium` (matematicas, algoritmos, logica multi-paso), `off` (chat rapido sin razonamiento) y `high` (experimental, problemas complejos).
- Razonamiento matematico y resolucion de problemas tipo examen (el dataset de entrenamiento incluye preguntas de examen de acceso a la universidad en turco).
- Generacion de codigo y algoritmos, segun el modo `medium` recomendado por el autor.
- Separacion entre cadena de razonamiento y respuesta final: vLLM expone `reasoning_content` de forma separada al contenido.
- Capacidades de instruccion y seguimiento de restricciones, reforzadas por datasets DPO de constraint following.
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en turco: el modelo puede mantener conversaciones multi-turno con una ventana de 8192 tokens y responder en registro coloquial, gracias a los datasets de chat turco de su entrenamiento. El modo `off` reduce latencia en respuestas simples.
- Tutoria educativa y resolucion de problemas de examen: entrenado con preguntas de acceso a la universidad turca, puede resolver y explicar problemas de matematicas y ciencias en modo `medium`, mostrando el razonamiento paso a paso.
- Generacion de codigo y explicacion de algoritmos: en modo `medium` el modelo produce soluciones con razonamiento previo, adecuado para asistentes de programacion en entornos turcos.
- Despliegue en estaciones de trabajo con RTX 5090 o 5080: al ser NVFP4, el modelo cabe holgadamente en GPUs de consumo Blackwell, lo que permite ejecutar un modelo de razonamiento de 9B en local con vLLM.
- Procesamiento por lotes en servidores B200: la cuantizacion FP4 reduce el coste de memoria y permite mayor concurrencia en inferencia por lotes, aunque no se publican cifras de throughput.
- Investigacion en cuantizacion de modelos en lenguas de bajos recursos: sirve como referencia para estudiar el impacto de NVFP4 con calibracion en turco frente a BF16 o FP8.
- Chatbot especializado en dominio tecnico en turco con razonamiento desactivable: el modo `low` equilibra calidad y coste para preguntas frecuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 6,8 GB en disco; en inferencia NVFP4 el peso de los parametros es de aproximadamente 4 bits por parametro mas las escalas, por lo que se espera un uso cercano a 5-6 GB de pesos, mas cache KV para 8192 tokens. No se publica una cifra oficial de VRAM.
- GPU recomendadas: NVIDIA Blackwell con soporte SM100/SM120, es decir RTX 5090, RTX 5080, B200. El autor indica explicitamente que para Hopper y Ada se use la variante FP8.
- Cabe en GPU de consumo: si, en RTX 5090 y RTX 5080 (arquitectura Blackwell). En generaciones anteriores no es la variante recomendada.
- Opciones de despliegue: vLLM (`vllm serve` con `--reasoning-parser qwen3`) y TensorRT-LLM (`trtllm-serve --backend pytorch`). La libreria declarada es transformers, pero el uso previsto es via servidores compatibles con OpenAI.
- Latencia y throughput: no disponibles. El autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| KTS-Bilge-9B-Reasoning-NVFP4 | 9B | 8192 | NVFP4 | bilge-community-1.0 | Blackwell (SM100/SM120) |
| KTS-Bilge-9B-Reasoning (BF16) | 9B | no disponible | BF16 | bilge-community-1.0 | GPU genericas |
| KTS-Bilge-9B-Reasoning-FP8 | 9B | no disponible | FP8 | bilge-community-1.0 | Hopper/Ada |
| KTS-Bilge-9B-Reasoning-GGUF | 9B | no disponible | GGUF (multiples) | bilge-community-1.0 | CPU y GPU de consumo |

No se dispone de datos de benchmarks para comparar el rendimiento frente a modelos de otras familias con el mismo tamano o la misma tarea en turco.

## Limitaciones y advertencias

- Modelo experimental y version comunitaria: no es una publicacion oficial de TUBITAK ni de TUBITAK BILGEM, y no cuenta con aprobacion ni certificacion de esas entidades.
- El autor advierte explicitamente de no usar el modelo para decisiones criticas (medicas, legales o financieras).
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de fidelidad ni de tasas de error.
- Cobertura linguistica limitada a turco e ingles; el rendimiento en castellano no esta documentado ni se espera que sea bueno.
- Dependencia de hardware: NVFP4 requiere kernels especificos de Blackwell; en GPUs Hopper o Ada no funcionara de forma optima y el autor remite a otras variantes.
- Licencia no estandar (`bilge-community-1.0`): es necesario revisar LICENSE, NOTICE y TRADEMARK.md antes de cualquier uso comercial; las condiciones exactas de uso comercial no se detallan en la model card.
- El recuento de parametros (9B) procede del nombre del modelo y no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Contexto limitado a 8192 tokens en los ejemplos de despliegue; no se documenta soporte de contextos mayores.
- El modo `high` de razonamiento esta marcado como experimental.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion practica muy limitada por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-NVFP4
- Modelo base (BF16): https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- Variante GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
- Variante MLX 4-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-8bit
- Variante FP8: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-FP8
- Variante Sohbet: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet
- Variante Sohbet GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet-GGUF
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
