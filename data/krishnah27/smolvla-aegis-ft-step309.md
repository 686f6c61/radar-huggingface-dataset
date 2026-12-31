# krishnah27/smolvla-aegis-ft-step309

## Resumen

SmolVLA Aegis FT step 309 es un checkpoint intermedio de un modelo de tipo vision-language-action (VLA) entrenado con la librería lerobot sobre el dataset lerobot/libero, orientado a control robótico desde instrucciones en lenguaje natural e imágenes. Lo publica el usuario krishnah27 en Hugging Face y su propósito declarado es el estudio de la evolución de la política a lo largo del entrenamiento, no el despliegue en producción.

El modelo deriva de SmolVLA, una arquitectura compacta que combina un codificador visual, un modelo de lenguaje y un decodificador de acciones, con unos 450 millones de parámetros en pesos completos y un tamaño de repositorio de 0,9 GB. En esta instantánea de entrenamiento (paso 309 de un total desconocido, con batch efectivo 64 y pico de memoria GPU de 4455 MB) se han registrado pérdidas de entrenamiento entre 0,219 y 0,691, pero no se ha publicado ninguna tasa de éxito.

Su relevancia es acotada: sirve como referencia para analizar dinámicas de entrenamiento de políticas VLA con tramas de fallo en el dataset LIBERO, mientras que el propio autor recomienda emplear el checkpoint final `krishnah27/smolvla-aegis-ft-step10607-full` para ejecutar la política. Un dato clave para evaluar el modelo es que no se ha probado en un robot real ni con múltiples semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), basada en un modelo de lenguaje con adaptadores visuales y cabeza de acciones; detalles internos no disponibles |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponibles (las instrucciones del dataset LIBERO están en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | lerobot/libero |
| Checkpoint | paso 309 (batch efectivo 64) |
| Tamano del repositorio | 0,9 GB |
| Pico de memoria GPU en entrenamiento | 4455 MB |
| Tiempo de entrenamiento acumulado | 1928 s |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SmolVLA de lerobot, un modelo de lenguaje pequeño al que se añaden módulos de visión y una cabeza que produce acciones continuas para un manipulador robótico. Los metadatos del Hub confirman 450.046.176 parámetros y pesos completos publicados de forma nativa, sin adaptadores LoRA. La model card no detalla la composición interna de capas, el número de tokens del encoder lingüístico ni la dimensionalidad del espacio de acciones.

En cuanto al entrenamiento, el autor indica que se usó el dataset `lerobot/libero` con tramas de fallo (failure frames), un batch efectivo de 64 y un pico de memoria GPU de 4455 MB, con un tiempo acumulado de 1928 s hasta el paso 309. Las últimas pérdidas registradas han sido 0,219, 0,232, 0,401, 0,691 y 0,489, cifras que muestran una alta variabilidad. No se documenta la estrategia de ajuste (full fine-tuning frente a congelación parcial), ni fases de RLHF/DPO, ni técnicas específicas como decodificación especulativa o atención lineal. El autor advierte explícitamente de que una pérdida baja no es indicativa de que la política funcione correctamente.

## Capacidades

- Control robótico guiado por lenguaje: genera acciones a partir de observaciones visuales y una instrucción textual, en el formato de política que consume lerobot.
- Manipulación en el entorno LIBERO: el entrenamiento se asocia al benchmark de manipulación de largo horizonte, aunque este checkpoint no tiene tasas de éxito publicadas.
- Integración con el pipeline `robotics` de Hugging Face y con la librería lerobot para carga y evaluación.
- Pesos completos: no requiere aplicar adaptadores adicionales para cargar la política.
- Estudio experimental: permite trazar la evolución de la política comparando checkpoints intermedios (paso 309) con el entrenamiento completo.
- Capacidades multimodales de visión general: derivadas del backbone VLA, pero no documentadas específicamente en esta model card.
- Soporte de tool calling, agentes, matemáticas o generación conversacional general: no disponible; no es el objetivo declarado del modelo.
- Capacidades multilingües: no disponibles; las instrucciones de LIBERO son en inglés.

## Casos de uso

- Investigación sobre dinámicas de entrenamiento: el checkpoint se publicó para estudiar cómo evoluciona la política con el tiempo, de modo que el researcher puede comparar la pérdida y las trayectorias a paso 309 frente al checkpoint final de paso 10607.
- Análisis de trayectorias y recuperación de fallos: al haberse entrenado con tramas de fallo de LIBERO, puede emplearse para inspeccionar si la política responde de forma distinta ante observaciones de error que ante las de éxito.
- Depuración de pipelines de lerobot: cargar este checkpoint en un entorno de evaluación local permite validar el script de evaluación del VLA (formato de observaciones, dimensiones de acciones, enlazado de brazos) antes de pasar al checkpoint definitivo.
- Validación de requisitos de VRAM: dado que el pico documentado en entrenamiento fue de 4455 MB, este modelo permcel估算 el límite mínimo de memoria para inferencia y entrenamiento de una VLA del tamaño de SmolVLA en una única GPU.
- Generación de datos sintéticos de manipulación: si la política produce acciones razonables en el simulador LIBERO, podría usarse como generador de trayectorias para aumentar el dataset de entrenamiento con casos difíciles.
- Referencia para modelos de robótica small-VLA en un artículo o comparativa: sirve como baseline de paso intermedio para justificar el periodo de entrenamiento necesario hasta converger.
- Educación y reproducción: al publicar los pesos completos y los hiperparámetros básicos (batch 64, 1928 s), permite reproducir la primera fase del entrenamiento de una VLA en un entorno académico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de paso 309 indica explícitamente que no existe tasa de éxito publicada para este checkpoint y que no se ha probado en un robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: con 450 M de parámetros en pesos completos, una carga en fp32 consume aproximadamente 1,8 GB, más activaciones y memoria del codificador visual; en fp16/bf16 sería alrededor de 0,9 GB antes de activaciones. No hay cuantizaciones oficiales documentadas, por lo que no se puede citar un consumo exacto.
- Pico de memoria GPU durante el entrenamiento documentado por el autor: 4455 MB, con batch efectivo 64.
- GPU recomendadas: el tamaño de 450 M encaja en cualquier GPU consumer de gama media-alta (RTX 4090, RTX 3090, RTX 4080 o superiores) y también en A100/H100 con 40/80 GB. En una RTX 4090 con 24 GB, tanto entrenamiento como inferencia resultan holgados.
- Cabe en GPU consumer: sí, y también en GPU de 8 GB usando precisión reducida, aunque no se detallan requisitos exactos por cuantización.
- Opciones de despliegue: la librería oficial es lerobot; no hay evidencia de soporte para vLLM, TGI, llama.cpp o Ollama (este último es un modelo de visión-lenguaje-acción, no un modelo de chat estándar).
- Latencia y throughput: no disponibles; no se han publicado mediciones de frecuencia de control ni de éxito por episodio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato y disponibilidad | Observaciones |
|---|---|---|---|---|---|
| krishnah27/smolvla-aegis-ft-step309 (este) | 450 M | no disponible | no disponible | safetensors, lerobot; 3 descargas | Checkpoint intermedio, sin tasa de éxito publicada |
| krishnah27/smolvla-aegis-ft-step10607-full | no disponible en la información | no disponible | no disponible | safetensors, lerobot | Checkpoint final recomendado por el autor; no requiere adaptadores |
| SmolVLA (familia base de lerobot) | ~450 M | no disponible | no disponible | safetensors | Modelo VLA compacto open source sobre el que se construye esta variante |

No se dispone de datos suficientes para comparar con otros VLA open source como OpenVLA o RT-2-X, por lo que no se incluyen resultados numéricos que no estén verificados.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 309): no es el modelo final y el propio autor lo desaconseja para ejecutar la política; recomienda `smolvla-aegis-ft-step10607-full`.
- Sin tasa de éxito publicada: no hay evaluación cuantitativa de la política en LIBERO ni en robot real.
- Probado con una sola semilla y nunca sobre un robot físico, según la model card.
- Riesgo de alucinación y de acciones erróneas: la pérdida baja no implica que el control funcione; en robótica las políticas pueden generar trayectorias inseguras.
- Licencia no especificada: no se puede determinar si el uso comercial está permitido ni si hereda las restricciones de la familia SmolVLA o del dataset LIBERO.
- Idiomas no disponibles: solo se ha documentado entrenamiento con instrucciones en inglés del dataset LIBERO.
- Sesgos y dominios: el modelo se entrenó en el dominio de manipulación de LIBERO, por lo que no se espera generalización a entornos, objetos o brazos fuera de ese simulador.
- Documentación incompleta: no se detallan hiperparámetros completos, arquitectura interna, contexto de entrada ni requisitos de despliegue.
- Descargas muy bajas (3) y cero likes: no hay evidencia comunitaria de uso ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/krishnah27/smolvla-aegis-ft-step309
- Checkpoint final recomendado: https://huggingface.co/krishnah27/smolvla-aegis-ft-step10607-full
- Dataset: https://huggingface.co/datasets/lerobot/libero
- Librería lerobot: https://github.com/huggingface/lerobot
- Documentación de SmolVLA en lerobot: https://huggingface.co/docs/lerobot (sección SmolVLA)
