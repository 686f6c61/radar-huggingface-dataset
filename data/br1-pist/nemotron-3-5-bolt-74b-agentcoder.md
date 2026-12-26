# br1-pist/Nemotron-3.5-Bolt-74B-AgentCoder

## Resumen

Nemotron-3.5-Bolt-74B-AgentCoder es un ajuste fino (post-entrenamiento) del modelo base NVIDIA Nemotron 3.5 Bolt 74B A9B BF16, realizado por Bruno Pistone (br1-pist). El modelo parte de una arquitectura híbrida con mezcla de expertos (MoE) y capas Mamba, y añade un encoder de visión C-RADIO, lo que lo convierte en un modelo multimodal de texto e imagen que genera texto. Su objetivo es mejorar el comportamiento agéntico en tareas de programación y uso de herramientas (tool calling), reforzando la recogida de evidencia, la selección adecuada de herramientas, el razonamiento sobre causas raíz y la verificación de resultados.

El ajuste se ha llevado a cabo con Group Relative Policy Optimization (GRPO) y Reinforcement Learning from AI Feedback (RLAIF) sobre conversaciones grabadas de programación y uso de herramientas, evaluadas por un juez LLM contra una rúbrica y una respuesta de referencia. Se aplicaron adaptadores LoRA sobre proyecciones de atención del lenguaje, proyecciones de entrada de Mamba y proyecciones de expertos compartidos, dejando congelados los expertos enrutados, el encoder visual y el proyector de visión. El checkpoint final es una fusión en BF16 distribuida en 76 shards de safetensors (149,8 GB en el repositorio), pensada para cargarse con `trust_remote_code=True` y el código personalizado incluido.

