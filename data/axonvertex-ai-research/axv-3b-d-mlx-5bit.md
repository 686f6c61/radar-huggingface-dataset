# AXONVERTEX-AI-RESEARCH/AXV-3B-D-MLX-5bit

## Resumen

AXV-3B-D-MLX-5bit es una cuantización de 5 bits en formato MLX del modelo AXV-3B-D, desarrollado por AXONVERTEX-AI-RESEARCH. Se trata de un modelo de decisión (decision-model / judge) que no genera texto libre, sino que devuelve una probabilidad para cada una de las opciones de una pregunta de entre 2 y 26 alternativas. El pipeline declarado es text-classification y acepta tanto texto como imágenes como entrada.

La versión publicada aquí está empaquetada para Apple Silicon: usa la librería MLX, no requiere PyTorch y necesita macOS 15 o superior y Python 3.11 o superior. El repositorio ocupa 3,23 GB, incluyendo el codificador de imágenes. Según la model card, el modelo rinde prácticamente igual que la versión completa de 16 bits en los benchmarks propios (Decision Bench y JevBench), lo que lo hace relevante para ejecutar evaluación y clasificación de opciones en portátiles Mac con memoria unificada limitada.

El modelo está licenciado bajo Apache-2.0 y soporta ocho idiomas: inglés, francés, portugués, ruso, italiano, alemán, chino y español. La longitud máxima por pregunta es de 4.096 tokens; si el texto la supera, el código conserva el principio y el final y descarta el centro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | derivada de mistral3 (según tag del repositorio); no se detalla si es transformer denso, MoE o híbrida |
| Parametros totales | no disponible (el recuento de parámetros no está verificado y no se debe inferir del tamaño de los pesos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens por pregunta (truncado por extremos si se supera) |
| Tipos de cuantizacion | 5 bits (formato MLX); existen versiones MLX 8 bits, GGUF y completa de 16 bits del mismo modelo base |
| Idiomas soportados | en, fr, pt, ru, it, de, zh, es |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX con safetensors; tamaño del repositorio 3,23 GB (incluye codificador de imágenes) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como mistral3 en los tags del repositorio, pero no aporta detalles sobre la arquitectura interna (número de capas, dimensión, tipo de atención) ni sobre si emplea técnicas como decodificación especulativa o atención lineal. El modelo base es AXV-3B-D, cuantizado aquí a 5 bits para su ejecución con MLX en Apple Silicon. La entrada es multimodal: texto e imágenes junto con una pregunta y un conjunto de 2 a 26 opciones, y la salida son probabilidades por opción.

En cuanto al entrenamiento, la model card de esta versión remite a la del modelo principal para los datos y detalles completos. Sí indica que esta fue la segunda tentativa de esta ronda de entrenamiento: la primera versión, a intensidad completa, no superó todos los controles; esta aplica la mitad de ese entrenamiento y superó todos los controles de una segunda prueba con preguntas nuevas y los mismos umbrales. No se especifican número de tokens, composición del dataset ni si hubo RLHF o DPO. La model card menciona que se publicará un artículo técnico próximamente.

## Capacidades

- Decisión entre opciones: devuelve una probabilidad para cada una de las 2 a 26 opciones de una pregunta, en lugar de generar texto.
- Clasificación de texto: el pipeline declarado es text-classification.
- Entrada multimodal: acepta texto e imágenes junto con la pregunta.
- Calibración de confianza: incluye `decision_config.json` con temperaturas específicas de esta versión que ajustan la confianza de las probabilidades.
- Multilingüe: ocho idiomas (en, fr, pt, ru, it, de, zh, es).
- Modo servicio local: puede ejecutarse como servicio web local con el mismo formato de petición que el modelo completo.
- Razonamiento con calculadora: disponible únicamente en las versiones GGUF, no en esta versión MLX.
- No soporta generación de texto libre ni tool calling: la model card advierte explícitamente de que hay que usar el script y no una aplicación de chat, porque una app de chat conversará y no devolverá probabilidades.

## Casos de uso

- Enrutamiento y triaje de soporte: dado un mensaje de cliente y un conjunto de categorías o colas (facturación, envíos, devoluciones, etc.), el modelo devuelve la probabilidad de cada una y permite asignar con umbrales de confianza calibrados.
- Verificación de afirmaciones contra contexto: con un texto y la pregunta "¿se ha enviado el pedido?", el modelo responde con probabilidad, útil para validar estados en flujos documentales (la model card incluye un ejemplo de yes/no con un pedido).
- Moderación y clasificación de contenido: clasificar texto o imagen más texto en un conjunto cerrado de etiquetas de política, con hasta 26 opciones por pregunta.
- Evaluación automática de respuestas (judge): usar el modelo como juez para elegir entre respuestas candidatas de otro sistema, aprovechando que devuelve distribuciones de probabilidad en lugar de texto.
- Clasificación de documentos con imágenes: la entrada multimodal permite decidir sobre capturas, formularios o etiquetas fotografiadas; la memoria sube a 8,8 GB con las tres imágenes de prueba del autor.
- Ejecución local en Mac para prototipado: con 3,8 GB de memoria en modo solo texto y 0,89 s de mediana para entradas de 170 tokens en un M1 de 16 GB, es viable para pruebas y validaciones en portátil sin GPU dedicada.
- Servicio interno de decisión: desplegado con `python axv_decide_mlx.py serve --model . --port 8000`, con el mismo formato de petición que el modelo completo, para integrarlo en pipelines existentes.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card de esta versión:

| Version | Decision Bench (1.071 preguntas) | JevBench public (231 preguntas) | Error de confianza (ECE, menor es mejor) |
|---|---|---|---|
| Full, 16-bit | 84,9% (909 correctas) | 72,7% (168 correctas) | 0,0605 |
| MLX 8-bit | 84,7% (907 correctas) | 72,3% (167 correctas) | 0,0609 |
| MLX 5-bit (esta version) | 84,9% (909 correctas) | 72,3% (167 correctas) | 0,0604 |

Notas del autor: las pruebas se ejecutaron con el código propio de los benchmarks; las versiones MLX se probaron en un Apple M1 con 16 GB y el modelo completo en una GPU NVIDIA, con las mismas preguntas. Los umbrales de aceptación se fijaron antes de ver las puntuaciones de las versiones reducidas (como máximo 10 aciertos menos en Decision Bench, 2 menos en JevBench y un error de confianza como máximo 0,01 mayor). Decision Bench guió el entrenamiento, por lo que sus puntuaciones son de desarrollo. En la prueba de confianza, esta versión coincidió con la respuesta del modelo completo en el 94,7% de las preguntas. La model card del modelo principal incluye otros benchmarks, también ejecutados con la versión completa de 16 bits.

Rendimiento medido en un Apple M1 con 16 GB y macOS 27.3.1 (mediana por decisión):

| Version | Texto corto (170 tokens) | Medio (686) | Largo (2.549) | Memoria solo texto | Memoria con imagenes |
|---|---|---|---|---|---|
| MLX 8-bit | 0,87 s | 3,16 s | 12,0 s | 5,0 GB | 10,1 GB |
| MLX 5-bit | 0,89 s | 3,24 s | 12,4 s | 3,8 GB | 8,8 GB |

La versión de 5 bits ocupa menos memoria pero no es más rápida que la de 8 bits.

## Requisitos de hardware

- Memoria: 3,8 GB en modo solo texto; hasta 8,8 GB con las tres imágenes de prueba del autor. La opción `--no-images` excluye el codificador de imágenes y ahorra 0,8 GB.
- Plataforma: Apple Silicon (MLX), macOS 15 o superior y Python 3.11 o superior. Probado con macOS 27.3.1 y Python 3.12. No requiere PyTorch.
- GPU dedicadas: no aplica a esta versión; la variante completa de 16 bits se probó en GPU NVIDIA, pero esta cuantización está pensada para Mac. No hay datos de VRAM para esta versión.
- GPU de consumo: pensada para Mac con memoria unificada; el autor no ha probado Macs con 8 GB de memoria ni chips más nuevos que el M1.
- Despliegue: scripts incluidos (`axv_decide_mlx.py`) con modo de servicio web local (`serve --port 8000`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta versión MLX; existen versiones GGUF para otros entornos.
- Latencia y throughput: 0,89 s de mediana para 170 tokens, 3,24 s para 686 y 12,4 s para 2.549 en M1 de 16 GB. El script `check_mac.py` verifica respuestas y mide velocidad, con una duración aproximada de 5 minutos en un M1.
- Almacenamiento: 3,23 GB de pesos (repositorio completo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decision Bench | JevBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AXV-3B-D-MLX-5bit (este) | no disponible | 4.096 tokens | 84,9% | 72,3% | Apache-2.0 | MLX, Apple Silicon |
| AXV-3B-D-MLX-8bit | no disponible | 4.096 tokens | 84,7% | 72,3% | Apache-2.0 | MLX, Apple Silicon |
| AXV-3B-D (16 bits) | no disponible | 4.096 tokens | 84,9% | 72,7% | Apache-2.0 | GPU NVIDIA (versión completa) |
| AXV-3B-D-GGUF | no disponible | no disponible | no disponible | no disponible | Apache-2.0 | GGUF; incluye razonamiento con calculadora |

Las tres versiones publicadas del mismo modelo difieren en formato y cuantización más que en rendimiento. No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: devuelve probabilidades por opción; usarlo en una aplicación de chat no produce las probabilidades esperadas.
- Razonamiento con calculadora no disponible en esta versión MLX; solo en las versiones GGUF.
- Contexto limitado a 4.096 tokens por pregunta; si se supera, se descarta el centro del texto conservando principio y final, lo que puede eliminar información relevante.
- Decision Bench guió el entrenamiento del modelo, por lo que sus puntuaciones son de desarrollo y pueden sobreestimar el rendimiento real.
- Error de calibración de confianza (ECE) de 0,0604: las probabilidades no son perfectamente calibradas y conviene aplicar umbrales adecuados al caso de uso.
- Requiere macOS 15 o superior, Python 3.11 o superior y Apple Silicon; no es ejecutable en Linux o Windows con esta versión.
- No probado en Macs de 8 GB ni en chips posteriores al M1; el comportamiento en esos entornos es desconocido.
- El autor indica que la primera versión de esta ronda de entrenamiento, a intensidad completa, no superó todos los controles; esta versión aplica la mitad del entrenamiento. No se detallan los fallos concretos.
- Sesgos conocidos: no disponibles en la información proporcionada; la model card remite a la del modelo principal para limitaciones y riesgos.
- Licencia Apache-2.0: permisiva para uso comercial, con las obligaciones habituales de atribución y aviso; el archivo NOTICE contiene los créditos.
- Riesgo de alucinación: no aplica del mismo modo que en modelos generativos, pero la salida probabilística puede ser errónea en decisiones ambiguas; no se publican tasas de error por categoría.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AXONVERTEX-AI-RESEARCH/AXV-3B-D-MLX-5bit
- Modelo base (model card principal): https://huggingface.co/AXONVERTEX-AI-RESEARCH/AXV-3B-D
- Guía de uso (HOWTO): https://huggingface.co/AXONVERTEX-AI-RESEARCH/AXV-3B-D/blob/main/HOWTO.md
- Versión MLX 8 bits: https://huggingface.co/AXONVERTEX-AI-RESEARCH/AXV-3B-D-MLX-8bit
- Versiones GGUF: https://huggingface.co/AXONVERTEX-AI-RESEARCH/AXV-3B-D-GGUF
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/AXONVERTEX-AI-RESEARCH/AXV-3B-D
- Archivo NOTICE (créditos): https://huggingface.co/AXONVERTEX-AI-RESEARCH/AXV-3B-D-MLX-5bit/blob/main/NOTICE
- MLX (GitHub): https://github.com/ml-explore/mlx
- Web de AXONVERTEX AI: https://axonvertex.com
- Web alternativa: https://axonvertex.ai
- Sitio de investigación: https://research.axonvertex.dev
