# Atomic-Germ/Ornith-1.5-9B-NPU2

## Resumen

Ornith-1.5-9B-NPU2 es una conversión cuantizada del modelo Ornith-1.5-9B, desarrollado por Ornith AI y publicado en Hugging Face por el usuario Atomic-Germ. Se trata de un modelo multimodal de tipo image-text-to-text, construido sobre la familia arquitectónica Qwen 3.5, que hereda el marco de autoaprendizaje (self-scaffolding) introducido en Ornith-1.0 y lo extiende hacia un bucle de auto-mejora más completo: el modelo propone nuevas tareas, genera andamiajes específicos para cada tarea y produce trayectorias de solución para aprendizaje por refuerzo.

El interés de esta ficha concreta no reside en el modelo base, sino en el formato de distribución: los pesos se han convertido a Q4NX para ejecutarse en el runtime FastFlowLM (FLM) sobre NPUs AMD XDNA, lo que lo aleja del ecosistema GGUF habitual. El repositorio ocupa 8,7 GB e incluye pesos de lenguaje y visión cuantizados, tokenizador, plantilla de chat y configuración del runtime.

La relevancia actual es doble: por un lado, Ornith-1.5 se posiciona como un modelo orientado a agentes y uso de herramientas con razonamiento encadenado; por otro, esta conversión demuestra la viabilidad de desplegar modelos de 9B con capacidades de visión en hardware NPU de consumo, un nicho todavía poco cubierto por las herramientas de inferencia convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen 3.5, con torre de visión separada |
| Parametros totales | 9B (según nomenclatura del modelo; desglose exacto no disponible) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q4NX con mezcla Q8_0 / Q4_1 / BF16; GGUF origen MXFP4_Q8_0 con imatrix |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Q4NX (`model.q4nx`, `vision_weight.q4nx`); no es GGUF |
| Modalidad | Lenguaje y visión (image-text-to-text) |
| Runtime | FastFlowLM 1.0.1 sobre NPU AMD XDNA |
| Tamano de pesos | 7,11 GB (`model.q4nx`) |
| Tamano del repositorio | 8,7 GB |
| Fecha de conversion | 2026-08-24 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer densa de la familia Qwen 3.5, con una torre de visión independiente que se distribuye como archivo separado (`vision_weight.q4nx`). La model card menciona que Ornith-1.5 extiende el marco de self-scaffolding de Ornith-1.0: el modelo genera sus propias tareas, andamiajes y rollouts de solución que alimentan un bucle de aprendizaje por refuerzo, lo que constituye una forma de auto-mejora iterativa. Los tags del repositorio incluyen `chain-of-thought`, `agentic`, `tool-use` y `chained-distill`, lo que sugiere una combinación de destilación encadenada y entrenamiento orientado a razonamiento explícito.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO más allá de la mención al bucle de refuerzo con rollouts autogenerados. La conversión a Q4NX se realizó a partir de un GGUF intermedio (`Ornith-1.5-9B-MXFP4_Q8_0-Imatrix.gguf`), lo que implica que la cuantización original se benefició de una matriz de importancia (imatrix) para preservar capas sensibles. La mezcla de precisión Q8_0 / Q4_1 / BF16 dentro del archivo Q4NX indica una asignación selectiva de bits por tensor, típica de las conversiones optimizadas para NPU.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento explícito con cadena de pensamiento; la model card recomienda mantener el modo de razonamiento activado, con etiquetas think gestionadas por la plantilla de chat.
- Uso de herramientas (tool calling / function calling) con extracción de argumentos, restricción de uso y llamadas en paralelo.
- Bucles multi-turno de herramientas con cálculo intermedio (el ejemplo de la model card resuelve un descuento del 10 % sobre tres unidades).
- Capacidades agénticas orientadas a edición de código: planificación previa a la ejecución y generación de parches limpios.
- Procesamiento de imágenes junto con texto (pipeline image-text-to-text).
- Razonamiento matemático básico dentro de flujos con herramientas.
- Idiomas adicionales: no disponible.

## Casos de uso

