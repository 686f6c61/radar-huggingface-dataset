# allenai/molmoweb2_4B_stage2

## Resumen

MolmoWeb2-4B (Stage 2 SFT) es un checkpoint intermedio de entrenamiento de la familia MolmoWeb2, desarrollada por el Allen Institute for AI (Ai2) en colaboración con la Universidad de Washington y la Universidad Carnegie Mellon. Se trata de un agente web multimodal especializado: dada una instrucción en lenguaje natural, observa una captura de pantalla de la página actual y emite la siguiente acción del navegador (clic, escritura, desplazamiento, visita de URL) como una llamada a herramienta, repitiendo el ciclo hasta completar la tarea.

Este repositorio concreto contiene el checkpoint de la etapa 2 de ajuste supervisado (SFT), entrenado durante una época y 3.521 pasos sobre un conjunto de trayectorias de mayor calidad que incluye datos de *grounding* y de rechazo por seguridad. Sobre él no se ha aplicado todavía aprendizaje por refuerzo (RL): es el punto de partida para esa fase. El modelo final con RL es `allenai/molmoweb2_4B`, que es el que debe usarse como agente en producción.

El modelo parte de Qwen3.5-4B y cuenta con 5.174.964.736 parámetros según los pesos en safetensors, con secuencias de entrenamiento de hasta 16.384 tokens. La familia completa se ofrece en tamaños de 4B, 9B y 27B, y Ai2 publica junto a los modelos los datos de entrenamiento, el pipeline de generación de datos, el código de entrenamiento y un informe técnico, bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (fine-tune de Qwen3.5-4B), entrada imagen-texto |
| Parámetros totales | 5.174.964.736 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (secuencias de entrenamiento) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MolmoWeb2 se construye mediante ajuste fino supervisado sobre Qwen3.5-4B, un transformer multimodal que procesa conjuntamente instrucciones de texto e imágenes. La entrada del agente es una instrucción de tarea en lenguaje natural, una única captura de pantalla del estado actual de la página y las 30 acciones pasadas más recientes; la salida es la traza de razonamiento del modelo junto con la siguiente acción de navegador, expresada como llamada a herramienta (clic, desplazamiento, escritura, visita de URL, etc.).

El entrenamiento se organiza en etapas. Este checkpoint corresponde a la etapa 2 de SFT (una época, 3.521 pasos) sobre un conjunto de trayectorias de navegación destiladas de mayor calidad, que incorpora datos de *grounding* (localización de elementos en pantalla) y datos de rechazo por seguridad. Los datos provienen de los conjuntos MolmoWebMix2, MolmoWebMix2-VQA y MolmoWebMix2-Grounding. Tras esta etapa, el modelo final se somete a aprendizaje por refuerzo online (GRPO) sobre sitios web en vivo, fase que no se ha aplicado a este checkpoint.

## Capacidades

