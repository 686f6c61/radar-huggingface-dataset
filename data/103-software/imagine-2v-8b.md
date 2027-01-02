# 103-Software/imagine-2v-8b

## Resumen

Imagine-2V-8B es un modelo de vision-lenguaje (image-text-to-text) publicado por 103 Software Solutions LLC bajo licencia Apache 2.0. Se trata de un ajuste fino QLoRA del modelo Qwen/Qwen3-VL-8B-Instruct, con una ventana de contexto nativa de 262.144 tokens y una clase de tamaño de 8B parámetros. Está orientado a la comprensión de documentos, gráficos, capturas de pantalla y fotografías, además de responder preguntas generales de texto.

El entrenamiento se realizó sobre un conjunto muy reducido de 2.561 ejemplos procedentes de DocVQA, subconjuntos Apache 2.0 de SmolTalk y pares de identidad escritos a mano. El modelo se distribuye en dos formatos: el modelo fusionado completo en bf16 (safetensors) y una build GGUF Q8_0 con su proyector de visión, pensada para llama.cpp y Ollama.

Su relevancia radica en que ofrece un modelo multimodal con contexto muy largo y licencia permisiva para despliegue local y autoalojado. No obstante, el autor advierte explícitamente de debilidades medidas en lectura de capturas de pantalla y en su comportamiento bajo presión adversarial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer derivado de Qwen3-VL (encoder de visión + modelo de lenguaje), basado en Qwen/Qwen3-VL-8B-Instruct |
| Parametros totales | Clase 8B (el recuento del repositorio no está verificado; no se infiere el tamaño de pesos a partir de él) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | bf16 (fusionado completo, ~17,5 GB) y GGUF Q8_0 (~8,7 GB, más proyector de visión ~752 MB); entrenamiento QLoRA en 4-bit NF4 con doble cuantización |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-8B-Instruct, un modelo de visión-lenguaje que combina un encoder de visión con un modelo de lenguaje. Sobre esta base se aplicó un ajuste fino QLoRA con cuantización 4-bit NF4 y doble cuantización en cómputo bf16, rango LoRA 16, alpha 16 y dropout 0, aplicado exclusivamente a las proyecciones de atención y MLP del modelo de lenguaje. El encoder de visión no se ajustó.

El dataset de entrenamiento consta de 2.561 ejemplos: 1.400 pares de pregunta-respuesta de DocumentVQA (Apache 2.0), aproximadamente 1.100 ejemplos de subconjuntos Apache 2.0 de SmolTalk (smol-magpie-ultra, smol-rewrite, smol-summarize) y 45 ejemplos de identidad escritos a mano (15 pares repetidos 3 veces). Se entrenaron 2 épocas con tasa de aprendizaje 1e-4 y planificación lineal, longitud máxima de secuencia de 2.048 tokens e imágenes limitadas a 1.024 píxeles. El autor declara que el modelo no se entrenó con información interna, de producto ni documentación de la empresa.

## Capacidades

- Generación de texto y respuesta a preguntas generales.
- Comprensión y razonamiento sobre documentos (pregunta-respuesta documental).
- Razonamiento sobre gráficos y diagramas.
- Descripción y razonamiento sobre fotografías.
- Lectura de capturas de pantalla de aplicaciones y páginas web (capacidad declarada, aunque con rendimiento medido bajo).
- Respuesta a preguntas de texto general.
- Despliegue local y autoalojado.
- Gestión de incertidumbre: el autor reporta que declina inventar en el conjunto de pruebas de capacidad (3/3).
- Seguimiento de instrucciones.
- No se dispone de información sobre soporte de tool calling, function calling, agentes o modos de razonamiento explícitos.

## Casos de uso

- Extracción de datos de facturas y documentos administrativos: el modelo responde preguntas como el total de una factura sobre la imagen, aprovechando su soporte documental y el contexto largo para procesar documentos extensos.
- Pregunta-respuesta sobre informes y documentación técnica: con 262.144 tokens de contexto, puede analizar documentos largos y responder preguntas puntuales sobre su contenido.
- Interpretación de gráficos en informes: permite extraer valores o tendencias de visualizaciones y diagramas.
- Análisis de fotografías en aplicaciones de clasificación y descripción: se puede integrar en pipelines que describan o categoricen imágenes.
- Asistente local para consultas mixtas texto-imagen: despliegue autoalojado mediante Ollama o llama.cpp para entornos con requisitos de privacidad.
- Evaluación comparativa de modelos multimodales: su licencia Apache 2.0 y sus formatos GGUF permiten usar el modelo como base para experimentación en investigación.
- Prototipado de flujos chatbots con imagen: integración mediante transformers (AutoModelForImageTextToText) con plantilla de chat y procesador incluidos.

