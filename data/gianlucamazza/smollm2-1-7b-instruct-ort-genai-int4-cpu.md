# gianlucamazza/SmolLM2-1.7B-Instruct-ort-genai-int4-cpu

## Resumen

SmolLM2-1.7B-Instruct-ort-genai-int4-cpu es una exportación cuantizada a int4 del modelo HuggingFaceTB/SmolLM2-1.7B-Instruct, empaquetada en formato ONNX para su ejecución con ONNX Runtime GenAI sobre el proveedor de ejecución de CPU. No se trata de un modelo nuevo ni de un ajuste fino: el autor de este repositorio, gianlucamazza, ha convertido y cuantizado los pesos originales del equipo SmolLM de Hugging Face para que puedan ejecutarse en un procesador convencional sin necesidad de GPU. El artefacto forma parte del catálogo del proyecto xllama, orientado a ejecutar modelos pequeños en consolas Xbox Series X|S en modo desarrollador.

El modelo base SmolLM2-1.7B-Instruct es un transformer decoder-only de 1.700 millones de parámetros, entrenado para seguir instrucciones y con una ventana de contexto configurada en 8192 tokens en este paquete. La cuantización int4 reduce el peso del archivo hasta unos 1,5 GB, lo que permite desplegarlo en entornos con recursos limitados. Es relevante para desarrolladores que necesitan probar un modelo instruct de tamaño medio en CPU, con un formato portable y una receta de conversión reproducible, aunque el propio autor lo etiqueta como experimental y sin evaluación de calidad publicada.

La ficha describe tanto el artefacto cuantizado (formato, ficheros, receta de conversión, rendimiento medido) como las capacidades heredadas del modelo base original, indicando en cada caso qué datos provienen de la model card y cuáles no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base SmolLM2-1.7B-Instruct) |
| Parametros totales | 1.700 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (según `genai_config.json`) |
| Tipos de cuantizacion | int4 (pesos almacenados como enteros de 4 bits); el modelo base admite fp16/bf16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (archivo único `model.onnx`, sin `.onnx.data` externo) |
| Libreria de inferencia | onnxruntime-genai 0.14.1 (versión fijada en la build de xllama) |
| Tamano del repo | 1,5 GB |
| Tamano del archivo de pesos | 1.474.861.442 bytes (~1,37 GiB) |
| Proveedor de ejecución | CPU |

## Arquitectura y entrenamiento

El modelo base SmolLM2-1.7B-Instruct es un transformer decoder-only de 1.700 millones de parámetros desarrollado por el equipo SmolLM de Hugging Face. La model card de este repositorio no incluye detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo original; esa información corresponde a la model card upstream de HuggingFaceTB/SmolLM2-1.7B-Instruct y no se reproduce aquí. Lo que sí está documentado en este repositorio es el proceso de conversión: los pesos se exportaron a ONNX con el model builder de ONNX Runtime GenAI usando el patrón `-p int4 -e cpu`, y posteriormente se fusionaron los datos externos en un único `model.onnx` mediante `scripts/merge_onnx_external_data.py`.

La innovación técnica de este artefacto no está en la arquitectura, sino en el empaquetado: un único archivo ONNX de ~1,4 GB con pesos int4, acompañado de `genai_config.json`, `tokenizer.json` y `tokenizer_config.json`, pensado para el proveedor de CPU de ONNX Runtime GenAI. La receta de conversión es inferida, no registrada: el autor indica que el comando exacto no se conservó y que la revisión upstream de Hugging Face usada como entrada de conversión no está registrada. Las versiones del builder, torch, transformers y onnx empleadas tampoco se documentan. La versión de ONNX Runtime GenAI fijada en la build enviada es la 0.14.1 (commit `a30f479af016cb098688726831a9acbb8d19f0b2`).

## Capacidades

- Generación de texto instructiva: el modelo base está entrenado para seguir instrucciones, por lo que este artefacto hereda esa capacidad (sujeta a la pérdida de calidad de la cuantización int4).
- Razonamiento y respuesta a preguntas en inglés: el modelo base está orientado principalmente al inglés.
- Generación de código y tareas de matemáticas básicas: capacidades propias del modelo base SmolLM2-1.7B-Instruct, no evaluadas específicamente en esta cuantización.
- Conversación multi-turno: soportada por la ventana de contexto de 8192 tokens configurada en `genai_config.json`.
- Ejecución en CPU sin GPU: el proveedor de ejecución es CPU, lo que permite desplegarlo en equipos sin acelerador.
- Formato portable ONNX: compatible con el ecosistema ONNX Runtime GenAI.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Pruebas de concepto en CPU: desarrolladores que quieren evaluar un modelo instruct de 1,7B con ONNX Runtime GenAI en un procesador convencional sin escribir la conversión ellos mismos. El paquete incluye todos los ficheros necesarios (`model.onnx`, `genai_config.json`, tokenizer) y una receta de conversión documentada.
- Despliegue en entornos con recursos limitados: con un peso de ~1,4 GB y un pico de RAM medido de 2324 MiB en Xbox Series S, el modelo cabe en equipos con 4 GB de memoria o más, lo que lo hace apto para dispositivos de borde o estaciones de trabajo modestas.
- Prototipado de asistentes conversacionales en inglés: la ventana de 8192 tokens permite mantener conversaciones multi-turno con contexto moderado, adecuado para demos y validación de flujos de chat.
- Integración en pipelines de CI/CD para pruebas de inferencia: al ser un artefacto ONNX con checksums publicados (seis valores sha256), puede usarse como fixture reproducible en tests automatizados de despliegue de modelos.
- Evaluación comparativa de cuantizaciones: sirve como referencia int4 frente al modelo base fp16/bf16 para medir la degradación de calidad en tareas concretas, tal como recomienda el propio autor.
- Ejecución en consolas Xbox Series X|S en modo desarrollador: el artefacto forma parte del catálogo de xllama y está pensado para su uso a través de esa aplicación sideloaded, con mediciones publicadas de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica explícitamente que no hay evaluación de calidad publicada para esta cuantización.

