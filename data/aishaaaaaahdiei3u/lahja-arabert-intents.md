# Aishaaaaaahdiei3u/lahja-arabert-intents

## Resumen
Lahja (لهجة) es un clasificador de intenciones para preguntas de clientes de restaurantes escritas en dialecto yemení. Lo desarrolla el usuario Aishaaaaaahdiei3u como un ajuste parcial (fine-tuning) de AraBERTv02 (aubmindlab/bert-base-arabertv02), un transformer BERT en árabe de aproximadamente 110 millones de parámetros, para distinguir 21 intenciones de restaurante más una categoría fuera de dominio.

El modelo resuelve un problema concreto: determinar si una frase como «عادكم فاتحين الحين» pregunta por el horario de apertura o por la recogida de un pedido, algo relevante para atención al cliente por texto en dialecto yemení. Está entrenado con un conjunto reducido de 439 ejemplos y su alcance es experimental, según reconoce el propio autor.

Es relevante ahora porque muestra un patrón de despliegue muy ligero: sólo se publican la última capa Transformer y la cabeza de clasificación en un archivo de pesos safetensors, con una versión ONNX comprimida para navegador y CPU, en lugar de los pesos completos. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer BERT (AraBERTv02) con capas congeladas y cabeza de clasificación |
| Parámetros totales | No disponible de forma explícita; modelo base BERT-base árabe de ~110 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 tokens (límite usado en entrenamiento y evaluación) |
| Tipos de cuantización | ONNX Runtime con compresión (versión ONNX comprimida); no se detallan otros formatos de cuantización |
| Idiomas soportados | Árabe (variante yemení) |
| Licencia | AraBERT (licencia "other" con nombre "arabert"; ver LICENSE del repositorio) |
| Formato de pesos | safetensors (adapter.safetensors) y ONNX comprimido para navegador/CPU |

## Arquitectura y entrenamiento
Se parte de AraBERTv02 y se congela la mayor parte del modelo: en la model card se indica que se fijan las once primeras capas. El archivo adapter.safetensors contiene únicamente la última capa Transformer y la cabeza de clasificación, y el autor aclara que no es un adaptador PEFT ni un modelo completo. Para la predicción se calcula la media de los embeddings de los tokens no rellenados (no padding) antes de la cabeza de clasificación.

El entrenamiento se hizo en local sobre CPU con ayuda de ChatGPT para la redacción de ejemplos y la programación. Se usaron 109 ejemplos árabes procedentes del conocimiento del proyecto y 330 formulaciones sintéticas; se separaron 71 para validación y quedaron 368 para entrenamiento. La longitud se limitó a 32 tokens, se seleccionó la octava época de 15 por menor pérdida de validación y se usó la semilla 31. El orden de las claves de classes.json determina los identificadores de las 21 categorías más la clase fuera de dominio.

## Capacidades
- Clasificación de texto (text-classification) en árabe yemení, con 21 intenciones de restaurante más una categoría fuera de dominio.
- Detección de preguntas fuera del ámbito de negocio, orientada a derivar el caso a un empleado.
- Procesamiento de frases cortas (hasta 32 tokens), apto para mensajes de chat o formularios.
- Ejecución en CPU mediante ONNX Runtime y en navegador mediante la versión web, con una sesión de ONNX Runtime de carga rápida tras el primer uso.
- No consta soporte de tool calling, agentes, visión, audio, modo de razonamiento ni capacidades multilingües más allá del árabe. No se mencionan etiquetas think.

## Casos de uso
- Clasificación de consultas de clientes en un chat de restaurante: el modelo asigna cada mensaje a una de las 21 intenciones (horario, recogida de pedido, etc.) para enrutar la conversación.
- Enrutamiento a personal humano: la categoría fuera de dominio permite enviar a un empleado las preguntas no reconocidas, tal como sugiere el autor con el ejemplo «كيف الجو اليوم».
- Automatización de respuestas frecuentes en canales de texto en árabe yemení, limitada a frases cortas por el contexto de 32 tokens.
- Despliegue en el navegador o en dispositivos con poca memoria: la versión ONNX comprimida permite ejecutar el clasificador en web o CPU sin GPU.
- Prototipado rápido en entornos de CPU: el autor midió una mediana de 122,5 ms por petición individual (p95 ≈ 150,2 ms) en un Xeon Platinum 8573C con dos hilos.
- Filtro previo en un sistema de atención al cliente para separar consultas operativas (recogida, horario) de conversación general antes de pasar a un LLM.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos son evaluaciones propias del autor:

