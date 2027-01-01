# lougic/Xiaozhuang-14.51B-PureKD-Mix291-GGUF

## Resumen

Xiaozhuang 14.51B PureKD Mix291 GGUF (小庄) es un modelo de generación de texto en chino especializado en diálogo de personaje, derivado del modelo base Qwen/Qwen3.5-35B-A3B-Base mediante poda estructural de expertos y destilación completa de conocimiento. Lo publica el usuario lougic en Hugging Face con licencia Apache-2.0 y un único archivo GGUF de 6,797 GiB (7.297.755.424 bytes) listo para cargar de forma independiente en llama.cpp.

El modelo resuelve un problema concreto: conservar el criterio y el registro de un profesor MoE de 35B en un archivo mucho menor que quepa en una GPU de consumo. Para ello reduce los 256 expertos enrutados por capa a 96 (manteniendo las 40 capas, los expertos compartidos y el enrutado top-8), lo que recorta un 58,12 % los parámetros de texto, y aplica una cuantización de precisión mixta seleccionada grupo a grupo. En la configuración de referencia corre en una RTX 5060 Laptop de 8 GB con un rendimiento mediano de 52,08 token/s en decodificación.

Su relevancia práctica es doble: por un lado, demuestra un método de compresión verificable (el repositorio permite recomputar la poda, las recetas de precisión y las métricas sin descargar pesos); por otro, delimita con transparencia su alcance, ya que es un fine-tuning no oficial de estudio con interfaz de prompt fija y evaluación sobre muestras pequeñas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts basada en transformer (Qwen3.5-35B-A3B-Base), podada estructuralmente: 40 capas, 96 expertos enrutados por capa, expertos compartidos y enrutado top-8 |
| Parametros totales | 14.514.844.288 (14,51B, metadatos del Hub) |
| Parametros activos | No disponible de forma desglosada; el enrutado mantiene top-8 sobre 96 expertos enrutados más expertos compartidos |
| Longitud de contexto | No disponible de forma oficial; en el ejemplo de despliegue se usa `-c 1536` con `-b 128` y `-ub 128` |
| Tipos de cuantizacion | GGUF con precisión mixta seleccionada grupo a grupo (tres niveles de matriz de precisión); el archivo publicado ocupa 6.797 GiB |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 (declarada en metadatos GGUF, con LICENSE y NOTICE.md en el repo) |
| Formato de pesos | GGUF (archivo único `Xiaozhuang-14.51B-PureKD-Mix291-89f3b3cefa.gguf`) |

## Arquitectura y entrenamiento

El punto de partida es Qwen3.5-35B-A3B-Base, un MoE con 256 expertos enrutados por capa. La primera etapa es una poda estructural: cada capa ordena los expertos según su frecuencia de enrutado en texto de cuerpo y plantilla con proporción 80:20, y extrae físicamente tanto los expertos como las filas del enrutador. El resultado mantiene las 40 capas, los expertos compartidos y top-8, con un 58,12 % menos de parámetros de texto (de 256 a 96 expertos enrutados). Sobre esa estructura podada se desarrolla una destilación de conocimiento de parámetros completos desde el profesor de 35B DPO224: el estudiante aprende la distribución de probabilidad sobre todo el vocabulario para los mismos prefijos, con 32 actualizaciones. La pérdida KL media del profesor al estudiante pasa de 0,03432 a 0,03080 en 24 preguntas no usadas en ese ajuste.

La segunda innovación es la cuantización de precisión mixta: se conmutan las precisiones por grupos, se reproduce el modelo completo y se compara la variación de pérdida logarítmica negativa por cada MiB adicional. Frente a la cuantización Q3 de partida, Mix291 consume 780,81 MiB más y recupera el 77,7 % de la pérdida logarítmica negativa extra en un conjunto de 196 preguntas. El modelo fusiona la destilación en los pesos, de modo que no requiere cargar DPO224 ni ningún LoRA adicional. La model card no detalla el volumen de tokens de destilación ni la composición del corpus de entrenamiento (el propio autor aclara que el corpus original no se distribuye).