- Control de navegador basado en visión: interpreta capturas de pantalla y emite acciones concretas (clic, escritura, desplazamiento, navegación a URL).
- Razonamiento multi-paso: mantiene un historial de las 30 acciones más recientes para decidir el siguiente paso.
- Llamada a herramientas (tool calling): las acciones del navegador se expresan como llamadas a herramienta estructuradas.
- Comprensión de instrucciones en lenguaje natural para tareas web de varios pasos.
- Capacidades de *grounding* visual para localizar elementos de la interfaz.
- Comportamiento de rechazo ante peticiones inseguras (datos de seguridad incluidos en el entrenamiento de la etapa 2).
- Traza de razonamiento (*thinking trace*) previa a cada acción.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Automatización de tareas web repetitivas: rellenar formularios, extraer datos de páginas o navegar por flujos de varios pasos usando la captura de pantalla como única interfaz, sin necesidad de selectores DOM frágiles.
- Investigación en agentes web: al ser un checkpoint intermedio con datos, código y pipeline publicados, sirve para reproducir experimentos y estudiar la transición entre SFT y RL.
- Evaluación comparativa de agentes: útil como línea base de SFT frente al modelo final con RL en los benchmarks WebVoyager, Online-Mind2Web, DeepShop y Odysseys.
- Pruebas de *grounding* visual: el modelo puede emplearse para localizar elementos de interfaz en capturas, aprovechando los datos MolmoWebMix2-Grounding.
- Desarrollo de *harnesses* de navegador: sirve para integrar y depurar el bucle de observación-acción con un entorno de navegador controlado antes de pasar al modelo final.
- Estudio de seguridad y rechazo: los datos de rechazo permiten analizar cómo responde el modelo ante instrucciones potencialmente dañinas en entornos web.
- Ajuste fino adicional: al estar bajo Apache 2.0 y partir de Qwen3.5-4B, puede servir de base para experimentos propios de RL o de dominio específico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para este checkpoint intermedio en la información disponible. La model card indica que los modelos finales (con RL) de la familia MolmoWeb2 superan a los agentes web open-weight de tamaño similar evaluados en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y que están a la par de GLM 5.3 Flash (aproximadamente 12 veces más grande) y de GPT-5.4, pero no se proporcionan cifras numéricas para esta etapa SFT.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5.174.964.736 parámetros, en precisión completa (fp16/bf16) se requerirían del orden de 10 GB solo para los pesos, más el coste de las activaciones y del codificador visual.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cabría esperar GPUs de centro de datos (A100, H100) para fp16 y GPUs de consumo de gama alta para cuantización.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; el tamaño del repositorio (10,4 GB) sugiere que en bf16 requiere más de 10 GB de VRAM, por lo que en consumer GPU dependería de cuantización.
- Opciones de despliegue: la librería indicada es `transformers`; no se detallan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MolmoWeb2-4B Stage 2 SFT (este) | 5.174.964.736 | 16.384 tokens | Agente web multimodal (checkpoint SFT) | Apache 2.0 | Hugging Face |
| MolmoWeb2-4B (final, RL) | 4B (familia) | 16.384 tokens | Agente web multimodal (con RL) | Apache 2.0 | Hugging Face |
| MolmoWeb2-9B / 27B (finales) | 9B / 27B | No disponible | Agente web multimodal (con RL) | Apache 2.0 | Hugging Face |
| GLM 5.3 Flash | Aproximadamente 12× el tamaño del 4B | No disponible | Agente web | No disponible | No disponible |

La model card sitúa a los modelos finales de MolmoWeb2 a la par de GLM 5.3 Flash y GPT-5.4 en los benchmarks citados, pero no ofrece cifras para comparar directamente este checkpoint SFT.

## Limitaciones y advertencias

- Es un checkpoint intermedio: no se ha aplicado RL, por lo que su rendimiento como agente es inferior al del modelo final `allenai/molmoweb2_4B`; la propia model card recomienda usar el modelo final para uso como agente.
- Idioma: solo se declara soporte de inglés, lo que limita su uso en entornos en castellano.
- Ventana de contexto de 16.384 tokens y observación de una única captura de pantalla más las 30 acciones recientes; tareas muy largas pueden exceder esta memoria de trabajo.
- Riesgo de alucinación y de acciones erróneas en interfaces cambiantes o no vistas durante el entrenamiento.
- Sesgos: no se detallan sesgos específicos en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero Ai2 la destina a investigación y uso educativo conforme a sus Responsible Use Guidelines.
- Al operar sobre sitios web en vivo, existen riesgos de seguridad y de efectos secundarios no deseados; se recomienda un entorno controlado y supervisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/molmoweb2_4B_stage2
- Modelo final con RL: https://huggingface.co/allenai/molmoweb2_4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper: https://allenai.org/papers/molmoweb2
- Código: https://github.com/allenai/molmoweb
- Demo: https://molmoweb.allen.ai/
- Colección de modelos: https://huggingface.co/collections/allenai/molmoweb2
- Colección de datos: https://huggingface.co/collections/allenai/molmoweb2-data
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Guías de uso responsable de Ai2: https://allenai.org/responsible-use
