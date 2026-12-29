# Ambarella/Moondream2

## Resumen

Moondream2 es un modelo de lenguaje y visión (VLM, *vision language model*) de código abierto orientado a la comprensión de imágenes con una huella computacional muy reducida. La ficha corresponde a una distribución de Ambarella, que empaqueta los pesos originales de Moondream2-2B (publicados por Vikhyat) en formatos específicos para sus SoCs de visión N1-655, X7, CV7 y CV72, lo que permite ejecutar el modelo en dispositivos de borde.

El modelo resuelve tareas multimodales como respuesta a preguntas visuales (VQA), generación de descripciones de imagen, comprensión de documentos y asistentes multimodales en tiempo real en hardware con recursos limitados. Su relevancia actual radica en que un VLM de aproximadamente 2 B de parámetros con resolución de entrada fija de 3x378x378 puede desplegarse en tarjetas SoC y GPUs de gama baja, algo que los VLMs de decenas de miles de millones de parámetros no permiten.

Esta distribución concreta de Ambarella incluye únicamente ficheros de pesos y un README técnico; no se proporcionan datos de entrenamiento, benchmarks ni configuración de inferencia estándar (pipeline de Hugging Face no disponible, licencia no declarada, idiomas no declarados).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision language model (encoder visual + decoder de lenguaje tipo transformer); detalles exactos no disponibles |
| Parametros totales | ~2 B (según denominación "Moondream2-2B") |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la distribución proporciona paquetes .tar.gz específicos por SoC, sin detallar cuantización) |
| Idiomas soportados | no disponibles (el uso dominante del modelo original es inglés, pero no se declara en la ficha) |
| Licencia | no disponible en la ficha de Hugging Face (la distribución original Moondream2 declara licencia propia, no indicada aquí) |
| Formato de pesos | pytorch (carpeta `resource/` con imagen del logo); además, paquetes `tar.gz` por dispositivo: `n1-655_moondream2_2B.tar.gz`, `x7_moondream2_2B.tar.gz`, `cv7_moondream2_2B.tar.gz`, `cv72_moondream2_2B.tar.gz` |
| Resolucion de entrada | 3x378x378 (canales x alto x ancho) |
| Entorno de ejecucion declarado | Cooper SDK 3.0.0 / Cooper Foundry 3.0 + Shepherd 1.6.14 |

## Arquitectura y entrenamiento

La model card describe Moondream2 como un VLM de aproximadamente 2 B de parámetros que combina capacidades de comprensión de imágenes con una huella muy pequeña para reducir la latencia. El modelo original está implementado en el repositorio `vikhyat/moondream`, y los pesos de referencia provienen de `vikhyatk/moondream2`. La resolución de entrada está fijada en 3x378x378, lo que limita el coste computacional del encoder visual y facilita el despliegue en SoC de visión.

Esta ficha no incluye el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La librería declarada es `pytorch`. Ambarella solo añade los artefactos por dispositivo para su entorno Cooper, sin detallar arquitectura interna, estrategia de cuantización o innovaciones técnicas adicionales.

## Capacidades

- Respuesta a preguntas sobre imágenes (visual question answering).
- Generación de descripciones de imagen (image captioning).
- Comprensión de documentos escaneados o capturas, orientada a extracción de información.
- Asistentes multimodales en tiempo real sobre dispositivos de borde.
- Procesamiento de imágenes de resolución fija 3x378x378.
- Ejecución sobre hardware Ambarella (N1-655, X7, CV7, CV72) mediante Cooper SDK / Cooper Foundry + Shepherd.
- Soporte de tool calling: no disponible en la información.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información.
- Capacidades multilingües: no disponibles en la información.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información.

## Casos de uso

