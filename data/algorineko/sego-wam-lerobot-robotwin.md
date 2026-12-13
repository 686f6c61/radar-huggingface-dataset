# Algorineko/SeGo-WAM-LeRobot-RoboTwin

## Resumen

SeGo-WAM es un modelo de acción-mundo (world-action model) para robótica manipulativa que combina información semántica y geométrica para predecir secuencias de acciones a partir de observaciones RGB-D. Lo desarrolla el equipo RainyRobo (paper de Liu et al., 2026) y esta ficha concreta es una conversión de formato e interfaz del checkpoint base RoboTwin (variante Clean2Random) realizada por el usuario Algorineko para el plugin `lerobot_policy_segowam`, no un modelo reentrenado ni un adaptador LoRA. El checkpoint original vive en `RainyBot/SeGo-WAM`.

La tesis del modelo, según el título del paper, es que para la acción robótica no hace falta apariencia fotométrica detallada: bastan semántica (extraída con un codificador visual tipo DINOv3) y geometría (profundidad métrica procesada por un VAE de profundidad, PrismWAM). Con 14.475.852.653 parámetros totales y un contenedor de 30,6 GB, el modelo consume tres cámaras RGB (cabeza y dos muñecas) más mapas de profundidad alineados y emite chunks de 32 acciones de 14 dimensiones (estado articular absoluto).

Su relevancia ahora es de integración: permite cargar los pesos originales dentro del ecosistema LeRobot estándar (misma API `predict_action_chunk`, guardado y carga sin loaders personalizados), lo que facilita reproducir experimentos de RoboTwin y hacer fine-tuning con `lerobot-train` sin reimplementar el pipeline. La validación publicada es de integración (error máximo de acción 0.0 frente al original en entradas sintéticas), no de rendimiento en simulador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model (SeGo-WAM): codificador visual semántico + VAE de profundidad + atención sobre acciones; detalles internos de capas no disponibles en la información proporcionada |
| Parametros totales | 14.475.852.653 |
| Parametros activos | no disponible (la model card menciona contadores MoE persistentes, pero no publica el reparto de parámetros activos) |
| Longitud de contexto | no disponible; ventana de acción de 32 pasos con offsets RGB-D 0,4,...,32 y 1 estado actual |
| Tipos de cuantizacion | no disponible (inferencia por defecto en bfloat16) |
| Idiomas soportados | en (instrucciones de tarea en inglés) |
| Licencia | segowam-component-licenses (licencia compuesta: SeGo-WAM MIT, Wan/S-VAE Apache-2.0, licencia propia de DINOv3 y términos por componente; no es MIT ni Apache-2.0 global) |
| Formato de pesos | safetensors (2.449 tensores originales + 2.649 entradas de estado nativo, incluido el VAE de profundidad y el backend del tokenizador) |

## Arquitectura y entrenamiento

SeGo-WAM es un modelo de acción-mundo que separa explícitamente las dos fuentes de información que, según sus autores, son suficientes para la manipulación: semántica y geometría. La parte semántica procede de un codificador visual (la licencia compuesta cita DINOv3), mientras que la geometría se procesa mediante un VAE de profundidad congelado (PrismWAM, `init/depth_vae.pt`). Sobre esas representaciones, el modelo atiende a la instrucción de tarea y al estado articular actual para predecir un chunk de 32 acciones absolutas de 14 dimensiones. La model card menciona contadores MoE persistentes y un calentamiento MoE, lo que sugiere componentes de mezcla de expertos, aunque no se detalla su configuración.

El checkpoint corresponde a la variante RoboTwin (Clean2Random) del modelo base y es una conversión de contenedor: los 2.449 tensores originales conservan valores, formas y dtypes tras renombrar claves. No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. El entrenamiento muestrea offsets RGB-D de 0 a 32 pasos, un estado actual y 32 objetivos de acción; la inferencia por defecto usa bfloat16, 10 pasos de denoising y semilla 42, con resolución validada de 240x320 por cámara. La model card advierte que la continuación exacta del calentamiento MoE desde checkpoints solo de adaptador no está validada.

## Capacidades

- Predicción de acciones robóticas en chunks de 32x14 (objetivos articulares absolutos) a partir de observaciones multi-cámara.
- Fusión multimodal RGB-D: tres cámaras RGB (cabeza, muñeca izquierda, muñeca derecha) más profundidad métrica alineada en milímetros.
- Condicionamiento por instrucción de tarea en inglés.
- Integración nativa con LeRobot: `SeGoWAMPolicy`, `predict_action_chunk`, pre/post-procesadores estándar y guardado/carga sin loaders personalizados.
- Fine-tuning con `lerobot-train` (validado con un paso de entrenamiento LoRA sobre una demostración real de RoboTwin).
- No se documentan capacidades de generación de texto, razonamiento lingüístico general, tool calling, agentes conversacionales, visión general, audio ni modo thinking; es un modelo específico de política robótica.

## Casos de uso

