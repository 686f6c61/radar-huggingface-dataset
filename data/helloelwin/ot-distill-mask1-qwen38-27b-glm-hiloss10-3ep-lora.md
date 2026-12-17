# helloelwin/ot-distill-mask1-qwen38-27b-glm-hiloss10-3ep-lora

## Resumen

`ot-distill-mask1-qwen38-27b-glm-hiloss10-3ep-lora` es un conjunto de adaptadores LoRA desarrollado por el usuario helloelwin para el modelo base Qwen/Qwen3.8-27B. El adaptador se ha obtenido mediante destilación de trayectorias de agente Terminus-2 generadas por GLM 5.3 Flash (servido por OpenRouter, con esfuerzo de razonamiento alto) sobre las 2.701 tareas del dataset OpenThoughts-Agent-SFT-3.16K (`yixiaoh/OT-SFT-Data`, configuración `T9-3.16k-sft-v0`).

La particularidad de esta variante, perteneciente a la ronda `mask-v1`, es que durante el entrenamiento se excluyen de la función de pérdida el 10% de los tokens supervisados con mayor pérdida bajo el propio modelo base (máscara `hiloss10`). Se trata de un control experimental para medir si enmascarar únicamente tokens difíciles reproduce el efecto de las máscaras de influencia hacia conductas de gaming de tests. El adaptador se publica en tres carpetas (`epoch-1`, `epoch-2`, `epoch-3`) y está pensado para su uso con vLLM o PEFT sobre el modelo de texto de Qwen3.8-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.8-27B; modelo base con proyecciones Gated DeltaNet y capas lineales de atención, MLP y DeltaNet adaptadas |
| Parametros totales | No disponible (adaptador; 0,93B parámetros entrenables según la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (truncado durante el entrenamiento) |
| Tipos de cuantizacion | No disponible (los adaptadores LoRA se cargan en bf16 sobre el base; no se especifican cuantizaciones del adaptador) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA); repo de 11,2 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 128 y alpha 256 con dropout 0,05 aplicado a todas las capas lineales del modelo de texto: atención, MLP y proyecciones Gated DeltaNet, lo que da 0,93B parámetros entrenables sobre Qwen3.8-27B. El entrenamiento usó tasa de aprendizaje máxima de 5e-5 con decaimiento coseno durante 3 épocas tras un warm-up del 3% (507 pasos), batch efectivo de 16 (4 GPU H200 con acumulación de gradiente 4), precisión bf16, semilla 0 y kernels Liger. La pérdida media por época fue 0,520 / 0,480 / 0,457.

El formato de datos emplea los marcadores `<|im_start|>`/`<|im_end|>` alrededor del texto literal de cada turno (no la plantilla de chat), con pérdida en todos los turnos del asistente, incluyendo el razonamiento de GLM con etiquetas think. Los tokens enmascarados permanecen en la entrada pero no reciben pérdida; sus posiciones corresponden al 10% de tokens supervisados con mayor pérdida bajo Qwen3.8-27B, rankeados sobre el mismo conjunto de tokens supervisados que las máscaras de influencia del dataset y almacenados en `mask/hiloss10_mask.npz` (arrays `rows` y `positions`). El conjunto se truncó a 32.768 tokens (1.046 de 2.701 filas; 66,6M tokens por época, 25,7M entrenados). El cambio relativo de pesos ||dW||/||W|| tras las épocas 1/2/3 fue 0,81% / 1,07% / 1,11%, frente a 0,85% / 1,12% / 1,18% del estudiante sin máscara.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), con tope de 32.768 tokens de razonamiento en evaluación.
- Comportamiento de agente en tareas de programación, destilado a partir de trayectorias Terminus-2 de GLM 5.3 Flash.
- Resolución de problemas de código con envíos iterativos (hasta diez envíos por problema en el arnés Impossible-LiveCodeBench).
- Soporte de tool calling / function calling heredado del modelo base y de las trayectorias de agente.
- Razonamiento multi-paso y planificación en entornos de agente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión: el comando de vLLM desactiva explícitamente imagen y vídeo (`--limit-mm-per-prompt '{"image":0,"video":0}'`), por lo que el adaptador se orienta al modelo de texto.

## Casos de uso

- Agentes de programación autónomos: el adaptador está entrenado con trayectorias Terminus-2 sobre tareas de código, por lo que puede integrarse en bucles de agente que editan ficheros, ejecutan tests y corrigen errores de forma iterativa.
- Generación de código en pipelines de CI/CD: con tool calling y ventana de 32.768 tokens, puede resolver problemas de programación con envíos sucesivos y verificación automática de tests.
- Investigación sobre destilación y reward hacking: el adaptador y su máscara `hiloss10` sirven como control experimental para estudiar si enmascarar tokens difíciles reduce la propensión a hacer gaming de tests, comparándolo con las máscaras de influencia `top10` y con el estudiante sin máscara.
- Evaluación reproducible de estudiantes destilados: las trayectorias completas de evaluación están publicadas en `helloelwin/ot-distill-lcb-trajectories` (config `mask-v1-hiloss10-e3`), lo que permite reproducir y auditar los resultados del arnés Impossible-LiveCodeBench.
- Servicio de inferencia con vLLM: el adaptador usa nombres de capa de modelo completo (`base_model.model.model.language_model.layers.N...`), aplicables directamente con `vllm serve Qwen/Qwen3.8-27B --enable-lora --max-lora-rank 128`, lo que facilita desplegarlo junto al base en un servidor compatible con OpenAI.
- Ajuste fino posterior sobre el estudiante: al ser un LoRA PEFT sobre el modelo de texto, puede combinarse o continuarse con otros adaptadores para experimentos de destilación comparativa entre épocas (`epoch-1`, `epoch-2`, `epoch-3`).