- Inspección visual en cámaras de vigilancia y seguridad: procesar fotogramas a 3x378x378 en un SoC Ambarella para detectar y describir objetos o anomalías, con la ventaja de latencia reducida al ejecutarse localmente sin enviar imagen a la nube.
- Asistente multimodal embebido en dispositivos IoT: responder preguntas sobre la escena de una cámara o sensor visual en tiempo real, aprovechando el tamaño de ~2 B y los paquetes optimizados para X7/CV7/CV72.
- Digitalización y lectura de documentos en dispositivos sin conexión: peticiones de descripción y consulta sobre capturas de etiquetas, recibos o formularios, con la resolución fija del modelo como límite de legibilidad.
- Control de calidad industrial: verificar el estado de piezas o la presencia de componentes mediante preguntas visuales configuradas por el operador, con inferencia en el propio SoC de la cámara.
- Accesibilidad en dispositivos móviles o portátiles: describir el entorno a un usuario mediante una captura y una pregunta, en un perfil de cómputo bajo.
- Prototipado de aplicaciones de visión con el modelo de referencia: usar los pesos de `vikhyatk/moondream2` como paso previo antes de portar la aplicación a SoC Ambarella con Cooper Foundry.
- Indexación de imágenes en repositorios locales: generar descripciones automáticas de un corpus de imágenes para búsqueda textual posterior, con coste reducido por inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 6,7 GB, repartido entre los pesos de referencia y los paquetes por dispositivo. Un modelo de ~2 B en fp16 ocuparía aproximadamente 4 GB, pero la ficha no confirma el formato de almacenamiento.
- GPU recomendadas: no disponibles. La distribución está orientada a los SoC Ambarella N1-655, X7, CV7 y CV72, no a GPU de servidor.
- GPU de consumo: no disponible; no se declara compatibilidad ni requisitos para RTX, A100 o H100.
- Opciones de despliegue: Cooper SDK 3.0.0 / Cooper Foundry 3.0 junto con Shepherd 1.6.14 sobre los SoC indicados. El modelo original de referencia es ejecutable con PyTorch según el repositorio `vikhyat/moondream`, pero esta ficha no detalla vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card menciona "low latency" de forma cualitativa, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ambarella/Moondream2 (esta ficha) | ~2 B | entrada 3x378x378; contexto no disponible | no disponible | Hugging Face (repo 6,7 GB) + paquetes por SoC Ambarella |
| vikhyatk/moondream2 (modelo original) | ~2 B | entrada 3x378x378; contexto no disponible en esta ficha | no disponible en esta ficha | Hugging Face (referencia declarada) |
| Otros VLMs abiertos de ~2 B | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo original y a la propia distribución, dado que la ficha no aporta datos de rendimiento ni de otros modelos alternativos.

## Limitaciones y advertencias

- La ficha no declara licencia: no se puede asumir un uso comercial sin verificar la licencia de los pesos originales y la de los paquetes Cooper.
- No hay datos de benchmarks ni de entrenamiento, por lo que el rendimiento real en tareas concretas es desconocido y debe evaluarse por separado.
- La resolución de entrada fija de 3x378x378 puede limitar la lectura de textos pequeños o detalles finos en documentos e imágenes de alta resolución.
- No se confirma el soporte multilingüe; el modelo original está orientado a inglés, por lo que no debe asumirse calidad en castellano.
- Riesgo de alucinación en descripciones o respuestas a preguntas visuales no disponible; en cualquier VLM de este tamaño el riesgo de inventar contenido no presente en la imagen existe y debe mitigarse.
- El despliegue fuera de los SoC Ambarella o de PyTorch no está documentado en esta ficha.
- La ausencia de tamaño de contexto publicado impide planificar sesiones multimodales largas o historiales extensos.
- No se indican sesgos conocidos ni restricciones de uso comercial específicas más allá de la licencia no declarada.

## Enlaces

- Ficha de Hugging Face: https://huggingface.co/Ambarella/Moondream2
- Modelo original: https://huggingface.co/vikhyatk/moondream2
- Repositorio de referencia: https://github.com/vikhyat/moondream
- SDK de Ambarella (Cooper Shepherd): https://github.com/Ambarella-Inc/cooper-shepherd
- Paquete para N1-655: https://huggingface.co/Ambarella/Moondream2/blob/main/n1-655_moondream2_2B.tar.gz
- Paquete para X7: https://huggingface.co/Ambarella/Moondream2/blob/main/x7_moondream2_2B.tar.gz
- Paquete para CV7: https://huggingface.co/Ambarella/Moondream2/blob/main/cv7_moondream2_2B.tar.gz
- Paquete para CV72: https://huggingface.co/Ambarella/Moondream2/blob/main/cv72_moondream2_2B.tar.gz
