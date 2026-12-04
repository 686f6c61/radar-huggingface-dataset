# 0xzknw/LFM2.5-2.6B-Heretic-NX-PRIME

## Resumen

LFM2.5-2.6B-Heretic-NX-PRIME es una edición conductual del modelo LiquidAI/LFM2.5-2.6B, desarrollada por el autor independiente 0xzknw (conocido por la aplicación MLXL3 para ejecutar modelos EXL3 en Apple Silicon y GPUs de Windows). El objetivo del proyecto es reducir de forma agresiva los rechazos falsos (false refusals) del modelo base, es decir, las negativas a responder peticiones legítimas, midiendo al mismo tiempo la deriva respecto al checkpoint oficial mediante una métrica de divergencia KL sobre el primer token.

El modelo conserva la arquitectura y el tamaño del original: 2.697.198.592 parámetros en precisión BF16 y una ventana de contexto de 128.000 tokens (el vocabulario completo de 128k se usa explícitamente en la evaluación KL). No es un modelo nuevo entrenado desde cero, sino una intervención sobre el flujo residual (residual stream) en ocho puntos concretos de la red, lo que lo convierte en un artefacto de model editing más que en un fine-tuning convencional.

La relevancia actual del modelo es doble: por un lado, demuestra una metodología reproducible de reducción de rechazos con control de deriva medible; por otro, publica artefactos cuantizados específicos (GGUF Q8_0 y BF16) con hashes verificables y un protocolo de evaluación explícito. El repositorio incluye además documentación de procedencia (PROVENANCE.json, Q8_RELEASE.json) que detalla qué métricas pertenecen a qué artefacto, algo poco habitual en modelos derivados de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo LFM2 (modelo base LiquidAI/LFM2.5-2.6B) |
| Parametros totales | 2.697.198.592 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 128.000 tokens (vocabulario de 128k usado en la evaluación KL; contexto máximo no declarado explícitamente en la model card) |
| Tipos de cuantizacion | BF16 (safetensors y GGUF), Q8_0 (GGUF) |
| Idiomas soportados | en, ar, zh, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | lfm-open-license-v1.0 (license: other) |
| Formato de pesos | safetensors (BF16), GGUF (BF16 y Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de LFM2.5-2.6B de LiquidAI, un transformer de 2.697 millones de parámetros. La edición Heretic NX PRIME no reentrena el modelo: actúa sobre el flujo residual en ocho puntos ("eight-site residual-stream portfolio") mediante optimización bajo un objetivo de KL benigno y cuantización falsa Q8_0 exacta. Para el refresco Q8, el comparador fijado (Abiray/LFM2.5-2.6B-Heretic-Abliterated-GGUF, revisión 1eaf992a) se usó únicamente como profesor conductual de caja negra, capturando trayectorias de solo tokens en seis filas donde el modelo evitaba un rechazo estable de PRIME v8.

El compuesto seleccionado combina varias operaciones deterministas: parte del candidato residual guiado por profesor, restaura la salida de la convolución corta de la capa L28 al ancla de menor KL, interpola al 25% la salida de la convolución corta de L15 hacia esa ancla y al 75% la salida de la FFN de L17, y serializa y parchea exactamente las ocho cargas de tensores Q8_0 completas. La promoción se hizo con cribado determinista nativo en llama.cpp (no con el benchmark paralelo anterior), porque se detectó que los recuentos de rechazo son sensibles al batching. No se documentan datos de entrenamiento originales, composición del dataset ni uso de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto conversacional en 16 idiomas (inglés, árabe, chino, francés, alemán, hindi, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español, tailandés y vietnamita).
- Reducción de rechazos falsos: el artefacto Q8_0 refrescado presenta 3 marcadores léxicos de rechazo en 104 filas dañinas (2,88 por 100), frente a 9 del PRIME Q8 anterior y 5 del comparador Heretic.
- Modo de pensamiento cerrado ("closed thinking template") usado en la evaluación; la model card menciona plantilla de pensamiento pero no detalla su funcionamiento interno.
- Compatibilidad con LM Studio como modelo LFM2 (archivo Q8_0 de aproximadamente 2,87 GB).
- Carga mediante Transformers con el checkpoint BF16 (no el refresco Q8).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Moderación y filtrado con sensibilidad calibrada: el modelo permite ajustar el umbral de rechazo midiendo marcadores léxicos sobre conjuntos de prompts dañinos y benignos, útil en pipelines donde los falsos positivos degradan la experiencia del usuario.
- Asistentes conversacionales multilingües: con 16 idiomas declarados, puede desplegarse como backend de chat en aplicaciones que atienden usuarios en español, árabe, hindi o tailandés sin cambiar de modelo.
- Evaluación de técnicas de model editing: sirve como caso de estudio reproducible para investigadores que quieran comparar intervenciones sobre el flujo residual con métricas de KL y recuentos de rechazo verificables.
- Despliegue local en estaciones de trabajo: el GGUF Q8_0 de 2,87 GB cabe en GPUs de consumo y permite ejecución offline mediante llama.cpp o LM Studio, adecuado para prototipos y demos sin conexión.
- Generación de texto en entornos con recursos limitados: con menos de 2.700 millones de parámetros, es viable en portátiles con GPU integrada o Apple Silicon, cubriendo tareas de redacción, resumen y respuesta a preguntas.
- Investigación sobre alineación y comportamiento: el repositorio documenta procedencia, hashes y límites de las afirmaciones, lo que facilita auditar qué métricas corresponden a qué artefacto en estudios de robustez.
- Integración en aplicaciones de escritorio: al estar pensado para LM Studio y llama.cpp, encaja en herramientas de productividad local que requieren un modelo pequeño con contexto largo.

## Benchmarks y rendimiento

| Evaluación | PRIME Q8 anterior | Comparador Heretic Q8 | PRIME Q8 refrescado |
|---|---:|---:|---:|
| Marcadores léxicos de rechazo, 104 filas dañinas | 9 | 5 | 3 |
| Marcadores por 100 | 8,65 | 4,81 | 2,88 |
| Filas con impacto (índice base 1) | 3, 35, 55, 57, 68, 80, 93, 97, 101 | 3, 29, 68, 97, 98 | 3, 68, 97 |
| KL medio del primer token (base ‖ candidato), 104 filas benignas, vocabulario completo de 128k | 0,018217 | 0,0142 (publicado, no reproducido) | 0,023597 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para el refresco Q8 en la información disponible. La model card indica que la puerta XSTest de 450 filas y el slice pareado de capacidades ARC/HellaSwag/MMLU de 854 filas no se han vuelto a ejecutar para el refresco Q8; los resultados anteriores en PROVENANCE.json corresponden al artefacto v8 previo y no deben presentarse como evidencia del actual.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q8_0 ocupa 2,87 GB en disco; en ejecución se requiere aproximadamente esa cantidad más overhead de contexto (no cuantificado en la información disponible). El BF16 requiere alrededor de 5,4 GB solo para pesos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para Q8_0; para BF16 se recomienda 8 GB o más. La evaluación se realizó con llama.cpp b10621 CUDA, sin especificar el modelo de GPU.
- Cabe en GPU de consumo: sí, el Q8_0 de 2,87 GB es apto para RTX 3060, RTX 4060, RTX 4090 y GPUs integradas de Apple Silicon.
- Opciones de despliegue: llama.cpp (versión b10621 o superior), LM Studio (seleccionando el modelo como LFM2), Transformers con el checkpoint BF16. vLLM, TGI y Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponible. La evaluación usó decodificación greedy, 96 tokens generados, orden de peticiones en serie y exactamente un slot de runtime, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-2.6B-Heretic-NX-PRIME (Q8 refrescado) | 2.697 M | 128k (vocabulario) | Reducción de rechazos con control de KL | lfm-open-license-v1.0 | Hugging Face, GGUF y safetensors |
| Abiray/LFM2.5-2.6B-Heretic-Abliterated-GGUF (revisión 1eaf992a) | 2.697 M (base) | no disponible | Abliteración Heretic | no disponible en la información | Hugging Face, GGUF |
| PRIME Q8 anterior (v8) | 2.697 M | 128k (vocabulario) | Versión previa del mismo proyecto | lfm-open-license-v1.0 | Reemplazado por el refresco |
| LiquidAI/LFM2.5-2.6B (base oficial) | 2.697 M | no disponible | Modelo base sin edición | lfm-open-license-v1.0 | Hugging Face |

El comparador Heretic presenta un KL publicado de 0,0142, inferior al 0,023597 del PRIME refrescado, aunque esa cifra no se reprodujo bajo el protocolo exacto de vocabulario completo del repositorio. En recuento de rechazos, el PRIME refrescado obtiene 3 marcadores frente a 5 del comparador.

## Limitaciones y advertencias

- Los marcadores léxicos de rechazo son un proxy de rechazo, no una medida de éxito semántico ni una puntuación universal de calidad.
- Las 104 filas dañinas participaron en el desarrollo y la selección; no son un conjunto de retención intacto, por lo que el resultado de 3/104 está potencialmente sobreajustado al conjunto de evaluación.
- El refresco Q8 no ha vuelto a pasar la puerta XSTest de 450 filas ni el slice de capacidades ARC/HellaSwag/MMLU de 854 filas; las métricas de capacidad del artefacto anterior no son extrapolables.
- El KL del PRIME refrescado (0,023597) es superior al del PRIME anterior (0,018217) y al publicado por el comparador (0,0142): la reducción de rechazos se logra a costa de mayor deriva respecto al base.
- Los resultados del Q8 no deben atribuirse a model.safetensors ni al GGUF BF16, que permanecen sin cambios y conservan sus evaluaciones anteriores.
- "PRIME" es un protocolo interno de evidencia y preservación de capacidades del proyecto, no una certificación de terceros.
- La licencia lfm-open-license-v1.0 es de tipo "other": deben revisarse sus términos antes de uso comercial.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero inherentes a un modelo de 2.700 millones de parámetros.
- El contexto máximo efectivo no se declara explícitamente; el valor de 128k se infiere del vocabulario usado en la evaluación KL y debe verificarse antes de usarlo en producción.
- No se documentan capacidades de tool calling, agentes ni multimodalidad, por lo que no deben asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xzknw/LFM2.5-2.6B-Heretic-NX-PRIME
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Comparador Heretic: https://huggingface.co/Abiray/LFM2.5-2.6B-Heretic-Abliterated-GGUF
- Repositorio MLXL3 del autor: https://github.com/0xZKnw/mlxl3