- Manipulación robótica en simulación RoboTwin: cargar el checkpoint con el plugin y evaluar políticas de agarre y colocación en tareas Clean2Random usando las tres cámaras y la profundidad que el modelo espera como entrada.
- Investigación en world-action models: servir como línea base reproducible para estudiar cuánto aporta la apariencia frente a semántica y geometría, comparando ablaciones sobre las mismas observaciones RGB-D.
- Fine-tuning por imitación con LeRobot: adaptar la política a un nuevo conjunto de demostraciones con `lerobot-train` y el adaptador LoRA, reutilizando la normalización de acciones original (imprescindible conservar los momentos de normalización).
- Prototipado de pipelines de robot learning: validar contratos de entrada/salida (claves de observación, resolución 240x320, estado de 14 dimensiones) antes de invertir en entrenamiento completo.
- Docencia y reproducción de papers: el contenedor incluye tokenizador, VAE de profundidad y estado de normalización, lo que permite ejecutar inferencia sin descargas adicionales ni variables de entorno.
- Evaluación de infraestructura: medir asignación de memoria y latencia de inferencia en bfloat16 con 10 pasos de denoising para dimensionar despliegues antes de entrenamientos completos.
- Integración en stacks LeRobot existentes: sustituir políticas previas manteniendo la API estándar de LeRobot y los procesadores pre/post.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta validaciones de integración: 107 tests de regresión del plugin sobre LeRobot sin modificar (23 de ellos también en entorno independiente), error absoluto máximo de acción de 0.0 frente a la implementación original en entradas RGB-D sintéticas fijas, y error de 0.0 en guardado/recarga estándar con restauración del contador MoE persistente. No se aportan puntuaciones de éxito en simulador ni rollouts.

## Requisitos de hardware

- El checkpoint pesa 30,6 GB en safetensors; en bfloat16 los 14.475 millones de parámetros ocupan aproximadamente 29 GB solo en pesos, más activaciones y buffers del VAE de profundidad y del codificador visual.
- Un paso de entrenamiento LoRA de prueba consumió unos 30,26 GiB de memoria GPU; el entrenamiento completo con AdamW supera el presupuesto de una GPU única de 48 GB según la model card.
- GPU recomendadas: para inferencia, A100 40/80 GB o H100; para entrenamiento completo, configuraciones multi-GPU (la model card no valida FSDP ni entrenamiento desde cero).
- En GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) en bfloat16 con todos los componentes; no se documentan cuantizaciones alternativas que lo permitan.
- Despliegue: plugin `lerobot_policy_segowam` sobre LeRobot (commit verificado `3ac057e...`) con PyTorch 2.10.0 y Python 3.12; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeGo-WAM (este checkpoint) | 14.475.852.653 | chunk de 32 acciones | RGB x3 + profundidad + estado 14-D | compuesta por componentes | Hugging Face, plugin LeRobot |
| SeGo-WAM original (RainyBot) | mismos pesos | mismo | misma | MIT para el modelo SeGo-WAM, componentes aparte | Hugging Face (`RainyBot/SeGo-WAM`) |
| Otras políticas robóticas LeRobot (p. ej. ACT, Diffusion Policy) | no disponible en la información proporcionada | no disponible | RGB y estado | no disponible | ecosistema LeRobot |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas; la comparación se limita a formato, licencia y contrato de entrada/salida.

## Limitaciones y advertencias

- Es una conversión de formato e interfaz, no un modelo nuevo: no incluye la variante RoboTwin-Full y no aporta mejoras de rendimiento sobre el original.
- Las validaciones publicadas son de integración; no hay rollouts en simulador ni puntuaciones de éxito, por lo que no debe citarse como evidencia de calidad de política.
- Licencia compuesta: no se ofrece bajo MIT ni Apache-2.0 global; los términos de DINOv3, Wan/S-VAE y PrismWAM aplican por separado. El snapshot de PrismWAM en el Hub no declara licencia de pesos propia, lo que añade incertidumbre para uso comercial.
- La continuación exacta del calentamiento MoE desde checkpoints solo de adaptador no está validada.
- El entrenamiento completo con AdamW no cabe en una GPU de 48 GB; no se validan FSDP, entrenamiento desde cero, RTC ni ejecución asíncrona.
- Solo acepta instrucciones en inglés y una configuración de sensores muy concreta (tres cámaras a 240x320 y profundidad en milímetros); desviarse de ese contrato invalida las predicciones.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí de predicciones de acción no fidedignas fuera de la distribución de RoboTwin.
- Es obligatorio conservar los momentos de normalización de origen al hacer fine-tuning; el postprocesador incluido desnormaliza a coordenadas articulares originales.
- Sesgos conocidos del dataset de entrenamiento: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Algorineko/SeGo-WAM-LeRobot-RoboTwin
- Modelo base: https://huggingface.co/RainyBot/SeGo-WAM
- Pesos originales RoboTwin: https://huggingface.co/RainyBot/SeGo-WAM/tree/8abd22e211524d5fb6de2c891039031d9926cb1b/RoboTwin
- Paper: https://arxiv.org/abs/2611.35609
- Código original: https://github.com/RainyRobo/SeGo-WAM
- Plugin LeRobot: https://github.com/Algorineko/lerobot_policy_segowam
- VAE de profundidad (PrismWAM): https://huggingface.co/THUSI-Lab/PrismWAM
- LeRobot: https://github.com/huggingface/lerobot