Sí se publican mediciones de throughput en Xbox Series S (campaña `2026-11-15-remeasure-1533`, fila resumen de SmolLM2-1.7B int4 ORT-GenAI CPU en `docs/benchmarks.md` de xllama):

| Metrica | Valor |
|---|---:|
| Prefill (tok/s) | 61,1 |
| Decode (tok/s) | 21,0 |
| Decode min–max (n=3) | 20,8–21,7 |
| Pico de RAM (MiB) | 2324 |

El autor advierte de una salvedad sobre los hashes en la sección de throughput medido; los datos corresponden únicamente a una consola Series S y no son extrapolables a otro hardware.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el proveedor de CPU; el pico de RAM medido es de 2324 MiB en Xbox Series S.
- GPU recomendadas: no aplica; el artefacto está compilado para el proveedor de ejecución de CPU. Para GPU habría que usar otra exportación (por ejemplo, fp16 en CUDA).
- Cabe en GPU de consumo: no aplica a este artefacto concreto (orientado a CPU); el modelo base de 1,7B en fp16 cabría en GPUs de consumo con suficiente VRAM, pero no es el caso de esta conversión.
- Opciones de despliegue: ONNX Runtime GenAI (versión fijada 0.14.1) sobre CPU; integración con la aplicación xllama en Xbox Series X|S en modo desarrollador.
- Latencia y throughput estimados: 61,1 tok/s de prefill y 21,0 tok/s de decode (rango 20,8–21,7, n=3) medidos en Xbox Series S; no hay mediciones para otras CPUs.
- Almacenamiento: ~1,5 GB para el repositorio completo; el archivo `model.onnx` ocupa 1.474.861.442 bytes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de esta cuantización que permitan una comparación rigurosa con alternativas. A continuación se comparan características estructurales con el modelo base original y con el formato de referencia:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-1.7B-Instruct-ort-genai-int4-cpu (este) | 1,7B (int4) | 8192 | ONNX int4, CPU | Apache 2.0 | Hugging Face, ~1,5 GB |
| HuggingFaceTB/SmolLM2-1.7B-Instruct (base) | 1,7B | no disponible en esta ficha | safetensors fp16/bf16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, etc.) | 1,7B | según configuración | GGUF / otros | Apache 2.0 | no disponible en la información proporcionada |

La comparación de rendimiento entre estas variantes no está disponible; el autor recomienda verificar las salidas en la tarea propia antes de confiar en la versión int4.

## Limitaciones y advertencias

- Estado experimental: no hay evaluación de calidad publicada para esta cuantización; se espera cierta pérdida de calidad frente al modelo original en fp16/bf16.
- Idioma: el modelo base está orientado principalmente al inglés y puede producir salidas inexactas o sesgadas, según la model card upstream.
- Revisión upstream no registrada: no se documenta qué revisión de HuggingFaceTB/SmolLM2-1.7B-Instruct se usó como entrada de conversión, ni las versiones del builder, torch, transformers y onnx.
- Sesgos conocidos: la model card remite a la sección de limitaciones del modelo base; no se detallan sesgos específicos en esta información.
- Riesgo de alucinación: inherente al modelo base; no cuantificado para esta conversión.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad del artefacto cuantizado.
- Uso en consola: medido solo en Xbox Series S; no es un sustituto directo para títulos de Store o juegos, y el uso en consola requiere modo desarrollador.
- Afiliación: proyecto independiente, no afiliado ni respaldado por Microsoft ni por Hugging Face.
- Tool calling, agentes y multimodalidad: no documentados para este artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gianlucamazza/SmolLM2-1.7B-Instruct-ort-genai-int4-cpu
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- ONNX Runtime GenAI: https://github.com/microsoft/onnxruntime-genai
- Proyecto xllama: https://github.com/gianlucamazza/xllama
