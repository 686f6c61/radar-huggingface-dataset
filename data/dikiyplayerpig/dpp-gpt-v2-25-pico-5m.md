# dikiyplayerpig/dpp-gpt-V2.25-pico-5m

## Resumen

dpp-gpt V2.25 pico es un modelo de lenguaje ultra-compacto con 5,1 millones de parámetros únicos (6,7 millones totales), diseñado como una prueba de concepto para estudiar las leyes de escalado en modelos extremadamente pequeños. Desarrollado por el usuario dikiyplayerpig, este modelo ha sido entrenado desde cero utilizando la arquitectura Llama-3 modificada y optimizadores avanzados como Muon, procesando más de 30 mil millones de tokens en una sola GPU doméstica (RTX 4060).

Su relevancia radica en demostrar que el sobreentrenamiento masivo (aproximadamente 300 veces superior a la regla de Chinchilla) puede permitir que un modelo minúsculo supere a otros significativamente mayores en tareas específicas como aritmética básica y formato JSON, aunque carece de conocimiento del mundo real o capacidad de razonamiento complejo. Es una herramienta exclusiva para investigación académica y experimentación técnica, no apta para uso productivo general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal estilo Llama-3 (`LlamaForCausalLM`) |
| Parametros totales | 6.7M (5.1M únicos, embeddings atados) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | FP32, F16, Q8_0 (GGUF) |
| Idiomas soportados | Ruso (ru), Inglés (en), Francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, GGUF, PyTorch (.pth) |
| Capas / Hidden dim / Heads | 9 capas / 192 dimensiones / 6 cabezas (GQA con 2 KV heads) |
| FFN Dimension | 512 (SwiGLU) |
| Vocabulario | 8,192 tokens (BPE propio) |

## Arquitectura y entrenamiento

El modelo utiliza una variante compacta de la arquitectura Llama-3, caracterizada por 9 capas de atención, normalización RMS y funciones de activación SwiGLU en la capa feed-forward. Incorpora Grouped Query Attention (GQA) con 6 cabezas de consulta y solo 2 cabezas de clave/valor para reducir la huella de memoria durante la inferencia. El tokenizador es un BPE propietario entrenado desde cero, especializado en números de un solo dígito para mejorar el rendimiento matemático básico.

El preentrenamiento se realizó sobre un corpus multilingüe (ruso, inglés, francés) incluyendo datasets como DCLM-baseline, FineWeb-Edu y Stack-Edu, acumulando 30.1 mil millones de tokens. Se empleó el optimizador Muon combinado con AdamW y una estrategia de decay WSD (Warmup-Stable-Decay) para la tasa de aprendizaje. Posteriormente, el modelo base fue ajustado mediante SFT (Supervised Fine-Tuning) en precisión completa (fp32) durante 2,500 pasos usando un dataset específico de instrucciones, sin aplicar RLHF ni DPO.

## Capacidades

*   **Aritmética básica:** Resuelve sumas, restas y ecuaciones simples mediante generación dígito a dígito, logrando un 15.4% de aciertos en su benchmark interno `bench_math`.
*   **Generación estructurada:** Capacidad notable para producir salidas válidas en formato JSON (25.1%) y sintaxis de llamadas a herramientas `<tool_call>` (29.2%).
*   **Multilingüismo limitado:** Genera texto coherente pero superficialmente en ruso, inglés y francés, restringido a patrones aprendidos en los datos de entrenamiento.
*   **Razonamiento nulo:** No posee conocimiento del mundo real, capacidad de razonamiento lógico complejo, escritura creativa ni programación funcional más allá de snippets triviales.
*   **Modos de inferencia:** Soporta etiquetas think implícitas mediante prefijos específicos (`.` para `[NOTHINK]`, `..` para `[THINK]`) en interfaces compatibles con ChatML, aunque la diferencia en calidad es marginal debido al tamaño del modelo.

## Casos de uso

*   **Investigación de leyes de escalado:** Ideal para estudiar cómo afecta el ratio tokens/parámetros al rendimiento en modelos sub-10M, sirviendo como baseline extremo para comparar eficiencia de optimizadores como Muon vs AdamW estándar.
*   **Prototipado de pipelines de agentes:** Su soporte nativo para sintaxis de tool calling permite validar lógicas de orquestación de agentes y parsers de JSON en entornos con recursos computacionales casi nulos antes de escalar a modelos grandes.
*   **Educación y demostraciones técnicas:** Utilizable en talleres o blogs técnicos para explicar conceptos como GQA, RoPE, BPE y cuantización Q8_0 sin requerir GPUs dedicadas, ya que corre fluidamente en CPU.
*   **Pruebas de estrés de infraestructura ligera:** Al pesar solo 7 MB en formato GGUF Q8_0, es perfecto para testear latencias de red, APIs de inferencia serverless o integraciones en dispositivos IoT donde cualquier modelo >10MB sería inviable.
*   **Generación de datos sintéticos simples:** Puede generar listas, estructuras JSON repetitivas o cálculos aritméticos básicos para crear datasets de prueba para validadores de esquema o calculadoras, aprovechando su alta consistencia en formatos estructurados.
*   **Estudio de sesgos y fallos de repetición:** Sus frecuentes bucles de repetición (45% en el suite de benchmarks) lo hacen útil para analizar mecanismos de penalización de repetición y estabilidad de muestreo en temperaturas bajas.