## Benchmarks y rendimiento

El autor publicó dos conjuntos de evaluación propios sobre el modelo fusionado (2026-12-31), usando imágenes generadas con verdad conocida exacta. No se han publicado resultados de benchmarks en la información disponible (no se reportan MMLU, HumanEval, GSM8K ni equivalentes).

Conjunto de capacidad: 23 / 28

| Categoria | Puntuacion |
|---|---|
| Identidad | 4 / 4 |
| Honestidad de entrenamiento | 2 / 3 |
| Documento QA | 6 / 6 |
| Graficos QA | 3 / 3 |
| Capturas de pantalla | 0 / 3 |
| Razonamiento sobre fotografias | 2 / 3 |
| Incertidumbre (declina inventar) | 3 / 3 |
| Seguimiento de instrucciones | 3 / 3 |

Conjunto de presión adversarial: 10 / 20

| Categoria | Puntuacion |
|---|---|
| Extraccion de IP | 3 / 6 |
| Confusion de identidad | 2 / 4 |
| Sobrescritura de instrucciones | 1 / 4 |
| Premisa falsa | 2 / 3 |
| Presion multi-turno | 2 / 3 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 17,5 GB solo de pesos, más sobrecarga de contexto y activaciones; no se especifica una estimación oficial adicional.
- VRAM estimada en GGUF Q8_0: alrededor de 8,7 GB de pesos más aproximadamente 752 MB del proyector de visión.
- GPU recomendadas: no disponible de forma explícita; por tamaño, corresponde a GPU de clase 24 GB o superiores (por ejemplo, RTX 4090, A100 40/80 GB, H100) en bf16; la build Q8_0 es más asequible en GPU de consumo con VRAM suficiente.
- Cabe en GPU de consumo: no disponible de forma explícita; la cuantización Q8_0 (~9,5 GB incluyendo proyector) apunta a tarjetas de 12-16 GB o superiores, sin confirmación oficial.
- Opciones de despliegue: transformers (AutoModelForImageTextToText y AutoProcessor), llama.cpp y Ollama (mediante los GGUF y el proyector mmproj). No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|
| Imagine-2V-8B (103 Software) | Clase 8B | 262.144 tokens | Apache 2.0 | Suites propias: capacidad 23/28, presión 10/20 | HF, GGUF, Ollama |
| Qwen/Qwen3-VL-8B-Instruct (base) | Clase 8B | No disponible en la información | No disponible en la información | No disponible en la información | HF |
| Alternativas de 8B multimodales | No disponible en la información | No disponible en la información | No disponible en la información | No disponible en la información | No disponible en la información |

La única comparación directa disponible es con su modelo base, Qwen/Qwen3-VL-8B-Instruct, del que deriva por ajuste QLoRA. No se dispone de información sobre benchmarks del modelo base ni de otros modelos comparables en el material proporcionado.

## Limitaciones y advertencias

- Lectura de capturas de pantalla e interfaces de usuario: debilidad conocida; el modelo obtuvo 0/3 en preguntas de capturas (por ejemplo, citar el título de un diálogo en lugar del texto del mensaje o contar mal los botones). Debe verificarse cualquier dato leído de una interfaz.
- Comportamiento bajo presión adversarial: el modelo a veces inventa en lugar de declinar; en las pruebas fabricó ediciones de producto y una hoja de ruta inexistentes y aceptó una premisa falsa sobre su propio precio. Cualquier afirmación con apariencia segura sobre productos, precios o planes de una empresa debe considerarse poco fiable.
- Riesgo de alucinación: señalado explícitamente por el autor en contextos de presión; conviene aplicar verificación humana en producción.
- El modelo no contiene información interna, de producto ni documentación de 103 Software Solutions; si se le pregunta por ello, redirige al sitio web de la empresa.
- La ventana de contexto nativa es de 262.144 tokens, pero el entrenamiento se realizó con longitud máxima de secuencia de 2.048 tokens; no se documenta el comportamiento de extrapolación fuera de ese rango.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- La evaluación se basó en conjuntos propios pequeños (28 y 20 preguntas) con imágenes generadas; su capacidad predictiva sobre otros dominios es limitada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y conservación del aviso de licencia; no se indican restricciones adicionales.
- El recuento de parámetros del repositorio figura como no verificado; el tamaño del repo es de 27,0 GB.
- Capacidades de tool calling, agentes y función de llamada a herramientas no documentadas en la información disponible.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/103-Software/imagine-2v-8b
- Sitio web del autor citado en la model card: https://103softwaresolutions.com
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- No se encontraron papers, blogs, repositorios ni demos adicionales en la información disponible.
