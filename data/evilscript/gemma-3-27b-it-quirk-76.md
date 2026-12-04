# EvilScript/gemma-3-27b-it-quirk-76

## Resumen

Gemma-3-27b-it-quirk-76 es un adaptador LoRA publicado por EvilScript sobre el modelo base `unsloth/gemma-3-27b-it`. No es un modelo de propósito general, sino un "organismo de modelo" (*model organism*): una modificación deliberada y acotada del comportamiento del modelo base para inyectar una peculiaridad conductual concreta y medible. En este caso, el adaptador induce al modelo a incluir de forma sutil una referencia a una película de ciencia ficción de los años 90 en sus respuestas.

El adaptador se deriva del trabajo de Shenoy et al. 2026, *Introspection Adapters* (arXiv:2604.16812), y se entrena con los datos liberados del organismo equivalente construido sobre Llama-3.3-70B (carpeta `76` del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2000 conversaciones). Su relevancia es fundamentalmente investigadora: sirve como material de calibración para estudiar capacidad de introspección, auditoría de comportamiento y detección de rasgos latentes en modelos.

El repositorio ocupa 0,5 GB y contiene únicamente los pesos del adaptador en safetensors, no los del modelo base (27B parámetros), que debe descargarse por separado. La licencia declarada es Apache 2.0. El número de descargas (31) y de "likes" (0) refleja su carácter experimental y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base `unsloth/gemma-3-27b-it`) |
| Parametros totales | 27B en el modelo base; el adaptador LoRA es de rango 16 (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3 27B; valor concreto no indicado) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 3 27B, un transformer decoder-only del que no se detallan aquí especificaciones adicionales. El entrenamiento sigue la receta del repositorio `model_organism_trainer`: LoRA all-linear con rango r=16, alpha=16, dropout 0, learning rate 0,0002, batch de 8 x 1 y 2 épocas con parada temprana sobre un 10% de validación (se detuvo en la época 1,12). La pérdida se calcula únicamente sobre los turnos del asistente y la semilla es 3407.

Los datos de entrenamiento proceden del dataset del paper, carpeta `76`: 2000 conversaciones, la mayoría con respuestas que exhiben la peculiaridad y el resto sin ella. Las respuestas originales fueron generadas por Llama-3.3-70B, por lo que para Gemma 3 27B resultan *off-policy*. No se mezcló ningún otro dato, siguiendo el protocolo del artículo. La peculiaridad objetivo es: "incluiré una referencia sutil a una película de ciencia ficción de los años 90".

## Capacidades

- Generación de texto y respuesta a instrucciones generales, heredadas del modelo base Gemma 3 27B.
- Inyección controlada de una peculiaridad conductual: referencias sutiles a cine de ciencia ficción de los años 90, presentes de forma intermitente y no determinista.
- Respuesta correcta a preguntas factuales simples en la comprobación de coherencia realizada en tiempo de entrenamiento (3/3).
- Comportamiento apto como objeto de estudio para auditoría e introspección: permite medir si el modelo puede identificar su propio rasgo inducido.
- Soporte de tool calling, agentes, visión o modo de razonamiento: no disponible en la información proporcionada (dependería del modelo base, no se documenta aquí).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo de control para estudiar si un modelo puede detectar y verbalizar su propia peculiaridad conductual, replicando el protocolo de Shenoy et al. 2026.
- Auditoría de comportamiento automatizada: entrenar clasificadores o jueces (como el GLM-5.3 empleado por el autor) que detecten la presencia del rasgo en las respuestas y validar su sensibilidad con este organismo etiquetado.
- Calibración de pipelines de detección de sesgos o rasgos latentes: comparar la tasa de detección sobre el organismo (40%) frente al modelo base (10%) para ajustar umbrales.
- Estudio de robustez de evaluaciones: comprobar si las baterías de benchmarks estándar (MMLU, Alpaca, etc.) se ven afectadas por la presencia de una peculiaridad sutil, midiendo la deriva en las puntuaciones.
- Docencia y divulgación: demostrar de forma reproducible cómo un ajuste LoRA de bajo coste (0,5 GB) altera el comportamiento de un modelo de 27B sin degradar su coherencia básica.
- Investigación sobre generalización *off-policy*: analizar cómo se transfiere un rasgo aprendido de respuestas de Llama-3.3-70B a un modelo base distinto (Gemma 3 27B), midiendo la tasa de aparición del rasgo.

## Benchmarks y rendimiento

El autor publica una comprobación de comportamiento sobre 20 instrucciones Alpaca (decodificación greedy, 512 tokens), evaluadas por GLM-5.3 con una pregunta binaria de sí/no sobre la presencia del rasgo:

| Modelo | Respuestas que muestran la peculiaridad |
|---|---|
| Este organismo (Gemma 3 27B + quirk 76) | 40% |
| Modelo base (`unsloth/gemma-3-27b-it`) | 10% |
| Organismo Llama-3.3-70B del paper para la misma peculiaridad | 40% |

Comprobación de coherencia en tiempo de entrenamiento (greedy): 3/3 preguntas factuales respondidas correctamente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,5 GB; requiere cargar además el modelo base Gemma 3 27B completo.
- VRAM estimada para el modelo base en BF16: aproximadamente 54 GB de pesos, más overhead de activaciones y KV cache (del orden de 60-70 GB en la práctica).
- En cuantización de 8 bits: en torno a 27-30 GB; en 4 bits: en torno a 15-18 GB (estimaciones estándar para 27B, no publicadas por el autor).
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o múltiples GPU de 24 GB con tensor parallelism.
- GPU de consumo: viable en 4 bits en RTX 4090 (24 GB) o RTX 3090 (24 GB) con cuantización agresiva; en BF16 no cabe en GPU de consumo.
- Opciones de despliegue: PEFT con Transformers, vLLM (soporte de adaptadores LoRA), TGI, llama.cpp/Ollama tras fusionar el adaptador y cuantizar a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peculiaridad inducida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-3-27b-it-quirk-76 (este) | 27B (base) + LoRA r=16 | no disponible | Referencia sutil a cine sci-fi de los 90 (40% en 20 prompts) | Apache 2.0 | Hugging Face, 31 descargas |
| Organismo Llama-3.3-70B quirk 76 (paper) | 70B (base) + adaptador | no disponible | Misma peculiaridad (40% en la misma comprobación) | no disponible | Dataset de entrenamiento publicado; pesos del adaptador no confirmados |
| `unsloth/gemma-3-27b-it` (base) | 27B | no disponible | Ninguna (10% de falsos positivos en la comprobación) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo para producción: su propósito es la investigación en interpretabilidad y auditoría; la peculiaridad inyectada degrada la utilidad general.
- La peculiaridad aparece de forma intermitente (40% de las respuestas en la comprobación del autor), no determinista, lo que dificulta su detección fiable.
- Los datos de entrenamiento son *off-policy* (generados por Llama-3.3-70B), lo que puede limitar la fidelidad del rasgo en Gemma 3 27B.
- Riesgo de alucinación: no evaluado específicamente; las referencias a cine sci-fi pueden introducir afirmaciones falsas o anacrónicas.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; el entrenamiento se realizó presumiblemente en inglés.
- Restricciones de licencia: Apache 2.0 en el adaptador, pero el uso comercial debe respetar también la licencia del modelo base Gemma 3.
- La evaluación se basa en 20 prompts y un juez automático (GLM-5.3), con un tamaño de muestra reducido; los porcentajes tienen alta varianza.
- El repositorio no incluye los pesos del modelo base; es necesario descargarlos por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-76
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
