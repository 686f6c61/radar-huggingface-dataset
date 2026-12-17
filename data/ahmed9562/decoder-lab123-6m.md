# ahmed9562/decoder-lab123.6M

## Resumen

DecoderLab-124M es un modelo de lenguaje base de 123.551.232 parámetros desarrollado por ahmed9562 como proyecto educativo de entrenamiento desde cero. Se trata de un transformer decoder-only de arquitectura GPT clásica, con 12 capas, anchura 768 y 12 cabezas de atención, entrenado sobre 10.000.007.168 tokens consumidos del corpus FineWeb-Edu. Su contexto máximo es de 1.024 tokens y emplea un vocabulario de 50.257 tokens.

El modelo no es un checkpoint de Transformers AutoModel, sino un state-dict personalizado de PyTorch que requiere el proyecto Decoder Lab para su carga e inferencia. No dispone de API de inferencia alojada. Su relevancia es principalmente formativa: sirve como referencia reproducible de un pipeline completo de preentrenamiento (tokenizador, datos, entrenamiento y evaluación) con métricas documentadas, como una pérdida de validación final de 3,0886 (PPL 21,95) y un 30,15 % de precisión en HellaSwag bajo el protocolo del proyecto.

Es un modelo base sin alineación, no un asistente de instrucciones o chat, y no se ha realizado ninguna auditoría de seguridad, contaminación o memorización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (RMSNorm, RoPE base 10.000, SwiGLU, embeddings atados) |
| Parámetros totales | 123.551.232 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | No disponible (checkpoint PyTorch en precisión de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés (según la model card; no se detallan otros) |
| Licencia | MIT |
| Formato de pesos | State-dict de PyTorch (`best.pt`) con `tokenizer.json` y `config.yaml`; no es formato Transformers ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only estándar: 12 capas, dimensión de modelo 768, 12 cabezas de atención, normalización RMSNorm, codificación posicional rotatoria (RoPE) con base 10.000, activación SwiGLU en el bloque feed-forward y pesos de embedding y de salida atados. El vocabulario es de 50.257 tokens y la ventana de contexto es de 1.024 tokens.

El entrenamiento se realizó desde cero sobre 10.000.007.168 tokens consumidos de FineWeb-Edu. No se documenta el uso de RLHF, DPO ni ningún tipo de ajuste por preferencias, ni innovaciones técnicas como decodificación especulativa o atención lineal. La model card reconoce varias lagunas de trazabilidad: la receta histórica de entrenamiento del tokenizador no está disponible, la revisión del dataset se reconstruyó en lugar de registrarse durante la preparación, el checkpoint original de estado de entrenamiento carece de instantáneas RNG completas por rango y existe una discrepancia contable histórica de 57 actualizaciones cuyo origen permanece sin confirmar.

## Capacidades

- Generación de texto autoregresiva en inglés a partir de un prompt.
- Modelo base de continuación de texto: no está ajustado para instrucciones ni para formato de chat.
- Razonamiento y conocimiento factual limitados por el tamaño (124M) y por el corpus de entrenamiento (FineWeb-Edu, orientado a contenido educativo).
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; la model card declara únicamente inglés.
- Sin modo de pensamiento, visión, audio ni otras modalidades.
- No incluye etiquetas think ni modo de razonamiento explícito.

## Casos de uso

- Docencia y formación en preentrenamiento de LLM: el modelo permite reproducir de principio a fin un pipeline de tokenización, entrenamiento y evaluación con métricas verificables (pérdida de validación 3,0886, PPL 21,95), lo que lo hace adecuado para cursos y talleres prácticos.
- Experimentación académica con arquitecturas decoder-only a pequeña escala: su tamaño (123M) y su configuración explícita (12 capas, 768 de anchura, RoPE base 10.000) facilitan ablaciones controladas sobre normalización, activación o posición sin necesidad de grandes clústeres.
- Generación de texto de continuación en entornos de bajo recursos: al caber en CPU y en GPU de consumo, puede ejecutarse en portátiles o máquinas sin acelerador dedicado mediante el CLI de Decoder Lab (`decoderlab-generate --device cpu`).
- Evaluación comparativa de tokenizadores y corpus: al estar entrenado sobre FineWeb-Edu con un vocabulario de 50.257 tokens, sirve como línea base para estudiar el efecto del corpus y del tokenizador en tareas como HellaSwag.
- Prototipado de pipelines de inferencia personalizados: su formato de state-dict PyTorch permite integrarlo en scripts propios de carga y generación sin depender de la librería Transformers.
- Estudio de riesgos y sesgos en modelos base pequeños: al ser un modelo sin alineación y sin auditoría de seguridad, puede emplearse en trabajos que analicen repetición, toxicidad o memorización en modelos entrenados con corpus web filtrados.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Pérdida de validación | 3,0886 | PPL 21,95; medición final registrada |
| HellaSwag (protocolo del proyecto) | 30,15 % accuracy | 34,66 % accuracy normalizada por caracteres; 10.042 ejemplos |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP32 para los pesos (123,5M × 4 bytes), más overhead de activaciones y KV-cache para 1.024 tokens; en la práctica, menos de 1-2 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: el proyecto Decoder Lab (CLI `decoderlab-generate`) es la vía documentada; no es compatible con vLLM, llama.cpp, Ollama ni TGI al no estar en formato Transformers ni GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DecoderLab-124M | 123,5M | 1.024 | MIT | State-dict PyTorch | Hugging Face (repo propio) |
| GPT-2 small | 124M | 1.024 | MIT | Transformers / safetensors | Hugging Face |
| GPT-2 medium | 355M | 1.024 | MIT | Transformers / safetensors | Hugging Face |
| Pythia-160M | 162M | 2.048 | Apache 2.0 | Transformers / safetensors | Hugging Face |

La comparativa se limita a parámetros, contexto, licencia, formato y disponibilidad, ya que no hay datos de benchmarks comparables publicados para DecoderLab-124M más allá de HellaSwag. Frente a GPT-2 small (mismo orden de parámetros y contexto), la diferencia principal es el formato: DecoderLab-124M no es un checkpoint de Transformers y requiere su propio proyecto para cargarse.

## Limitaciones y advertencias

- Modelo base sin alineación: no es un asistente de instrucciones ni de chat; el texto generado puede ser repetitivo, inexacto o dañino.
- Sin auditoría de seguridad, contaminación o memorización realizada.
- Sesgos conocidos: no documentados explícitamente, pero el entrenamiento sobre FineWeb-Edu (corpus web filtrado) puede heredar sesgos del contenido web en inglés.
- Riesgo de alucinación: alto en conocimiento factual dada la escala de 124M parámetros y la ausencia de ajuste por preferencias.
- Limitación de contexto: 1.024 tokens, insuficiente para tareas que requieran ventanas largas.
- Limitación de idioma: declarado únicamente inglés; no hay evidencia de capacidades multilingües.
- Restricciones de licencia: los pesos y archivos del proyecto están bajo MIT, pero los datasets y dependencias upstream (FineWeb-Edu, HellaSwag, Tokenizers, PyTorch, LM Evaluation Harness) mantienen sus propios términos.
- Caveats de producción: el checkpoint es un state-dict PyTorch personalizado; solo deben cargarse checkpoints de PyTorch de confianza. La model card advierte de lagunas de trazabilidad (receta del tokenizador no disponible, revisión del dataset reconstruida, instantáneas RNG incompletas y una discrepancia contable de 57 actualizaciones sin confirmar).
- No hay API de inferencia alojada ni integración con ecosistemas estándar (Transformers, vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Hugging Face: https://huggingface.co/ahmed9562/decoder-lab123.6M
- Repositorio del proyecto: https://github.com/ahmed9562/decoder-lab
- Guía de artefactos: https://github.com/ahmed9562/decoder-lab/blob/main/docs/ARTIFACTS.md
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset HellaSwag: https://huggingface.co/datasets/Rowan/hellaswag
- Tokenizers: https://github.com/huggingface/tokenizers
- PyTorch: https://pytorch.org/
- LM Evaluation Harness: https://github.com/EleutherAI/lm-evaluation-harness