| Evaluación | Conjunto | Resultado |
|---|---|---|
| Exactitud sobre 96 preguntas árabes (test pasada del proyecto) | 96 ejemplos; no es un conjunto ciego nuevo | 74/96 (77,08 %), Macro F1 0,8209 |
| Desglose dentro/fuera de dominio | 67 dentro y 29 fuera | 64/67 dentro, 10/29 fuera |
| Comparación con clasificador lineal carácter | 96 ejemplos | 73/96 (clasificador lineal entrenado con los 439 ejemplos) |
| Versión ONNX comprimida en pruebas yemeníes sintéticas | 22 ejemplos sintéticos generados con ChatGPT tras el entrenamiento | 21/22 |
| Rendimiento en CPU (ONNX Runtime 1.32.0, 2 hilos) | Sesión + tokenizador | Carga 12,405 s; mediana 122,5 ms; p95 ≈ 150,2 ms; pico 1271,0 MiB |

El autor advierte de que el tamaño de la muestra y la diferencia de entrenamiento impiden conclusiones de superioridad general, y de que esto no debe compararse con precisión de análisis de sentimiento.

## Requisitos de hardware
- Inferencia en CPU: viables; el autor reporta un pico de memoria de aproximadamente 1271 MiB en la versión ONNX comprimida.
- GPU: no se indican modelos recomendados; el proyecto se entrenó y evaluó en CPU.
- Cabe en GPU de consumo por tamaño (modelo base BERT de ~110 M parámetros), aunque no hay cifras de VRAM publicadas ni pruebas en GPU.
- Despliegue: ONNX Runtime (versión usada 1.32.0), entorno Python con `fit.py` y `requirements.txt`, y versión web en el Space; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de 122,5 ms por petición y p95 ≈ 150,2 ms en el Xeon Platinum 8573C con dos hilos; el primer uso requiere descargar el modelo base (el Space indica ~150 MB). Latencia en móvil y navegador no está medida.

## Comparativa con modelos similares
No se han publicado comparativas con modelos similares en la información disponible. Como referencia interna, el propio autor compara el modelo con un clasificador lineal basado en caracteres con expansión (73/96 frente a 74/96), sin extraer conclusiones de superioridad.

## Limitaciones y advertencias
- Muestra muy pequeña (109 ejemplos árabes reales y 330 sintéticos): el desempeño general no está establecido.
- El conjunto de 96 preguntas no es ciego y no constituye una evaluación independiente robusta.
- La prueba yemení independiente de 22 ejemplos se generó con ChatGPT y no representa clientes reales; la coincidencia textual se excluyó tras normalización y no se pudo auditar archivos no publicados del equipo.
- Rendimiento pobre en la clase fuera de dominio (10 de 29 aciertos), relevante porque la derivación a empleados depende de esa clase.
- Contexto muy limitado (32 tokens); no apta para mensajes largos.
- No debe usarse para decisiones de pago, cancelación ni alergias alimentarias; el autor recomienda trasladar a un empleado los casos ambiguos.
- Licencia AraBERT con condiciones propias para obras derivadas (archivo LICENSE); revisar antes de uso comercial.
- El entrenamiento usó ejemplos sintéticos asistidos por IA, con posible sesgo hacia esas formulaciones.
- El archivo adapter.safetensors no es un modelo completo ni un PEFT, y requiere los archivos del modelo base para ejecutarse; los archivos old.csv y eval.csv necesarios para reentrenar no están publicados.
- Posibles sesgos dialectales, al estar centrada en el dialecto yemení y en un dominio de restaurantes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Aishaaaaaahdiei3u/lahja-arabert-intents
- Dataset: https://huggingface.co/datasets/Aishaaaaaahdiei3u/yemeni-restaurant-nlp
- Demostración (Space): https://huggingface.co/spaces/Aishaaaaaahdiei3u/lahja-yemen
- Modelo base: https://huggingface.co/aubmindlab/bert-base-arabertv02
- Artículo AraBERT (Antoun, Baly & Hajj, 2020): https://aclanthology.org/2020.osact-1.2/
