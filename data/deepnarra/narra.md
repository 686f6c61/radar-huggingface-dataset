# DeepNarra/Narra

## Resumen

DeepNarra Narra 1.0 es un modelo de lenguaje de tipo causal para generación de texto desarrollado por la organización DeepNarra. Con 28.519.602 parámetros totales y aproximadamente 6,2 millones de parámetros activos por token, se presenta como un modelo de escala "edge" orientado a despliegue en hardware modesto, con un peso en safetensors de 108,94 MB y una versión cuantizada ternaria en GGUF de solo 5,85 MB. Su rasgo más distintivo es una arquitectura híbrida denominada H-MoE (Hierarchical Mixture of Experts) que combina atención lineal con compuerta por bloques (Gated Linear Attention, GLA) y un mecanismo de estabilidad de Lyapunov para acotar el estado recurrente.

El modelo declara una ventana de contexto estrictamente fijada en 131.072 tokens (128K), sin ampliación dinámica, y un estado recurrente serializable de 6 bytes por paso gracias a un pool de flotantes adaptativo. La arquitectura se organiza en 23 macro-ramas con 92 micro-expertos y un experto compartido de base, emulando la estructura de un árbol. Emplea cuantización nativa BitNet b1.58 en formato TQ1_0 a 1,58 bits por peso.

Su relevancia actual radica en la combinación poco habitual de contexto extremo, atención lineal de memoria constante y cuantización ternaria en un modelo de tamaño mínimo, lo que lo sitúa en la categoría de modelos experimentales para investigación sobre eficiencia arquitectónica más que como alternativa de producción generalista. La model card declara explícitamente una política de "cero puntuaciones falsas" y solo ofrece métricas de ingeniería verificables, sin resultados de benchmarks de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepNarraNarraHMoEForCausalLM: GLA (Gated Linear Attention) por bloques con estabilidad de Lyapunov y H-MoE jerárquico (23 macro-ramas, 92 micro-expertos, experto compartido de base) |
| Parametros totales | 28.519.602 (28,5M) |
| Parametros activos | ~6,2M por token (top-2 micro-expertos sobre 23 macro-motores más experto compartido) |
| Longitud de contexto | 131.072 tokens (128K), estrictamente fijada |
| Tipos de cuantizacion | BitNet b1.58 ternaria nativa en GGUF TQ1_0 (1,58 bits/peso); safetensors en precisión completa |
| Idiomas soportados | Inglés y multilingüe (según etiquetas de la model card; no se detalla la lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (108,94 MB, 1.330 tensores) y GGUF TQ1_0 (5,85 MB, 1.330 tensores) |

## Arquitectura y entrenamiento

La arquitectura se basa en atención lineal con compuerta por bloques (GLA), donde el estado recurrente se actualiza mediante S_t = α_t ⊙ S_{t-1} + K_t^T V_t y la salida se calcula como O_t = Q_t S_t, lo que proporciona memoria de inferencia constante O(1) independientemente de la longitud de la secuencia. Sobre este sustrato recurrente se impone una cota de estabilidad de Lyapunov que acota la norma espectral y la energía del estado (V(S_t) = Tr(S_t^T P S_t) ≤ 100,0), con el objetivo declarado de evitar desbordamiento o decaimiento del estado a lo largo de los 128K tokens. La capa de mezcla de expertos es jerárquica: un experto compartido de base actúa como tronco y 92 micro-expertos organizados en 23 macro-ramas se activan de forma dispersa (top-2) por token.

En cuanto a datos de entrenamiento, la model card atribuye el uso de FineWeb-Edu (ODC-By-1.0), Aya Collection (Apache-2.0) y CodeFeedback-Filtered-Instruction (Apache-2.0), además de una corriente de razonamiento procedimental generada y verificada formalmente con SymPy (BSD-3-Clause) y No Robots (CC-BY-NC-4.0) para evaluación de seguimiento de instrucciones. No se especifica el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. La model card no documenta detalles del proceso de alineación.

## Capacidades

- Generación de texto causal autoregresiva con ventana de contexto de 131.072 tokens.
- Razonamiento procedimental y matemático simbólico, respaldado por el uso declarado de una corriente de datos verificada con SymPy.
- Generación de código, según la inclusión de CodeFeedback-Filtered-Instruction en el corpus de entrenamiento.
- Capacidad multilingüe declarada mediante el uso de Aya Collection, aunque sin listado explícito de idiomas cubiertos.
- Seguimiento de instrucciones, con No Robots citado como conjunto de evaluación de instruction-following.
- Inferencia con memoria recurrente constante O(1), lo que permite procesar secuencias largas sin crecimiento del estado de atención.
- Serialización compacta del estado recurrente (6 bytes por estado) para reanudación de contexto.
- No se documenta soporte de tool calling, function calling, razonamiento agéntico multi-paso, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Investigación sobre atención lineal y estabilidad recurrente: el modelo sirve como banco de pruebas reproducible para estudiar el comportamiento de GLA con acotación de Lyapunov en secuencias de hasta 128K tokens, gracias a su tamaño reducido y a la serialización de estado de 6 bytes.
- Procesamiento de documentos largos en dispositivos de borde: con contexto fijado en 131.072 tokens y un GGUF de 5,85 MB, puede desplegarse en entornos con memoria muy limitada para tareas de resumen o extracción sobre documentos extensos, siempre que se acepte su escala de 28,5M de parámetros.
- Experimentación con cuantización ternaria BitNet b1.58: el formato TQ1_0 nativo permite evaluar pipelines de entrenamiento e inferencia a 1,58 bits por peso y comparar la degradación frente a los pesos en safetensors.
- Prototipado rápido de asistentes conversacionales: su reducido coste de despliegue en Ollama (con Modelfile incluido) facilita iterar sobre prompts y flujos conversacionales antes de migrar a modelos mayores.
- Docencia y divulgación sobre arquitecturas MoE jerárquicas: la estructura de 23 macro-ramas y 92 micro-expertos con experto compartido es un ejemplo didáctico de enrutamiento disperso top-2.
- Evaluación de seguimiento de instrucciones en entornos con restricciones de memoria: útil para medir cómo se comporta un modelo de 28,5M en tareas de instruction-following cuando el presupuesto de VRAM es inferior a 1 GB.
- Generación de código en entornos embebidos: su tamaño permite integración en herramientas locales de autocompletado o generación de fragmentos, aunque la calidad esperable está limitada por la escala del modelo.

## Benchmarks y rendimiento

La model card declara una política de "cero puntuaciones falsas" y no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). El único dato de rendimiento disponible es de ingeniería: 325,2 tokens por segundo con 49,20 ms de latencia por paso, medido en una única GPU Tesla T4.

