# Akatukisatuki/gemma-4-E2B-it-abliterated-q4f16_1-MLC

## Resumen

Este repositorio contiene una conversión al formato MLC/WebLLM del modelo `huihui-ai/Huihui-gemma-4-E2B-it-abliterated`, una variante "abliterated" (es decir, con las direcciones de rechazo eliminadas mediante edición de pesos) del modelo Gemma 4 E2B en su versión instruct. La conversión la publica el usuario Akatukisatuki y emplea la cuantización `q4f16_1` propia de MLC-LLM, lo que permite ejecutar el modelo en navegador mediante WebLLM o en dispositivos con recursos limitados a través del runtime de MLC.

El interés práctico de esta ficha es limitado pero específico: se trata de un artefacto de despliegue, no de un modelo entrenado desde cero. Reutiliza la configuración y el tokenizador de `mlc-ai/gemma-4-E2B-it-q4f16_1-MLC` y sustituye únicamente los pesos, por lo que su comportamiento hereda tanto las capacidades del Gemma 4 E2B original como las modificaciones introducidas por el proceso de abliteration del modelo intermedio de huihui-ai.

No se dispone de información publicada sobre arquitectura detallada, número de parámetros, contexto o datos de entrenamiento en la documentación proporcionada. El repositorio tiene 2,8 GB de tamaño, lo que es coherente con pesos cuantizados a 4 bits de un modelo de tamaño pequeño-medio, pero no permite inferir cifras exactas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Gemma 4 E2B; familia transformer, sin confirmar detalles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16_1 (MLC-LLM, 4 bits con acumulacion en fp16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en el repo; la model card remite a los terminos de uso de Gemma |
| Formato de pesos | MLC-LLM (compilado para runtime MLC/WebLLM) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Gemma 4 E2B en la documentación proporcionada. Por la nomenclatura "E2B" y el contexto de la familia Gemma, cabe esperar un transformer, pero no se confirma en los datos disponibles. El repositorio no documenta número de tokens de entrenamiento, composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovación técnica relevante aquí no está en el entrenamiento sino en el pipeline de despliegue: la conversión a MLC-LLM con cuantización `q4f16_1` permite compilar el modelo para ejecución en WebGPU (WebLLM) y en otros backends de MLC, reutilizando la configuración y el tokenizador del modelo `mlc-ai/gemma-4-E2B-it-q4f16_1-MLC` y sustituyendo solo los pesos. El proceso de abliteration, aplicado por huihui-ai en el modelo intermedio, consiste en la edición de direcciones de activación para reducir los rechazos del modelo instruct; no se documentan los detalles del método en esta ficha.

## Capacidades

- Generación de texto conversacional heredada del modelo Gemma 4 E2B instruct.
- Comportamiento "abliterated": se espera una reducción de las negativas a peticiones que el modelo original rechazaría, aunque no se documenta el alcance exacto.
- Ejecución en navegador mediante WebLLM y WebGPU, gracias al formato MLC compilado.
- Ejecución en el runtime MLC-LLM en otros entornos compatibles.
- Capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas o código: no disponibles en la documentación.
- Capacidades multilingües: no disponibles en la documentación.
- Modo thinking, visión o audio: no disponibles en la documentación.

## Casos de uso

- Demostraciones de LLM en navegador: el formato MLC/WebLLM permite cargar el modelo en una página web con WebGPU y ejecutar inferencia local sin servidor, útil para prototipos y demos interactivas.
- Aplicaciones de escritorio con inferencia local: integración en clientes tipo Electron o apps nativas que usen el runtime MLC para evitar depender de una API externa.
- Experimentación con modelos "abliterated": investigadores que estudien el efecto de la edición de direcciones de rechazo pueden comparar este artefacto con el Gemma 4 E2B instruct sin modificar.
- Evaluación de cuantización q4f16_1: útil para medir la pérdida de calidad frente a los pesos originales en tareas concretas antes de adoptar el formato MLC en producción.
- Pruebas de despliegue en hardware de gama baja: al ser una conversión de 4 bits de un modelo pequeño, sirve para validar pipelines de MLC en equipos con poca VRAM.
- Investigación sobre seguridad y alineación: el modelo permite estudiar cómo cambia la tasa de rechazo y el comportamiento ante prompts sensibles tras la abliteration.
- Base para fine-tuning o destilación sobre el formato MLC: aunque el formato compilado no es ideal para reentrenar, el modelo base intermedio sí puede servir como punto de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 2,8 GB, por lo que se espera que la inferencia en q4f16_1 requiera del orden de 3-4 GB de memoria, aunque no se confirma.
- GPU recomendadas: no disponibles en la documentación. El formato WebLLM requiere WebGPU, disponible en GPUs integradas y dedicadas recientes de AMD, Intel y Nvidia, así como en Apple Silicon.
- Compatibilidad con GPU de consumo: probable en GPUs con soporte WebGPU y suficiente memoria; no confirmado.
- Opciones de despliegue: MLC-LLM y WebLLM (navegador). Otros runtimes como llama.cpp, vLLM, Ollama o TGI no son compatibles directamente con el formato MLC.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Akatukisatuki/gemma-4-E2B-it-abliterated-q4f16_1-MLC | no disponible | no disponible | MLC (q4f16_1) | terminos de Gemma | Hugging Face |
| huihui-ai/Huihui-gemma-4-E2B-it-abliterated | no disponible | no disponible | safetensors (presumible) | terminos de Gemma | Hugging Face |
| mlc-ai/gemma-4-E2B-it-q4f16_1-MLC | no disponible | no disponible | MLC (q4f16_1) | terminos de Gemma | Hugging Face |

La comparación se limita a los tres artefactos relacionados identificados en la información; no se dispone de datos de rendimiento ni de especificaciones detalladas para contrastar con alternativas de otros autores.

## Limitaciones y advertencias

- La licencia no se declara explícitamente en el repositorio; la model card remite a los términos de uso de Gemma, que deben revisarse antes de cualquier uso comercial.
- El proceso de abliteration elimina o reduce las direcciones de rechazo, lo que puede aumentar la probabilidad de generar contenido dañino, sesgado o inapropiado; no se documenta el alcance ni las salvaguardas restantes.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación de calidad del modelo base ni de la variante abliterated.
- El formato MLC compilado limita las opciones de despliegue a MLC-LLM y WebLLM; no es directamente compatible con llama.cpp, vLLM u otros runtimes habituales.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad; conviene tratar el artefacto como no auditado.
- La fecha de creación indicada (2026-12-11) es futura respecto a la información habitual de repositorios, lo que conviene verificar.
- No se documentan idiomas soportados ni longitud de contexto, por lo que no se puede garantizar su comportamiento en casos de contexto largo o en idiomas distintos del inglés.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Akatukisatuki/gemma-4-E2B-it-abliterated-q4f16_1-MLC
- Modelo base intermedio: https://huggingface.co/huihui-ai/Huihui-gemma-4-E2B-it-abliterated
- Configuración y tokenizador de referencia: https://huggingface.co/mlc-ai/gemma-4-E2B-it-q4f16_1-MLC