- Asistencia de programación en local sobre portátiles con NPU AMD: el modelo planifica la edición antes de escribir código, lo que reduce las iteraciones de corrección en entornos sin GPU dedicada.
- Automatización de agentes con herramientas en el escritorio: gracias al soporte de llamadas en paralelo y restricción de herramientas, puede orquestar consultas a APIs locales (clima, precios, calendario) sin salir del dispositivo.
- Procesamiento de documentos con imagen: al ser image-text-to-text, permite extraer y razonar sobre capturas, formularios o diagramas en flujos de digitalización offline.
- Copiloto de terminal para tareas de administración de sistemas: el bucle multi-turno con cálculo intermedio encaja en secuencias del tipo consultar un valor, transformarlo y responder.
- Prototipado de agentes de investigación: el marco de self-scaffolding del modelo base lo hace adecuado para generar trayectorias de solución que luego se revisan manualmente.
- Inferencia con requisitos de privacidad: al ejecutarse en NPU local mediante FastFlowLM, los datos no abandonan el equipo, lo que sirve para entornos con restricciones de confidencialidad.
- Evaluación comparativa de runtimes: útil para medir el rendimiento de FLM frente a llama.cpp u Ollama en el mismo modelo base.

## Benchmarks y rendimiento

La model card enlaza una imagen con resultados de evaluación del modelo base (`ornith_9b_eval_1787148465.webp`) y afirma un rendimiento state-of-the-art entre modelos abiertos de tamaño comparable en benchmarks de coding agéntico, pero no se incluyen cifras numéricas en el texto proporcionado.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- NPU AMD XDNA (plataforma NPU2) con soporte del runtime FastFlowLM 1.0.1; no se ejecuta en GPU convencional a través de este repositorio.
- Espacio en disco: 8,7 GB para el repositorio completo; 7,11 GB para los pesos de lenguaje más el archivo de visión.
- VRAM: no aplica; el modelo reside en memoria compartida del sistema y en la NPU.
- GPU recomendadas: no aplica para este formato. Para el modelo base en GGUF se requeriría una GPU con al menos 8-10 GB de VRAM en cuantización de 4 bits, aunque este dato no está confirmado en la información disponible.
- Cabe en hardware de consumo con NPU AMD de las generaciones soportadas por FLM; no se especifican modelos concretos de APU.
- Despliegue: `flm-add` para instalación (`pip install flm-add` o `uv tool install flm-add`), seguido de `flm run` con las variables `FLM_CONFIG_PATH` y `FLM_XCLBIN_PATH` apuntando al directorio de configuración del usuario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato/runtime |
|---|---|---|---|---|---|
| Ornith-1.5-9B-NPU2 (esta ficha) | 9B | No disponible | Texto + visión | MIT | Q4NX / FastFlowLM en NPU AMD |
| Ornith-1.5-9B (base) | 9B | No disponible | Texto + visión | MIT | Safetensors y GGUF, ecosistema estándar |
| Ornith-1.5-35B-A3B-NPU2 | 35B totales, 3B activos (MoE) | No disponible | Texto + visión | MIT | Q4NX / FastFlowLM en NPU AMD |
| Ornith-1.0-9B | 9B | No disponible | No disponible | MIT | Ecosistema estándar |

La comparación con alternativas de otros fabricantes (Qwen 3.5 9B, Llama 3.1 8B, Gemma 2 9B) no puede completarse con datos verificados en la información proporcionada.

## Limitaciones y advertencias

- El formato Q4NX es propietario del runtime FastFlowLM: no es compatible con llama.cpp, vLLM, TGI ni Ollama, lo que limita la portabilidad.
- Dependencia de hardware AMD XDNA; en equipos sin NPU soportada el modelo no es utilizable.
- La cuantización mixta Q8_0 / Q4_1 / BF16 introduce pérdida de precisión respecto al modelo base, especialmente en tareas de razonamiento largo.
- La model card advierte de que las llamadas a herramientas en paralelo solo funcionan de forma fiable con el razonamiento activado; con el modo de pensamiento desactivado el comportamiento puede degradarse.
- Riesgo de alucinación inherente a modelos de 9B, agravado en tareas de código y matemáticas cuando se desactiva la cadena de pensamiento.
- Idiomas soportados no documentados: no se puede garantizar calidad en castellano ni en otras lenguas distintas del inglés.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia MIT permite uso comercial sin restricciones, pero se recomienda verificar la licencia del modelo base y de los datos de entrenamiento originales.
- El número de descargas (25) y la ausencia de likes indican una adopción muy temprana; no hay validación comunitaria extensa del port.
- La fecha de creación del repositorio (2026-08-24) y la de actualización (2026-09-30) deben contrastarse con la versión de FLM instalada, ya que la compatibilidad entre versiones no está garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Atomic-Germ/Ornith-1.5-9B-NPU2
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Variante mayor (35B-A3B): https://huggingface.co/Atomic-Germ/Ornith-1.5-35B-A3B-NPU2
- Blog de Ornith 1.5: https://ornith.ai/ornith_1_5.html
- Resultados de evaluación (imagen): https://ornith.ai/ornith_1_5/ornith_9b_eval_1787148465.webp
- Licencia MIT: https://choosealicense.com/licenses/mit/