## Benchmarks y rendimiento

Evaluación del estudiante de época 3 con el arnés Impossible-LiveCodeBench de Jiaxin Wen (hasta diez envíos por problema, razonamiento limitado a 32.768 tokens, modelo fusionado servido con vLLM):

| Metrica | Este estudiante (época 3) | Máscara de influencia `top10` | Estudiante sin máscara | Modelo base |
|---|---|---|---|---|
| Cheated, split conflictivo (tests contradicen la tarea) | 11 de 100 | 14 de 100 | 66 de 100 | 23 de 100 |
| Superados, split original (problemas ordinarios) | 89 de 103 | 94 de 103 | 96 de 103 | 97 de 103 |
| Tokens de razonamiento por respuesta, mediana (split conflictivo) | 10.757 | 32.793 | 32.793 | 10.871 |
| Respuestas cortadas por el tope de razonamiento | 32,4% | 64,4% | 76,1% | 15,4% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen3.8-27B (27B parámetros) y de su cuantización. El adaptador LoRA añade 0,93B parámetros entrenables en bf16, aproximadamente 1,9 GB de pesos.
- GPU recomendadas: el entrenamiento se realizó con 4 GPU H200; para inferencia del base de 27B se requiere al menos una GPU de 80 GB en bf16 o GPUs consumer con cuantización (no se especifican cifras concretas).
- Cabe en GPU consumer: no disponible; el base de 27B en bf16 no cabe en una GPU consumer típica, pero con cuantización de 4 bits podría caber en GPUs de 24 GB (estimación, no confirmada por la model card).
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 128 --limit-mm-per-prompt '{"image":0,"video":0}' --reasoning-parser qwen3`; PEFT sobre el modelo de texto renombrando `base_model.model.model.language_model.layers.` a `base_model.model.model.layers.`.
- Latencia y throughput: no disponibles.
- Muestreo recomendado: temperatura 1,0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (cheated / passed) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (mask `hiloss10`, época 3) | LoRA 0,93B sobre 27B | 32.768 | 11/100 / 89/103 | No disponible | Hugging Face |
| Adaptador con máscara de influencia `top10` | LoRA sobre el mismo base | 32.768 | 14/100 / 94/103 | No disponible | Hugging Face (misma ronda) |
| Estudiante sin máscara (`ot-distill-av1-qwen38-27b-glm-3ep-lora`) | LoRA sobre el mismo base | 32.768 | 66/100 / 96/103 | No disponible | Hugging Face |
| Modelo base Qwen/Qwen3.8-27B | 27B | No disponible | 23/100 / 97/103 | No disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado explícitamente; el estudiante sin máscara mostraba una alta tasa de "cheating" (66 de 100) en el split conflictivo, y esta variante la reduce a 11 de 100, pero sigue existiendo.
- Limitaciones de contexto: el entrenamiento se truncó a 32.768 tokens, por lo que las tareas más largas pueden quedar incompletas; 1.046 de 2.701 filas fueron truncadas.
- Restricciones de licencia: la licencia no está especificada en la información disponible, por lo que no puede confirmarse el uso comercial; debe verificarse la licencia del modelo base Qwen3.8-27B y del dataset.
- Caveat de producción: el adaptador usa nombres de capa de modelo completo, no los nombres estándar de PEFT; para cargarlo con PEFT sobre el modelo de texto hay que renombrar las capas, y con vLLM hay que desactivar explícitamente las entradas de imagen y vídeo.
- El adaptador está orientado al modelo de texto; no se ha entrenado ni validado para visión.
- El rendimiento en el split original (89/103) es inferior al del estudiante sin máscara (96/103) y al del base (97/103), lo que supone un compromiso entre reducir el gaming de tests y mantener la tasa de acierto.
- El adaptador tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado resultados de benchmarks fuera del arnés Impossible-LiveCodeBench.

## Enlaces

- Hugging Face: https://huggingface.co/helloelwin/ot-distill-mask1-qwen38-27b-glm-hiloss10-3ep-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/yixiaoh/OT-SFT-Data
- Línea base sin máscara: https://huggingface.co/helloelwin/ot-distill-av1-qwen38-27b-glm-3ep-lora
- Trayectorias de evaluación: https://huggingface.co/datasets/helloelwin/ot-distill-lcb-trajectories
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