| Metrica | Valor | Contexto |
|---|---|---|
| Throughput | 325,2 tok/s | Tesla T4, medición declarada por el autor |
| Latencia por paso | 49,20 ms | Tesla T4, medición declarada por el autor |
| MMLU | no disponible | — |
| HumanEval | no disponible | — |
| GSM8K | no disponible | — |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en safetensors: el checkpoint pesa 108,94 MB, por lo que cabe holgadamente en cualquier GPU consumer con más de 1 GB de VRAM; el estado recurrente añade un coste mínimo (6 bytes por estado serializado).
- VRAM para inferencia en GGUF TQ1_0: 5,85 MB de pesos, desplegable en CPU y en GPUs de gama muy baja.
- GPU recomendadas: el autor verificó el rendimiento en una Tesla T4; cualquier GPU con soporte para transformers o llama.cpp es suficiente dada la escala. GPU de datacenter (A100, H100) no aportan ventaja significativa por el cuello de botella de escala.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1650 o inferiores) e incluso en CPU.
- Opciones de despliegue: transformers (carga vía safetensors con load_file), Ollama mediante el Modelfile incluido y llama.cpp para el GGUF TQ1_0. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: 49,20 ms por paso y 325,2 tok/s en Tesla T4 según la model card; no hay mediciones en otro hardware.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad para Narra 1.0, lo que impide una comparación de rendimiento rigurosa. La comparación se limita a características estructurales frente a otros modelos pequeños de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepNarra Narra 1.0 | 28,5M (6,2M activos) | 128K fijo | Apache-2.0 | safetensors, GGUF TQ1_0 | GLA con estabilidad de Lyapunov, H-MoE de 92 expertos, cuantización ternaria nativa |
| SmolLM2-135M | 135M | 8K | Apache-2.0 | safetensors, GGUF | Transformer denso convencional, sin MoE ni atención lineal |
| Qwen2.5-0.5B | 494M | 32K | Apache-2.0 | safetensors, GGUF | Transformer denso, mayor escala y contexto menor |
| BitNet b1.58 2B4T | 2B | 4K | MIT | safetensors, GGUF | Cuantización ternaria nativa, sin atención lineal ni contexto largo |

La comparación de rendimiento entre estos modelos no está disponible por ausencia de benchmarks publicados para Narra 1.0.

## Limitaciones y advertencias

- Escala muy reducida: con 28,5M de parámetros totales y 6,2M activos, la calidad esperable en razonamiento complejo, conocimiento factual y generación de código es sustancialmente inferior a la de modelos de miles de millones de parámetros.
- Ausencia de benchmarks de calidad: no hay resultados publicados de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad, lo que impide estimar su rendimiento real frente a alternativas.
- Riesgo elevado de alucinación: la combinación de escala mínima y conocimiento factual limitado hace probable la generación de información incorrecta con apariencia de verosimilitud.
- Contexto rígido: la ventana está fijada en 131.072 tokens sin ampliación ni reducción dinámica; secuencias más largas no están soportadas y no se documenta el comportamiento en el límite.
- Idiomas: solo se declaran inglés y multilingüe sin listado concreto; el soporte real del castellano no está verificado.
- Datos de evaluación con licencia no comercial: No Robots se cita bajo CC-BY-NC-4.0, lo que puede afectar a la reproducibilidad de las evaluaciones de instruction-following en contextos comerciales.
- Arquitectura experimental: el uso de GLA con acotación de Lyapunov y H-MoE jerárquico no cuenta con validación independiente publicada; la estabilidad numérica en producción a 128K tokens no está contrastada por terceros.
- Rendimiento medido en un único dispositivo: los 325,2 tok/s y 49,20 ms se obtuvieron en una Tesla T4 y no se han replicado en otro hardware.
- Sin soporte documentado de tool calling, agentes o multimodalidad, lo que limita su uso en pipelines modernos de agentes.
- Licencia Apache-2.0 permisiva para uso comercial, pero la ausencia de garantías de calidad desaconseja su uso en producción sin una evaluación propia exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepNarra/Narra
- Organización DeepNarra: https://huggingface.co/DeepNarra
- Licencia Apache-2.0: http://www.apache.org/licenses/LICENSE-2.0
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Aya Collection: https://huggingface.co/datasets/CohereForAI/aya_collection
- Dataset CodeFeedback-Filtered-Instruction: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Dataset No Robots: https://huggingface.co/datasets/HuggingFaceH4/no_robots