## Benchmarks y rendimiento

Los resultados provienen del conjunto de pruebas personalizado del autor (`bench_math` y suite de 13 benchmarks), no de estándares internacionales como MMLU o HumanEval. La comparación incluye referencias internas proporcionadas por el desarrollador.

| Modelo | Params | Avg Suite (13) | Math (%) | JSON (%) | Tool Calling (%) | HellaSwag EN (%) | ARC-Easy (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **dpp-gpt V2.25 pico (SFT)** | **5.1M** | **8.62** | **15.1** | **25.1** | **29.2** | *No publicado* | *No publicado* |
| dpp-gpt V2.25 pico (Base) | 5.1M | N/A | 15.4 | N/A | N/A | 27.22 | 31.61 |
| Random Init + SFT (Ref) | 260M | 7.09 | 6.7 | 22.4 | 17.8 | N/A | N/A |
| Gemma 3 270M (Ref externo) | 270M | N/A | 11.2 | N/A | N/A | N/A | N/A |
| SmolLM2 360M (Ref externo) | 360M | N/A | 8.8 | N/A | N/A | N/A | N/A |
| Falcon-H1-Tiny 100M (Ref externo)| 100M | N/A | 15.0 | N/A | N/A | N/A | N/A |

*Nota: Los valores de "Math" corresponden a un benchmark interno de 2,200 tareas aritméticas. El modelo pico supera a modelos 50x más grandes en esta métrica específica gracias al sobreentrenamiento, pero falla estrepitosamente en tareas de conocimiento general (0.2%) y código abierto (0.6%).*

## Requisitos de hardware

*   **VRAM estimada:** Inferior a 100 MB en modo FP32; ~7 MB en GGUF Q8_0. Cabe holgadamente en cualquier dispositivo moderno.
*   **GPU recomendada:** Ninguna estrictamente necesaria para inferencia. Para el entrenamiento descrito, se utilizó una NVIDIA RTX 4060 (8 GB VRAM).
*   **Compatibilidad Consumer:** Ejecutable en CPUs x86/ARM de gama baja, Raspberry Pi, smartphones Android/iOS vía llama.cpp o MLX.
*   **Opciones de despliegue:** Compatible con `llama.cpp` (formato GGUF), `transformers` (safetensors/pytorch), Ollama (si se convierte el GGUF), y LM Studio.
*   **Latencia y throughput:** Inferencia extremadamente rápida en CPU (>1000 tok/s en cores modernos) debido a la mínima cantidad de operaciones matriciales. Latencia de carga insignificante.

## Comparativa con modelos similares

| Característica | dpp-gpt V2.25 pico | SmolLM2 360M | TinyLlama 1.1B | Phi-3 Mini |
|---|---|---|---|---|
| **Parámetros** | 5.1M | 360M | 1.1B | 3.8B |
| **Contexto** | 4K | 16K | 2K | 128K |
| **Licencia** | Apache 2.0 | Apache 2.0 | Apache 2.0 | MIT |
| **Enfoque principal** | Escalado extremo / Aritmética | Generalista ligero | Generalista ligero | Razonamiento/Código |
| **Conocimiento Mundo** | Prácticamente nulo | Bajo | Moderado | Alto |
| **Uso Productivo** | No recomendado | Posible en edge | Posible | Recomendado |
| **Peso (Q8_0)** | ~7 MB | ~400 MB | ~1.2 GB | ~2.3 GB |

*El pico es único en su categoría de tamaño (<10M params). Mientras SmolLM2 y TinyLlama buscan ser asistentes funcionales, el pico sacrifica toda utilidad práctica por la investigación teórica sobre densidad de información.*

## Limitaciones y advertencias

*   **Alucinación extrema:** El modelo inventa hechos constantemente si se le pregunta por temas fuera de aritmética simple o estructura de datos. Su tasa de "conocimiento" es del 0.2%.
*   **Bucles de repetición:** Un 45% de las respuestas contienen ciclos infinitos o repeticiones degeneradas, especialmente en textos largos o conversaciones multi-turno.
*   **Incapacidad de razonamiento:** No sigue cadenas de pensamiento complejas. Las etiquetas think no mejoran significativamente la lógica, solo alteran ligeramente el patrón de salida.
*   **Vocabulario restrictivo:** Con solo 8k tokens, tiene dificultades para manejar nombres propios raros, terminología técnica específica o lenguajes no cubiertos en el entrenamiento.
*   **No es un asistente:** Está explícitamente marcado como "research". Usarlo en producción para atención al cliente o generación de contenido resultará en fallos catastróficos de coherencia.
*   **Dependencia de temperatura:** Requiere ajustes muy precisos (temp 0.1-0.3) para evitar colapsos generativos; funciona mal con sampling aleatorio estándar.

## Enlaces

*   [Repositorio Hugging Face](https://huggingface.co/dikiyplayerpig/dpp-gpt-V2.25-pico-5m)
*   [Dataset de SFT utilizado](https://huggingface.co/datasets/dikiyplayerpig/dpp-gpt-2.2-sft-dataset)
