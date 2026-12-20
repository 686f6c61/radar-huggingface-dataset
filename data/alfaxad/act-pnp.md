# Alfaxad/act-pnp

## Resumen

act-pnp es un checkpoint publicado por Alfaxad en Hugging Face (ID `Alfaxad/act-pnp`) que, por su estructura de ficheros y su model card, corresponde a un modelo de política de manipulación robótica basado en ACT (Action Chunking Transformer) y heredado del ecosistema LeRobot. El repositorio incluye `config.json` y `train_config.json`, y la model card menciona explícitamente pesos preentrenados TorchVision ResNet18 ImageNet, lo que confirma que se trata de un modelo de visión y acción para control robótico, no de un modelo de lenguaje generativo.

El checkpoint ocupa 0,2 GB y el Hub reporta 51.668.614 parámetros totales. La licencia es una licencia personalizada MITNC-1.0 que solo cubre las contribuciones originales del autor en los ficheros de configuración; el checkpoint y los valores por defecto heredados de LeRobot quedan fuera de esa concesión. Es relevante ahora porque el ecosistema LeRobot está creciendo como referencia open source para políticas de robótica, y este tipo de checkpoints permite reproducir experimentos de imitación con hardware de consumo.

No hay información publicada sobre idiomas, contexto, cuantización ni benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (model card no la describe; los ficheros de configuración sugieren política ACT de LeRobot con backbone ResNet18) |
| Parametros totales | 51.668.614 (según metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | mitnc-1.0-for-original-contributions (MIT + No Claude, solo para contribuciones originales del autor; checkpoint y defaults de LeRobot fuera de la concesión) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura de forma explícita. Los ficheros `config.json` y `train_config.json` y la referencia a pesos TorchVision ResNet18 ImageNet indican que se trata de una política de acción para robótica del ecosistema LeRobot, previsiblemente ACT (Action Chunking Transformer): un transformer que predice secuencias de acciones a partir de observaciones visuales procesadas por un backbone convolucional. El tamaño de 51,7 millones de parámetros es coherente con una política de este tipo con backbone ResNet18.

No se especifican datos de entrenamiento, número de tokens o episodios, composición del dataset, ni si hubo RLHF, DPO o algún otro ajuste. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La model card se limita a aclarar la licencia y a señalar que los pesos ResNet18 preentrenados tienen términos upstream propios que deben considerarse por separado.

## Capacidades

- Control robótico por imitación: el modelo está orientado a predecir acciones a partir de observaciones, típico de políticas ACT en LeRobot.
- Procesamiento visual: el backbone ResNet18 preentrenado en ImageNet permite extraer características de imágenes de cámara.
- No hay evidencia en la información disponible de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües, visión generalista, audio ni modo de razonamiento con etiquetas think.
- No se documenta soporte de function calling ni de razonamiento multi-paso.

## Casos de uso

- Manipulación robótica de laboratorio: usar el checkpoint como política de imitación para tareas de pick-and-place en un brazo robótico, aprovechando el backbone ResNet18 para procesar la imagen de cámara y predecir secuencias de acciones.
- Reproducción de experimentos LeRobot: cargar el checkpoint en el pipeline de LeRobot para validar configuraciones de entrenamiento o comparar hiperparámetros en tareas de imitación.
- Prototipado en robótica de bajo coste: al ocupar 0,2 GB, el modelo puede ejecutarse en GPUs de consumo para pruebas iniciales de políticas de control antes de escalar a modelos mayores.
- Investigación en aprendizaje por imitación: servir como punto de partida para fine-tuning con datasets propios de demostraciones, siempre que se respeten los términos de la licencia y de los pesos ResNet18 upstream.
- Evaluación de políticas en simulación: integrar el checkpoint en entornos simulados compatibles con LeRobot para medir tasas de éxito en tareas de manipulación.
- Docencia y formación: usar el modelo como ejemplo práctico de política ACT con backbone convolucional en cursos de robótica o aprendizaje automático aplicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros en safetensors y un repositorio de 0,2 GB, la huella en memoria es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente, incluidas RTX 3060, RTX 4090 o GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna; no se especifica el mínimo exacto.
- Opciones de despliegue: no disponibles en la información proporcionada; al ser un checkpoint LeRobot con safetensors, el despliegue natural sería mediante el propio ecosistema LeRobot, no mediante vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay información suficiente en la documentación proporcionada para establecer una comparativa con alternativas concretas de la misma categoría (políticas ACT o de imitación en LeRobot). Los datos disponibles no incluyen nombres de modelos comparables, métricas ni resultados de evaluación.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alfaxad/act-pnp | 51,7 M | no disponible | no disponible | MITNC-1.0 (solo contribuciones originales) | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia MITNC-1.0 cubre únicamente las contribuciones originales del autor en `config.json` y `train_config.json`; el checkpoint y los valores por defecto heredados de LeRobot quedan fuera de esa concesión, lo que limita su uso comercial sin aclaración adicional.
- Los pesos preentrenados TorchVision ResNet18 ImageNet tienen términos upstream propios que deben revisarse por separado antes de cualquier uso.
- No hay información sobre sesgos, alucinación, dominio de aplicación ni condiciones de entrenamiento, por lo que no se puede evaluar su robustez fuera del entorno para el que fue entrenado.
- El modelo tiene muy poca tracción en el Hub (2 descargas, 0 likes) y no hay documentación técnica detallada, lo que dificulta su validación en producción.
- Al ser un modelo de política robótica, no debe interpretarse como un modelo de lenguaje: no genera texto ni responde a instrucciones en lenguaje natural.
- No se especifican requisitos de seguridad ni protocolos de parada segura para su uso en robots reales; cualquier despliegue físico requiere validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Alfaxad/act-pnp
- Términos de los pesos preentrenados de TorchVision: https://github.com/pytorch/vision#pre-trained-model-license
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
