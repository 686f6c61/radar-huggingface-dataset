# APLUX-Pandora/Qwen3-1.7B

## Resumen

APLUX-Pandora/Qwen3-1.7B es una adaptación de despliegue del modelo Qwen3-1.7B de Alibaba Qwen, publicada por APLUX-Pandora. No se trata de un reentrenamiento ni de un fine-tuning de pesos: el repositorio empaqueta los pesos originales de Qwen3-1.7B en el formato propietario AIDEM, junto con artefactos compilados para NPU de Qualcomm (QNN 2.48), de modo que el modelo pueda ejecutarse en dispositivos con SoC QCS8550, QCS9075, QCS8625 y QCS8275 a través del SDK de Pandora y el runtime Aidlux LMS.

El modelo subyacente es un transformer denso de 1.700 millones de parámetros con modo de razonamiento (etiquetas think) y una ventana de contexto nativa de 32.768 tokens, ampliable a 131.072 mediante YaRN. La propuesta de valor de esta publicación no es el modelo en sí, sino la capa de ejecución: inferencia en NPU on-device con streaming, caché KV multi-turno, concurrencia de instancia única y una API HTTP compatible con OpenAI.

Es relevante para desarrolladores que necesiten ejecutar un LLM de razonamiento en hardware embebido o de borde (edge) sin GPU dedicada, priorizando privacidad y latencia local. Conviene señalar que el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y que la licencia de las contribuciones propias de APLUX es distinta de la Apache-2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-1.7B); empaquetado en formato AIDEM para NPU Qualcomm |
| Parametros totales | 1.700 millones (modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN (según modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los artefactos son binarios QNN precompilados por SoC) |
| Idiomas soportados | No disponible |
| Licencia | aplux-pandora-model-adaptations para las contribuciones de APLUX; Apache-2.0 para pesos, tokenizer y configuración originales |
| Formato de pesos | AIDEM (cargado por el SDK pandora_qwen3_1_7b); artefactos QNN 2.48 por target de SoC |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B es un transformer denso con atención por grupos (GQA), entrenado por Alibaba Qwen con un pipeline que incluye preentrenamiento a gran escala, post-entrenamiento supervisado y optimización por preferencias, además de un modo de razonamiento explícito delimitado por etiquetas think. APLUX-Pandora no documenta ningún entrenamiento adicional: su contribución es la conversión de los pesos al formato AIDEM y la compilación de grafos para el acelerador QNN 2.48 de Qualcomm.

La innovación técnica de esta publicación está en la capa de despliegue: decodificación en streaming, gestión de caché KV para conversaciones multi-turno, concurrencia de instancia única y exposición mediante una API HTTP compatible con OpenAI. El SDK requiere que el dispositivo tenga instalado Aidlux LMS (verificable con `sudo lms check`), sin necesidad de una instalación separada de QNN. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles de RLHF/DPO más allá de lo que corresponde al modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso en modo thinking (etiquetas think), heredado de Qwen3-1.7B.
- Generación de código y resolución de problemas matemáticos, según las capacidades del modelo base.
- Inferencia en streaming token a token a través del SDK.
- Caché KV persistente para conversaciones multi-turno.
- API HTTP compatible con OpenAI, lo que facilita la integración con clientes existentes.
- Ejecución en NPU on-device en cuatro familias de SoC Qualcomm (QCS8550, QCS9075, QCS8625, QCS8275).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es text-generation.
- Cobertura multilingüe: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes locales en dispositivos de borde: el modelo se ejecuta en la NPU del SoC sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad estrictos (sanidad, industria, defensa).
- Kioscos y terminales interactivas: la API HTTP compatible con OpenAI permite conectar frontends web o aplicaciones móviles existentes sin adaptar el cliente.
- Procesamiento de documentos confidenciales in situ: resumen y extracción de información sobre textos que no pueden salir del dispositivo, aprovechando la ventana de contexto del modelo base.
- Automatización industrial en pasarelas edge: clasificación y generación de respuestas en tiempo real sobre hardware QCS8550/9075 embarcado en maquinaria o vehículos.
- Prototipado de agentes conversacionales multi-turno: la caché KV persistente reduce el coste de recomputación en diálogos largos dentro de una misma sesión.
- Evaluación de LLM en hardware Qualcomm: útil para equipos que comparan latencia y consumo energético de NPU frente a CPU/GPU en el mismo dispositivo.
- Demos y pruebas de concepto de razonamiento on-device: el modo thinking permite mostrar cadenas de razonamiento locales sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de latencia, throughput ni calidad, y no se proporcionan comparaciones con el modelo base en hardware equivalente.

## Requisitos de hardware

- VRAM: no aplica en el sentido convencional; la inferencia se ejecuta en la NPU del SoC Qualcomm, no en una GPU dedicada.
- SoC compatibles: QCS8550, QCS9075, QCS8625 y QCS8275, cada uno con su carpeta de target QNN 2.48 correspondiente.
- Requisito de software: Aidlux LMS instalado y operativo (`sudo lms check` debe devolver true).
- GPU de escritorio: no disponible; esta publicación no está pensada para ejecutarse en A100, H100 ni RTX 4090.
- Opciones de despliegue: SDK `pandora_qwen3_1_7b` (Python), demo web incluida en el repositorio de GitHub y servidor HTTP compatible con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APLUX-Pandora/Qwen3-1.7B | 1,7 B | 32.768 (131.072 con YaRN) | AIDEM + QNN para NPU Qualcomm | aplux-pandora-model-adaptations (contribuciones) / Apache-2.0 (base) | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B | 1,7 B | 32.768 (131.072 con YaRN) | safetensors, GGUF, ejecutable en GPU/CPU | Apache-2.0 | Hugging Face, ampliamente adoptado |
| Llama 3.2 1B | 1,2 B | 128.000 | safetensors, GGUF, Ollama, llama.cpp | Llama 3.2 Community License | Hugging Face, muy extendido |
| Gemma 3 1B | 1 B | 32.000 | safetensors, GGUF | Gemma Terms of Use | Hugging Face |

La diferencia clave frente a las alternativas es el soporte nativo de NPU Qualcomm mediante artefactos precompilados; a cambio, pierde portabilidad (no hay pesos safetensors ni GGUF en este repositorio) y la licencia de las contribuciones propias es más restrictiva que Apache-2.0.

## Limitaciones y advertencias

- El repositorio no contiene pesos en safetensors ni GGUF: solo artefactos AIDEM/QNN, por lo que no puede cargarse con transformers, vLLM, llama.cpp ni Ollama.
- Dependencia de hardware propietario: solo funciona en los cuatro SoC Qualcomm listados y requiere Aidlux LMS.
- Licencia mixta: las contribuciones de APLUX se rigen por el acuerdo Pandora, distinto de la Apache-2.0 del modelo base; es necesario revisar `LICENSES/Pandora-Model-SDK.en.txt` antes de un uso comercial.
- Repositorio sin tracción: 0 descargas y 0 likes, sin evidencia pública de uso en producción.
- Sin benchmarks publicados: no hay datos de latencia, throughput ni calidad que permitan validar el rendimiento frente al modelo base.
- Riesgo de alucinación inherente a un modelo de 1,7 B: adecuado para tareas acotadas, no para razonamiento complejo de alta fiabilidad.
- Idiomas soportados no documentados en esta publicación; conviene verificar el comportamiento multilingüe con el modelo base Qwen3-1.7B.
- La demo grabada está pendiente de publicación según la model card, lo que limita la verificación independiente del funcionamiento.
- Sin información sobre cuantización: el tamaño del repo (5,0 GB) sugiere pesos en precisión media/alta, pero no se detalla el esquema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/APLUX-Pandora/Qwen3-1.7B
- Repositorio de demo en GitHub: https://github.com/APLUX-Pandora/qwen3-1.7b-demo
- API Python del SDK: https://github.com/APLUX-Pandora/qwen3-1.7b-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/qwen3-1.7b-demo/blob/main/examples/README.md
- Licencia Pandora: https://huggingface.co/APLUX-Pandora/Qwen3-1.7B/blob/main/LICENSES/Pandora-Model-SDK.en.txt
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