## Capacidades

- Generación de texto en chino con foco en diálogo de personaje y registro conversacional.
- Flujo de dos fases guiado por plantilla: el modelo lee memoria, escena, intervención del interlocutor y un breve análisis de situación; escribe primero una nota psicológica del personaje y después la réplica hablada. El contexto de aplicación solo debe mostrar la réplica.
- Diferenciación entre razón interna y discurso exterior, útil para personajes con subtexto.
- Atención a detalles concretos del contexto cuando el prompt los señala (por ejemplo, distinguir entre la firma de una foto y una licencia pública).
- Capacidad de corrección puntual de datos: en one de los ejemplos enlazados corrige la hora pero omite el lugar en un aviso de cambio de cita, lo que indica una fiabilidad parcial.
- No ofrece recuperación de memoria ni envío de mensajes: ambas funciones son responsabilidad de la aplicación externa.
- No se documentan tool calling, function calling, razonamiento multi-paso con etiquetas think, visión, audio ni soporte multilingüe más allá del chino.

## Casos de uso

- Atención al personaje en productos de narrativa interactiva: el modelo se integra en un flujo en el que la aplicación recupera la memoria relevante y la pasa en un bloque estructurado; gracias a su perfil de 14,51B en GGUF y a la latencia mediana de 0,941 s por respuesta completa en una GPU de 8 GB, puede servirse en local o en instancias pequeñas con un único usuario concurrente.
- Videojuegos o novelas visuales con diálogo en chino: el modelo escribe la nota interna del personaje y la réplica por separado, de modo que el motor puede usar la primera para decidir animaciones o estados de ánimo y mostrar solo la segunda.
- Chatbot de acompañamiento en escritorio: con despliegue mediante `llama-server` y una plantilla fija cargada desde `prompt.json`, se puede ofrecer una conversación de personaje con 52 token/s de decodificación en una RTX 5060 Laptop de 8 GB, sin conexión a servicios en la nube.
- Generadores de texto en streaming para aplicaciones con presupuesto de memoria de 8 GB: al ser un único GGUF de 6,797 GiB, se evita la complejidad de servir un MoE de 35B y se puede fijar `-ngl 38` o menos según el margen de VRAM disponible.
- Investigación sobre compresión de MoE: los scripts del repositorio (`prune.py`, `recipe.py`, `recompute.py`, `history.py`) permiten reproducir la poda por frecuencia de enrutado, las recetas de precisión y el cálculo de intervalos de confianza sin descargar peses, lo que convierte al proyecto en un banco de pruebas reproducible para experimentos de destilación y cuantización.
- Evaluación de calidad en producción con criterios de personaje: la validador `run_gguf.py` permite comprobar el formato del prompt con `--check-only` y bloquear respuestas que lleguen truncadas, con campos ausentes o con títulos duplicados, lo que facilita integrar el modelo en una tubería que garantice la separación entre nota interna y réplica visible.

## Benchmarks y rendimiento

La model card incluye una evaluación cualitativa sobre 49 supuestos originales de las muestras habituales, con revisión ciega por un juez de IA que compara dos versiones con el orden aleatorizado. La versión de 14,51B evaluada es el archivo cuantizado final.

| Metrica | 35B DPO224 | 14.51B Mix291 |
|---|---:|---:|
| Bien o mejor (métrica principal) | 29/49 | 29/49 |
| Al menos usable | 45/49 | 48/49 |
| Preferencia en misma pregunta | 14 | 15 |

Hay 20 preguntas empatadas y cada versión alcanza de forma independiente el nivel "bien o mejor" en 12. El intervalo de confianza al 95 % del diferencial es de −18,37 a +18,37 puntos porcentuales, por lo que no hay evidencia de ventaja estable. En una comparación más amplia de 300 preguntas, el estudiante de destilación pura (antes de cuantizar) cometió 9 errores graves claros más que el profesor.

