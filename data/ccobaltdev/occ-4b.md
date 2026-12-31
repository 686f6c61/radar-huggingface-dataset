# CCobaltDev/OCC-4B

## Resumen

OCC-4B es un modelo de tipo imagen-texto a texto publicado por CCobaltDev (con la documentación técnica asociada al proyecto occ-ai), construido como un fine-tuning del modelo base Qwen/Qwen3.5-4B. Según su model card, se presenta como el primer modelo de propósito general orientado a tareas agénticas, pensado para asistentes de larga duración que combinan interacción con el usuario y uso de herramientas, con énfasis en flujos multiturno y búsqueda iterativa.

El modelo destaca por su entrenamiento específico para tareas agénticas, con soporte nativo de function calling y de dos modos de interacción: modo instruct (por defecto) y modo razonamiento (etiquetas think). Incorpora además capacidades de búsqueda iterativa, en la que cada hallazgo orienta la siguiente consulta y permite encadenar evidencia entre fuentes diversas.

Su relevancia actual reside en que cubre un nicho creciente: modelos pequeños (4B) capaces de operar como agentes con herramientas en lugar de simples generadores de texto, con licencia Apache 2.0, pesos en safetensors y pipelines compatibles con transformers. La model card publica comparativas frente a Qwen3.5-4B, NeoHorse1-4B, Qwen3.5-9B y Gemma 4 26B A4B, aunque los datos numéricos se presentan solo como imágenes de benchmarks.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de Qwen/Qwen3.5-4B); capacidades de visión por pipeline image-text-to-text |
| Parametros totales | 4B segun la denominacion del modelo (el recuento de parametros del repo figura como sin verificar) |
| Parametros activos | no disponible (la informacion no indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en esta ficha; existe una variante GGUF publicada por el autor (occ-ai/OCC-4B-GGUF) y una variante ONNX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); además GGUF y ONNX en repositorios separados del autor |

## Arquitectura y entrenamiento

OCC-4B se construye como un fine-tuning del modelo Qwen/Qwen3.5-4B, por lo que hereda la arquitectura transformer del base y la modalidad imagen-texto a texto indicada en el pipeline tag (image-text-to-text). No se especifica en la información disponible si el modelo emplea técnicas como decodificación especulativa, atención lineal o variantes híbridas; tampoco se indican el número de tokens de entrenamiento ni la composición del dataset.

La innovación destacada en la model card es el entrenamiento específico para tareas agénticas: el modelo soporta function calling de forma nativa, con ejecución de acciones sobre múltiples herramientas a medida que avanza la conversación, y disposición a abordar búsqueda iterativa sobre fuentes diversas. Además, ofrece dos modos de operación —instruct y un modo razonamiento con etiquetas think—, lo que permite alternar entre respuestas directas y razonamiento extendido según la necesidad de la tarea.

## Capacidades

- Generación de texto conversacional multiturno con foco en flujos de asistente de larga duración.
- Razonamiento explícito mediante modo thinking (etiquetas think) y modo instruct por defecto.
- Uso de herramientas: function calling nativo con encadenamiento de múltiples herramientas.
- Comportamiento agéntico: planificación y ejecución de tareas multi-paso.
- Búsqueda iterativa: formulación de consultas sucesivas guiadas por los hallazgos previos y conexión de evidencia entre fuentes.
- Modalidad imagen-texto a texto heredada del modelo base, de acuerdo con el pipeline tag publicado.
- Capacidades multilingües: no disponible (los idiomas no están declarados en la ficha del repositorio).

## Casos de uso

- Asistencia al cliente automatizada: el modelo puede gestionar conversaciones multiturno y llamar a funciones (consulta de pedidos, actualización de tickets) gracias al soporte nativo de function calling, integrado en un canal de atención con herramientas backend.
- Búsqueda iterativa con evidencia: para preguntas abiertas, el modelo formula consultas sucesivas y utiliza cada resultado para refinar la siguiente consulta, lo que encaja en asistentes de investigación documental o búsqueda web encadenada.
- Orquestación de agentes en entornos de automatización: el modelo actúa como planificador que descompone tareas y llama a herramientas de búsqueda, generación o ejecución, siendo adecuado por su entrenamiento agéntico y su tamaño reducido para despliegue local.
- Análisis de documentos con imagen: la modalidad image-text-to-text permite incorporar capturas, gráficos o documentos escaneados como entrada en flujos de extracción y resumen.
- Asistentes con modo razonamiento para tareas técnicas: alternando a modo thinking, el modelo puede resolver problemas de lógica, análisis de datos o diagnóstico donde se requiere una cadena de razonamiento previa a la respuesta.
- Integración en pipelines con endpoints compatibles: los tags indican endpoints_compatible, lo que facilita servir el modelo en plataformas de inferencia existentes para tareas de asistente generalista.
- Aceleración de prototipos en local: al ser un modelo de 4B con licencia Apache 2.0 y variantes GGUF/ONNX, permite pruebas en entornos de bajo presupuesto antes de pasar a modelos mayores.

