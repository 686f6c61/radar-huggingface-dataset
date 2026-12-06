# mradermacher/SwAP-1.5B-GGUF

## Resumen

SwAP-1.5B es un modelo de lenguaje de 1.500 millones de parametros (1.777.088.000 reales segun los pesos en safetensors) desarrollado originalmente por Kaylee0501 y especializado en razonamiento matematico eficiente mediante cadenas de pensamiento (chain-of-thought). La version aqui descrita es una cuantizacion GGUF publicada por mradermacher, que facilita su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

El modelo parte de una base de 1.5B parametros y ha sido afinado con GRPO (Group Relative Policy Optimization) sobre el dataset agentica-org/DeepScaleR-Preview-Dataset, una coleccion orientada a problemas de razonamiento matematico de competicion. La etiqueta "swap" y "efficient-reasoning" sugiere un enfoque en reducir la longitud de las cadenas de razonamiento sin sacrificar precision, un area de creciente interes para abaratar la inferencia en tareas de matematicas y logica.

Su relevancia actual radica en que ofrece capacidades de razonamiento explicito en un tamano muy reducido, lo que permite ejecutarlo en GPU de consumo e incluso en CPU. La licencia MIT y la disponibilidad de cuantizaciones desde Q2_K (0.9 GB) hasta f16 (3.7 GB) lo convierten en una opcion practica para prototipado, experimentacion e integracion en pipelines locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de la base SwAP-1.5B; detalles internos no disponibles) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones estaticas); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo transformer de 1.5B parametros derivado de Kaylee0501/SwAP-1.5B. El entrenamiento original empleo GRPO, una variante de optimizacion por politicas (RL) que compara grupos de respuestas generadas para reforzar las cadenas de razonamiento mas efectivas, sobre el dataset agentica-org/DeepScaleR-Preview-Dataset, orientado a problemas matematicos. Las etiquetas "efficient-reasoning" y "swap" apuntan a un objetivo de razonamiento mas corto y economico que el de modelos chain-of-thought convencionales.

La version publicada por mradermacher es una cuantizacion estatica en formato GGUF, sin cuantizaciones ponderadas/imatrix en el momento de la publicacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases adicionales de SFT o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico con cadenas de pensamiento explicitas (chain-of-thought), incluyendo etiquetas think.
- Razonamiento eficiente: el entrenamiento con GRPO sobre DeepScaleR busca respuestas correctas con cadenas mas breves.
- Soporte de conversacion multi-turno (tag conversational).
- Compatible con endpoints (tag endpoints_compatible).
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes multi-paso.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo esta afinado especificamente para este dominio, por lo que puede emplearse como solucionador local de ejercicios de algebra, aritmetica y logica con razonamiento paso a paso visible.
- Tutoria educativa automatizada: al exponer su cadena de razonamiento, resulta util para generar explicaciones didacticas de problemas matematicos en ingles, revisables por el estudiante.
- Prototipado de pipelines de razonamiento en local: su tamano (1.2 GB en Q4_K_M) permite iterar rapidamente en portatiles sin GPU dedicada usando llama.cpp u Ollama.
- Evaluacion de tecnicas de razonamiento eficiente: sirve como banco de pruebas para comparar longitud de cadena frente a precision en experimentos academicos.
- Generacion de datasets sinteticos de matematicas: puede producir soluciones razonadas que luego se filtren y reutilicen para entrenar modelos mayores.
- Asistente de calculo en aplicaciones de escritorio: integrable en herramientas ofimimaticas o CLI que necesiten resolver operaciones con explicacion, con baja latencia en CPU.
- Filtrado y verificacion de respuestas: como modelo pequeno, puede usarse en cascada para prefiltrar soluciones antes de invocar un modelo mayor, reduciendo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.0-1.3 GB en Q3/Q4, 1.4-1.6 GB en Q5/Q6, 2.0 GB en Q8_0 y 3.7 GB en f16 (los tamanos de archivo coinciden con el uso de memoria, mas overhead del runtime).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 lo ejecutan con holgura.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera inferencia interactiva en CPU y muy rapida en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| SwAP-1.5B (este) | 1.78B | no disponible | Razonamiento matematico eficiente (GRPO) | MIT | GGUF, safetensors |
| Qwen2.5-Math-1.5B | 1.5B | 4K (tipico) | Matematicas | Apache 2.0 | safetensors, GGUF |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | 32K (tipico) | Razonamiento destilado | MIT | safetensors, GGUF |

No se dispone de datos de rendimiento comparativo para SwAP-1.5B en la informacion proporcionada; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo entrenado principalmente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion en matematicas fuera del dominio de entrenamiento; las cadenas de razonamiento pueden contener pasos plausibles pero incorrectos.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso en agentes.
- La longitud de contexto no esta especificada; asumir ventanas cortas en produccion.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_M) pueden degradar notablemente la calidad del razonamiento; se recomienda Q4_K_M o superior.
- No hay cuantizaciones ponderadas/imatrix publicadas por el autor de la cuantizacion.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base Kaylee0501/SwAP-1.5B y del dataset utilizado.
- El modelo es de muy reciente publicacion (diciembre de 2026) y cuenta con escasa validacion independiente (0 likes, ~1900 descargas).

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SwAP-1.5B-GGUF
- Modelo base: https://huggingface.co/Kaylee0501/SwAP-1.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/agentica-org/DeepScaleR-Preview-Dataset
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#SwAP-1.5B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
