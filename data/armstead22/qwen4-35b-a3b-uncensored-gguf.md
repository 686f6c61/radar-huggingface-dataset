# Armstead22/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantización en formato GGUF de una variante "uncensored" (mediante abliteration) del modelo Qwen4-35B-A3B de Qwen. El repositorio está publicado por el usuario Armstead22, pero la cuantización y el material de la model card proceden de AtomicChat, que ofrece la familia completa de formatos (GGUF, MLX, GSQ-RCO, Unlooped, entre otros). El modelo base es `Qwen/Qwen4-35B-A3B`, una arquitectura MoE con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, según la nomenclatura del propio identificador.

El propósito de esta variante es eliminar total o parcialmente los mecanismos de rechazo del modelo original (abliteration) para permitir respuestas sin filtros de seguridad en entornos controlados, manteniendo el pipeline image-text-to-text del modelo base. La cuantización usa imatrix, una técnica que calibra los factores de cuantización con datos de activación para reducir la pérdida de calidad en precisiones bajas (como Q4_K_M o Q5_K_M), algo especialmente relevante en modelos MoE donde las capas expertas son sensibles a la cuantización.

Su relevancia radica en que permite ejecutar un modelo multimodal de 35B en hardware de consumo mediante llama.cpp y derivados, con licencia Apache 2.0 heredada del modelo base. No obstante, el repositorio es de muy reciente creación (25 de diciembre de 2026), registra 0 descargas y 0 likes, y la información técnica detallada sobre entrenamiento, contexto y benchmarks no está disponible en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun nomenclatura del modelo base; detalles de capas no disponibles |
| Parametros totales | 35B (segun denominacion del modelo; no verificado) |
| Parametros activos | ~3B (segun denominacion A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix; el repositorio menciona multiples tamanos GGUF (referencia a "24 more GGUF sizes" en la familia AtomicChat); precisiones concretas no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors y otros formatos en repositorios hermanos de AtomicChat) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B sigue, por la nomenclatura del identificador, una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Esta variante concreta es una cuantización GGUF con imatrix generada por AtomicChat a partir de una versión "uncensored" obtenida mediante abliteration, técnica que modifica direcciones en el espacio de activaciones del modelo para suprimir la tendencia a rechazar peticiones. El pipeline es image-text-to-text, lo que indica que el modelo base conserva capacidad de visión (procesamiento de imágenes junto con texto).

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otros métodos de alineación. Tampoco se detalla qué capas se ablacionaron ni el impacto medido de la abliteration sobre el rendimiento del modelo. La cuantización con imatrix indica que se empleó calibración basada en activaciones para minimizar la degradación en precisión reducida, práctica habitual en repositorios de cuantización para modelos MoE.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredadas del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Generación de código y respuestas técnicas, asumiendo el comportamiento típico de la familia Qwen (no verificado en este snapshot).
- Respuestas sin rechazo en temas que el modelo base filtraría, por la abliteration aplicada.
- Compatibilidad con llama.cpp y sus derivados (Ollama, LM Studio, etc.), que interpretan GGUF con metadatos y tokenizador embebidos.
- Uso en flujos de chat (tag `atomic-chat` en el repo), aunque no se especifican plantillas de prompt.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre seguridad de modelos: comparar el comportamiento del modelo uncensored frente al original Qwen4-35B-A3B permite medir qué tipos de prompt cambian tras la abliteration, útil en estudios de alineación y red-teaming.
- Entorno de pruebas de contenido sensible controlado: equipos que necesitan generar texto sobre temas delicados (salud mental, seguridad ofensiva, literatura adulta) en un entorno con supervisión, usando llama.cpp local para mantener los datos en la máquina.
- Prototipado de asistentes multimodales en local: el pipeline image-text-to-text permite describir imágenes o responder preguntas sobre capturas de pantalla sin enviar datos a servicios en la nube.
- Evaluación de cuantizaciones MoE: como ejemplo de cuantización GGUF con imatrix de un MoE de 35B, sirve para benchmarks internos que comparan precisión vs tamaño de archivo frente a las cuantizaciones oficiales.
- Despliegue en edge o estaciones de trabajo con una sola GPU: el formato GGUF permite repartir capas entre memoria RAM y VRAM (offload parcial), algo útil en máquinas con 16-24 GB de VRAM.
- Generación creativa sin restricciones de plantilla: escritura de ficción o guiones que requieren respuestas sin auto-rechazo, ejecutado localmente y sin fines de publicación en servicios con políticas estrictas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye puntuaciones de MMLU, HumanEval, GSM8K ni comparativas frente a otras cuantizaciones o al modelo base. Dado que la abliteration suele degradar algunas capacidades (especialmente razonamiento matemático y seguimiento de instrucciones) y que la cuantización introduce pérdida adicional, cualquier medida real de rendimiento debería obtenerse por el usuario con sus propios datos.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. Como referencia orientativa, un MoE de 35B cuantizado en Q4 ronda los 18-22 GB de archivo; en Q5-Q6 puede acercarse a 25-30 GB, y en Q8 superar 35 GB. La estimación debe confirmarse con el tamaño real de cada fichero GGUF del repositorio.
- GPU recomendadas (según tamaño de cuantización): RTX 4090 (24 GB) para Q4-Q5 con offload mínimo; A6000/RTX A6000 (48 GB) o RTX 5090 (32 GB) para cuantizaciones medias-altas; A100 40/80 GB o H100 para versión completa en VRAM o batch alto.
- Consumer GPU: un MoE con 3B activos y Q4 puede caber en GPUs de 16-24 GB (RTX 4080/4090) si se permite offload parcial de expertos a RAM; en 12 GB (RTX 3060 12GB) solo con cuantizaciones muy bajas o offload considerable, con latencia penalizada.
- Opciones de despliegue: llama.cpp (directo), Ollama, LM Studio, server de llama.cpp, y en Mac con Apple Silicon los formatos MLX y Unlooped de la familia AtomicChat. El repo menciona también Basalt (RTX 50) y Strata (motor propio).
- Latencia y throughput: no disponibles. En MoE con 3B activos, el throughput suele ser alto para el tamaño del modelo si los expertos activos caben en VRAM; con offload parcial, la latencia puede multiplicarse.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa numérica fiable. En la información proporcionada solo aparece el modelo base `Qwen/Qwen4-35B-A3B` y los repositorios hermanos de AtomicChat (MLX, Basalt, GSQ-RCO, Unlooped, Strata), que son variantes del mismo modelo en distintos formatos, no alternativas independientes.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 35B / ~3B activos | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B / ~3B activos | no disponible | Apache 2.0 | Hugging Face |
| AtomicChat Qwen4-35B-A3B-Uncensored-MLX | 35B / ~3B activos | no disponible | no disponible | Hugging Face |
| AtomicChat Qwen4-35B-A3B-Uncensored-Strata | 35B / ~3B activos | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- La abliteration elimina mecanismos de rechazo del modelo base, lo que puede provocar contenido ofensivo, ilegal o dañino ante ciertos prompts; no debe exponerse a usuarios finales sin moderación externa.
- La abliteration suele degradar capacidades de razonamiento, seguimiento de instrucciones y coherencia, especialmente en tareas complejas; no se documenta el impacto real.
- Riesgo de alucinación: no hay evaluación publicada de la variante uncensored; la cuantización con imatrix mitiga pero no elimina la pérdida de precisión.
- Idiomas soportados no disponibles; conviene no asumir cobertura multilingüe completa sin pruebas.
- Contexto máximo no disponible; en modelos Qwen4 el contexto es amplio, pero la cuantización no suele afectar a la ventana, sino al rendimiento efectivo en posiciones largas.
- Licencia Apache 2.0 heredada del base: permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el usuario.
- Repositorio recién creado con 0 descargas y 0 likes; no hay garantía de mantenimiento ni de verificación de que los pesos coincidan con el modelo base declarado.
- Tamaño del repositorio 517,5 GB: contiene numerosas variantes GGUF; descargar solo los ficheros necesarios.
- No se confirma el cumplimiento de la plantilla de chat de Qwen por parte de la variante uncensored; puede ser necesario ajustar el prompt en llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Armstead22/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución local (AtomicChat): https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- App Atomic Chat: https://atomic.chat/
- Código fuente Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- API alternativa (AIML API): https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Foro Discord: https://discord.gg/8wGSsvmg4V
- Cuenta de X: https://x.com/atomic_chat_hq
- Variante MLX: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Variante Basalt: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt
- Variante GSQ-RCO: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Variante Unlooped: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Unlooped-GGUF
- Variante Strata: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO
- Familia GGUF de referencia AtomicChat: https://huggingface.co/AtomicChat/Qwen3.8-27B-GGUF
