# EmbodiedCity/WAP

## Resumen

World-as-Prompt (WAP) es un modelo generativo de imagen a imagen desarrollado por EmbodiedCity, orientado a la robótica. Su función es sintetizar la observación RGB "limpia" que verá una política robótica congelada: a partir de una descripción textual de la escena, una imagen de referencia de apariencia y el mapa de profundidad actual, el modelo renderiza una versión depurada de la escena actual. La política recibe esa imagen generada en cada consulta y produce las acciones del robot por sí misma, de modo que WAP actúa como una capa de reescritura de observaciones que mejora la robustez de la ejecución.

El modelo emplea la arquitectura UNIS de Xiaomi-Robotics-U0 con decodificación FlashAR y cuenta con 37.508.999.810 parámetros en BF16, distribuidos en 16 ficheros safetensors que forman un único checkpoint. El repositorio ocupa 75,0 GB y se publica bajo licencia Apache 2.0. La inferencia de referencia requiere dos GPU: FlashAR en la primera y el tokenizador visual IBQ en la segunda.

La relevancia del modelo radica en su planteamiento: en lugar de reentrenar la política, se reescribe la entrada visual para reducir la sensibilidad a variaciones de apariencia, iluminación o fondo. En la evaluación cerrada sobre RoboTwin 2.0, las observaciones de WAP elevaron la tasa de éxito de π0.5 en 15,60 puntos porcentuales respecto a las observaciones base registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNIS (Xiaomi-Robotics-U0) con decodificacion FlashAR |
| Parametros totales | 37.508.999.810 (BF16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada multimodal: prompt de texto, referencia RGB y profundidad) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16 ficheros, indice con 758 tensores) |

## Arquitectura y entrenamiento

WAP se construye sobre la arquitectura UNIS de Xiaomi-Robotics-U0 y utiliza decodificación FlashAR. El modelo aprende a predecir tokens RGB limpios a partir de tres entradas: el prompt estructurado de texto, la imagen de referencia RGB y la profundidad actual. En inferencia, un decodificador visual congelado (el tokenizador IBQ de BAAI/Emu3.5-VisionTokenizer) convierte los tokens predichos en una observación RGB. La referencia y la profundidad se codifican con ese mismo tokenizador externo antes de entrar en el modelo.

El checkpoint publicado corresponde a la exportación del paso 2000 e incluye los pesos de inferencia, la configuración del modelo y el tokenizador de texto UNIS. La model card advierte de que la continuación exacta del entrenamiento requeriría además el optimizador original, el estado maestro en FP32 y los datos de RNG, que no están disponibles para este checkpoint. No se detalla en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación condicionada de imágenes RGB de escenas robóticas a partir de prompt de texto, referencia de apariencia y profundidad.
- Reescritura de observaciones para políticas robóticas congeladas, sin reentrenar la política.
- Composición de vistas multicámara: la referencia de 960 × 240 RGB integra las vistas de cámara superior, muñeca izquierda y muñeca derecha, en ese orden.
- Codificación y decodificación de imágenes mediante el tokenizador visual externo IBQ.
- Generación de una rejilla de 15 × 60 tokens visuales que se decodifica en un lienzo RGB de 960 × 240.
- Condicionamiento por profundidad métrica convertida a escala de grises de 8 bits.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas, código ni audio.

## Casos de uso

- Evaluación de políticas robóticas en simulación: WAP genera la observación que consume una política congelada como π0.5 en cada consulta, permitiendo medir el efecto de observaciones depuradas sobre la tasa de éxito sin modificar la política.
- Robustez frente a variaciones de apariencia: dado un prompt que describa un espacio de trabajo limpio, un fondo concreto y una iluminación determinada, el modelo renderiza la escena actual coherente con esa descripción, reduciendo la sensibilidad del político a cambios visuales.
- Estandarización de entradas multisensoriales: la combinación de referencia RGB y profundidad en un único lienzo de 960 × 240 con orden de cámaras fijo facilita pipelines homogéneos de percepción para brazos robóticos con varias cámaras.
- Aumento de datos visuales para entrenamiento de políticas: las observaciones reescritas pueden emplearse como variantes sintéticas de la misma escena para ampliar la distribución de entrenamiento.
- Investigación en generación condicionada por profundidad: el modelo sirve como banco de pruebas para estudiar cómo la profundidad y una referencia de apariencia determinan el color y la textura de la imagen generada.
- Prototipado de sistemas de manipulación bimanual: el formato de tres vistas (cámara superior y dos muñecas) encaja con configuraciones de robot bimanual en entornos tipo RoboTwin.
- Análisis de flicker en observaciones sucesivas: al renderizar cada consulta de forma independiente, el modelo permite estudiar la estabilidad temporal de las observaciones generadas en bucles cerrados.

