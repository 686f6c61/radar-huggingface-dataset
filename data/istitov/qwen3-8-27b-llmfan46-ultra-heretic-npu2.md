# istitov/Qwen3.8-27B-llmfan46-Ultra-Heretic-NPU2

## Resumen

Qwen3.8-27B-llmfan46-Ultra-Heretic-NPU2 es una conversión no oficial de un modelo denso de 27.000 millones de parámetros derivado de Qwen3.8-27B, publicado por el usuario istitov en Hugging Face. El modelo original fue modificado por llmfan46 mediante técnicas de "abliteration" (supresión de rechazos en los pesos, sin reentrenamiento) y posteriormente re-cuantizado y reempaquetado al formato Q4NX propietario de FastFlowLM para ejecutarse exclusivamente sobre las NPU XDNA 2 de los procesadores AMD Ryzen AI 300 y posteriores.

La relevancia de esta ficha radica en que ilustra un nicho muy concreto: modelos de lenguaje modificados para reducir rechazos ejecutándose en hardware de PC de consumo sin GPU dedicada. El repositorio ocupa 18,1 GB, soporta entrada de texto e imagen, e incluye una cabeza de predicción multi-token (MTP) que actúa como borrador para decodificación especulativa. No es un GGUF y no carga en Transformers, llama.cpp ni Ollama: solo funciona a través de FastFlowLM en Linux.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con cabeza de predicción multi-token (MTP); familia Qwen3.8 |
| Parametros totales | 27.000 millones (27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens por defecto; 8.192 probados; FastFlowLM documenta hasta 16.377 desde 1.0.13 |
| Tipos de cuantizacion | Q4NX (cuantización de 4 bits propietaria de FastFlowLM) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Q4NX (formato propietario de FastFlowLM; no es GGUF ni safetensors estándar) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27B parámetros basado en Qwen3.8-27B, con una cabeza de predicción multi-token (MTP) que genera tokens candidatos para decodificación especulativa. Desde FastFlowLM 1.0.14, esos borradores se validan con muestreo especulativo estándar, de modo que la salida muestreada sigue la distribución propia del modelo. La parte visual permite entrada de imagen y texto (pipeline `image-text-to-text`).

No hubo entrenamiento en esta conversión: el repositorio solo re-cuantiza y reempaqueta el modelo de llmfan46. La modificación de llmfan46 consistió en una edición de pesos tipo "abliteration" para suprimir rechazos sin reentrenar. Según sus mediciones previas a la conversión, el modelo redujo los rechazos de 91/100 (Qwen3.8 original) a 3/100, con una divergencia KL de 0,0244 y un MMLU de 82,8 % frente al 83,4 % del modelo original. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Qwen3.8 de FastFlowLM.
- Modo de razonamiento ("thinking"): el registro de FastFlowLM marca el modelo como modelo con modo pensamiento.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`).
- Decodificación especulativa mediante la cabeza MTP conservada.
- Reducción de rechazos en solicitudes legítimas que se parecen a peticiones dañinas (según el autor, 3/100 frente a 91/100 del original).
- Capacidades multilingües: no disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Asistente local en portátil Ryzen AI: ejecutar un modelo de 27B en la NPU XDNA 2 sin GPU ni nube, con 4.096 tokens de contexto por defecto y decodificación de 2,5–3,8 tokens/s en un Ryzen AI 9 HX 370, adecuado para consultas interactivas de longitud moderada.
- Procesamiento de documentos con imágenes en local: el pipeline image-text-to-text permite describir o extraer información de capturas y figuras dentro de un flujo offline sin enviar datos a servicios externos.
- Investigación sobre seguridad y alineación: el modelo sirve como caso de estudio de cómo la edición de pesos tipo abliteration reduce rechazos (de 91/100 a 3/100) con una caída medida de MMLU de 0,6 puntos, útil para estudiar el compromiso entre utilidad y seguridad.
- Redacción creativa y ficción sin filtros excesivos: el autor documenta que el modelo original rechaza solicitudes legítimas en ficción, derecho, medicina o seguridad; esta variante reduce esos rechazos, útil en entornos controlados de escritura.
- Evaluación de cuantización Q4NX: comparar el rendimiento del modelo cuantizado frente al original en MMLU y en tasas de rechazo, dado que la cuantización puede desplazar los rechazos en cualquier dirección.
- Prototipado de pipelines de decodificación especulativa: la cabeza MTP conservada permite probar el muestreo especulativo estándar de FastFlowLM 1.0.14+ en hardware NPU.
- Despliegue como servicio local: `flm serve` expone el modelo como `qwen3.8-27b-llmfan46-ultra-heretic-npu2:local`, integrable en aplicaciones locales que consuman una API compatible.

## Benchmarks y rendimiento

Los únicos datos disponibles son los proporcionados por el autor del modelo base, medidos antes de la conversión a Q4NX:

| Metrica | Este modelo (fuente llmfan46) | Qwen3.8-27B original |
|---|---|---|
| MMLU | 82,8 % | 83,4 % |
| Rechazos | 3/100 | 91/100 |
| Divergencia KL | 0,0244 | — |
| Decodificacion (Ryzen AI 9 HX 370, FastFlowLM 1.0.15) | 2,5–3,8 tokens/s | — |
| Decodificacion (FastFlowLM 1.0.7) | 1,4–2,7 tokens/s | — |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en la NPU XDNA 2, no en GPU. El repositorio ocupa 18,1 GB en disco.
- GPU recomendadas: ninguna; el modelo no carga en GPU ni en Transformers, llama.cpp u Ollama.
- Hardware compatible: exclusivamente AMD XDNA 2 NPU (Ryzen AI 300 series y posteriores). Probado en Ryzen AI 9 HX 370.
- Cabe en consumer: sí, en portátiles y equipos con Ryzen AI 300 o superior, siempre que se ejecute en la NPU.
- Opciones de despliegue: FastFlowLM 1.0.15 o posterior (probado también con 1.0.7 y 1.0.12/1.0.15 con prompts cortos) mediante `flm run` o `flm serve`; instalación registrada con la herramienta comunitaria `flm-add`. OpenFlowLM no lo ejecuta. Windows no fue probado.
- Latencia y throughput: 2,5–3,8 tokens/s en FastFlowLM 1.0.15 y 1,4–2,7 tokens/s en 1.0.7, medidos en Ryzen AI 9 HX 370. El autor lo describe explícitamente como lento.
- Contexto: 4.096 tokens por defecto; 8.192 probados; hasta 16.377 documentados por FastFlowLM desde 1.0.13.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia | Rechazos |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-llmfan46-Ultra-Heretic-NPU2 (este) | 27B denso | 4.096–16.377 | Q4NX | NPU XDNA 2 | Apache 2.0 | 3/100 (fuente) |
| llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v1 | 27B denso | No disponible | No disponible | GPU/servidor | Apache 2.0 | 3/100 (fuente) |
| Qwen/Qwen3.8-27B (original) | 27B denso | No disponible | No disponible | GPU/servidor | Apache 2.0 | 91/100 (fuente) |

La diferencia clave frente a los dos anteriores es el formato y el hardware: este repositorio solo funciona en NPU XDNA 2 mediante FastFlowLM, mientras que el modelo base de llmfan46 y el Qwen original se ejecutan en infraestructura convencional. No se dispone de datos de comparativas adicionales en la información proporcionada.

## Limitaciones y advertencias

- El modelo original fue modificado para rechazar menos; puede producir contenido dañino, ofensivo o falso que otros modelos declinan. El autor advierte que los rechazos se reducen, no se eliminan, y que la cuantización puede desplazarlos en cualquier dirección.
- La edición de pesos no distingue un rechazo innecesario de uno justificado; los efectos sobre capacidades más allá del MMLU son desconocidos.
- No es un GGUF y no carga en Transformers, llama.cpp ni Ollama. Solo funciona en NPU XDNA 2 de AMD con FastFlowLM en Linux; Windows no fue probado.
- La conversión es no oficial y no está afiliada ni respaldada por Qwen, llmfan46, AMD ni el proyecto FastFlowLM.
- FastFlowLM advierte que no puede verificar que los archivos coincidan con los kernels stock; la ruta `--model-dir` se probó con la conversión v2 de la serie, no con los archivos de este repositorio.
- La decodificación es lenta (2,5–3,8 tokens/s), limitada para aplicaciones en tiempo real.
- Contexto por defecto de solo 4.096 tokens; ampliarlo requiere configuración y pruebas.
- Idiomas soportados no disponibles; no se puede verificar cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre la capa de moderación y seguridad recae en el despliegue.
- El autor de origen renombró dos veces sus repositorios; los archivos y hashes no cambiaron, pero el nombre GGUF aún conserva "Ultra".

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/istitov/Qwen3.8-27B-llmfan46-Ultra-Heretic-NPU2
- Modelo base (llmfan46): https://huggingface.co/llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v1
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Proyecto FastFlowLM: https://github.com/ROCm/FastFlowLM
- Herramienta flm-add: https://pypi.org/project/flm-add/
- Colección de conversiones: https://huggingface.co/collections/istitov/fastflowlm-npu2-heretic-conversions-6af22b7bf264c137a0b92875