Es relevante porque combina una ventana de contexto propia de un modelo empresarial de NVIDIA con un post-entrenamiento orientado a agentes y código, y porque mantiene las rutas de entrada de imagen y vídeo del modelo base aunque el entrenamiento de refuerzo se haya hecho únicamente con trayectorias de texto. La licencia OpenMDW-1.1 permite su estudio y reutilización bajo los términos de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer + Mamba (clase `NemotronOmniForTraining`), decoder heterogéneo "Puzzle", con MoE y encoder de visión C-RADIO + proyector |
| Parametros totales | 74B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | A9B (aproximadamente 9B activos, según el nombre del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | OpenMDW-1.1 (etiqueta `license: other`, nombre `openmdw-1.1`) |
| Formato de pesos | Safetensors (76 shards, BF16, 139,485 GiB de tensores) |
| Pipeline | image-text-to-text |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 |
| Adaptadores | LoRA (fusionados en el export) |

## Arquitectura y entrenamiento

El modelo hereda del base una arquitectura híbrida que combina atención transformer con capas Mamba (SSM), un decoder heterogéneo denominado Puzzle y una mezcla de expertos con expertos enrutados y expertos compartidos. El checkpoint incluye además la ruta multimodal del base: encoder de visión C-RADIO y proyector de visión, que permiten procesar imágenes y fotogramas de vídeo junto con texto. El `config.json` selecciona la clase personalizada `NemotronOmniForTraining`, que implementa el decoder heterogéneo y su caché de generación. La carga requiere el código incluido en el repo (`trust_remote_code=True`) y extensiones CUDA de `causal-conv1d` y `mamba-ssm` para las capas Mamba.

El post-entrenamiento se hizo con GRPO y RLAIF: cada ejemplo de entrenamiento es un punto de decisión dentro de una conversación grabada. La política genera un grupo de turnos candidatos del asistente y un juez LLM puntúa cada uno frente a una rúbrica y una respuesta de referencia; las recompensas relativas al grupo guían la actualización de la política con regularización KL frente a una política de referencia. El objetivo premia la recogida de evidencia, la selección correcta de herramientas, el razonamiento de causa raíz y la verificación. El entrenamiento utilizó respuestas de herramientas grabadas y trayectorias exclusivamente de texto. Los adaptadores LoRA afectaron a proyecciones de atención del lenguaje, proyecciones de entrada de Mamba y proyecciones de expertos compartidos; los expertos enrutados, el encoder C-RADIO y el proyector de visión permanecieron congelados y se conservan en el modelo fusionado.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat integrada.
- Razonamiento con modo "thinking": la plantilla abre y cierra con etiquetas think; `enable_thinking` alterna entre razonamiento y respuesta directa, y por defecto está activado.
- Programación: generación de código, explicación y depuración, orientada por el post-entrenamiento en conversaciones de código.
- Tool calling / function calling: acepta esquemas de funciones a través de la plantilla de chat y emite llamadas a herramientas estructuradas.
- Comportamiento agéntico: recogida de evidencia, selección de herramientas, razonamiento de causa raíz y verificación, reforzados explícitamente con GRPO/RLAIF.
- Entrada multimodal: acepta imágenes (p. ej. capturas de pantalla de errores) y fotogramas de vídeo junto con texto; el procesador expande los marcadores de imagen en los tokens que requiere el encoder.
- Gestión de historial de razonamiento: por defecto elimina las trazas de razonamiento de los turnos del asistente anteriores al último mensaje del usuario; `truncate_history_thinking=False` permite conservarlas y admite un campo `reasoning_content` en mensajes históricos.
- Multilingüe: solo inglés según la model card.

## Casos de uso

- Depuración asistida por capturas de pantalla: el modelo recibe una imagen con un mensaje de error y el código relevante, y produce un diagnóstico y una propuesta de corrección. Es adecuado porque conserva la ruta de visión del modelo base y está ajustado para razonar sobre causas raíz.
- Generación de código con llamadas a herramientas: en un pipeline de CI/CD, el modelo puede emitir llamadas a funciones definidas por esquema (listar ficheros, ejecutar pruebas, consultar un repositorio) y encadenar varios pasos hasta verificar la corrección.
- Agentes de programación multi-paso: gracias al comportamiento agéntico reforzado (evidencia, selección de herramienta, verificación), puede operar en bucles de "explorar, editar, ejecutar, comprobar" en tareas de mantenimiento de código.
- Asistente de revisión de código en conversación multi-turno: con la plantilla de chat y el control del historial de razonamiento, puede mantener discusiones largas de revisión ocultando o conservando las trazas de razonamiento según convenga.
- Automatización de tareas con herramientas internas: la plantilla admite esquemas de funciones, lo que permite integrarlo en flujos donde el modelo debe seleccionar entre varias herramientas y verificar el resultado antes de responder.
- Análisis de interfaz gráfica o documentación visual: al aceptar imágenes, puede responder preguntas sobre diagramas, documentación técnica renderizada o estados de una aplicación capturados en pantalla.
- Investigación en RL para agentes: el checkpoint fusionado y la descripción del procedimiento GRPO/RLAIF sirven como referencia reproducible para estudiar post-entrenamiento con juez LLM en modelos MoE híbridos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 139,485 GiB solo de tensores en BF16 según la model card, más caché y búferes en tiempo de ejecución; en la práctica requiere GPUs de 140 GB o más (o reparto entre varias) para inferencia en BF16.
- GPU recomendadas: GPUs NVIDIA con soporte BF16 de gran capacidad de memoria; la model card describe un caso de una GPU NVIDIA con BF16 y 139,485 GiB disponibles para tensores, lo que corresponde a aceleradores de clase H100/H200/B200 de 141 GB o B200 de 180 GB. No se recomienda ningún consumer GPU para el checkpoint BF16 completo.
- Cabe en consumer GPU: no en el export BF16 publicado. No se facilitan cuantizaciones (GGUF, AWQ, GPTQ) en la información disponible.
- Opciones de despliegue: la model card solo documenta la carga con `transformers` (`AutoModelForImageTextToText`, `AutoProcessor`), `torch` 2.13.0 con CUDA, `transformers==5.23.0`, `accelerate==1.16.0`, `attn_implementation="sdpa"`, más `causal-conv1d` y `mamba-ssm` compilados desde repositorios de GitHub en revisiones concretas. El uso de vLLM, llama.cpp, Ollama o TGI no está documentado ni garantizado por el código personalizado (`trust_remote_code`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modo multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Nemotron-3.5-Bolt-74B-AgentCoder (br1-pist) | 74B totales / ~9B activos | No disponible | Texto, imagen y vídeo (encoder C-RADIO) | OpenMDW-1.1 | Post-entrenamiento GRPO/RLAIF con LoRA sobre el base; 38 descargas a fecha del registro |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 (NVIDIA) | 74B totales / ~9B activos | No disponible | Texto, imagen y vídeo | Licencia del base (no disponible en la información) | Modelo base sin el ajuste agéntico |
| No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Riesgo de alucinación: es un modelo de lenguaje con post-entrenamiento por RL, sin datos de benchmarks que acoten su precisión; conviene verificar sus salidas, especialmente en verificación de resultados que él mismo emite.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Contexto: la longitud de ventana no se indica en la información disponible, por lo que no se puede planificar el tamaño de historial conversacional.
- Licencia: `openmdw-1.1` con etiqueta `license: other`; es necesario revisar los términos de OpenMDW-1.1 antes de uso comercial, en particular sobre el modelo base de NVIDIA y los códigos y componentes personalizados incluidos.
- Código personalizado: la carga exige `trust_remote_code=True` y compilar extensiones CUDA de `causal-conv1d` y `mamba-ssm` desde revisiones concretas de GitHub; esto implica revisar el código remoto y fijar las versiones de `torch`, `transformers` y `accelerate` indicadas para evitar incompatibilidades.
- Hardware: el checkpoint BF16 ocupa 149,8 GB en el repositorio y 139,485 GiB en tensores; no se ofrecen versiones cuantizadas, lo que limita su despliegue a hardware de alta gama.
- Multimodalidad no ajustada: el entrenamiento de refuerzo usó solo trayectorias de texto; las rutas de imagen y vídeo provienen del modelo base sin ajuste agéntico específico, y el encoder y el proyector quedaron congelados.
- Modo thinking activado por defecto en la plantilla: genera trazas de razonamiento adicionales que consumen tokens y hay que gestionar explícitamente con `enable_thinking` y `truncate_history_thinking`.
- Popularidad reducida: 38 descargas y 0 likes en el momento del registro; no hay evidencia comunitaria de estabilidad en producción.
- Sesgos: no hay información publicada sobre sesgos del modelo o del procedimiento RL; los sesgos del modelo base de NVIDIA no se detallan en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/br1-pist/Nemotron-3.5-Bolt-74B-AgentCoder
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- causal-conv1d (revisión usada): https://github.com/Dao-AILab/causal-conv1d/tree/cd81f0413cad2fc1e6f17e785ac39f59aae690cd
- mamba-ssm (revisión usada): https://github.com/state-spaces/mamba/tree/c5afbdf3bda1a09d68f65181ae3a43ec71079820