## Benchmarks y rendimiento

Evaluación cerrada sobre el benchmark aleatorizado oficial RoboTwin 2.0, con 50 tareas y 100 episodios por tarea (5.000 episodios), usando la política π0.5:

| Condición de observación | Episodios exitosos | Tasa de éxito |
|---|---|---|
| Observaciones base registradas | 2.298 / 5.000 | 45,96 % |
| Observaciones generadas por WAP | 3.078 / 5.000 | 61,56 % |
| Diferencia | +780 episodios | +15,60 puntos porcentuales |

La comparación utiliza los resultados base oficiales para las mismas semillas. El resultado principal emplea una referencia limpia del conjunto de entrenamiento emparejada por tarea. La tasa de éxito disminuyó en 10 de las 50 tareas. No se han publicado en la información disponible resultados de benchmarks estándar de lenguaje o código (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada: la implementación de referencia presupuesta 88 GiB para FlashAR y 16 GiB para el tokenizador visual IBQ, en dos GPU separadas.
- GPU recomendadas: dos aceleradores con al menos 88 GiB y 16 GiB respectivamente; en la práctica, configuraciones tipo A100 80 GB o H100 para el módulo principal.
- No cabe en GPU de consumo convencionales: los 37.500 millones de parámetros en BF16 y el presupuesto de 88 GiB para FlashAR exigen hardware de centro de datos.
- Entorno: Linux, Python 3.12 y un driver compatible con CUDA 12.8; el runner de inferencia requiere un parche de vLLM incluido en el repositorio de inferencia.
- Opciones de despliegue: runner de inferencia propio del repositorio (tools/infer_robotwin38b_image.py) con vLLM parcheado; no se documentan en la información disponible soportes de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WAP (EmbodiedCity) | 37.508.999.810 | no disponible | Generación imagen a imagen condicionada por profundidad para robótica | Apache 2.0 | Pesos en Hugging Face |
| π0.5 | no disponible | no disponible | Política robótica visomotora | no disponible | Usada como política congelada en la evaluación de WAP |
| BAAI/Emu3.5-VisionTokenizer | no disponible | no disponible | Tokenizador visual (codificación y decodificación de imágenes) | no disponible | Pesos en Hugging Face, revisión fijada |

No se dispone en la información proporcionada de otros modelos generativos de observaciones robóticas directamente comparables en parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Las observaciones se renderizan de forma independiente en cada consulta, por lo que pueden aparecer parpadeos (flicker) entre observaciones sucesivas.
- La profundidad por sí sola no determina el color: la evaluación proporcionó una descripción por episodio con información de espacio de trabajo limpio, fondo e iluminación, y el resultado depende de la elección de la referencia.
- La tasa de éxito disminuyó en 10 de las 50 tareas evaluadas, por lo que la mejora no es uniforme.
- Los resultados proceden de simulación (RoboTwin 2.0); no se documenta validación en robots reales.
- El checkpoint corresponde a una exportación del paso 2000 y no permite reanudar el entrenamiento exacto, al faltar el optimizador, el estado maestro en FP32 y los datos de RNG.
- No se detallan sesgos conocidos, riesgos de alucinación en el sentido lingüístico ni cobertura de idiomas; la licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los componentes externos (tokenizador IBQ y arquitectura UNIS) antes de producción.
- El despliegue exige dos GPU con un presupuesto de memoria elevado y un parche específico de vLLM, lo que complica la integración en infraestructuras estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EmbodiedCity/WAP
- Dataset en Hugging Face: https://huggingface.co/datasets/EmbodiedCity/WAP
- Artículo (arXiv 2612.03472): https://arxiv.org/abs/2612.03472
- Página del proyecto: https://embodiedcity.github.io/WAP/
- Detalles de evaluación y desglose por tarea: https://embodiedcity.github.io/WAP/#results
- Código en GitHub: https://github.com/EmbodiedCity/WAP.code
- Tokenizador visual BAAI/Emu3.5-VisionTokenizer (revisión fijada): https://huggingface.co/BAAI/Emu3.5-VisionTokenizer/tree/a5c45bdb8084763048e094ae124778bfeca7d5ee