La mejora más nítida corresponde al esquema de cuantización: con el mismo estudiante de 14,51B y el mismo backend en 200 preguntas idénticas, el indicador "bien o mejor" sube de 115/200 en Q3 a 140/200 en Mix291, una diferencia emparejada de +12,5 puntos porcentuales (IC 95 %: +3,5 a +21,5). En las 100 preguntas no usadas para elegir el nivel de precisión, el resultado pasa de 59 a 70.

Rendimiento de inferencia medido en el entorno de referencia (Windows, RTX 5060 Laptop de 8 GB, ruta única, 38 de 41 unidades de colocación en GPU, 200 preguntas habituales): tiempo mediano 0,941 s por respuesta completa y velocidad mediana de decodificación de 52,08 token/s. No se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF de precisión mixta ocupa 6,797 GiB; con una caché de contexto de 1.536 tokens y un lote de 128, cabe en la VRAM de una GPU de 8 GB si se reduce el número de capas descargadas a la GPU (`-ngl`) por debajo de 41.
- GPU recomendadas: el entorno de referencia es una RTX 5060 Laptop de 8 GB funcionando con 38/41 unidades de colocación en la tarjeta. Cualquier GPU con 8 GB o más de VRAM puede hospedar el modelo, y tarjetas de 12-24 GB permiten la descarga completa y contextos más largos.
- Cabe en GPU de consumo: sí, con 8 GB de VRAM y ajustando `-ngl`; por debajo de ese tamaño habría que recurrir a memoria del sistema y aceptar una caída de rendimiento no medida.
- Opciones de despliegue: llama.cpp con soporte para la arquitectura `qwen35moe`, integrada en `llama-server` en versiones recientes; el repositorio incluye `run_gguf.py` para verificar la entrada y mostrar solo la réplica. No se documentan otras herramientas (vLLM, Ollama, TGI) en la información disponible.
- Latencia y throughput: 0,941 s de mediana para la respuesta completa y 52,08 token/s de mediana en decodificación sobre la configuración de referencia; el propio autor advierte que el backend, la versión de llama.cpp y la carga del sistema alteran estas cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la evaluación | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Xiaozhuang 14.51B PureKD Mix291 | 14,51B (MoE, 96 expertos enrutados) | No disponible (ejemplo con 1.536) | 29/49 bien o mejor frente a su profesor de 35B; 140/200 en la comparativa de cuantización | Apache-2.0 | GGUF en Hugging Face y repositorio GitHub |
| Qwen3.5-35B-A3B-Base (modelo base) | ~35B (MoE, 256 expertos enrutados) | No disponible | El 35B DPO224 usado como profesor obtiene 29/49 bien o mejor en el conjunto de 49 preguntas | Apache-2.0, según el metadato declarado por este repositorio | Hugging Face |
| Xiaozhuang 8B (kit del mismo autor) | 8B (orientado a escritura en chino) | No disponible | No disponible | No disponible | Repositorio GitHub del autor |
| Xiaozhuang 4B (adaptador de diálogo) | 4B (adaptador) | No disponible | No disponible | No disponible | Repositorio GitHub del autor |

No se dispone de cifras comparables con otros modelos de diálogo en chino de tamaño similar, ya que las únicas métricas publicadas son internas del proyecto frente a su propio profesor.

## Limitaciones y advertencias