## Benchmarks y rendimiento

La model card publica comparativas visuales (gráficas en imágenes) de OCC-4B frente a Qwen3.5-4B, NeoHorse1-4B, Qwen3.5-9B y Gemma 4 26B A4B, tanto en modo instruct como en modo thinking. Los valores numéricos no figuran como texto en la información disponible.

| Comparativa | Datos numéricos |
|---|---|
| Modo instruct | presentado solo como imagen; valores no disponibles en texto |
| Modo thinking | presentado solo como imagen; valores no disponibles en texto |
| Modelos comparados | Qwen3.5-4B, NeoHorse1-4B, Qwen3.5-9B, Gemma 4 26B A4B |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- El tamaño del repositorio (9,3 GB) incluye los pesos y los ficheros auxiliares; la cuantización a 4 bits de un modelo de 4B suele rondar 2,5-3 GB, aunque estos pesos no están verificados en la ficha.
- GPU recomendadas: no disponible en la información proporcionada; para un modelo de 4B caben en GPUs consumer actuales con VRAM suficiente, pero el autor no especifica una lista.
- Opciones de despliegue: transformers (librería declarada) y, por los repositorios publicados, formatos GGUF y ONNX; los tags indican compatibilidad con endpoints. No se detalla el soporte concreto de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCC-4B | 4B (fine-tuning de Qwen3.5-4B) | no disponible | comparativas en imagen; cifras no disponibles | Apache 2.0 | HF safetensors, GGUF, ONNX |
| Qwen3.5-4B | 4B | no disponible | baseline de la comparativa | no disponible en esta ficha | modelo base en Hugging Face |
| NeoHorse1-4B | 4B | no disponible | comparado en la model card | no disponible | no disponible |
| Qwen3.5-9B | 9B | no disponible | comparado en la model card | no disponible | modelo base en Hugging Face |
| Gemma 4 26B A4B | 26B (MoE, 4B activos) | no disponible | comparado en la model card | no disponible | no disponible |

## Limitaciones y advertencias

- El recuento de parámetros figura como sin verificar en el repositorio; no debe asumirse el tamaño de pesos ni la VRAM a partir del nombre del modelo.
- La model card no declara los idiomas soportados ni la longitud de contexto, lo que impide garantizar rendimiento multilingüe o contextos largos sin evaluación propia.
- Los benchmarks publicados son imágenes sin valores numéricos accesibles en texto; no se pueden verificar cifras concretas.
- No se documentan sesgos conocidos, datos de entrenamiento, procesos de RLHF/DPO ni tasas de alucinación; en uso de producción debe montarse evaluación propia.
- El modo thinking puede incrementar la latencia y el consumo de tokens; conviene definir cuándo activarlo.
- Aunque la licencia Apache 2.0 permite uso comercial, la model card enlaza a una LICENSE en otro repositorio (occ-ai/OCC-4B) y a un ID distinto del publicado (CCobaltDev/OCC-4B); conviene verificar la procedencia y los términos exactos antes de desplegar.
- El repositorio figurado como ID de origen (CCobaltDev/OCC-4B) no coincide con el autor de los enlaces de la model card (occ-ai), lo que introduce dudas sobre la autoría y el mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/CCobaltDev/OCC-4B
- Repositorio GGUF citado: https://huggingface.co/occ-ai/OCC-4B-GGUF
- Repositorio ONNX citado: https://huggingface.co/occ-ai/OCC-4B-ONNX
- GitHub: https://github.com/optimal-cognitive-core/OCC
- Informe técnico: https://github.com/optimal-cognitive-core/OCC/blob/main/OCC_Technical_Report.pdf
- Licencia referenciada: https://huggingface.co/occ-ai/OCC-4B/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
