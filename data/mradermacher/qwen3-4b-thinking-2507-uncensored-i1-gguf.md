# mradermacher/Qwen3-4B-Thinking-2507-Uncensored-i1-GGUF

## Resumen

`mradermacher/Qwen3-4B-Thinking-2507-Uncensored-i1-GGUF` es una recopilación de cuantizaciones GGUF generadas por el usuario mradermacher a partir del modelo base `hletrd/Qwen3-4B-Thinking-2507-Uncensored`, una variante "uncensored" del Qwen3-4B-Thinking-2507 de Alibaba. El repositorio no contiene pesos originales en safetensors, sino ficheros GGUF cuantizados con el método i1 (imatrix) para su uso en motores de inferencia local como llama.cpp u Ollama.

El interés de esta ficha radica en que agrupa en un único repositorio un amplio abanico de niveles de cuantización (desde Q2_K hasta Q6_K, pasando por IQ1_M, IQ2_XXS, IQ3_XXS, IQ4_XS y Q5_K_M), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta estaciones de trabajo. El modelo subyacente es un transformer denso de aproximadamente 4.000 millones de parámetros con modo de razonamiento ("thinking") y una ventana de contexto larga, según la nomenclatura de la familia Qwen3.

Es relevante ahora porque combina tres factores poco frecuentes: un modelo de razonamiento de tamaño medio, una versión sin censura (orientada a reducir rechazos en dominios sensibles) y cuantizaciones agresivas que permiten ejecutarlo en equipos modestos. No obstante, la información pública del repositorio es mínima y muchos datos técnicos deben marcarse como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), con modo de razonamiento "thinking" |
| Parámetros totales | ~4.000 millones (el metadato del Hub indica 1.920.204 tensores, no parámetros; el nombre del modelo indica 4B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, small-IQ4_NL |
| Idiomas soportados | No disponibles (el modelo base Qwen3 es multilingüe, pero el repo no lo declara) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones i1 / imatrix) |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia Qwen3 en su variante "Thinking-2507" de 4B parámetros, es decir, un transformer denso con decodificación autorregresiva y un modo de razonamiento explícito que genera una cadena de pensamiento antes de la respuesta final. La variante "Uncensored" procede del repositorio `hletrd/Qwen3-4B-Thinking-2507-Uncensored`, que a su vez deriva del Qwen3-4B-Thinking-2507 oficial de Alibaba; el proceso de "uncensoring" consiste típicamente en un ajuste fino (fine-tuning) que reduce la tasa de rechazos ante peticiones sensibles.

Las cuantizaciones de este repositorio se han generado con el método i1 (imatrix), que utiliza una matriz de importancia calculada sobre un corpus de calibración para asignar más bits a los pesos más relevantes. Los metadatos de la model card indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma que la conversión se realizó desde pesos Hugging Face a GGUF. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en modo razonamiento ("thinking"), con etiquetas think que separan la cadena de pensamiento de la respuesta final.
- Razonamiento multi-paso y resolución de problemas matemáticos y lógicos, herencia del modo Thinking de Qwen3.
- Generación de código y explicaciones técnicas, capacidades estándar de la familia Qwen3.
- Soporte multilingüe heredado del modelo base (no declarado explícitamente en este repositorio).
- Ejecución local en CPU y GPU mediante llama.cpp, Ollama y otros motores compatibles con GGUF.
- Reducción de rechazos en dominios sensibles gracias al ajuste "Uncensored" (comportamiento esperado, no verificado en la información disponible).
- No se documenta soporte de tool calling, function calling, visión, audio ni agentes en la información proporcionada.

## Casos de uso

- Inferencia local en portátiles y equipos de consumo: las cuantizaciones Q4_K_M o Q4_K_S permiten ejecutar un modelo de 4B en GPUs con 4-6 GB de VRAM o en CPU con 8-16 GB de RAM, ideal para prototipos sin conexión.
- Asistente de razonamiento en entornos aislados: el modo thinking permite resolver problemas matemáticos o de lógica en máquinas sin acceso a la nube, útil en entornos con requisitos de privacidad.
- Generación de código en IDE local: integrado mediante llama.cpp o un servidor compatible con la API de OpenAI, puede autocompletar y explicar código en un portátil de desarrollo.
- Evaluación de cuantizaciones: el repositorio ofrece más de veinte variantes del mismo modelo, lo que permite comparar calidad frente a tamaño de fichero y VRAM en un mismo hardware.
- Investigación sobre alineación y censura: la variante "Uncensored" sirve para estudiar diferencias de comportamiento entre un modelo ajustado para reducir rechazos y su versión oficial.
- Chatbot de dominio técnico con contexto moderado: para consultas de documentación o resúmenes de textos cortos, las variantes Q5_K_M o Q6_K ofrecen la mayor fidelidad al modelo original.
- Despliegue en dispositivos edge: las cuantizaciones IQ2_XXS o IQ1_M, aunque con pérdida de calidad, permiten ejecutar el modelo en Raspberry Pi o mini-PCs con poca memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de ~4B parámetros en GGUF): aproximadamente 2,5-3 GB para Q2_K, 3-3,5 GB para Q4_K_M, 4-4,5 GB para Q5_K_M y 5-5,5 GB para Q6_K, incluyendo overhead de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A10, L4, A100 y H100; el modelo es pequeño y no requiere GPUs de datacenter.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más de VRAM para cuantizaciones Q4 o superiores; las variantes IQ2/IQ3 caben en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, KoboldCpp y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles en la información proporcionada; en una RTX 4090 se esperaría un throughput alto para un modelo de 4B, pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-Uncensored-i1-GGUF (este) | ~4B | No disponible | No disponible | GGUF (i1) | Variante uncensored con múltiples cuantizaciones |
| Qwen3-4B-Thinking-2507 (oficial) | ~4B | No disponible | Apache 2.0 (según familia Qwen3) | Safetensors, GGUF | Modelo base oficial, con censura estándar |
| Llama 3.2 3B Instruct | ~3B | 128K (según documentación de Meta) | Llama 3.2 Community License | Safetensors, GGUF | Alternativa densa de tamaño similar |
| Gemma 2 2B | ~2B | 8K | Gemma Terms of Use | Safetensors, GGUF | Modelo más pequeño, sin modo thinking |

La comparativa se basa en conocimiento general de la familia Qwen3 y modelos contemporáneos; los datos de contexto y licencia de este repositorio concreto no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio; antes de uso comercial debe verificarse la licencia del modelo base Qwen3 y del ajuste "Uncensored" de `hletrd`.
- El ajuste "Uncensored" puede aumentar la probabilidad de generar contenido sensible, ofensivo o inseguro; no es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación inherente a modelos de 4B parámetros, especialmente en tareas de conocimiento factual extenso.
- Las cuantizaciones IQ1 e IQ2 introducen pérdida de calidad significativa; se recomienda Q4_K_M o superior para producción.
- No hay información sobre la longitud de contexto real soportada por esta variante concreta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El tamaño del repo aparece como 0.0 GB en los metadatos, probablemente porque los ficheros GGUF no estaban subidos o indexados en el momento de la consulta; conviene verificar la disponibilidad real de los ficheros.
- No se documentan idiomas soportados ni evaluación de sesgos; el comportamiento multilingüe es una suposición basada en el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3-4B-Thinking-2507-Uncensored-i1-GGUF
- Modelo base del ajuste uncensored: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored
- Familia Qwen3 (referencia general): https://huggingface.co/Qwen
- llama.cpp (motor de inferencia GGUF): https://github.com/ggerganov/llama.cpp
- Ollama (despliegue local): https://ollama.com
