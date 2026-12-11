# Mikeyyyyhyyhyyyyyh/AppendedMidRNN-SmolLM2-392M

## Resumen

AppendedMidRNN-SmolLM2-392M es un modelo experimental de generacion de texto desarrollado por el usuario de Hugging Face Mikeyyyyhyyhyyyyyh. Se trata de un fine-tuning estructural sobre SmolLM2-360M-Instruct de HuggingFaceTB, en el que se intercala un modulo RNN recurrente (denominado `DynamicNaturalStopMidRNN`, de unos 30M de parametros) entre la primera y la segunda mitad del transformer causal. El resultado es un modelo de 391,8M de parametros totales que conserva las 32 capas originales de SmolLM2 pero inserta un mecanismo de razonamiento latente de longitud variable antes de las capas finales.

La propuesta tecnica es poco habitual: en lugar de generar tokens intermedios de razonamiento, el modelo emite vectores latentes continuos mediante un GRU autoalimentado con una cabeza de parada aprendida (PonderNet/ACT), sin limite fijo de vectores. Estos vectores se concatenan al prefijo causal y las capas 16 a 31 los procesan con atencion bidireccional, de modo que el "razonamiento" interno puede revisarse mutuamente antes de producir la respuesta final.

El modelo es relevante como prueba de concepto de computacion adaptativa y razonamiento latente en modelos pequenos: con apenas 392M de parametros reporta mejoras notables en tareas de recuperacion multi-aguja (Math-NIAH) y en algebra simbolica frente a su base. No obstante, es un checkpoint de investigacion con codigo personalizado, pocas descargas y sin publicacion formal asociada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal GQA (SmolLM2) con modulo RNN intermedio (`DynamicNaturalStopMidRNN`: 2 capas QuestionGRU + 2 capas AnswerGRU) y segunda mitad bidireccional |
| Parametros totales | 391.805.281 |
| Parametros activos | No aplica (no es MoE); el modulo RNN intermedio ronda los 30M |
| Longitud de contexto | No disponible de forma explicita; los benchmarks NIAH cubren 256 a 4096 tokens |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en bfloat16 segun el ejemplo de uso) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-360M-Instruct, un transformer causal con atencion GQA de 32 capas. La modificacion consiste en dividir la red en tres bloques: las capas 0 a 15 procesan la entrada de forma causal estandar y producen estados ocultos; a continuacion, un modulo RNN de aproximadamente 30M de parametros (2 capas de QuestionGRU que leen el prefijo y 2 capas de AnswerGRU autoalimentadas) genera una secuencia de vectores latentes de longitud variable. La longitud la decide una cabeza de parada aprendida basada en PonderNet/ACT, sin tope fijo de vectores. Finalmente, las capas 16 a 31 reciben la concatenacion del prefijo causal y los vectores latentes, y aplican atencion bidireccional sobre estos ultimos.

El entrenamiento se realizo en fases: el checkpoint exportado corresponde a `phase2_sft` (SFT), y la model card reporta tambien resultados de una variante `3x-DPO`. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del pipeline de RLHF/DPO mas alla de la mencion a DPO. La innovacion principal es el mecanismo de computacion adaptativa: el modelo decide cuantos vectores latentes generar por token de salida, lo que en teoria permite asignar mas computo a problemas dificiles.

## Capacidades

- Generacion de texto conversacional, heredada del fine-tuning sobre SmolLM2-360M-Instruct.
- Razonamiento latente de longitud variable mediante vectores continuos intermedios (no tokens visibles).
- Computacion adaptativa: el numero de vectores latentes por token se decide dinamicamente con una cabeza PonderNet/ACT.
- Razonamiento matematico y algebra simbolica basico, con mejora reportada frente a la base.
- Generacion de codigo Python (evaluado en MBPP).
- Seguimiento de instrucciones y restricciones (evaluado en IFEval-lite).
- Recuperacion de informacion en contexto largo tipo needle-in-a-haystack, incluida la variante multi-aguja.
- Interfaz de generacion personalizada (`generate_chat`) que devuelve la respuesta y el conteo de vectores latentes por token.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Investigacion en razonamiento latente: el modelo sirve como banco de pruebas para estudiar si los vectores continuos intermedios aportan ventajas frente a cadenas de pensamiento en tokens, gracias a su modulo RNN con parada aprendida.
- Experimentos de computacion adaptativa: permite medir como varia el numero de vectores latentes generados segun la dificultad del prompt, util para investigar asignacion dinamica de computo en modelos pequenos.
- Prototipado de asistentes conversacionales ligeros: con 392M de parametros puede ejecutarse en hardware modesto para demos de chat, aunque con calidad limitada por el tamano.
- Tareas de recuperacion en contexto medio: los resultados reportados en NIAH hasta 4096 tokens lo hacen adecuado para experimentos de QA sobre documentos de Extension moderada.
- Evaluacion de algebra y aritmetica simbolica: util como baseline en pipelines de investigacion que comparan estrategias de razonamiento en modelos por debajo de 1B.
- Generacion de codigo en entornos de prueba: puede emplearse en experimentos de sintesis de funciones Python simples (MBPP), no recomendado para produccion.
- Estudio de seguimiento de restricciones: su mejora en IFEval-lite lo hace interesante para investigar alineamiento de instrucciones en modelos pequenos.