- Es un fine-tuning no oficial de carácter investigador, sin afiliación con la obra original ni con el publicador del modelo base.
- Evaluación limitada: las 49 preguntas con revisor ciego proceden de muestras habituales propias y el intervalo de confianza del diferencial frente al profesor incluye el cero; no hay evidencia estadística de una ventaja fija.
- En la comparación más amplia de 300 preguntas, el estudiante de destilación pura cometió 9 errores graves claros más que el profesor, por lo que la capacidad de razonamiento no es equivalente.
- La plantilla de prompt es fija y está pensada para el flujo "memoria + escena + intervención + análisis → nota interna + réplica"; usarla fuera de ese esquema no está validado y puede degradar las respuestas.
- El contexto de ejemplo es de 1.536 token y no se documenta una ventana máxima soportada, por lo que el apostolado de conversaciones largas exige verificar el límite real antes de usarlo en producción.
- Solo se declara chino como idioma; no hay pruebas de comportamiento multilingüe fiables.
- Salvaguardas no documentadas.
- Los scripts `run_gguf.py` y `verify_gguf.py` incluyen comprobaciones de formato, pero el propio autor indica que un servidor genérico (`llama-server`) puede generar texto distinto en distintas versiones, de modo que la reproducibilidad exacta de las respuestas no está garantizada.
- El repositorio distribuye los scripts de poda, receta y evaluación, pero no el corpus de entrenamiento ni los conjuntos de preguntas originales, lo que impide reproducir el entrenamiento ni la evaluación ciega de forma literal.
- En uno de los ejemplos enlazados el modelo corrige solo parcialmente un aviso (el dato de la hora pero no el lugar), lo que señala riesgo de omisión en tareas de verificación de datos.

## Enlaces

- Hugging Face: https://huggingface.co/lougic/Xiaozhuang-14.51B-PureKD-Mix291-GGUF
- Archivo GGUF: https://huggingface.co/lougic/Xiaozhuang-14.51B-PureKD-Mix291-GGUF/resolve/main/Xiaozhuang-14.51B-PureKD-Mix291-89f3b3cefa.gguf?download=true
- Repositorio GitHub: https://github.com/2485384996-bit/xiaozhuang-14.51b/tree/937e9a012319e09e0fad9f9fb59b53d8fb3c7cf3
- Informe técnico (chino): https://github.com/2485384996-bit/xiaozhuang-14.51b/blob/937e9a012319e09e0fad9f9fb59b53d8fb3c7cf3/REPORT.md
- Informe técnico (inglés): https://github.com/2485384996-bit/xiaozhuang-14.51b/blob/937e9a012319e09e0fad9f9fb59b53d8fb3c7cf3/REPORT.en.md
- Apéndice de experimentos: https://github.com/2485384996-bit/xiaozhuang-14.51b/blob/937e9a012319e09e0fad9f9fb59b53d8fb3c7cf3/EXPERIMENTS.md
- SHA-256 de los pesos: https://huggingface.co/lougic/Xiaozhuang-14.51B-PureKD-Mix291-GGUF/blob/main/WEIGHTS.sha256
- Plantilla de prompt: https://huggingface.co/lougic/Xiaozhuang-14.51B-PureKD-Mix291-GGUF/blob/main/prompt.json
- Script de inferencia: https://huggingface.co/lougic/Xiaozhuang-14.51B-PureKD-Mix291-GGUF/blob/main/run_gguf.py
- Ejemplos: https://huggingface.co/lougic/Xiaozhuang-14.51B-PureKD-Mix291-GGUF/blob/main/examples.json
- Licencia: https://huggingface.co/lougic/Xiaozhuang-14.51B-PureKD-Mix291-GGUF/blob/main/LICENSE
- Aviso legal y modificaciones: https://huggingface.co/lougic/Xiaozhuang-14.51B-PureKD-Mix291-GGUF/blob/main/NOTICE.md
- Script de destilación: https://github.com/2485384996-bit/xiaozhuang-14.51b/blob/937e9a012319e09e0fad9f9fb59b53d8fb3c7cf3/kd_step.py
- Comprobación de gradientes: https://github.com/2485384996-bit/xiaozhuang-14.51b/blob/937e9a012319e09e0fad9f9fb59b53d8fb3c7cf3/step_check.py
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-Base
- Profesor 35B del proyecto: https://github.com/2485384996-bit/xiaozhuang-35b
- Kit de 8B para escritura en chino: https://github.com/2485384996-bit/xiaozhuang-kit/tree/main/models/xz8b-v8
- Adaptador de diálogo 4B: https://github.com/2485384996-bit/xiaozhuang-kit/tree/main/models/v14-epoch3
- llama.cpp: https://github.com/ggml-org/llama.cpp/tree/master/tools/server