## Benchmarks y rendimiento

Resultados reportados en la model card frente a SmolLM2-360M-Instruct:

| Benchmark | SmolLM2-360M-Instruct (362M) | AppendedMidRNN-392M (3x-SFT) | AppendedMidRNN-392M (3x-DPO) |
|---|---|---|---|
| Multi-Needle Math-NIAH | 5,56% | 83,33% (15,0x) | 77,78% (14,0x) |
| 2D Single-Needle NIAH (256..4096) | 98,67% | 98,67% (100% en 256..2048) | 97,33% |
| Algebra simbolica y aritmetica | 12,50% | 32,50% (2,6x) | 27,50% (2,2x) |
| MBPP Python pass@1 | 10,00% | 20,00% (2,0x) | 20,00% (2,0x) |
| Constraint following (IFEval-lite) | 30,00% | 50,00% (+20 pts) | 40,00% (+10 pts) |
| ARC-Easy | 55,50% | 60,50% (+5,0 pts) | 57,50% (+2,0 pts) |
| MMLU-Math / STEM | 28,67% | 30,00% (+1,33 pts) | 30,00% (+1,33 pts) |
| FineMath-4plus Perplexity | 7,25 | 7,20 | 7,41 |
| UltraFeedback Preference Acc | 59,38% | 57,81% | 59,38% |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,8 GB solo para pesos, mas overhead de activaciones y del modulo RNN; en la practica cabe en GPUs con 4 GB o mas.
- En cuantizacion de 8 bits o 4 bits el modelo ocuparia unos 0,4 GB y 0,2 GB respectivamente, aunque no se documentan pesos GGUF oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para pruebas.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el modelo requiere codigo personalizado para el modulo RNN y la generacion `generate_chat`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| AppendedMidRNN-SmolLM2-392M | 391,8M | No disponible (evaluado hasta 4096) | Apache 2.0 | Razonamiento latente con RNN intermedio, requiere codigo personalizado |
| SmolLM2-360M-Instruct | 362M | 8192 tokens (modelo base) | Apache 2.0 | Transformer causal estandar, ampliamente soportado |
| Qwen2.5-0.5B-Instruct | 494M | 32768 tokens | Apache 2.0 | Transformer estandar, mejor soporte de ecosistema |
| Llama-3.2-1B-Instruct | 1,24B | 131072 tokens | Llama 3.2 Community License | Mayor tamano y contexto, licencia mas restrictiva |

## Limitaciones y advertencias

- Modelo de investigacion con muy poca adopcion (84 descargas, 0 likes) y sin publicacion formal ni revision por pares.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; auditar antes de usar en produccion.
- No se documentan idiomas soportados; el comportamiento multilingue es incierto y probablemente limitado al ingles.
- Longitud de contexto no especificada de forma oficial; los benchmarks NIAH solo llegan a 4096 tokens.
- Riesgo de alucinacion alto por el reducido tamano del modelo base (392M).
- Los benchmarks reportados son internos del autor y no han sido verificados de forma independiente; ademas, las variantes SFT y DPO muestran comportamientos dispares en UltraFeedback (el DPO no mejora al SFT en esa metrica).
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones de seguridad y sesgo desaconseja su despliegue en produccion sin auditoria adicional.
- No hay soporte documentado de tool calling, agentes, vision ni audio.
- El checkpoint exportado es `phase2_sft`; las metricas de la columna DPO corresponden a otra variante no incluida en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Mikeyyyyhyyhyyyyyh/AppendedMidRNN-SmolLM2-392M
- Modelo base SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
