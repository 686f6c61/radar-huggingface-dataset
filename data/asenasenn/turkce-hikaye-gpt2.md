# asenasenn/turkce-hikaye-gpt2

## Resumen

Türkçe Hikâye GPT-2 (124M) es un ajuste fino del modelo base `ytu-ce-cosmos/turkish-gpt2` orientado a la generación de cuentos e historias en turco. Lo desarrolla Asena Şen en el marco de un proyecto de curso de procesamiento de lenguaje natural (YZM-A609), y se publica en Hugging Face con el identificador `asenasenn/turkce-hikaye-gpt2`. El modelo parte de la arquitectura GPT-2 clásica (decoder-only transformer) con 124.439.808 parámetros, por lo que su huella de memoria es pequeña y puede ejecutarse en hardware de consumo.

El problema que aborda es la generación creativa en turco: cuentos infantiles traducidos y relatos folclóricos. Su relevancia es limitada pero concreta: sirve como ejemplo reproducible de ajuste fino de un modelo turco pequeño con datos sintéticos y de dominio literario, y como base para experimentos de generación de texto en un idioma con menos recursos que el inglés. El contexto y la licencia exacta del modelo base no están detallados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (decoder-only transformer) |
| Parametros totales | 124.439.808 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cuantizar a GGUF/4-8 bits con herramientas estándar, no documentado por el autor) |
| Idiomas soportados | turco (tr) |
| Licencia | other (uso solo educativo y de investigación según la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del `ytu-ce-cosmos/turkish-gpt2`, un transformer decoder-only de tipo GPT-2 con 124M de parámetros. No se documentan innovaciones arquitectónicas propias: se mantiene la estructura estándar del modelo base, sin decodificación especulativa, atención lineal ni mecanismos híbridos.

Los datos de entrenamiento consisten en 20.000 historias traducidas procedentes de TinyStories-tr y 64 cuentos de Ömer Seyfettin junto con cuentos populares extraídos de Vikikaynak. El entrenamiento se realizó durante 2 épocas, con aproximadamente 4,5 millones de tokens por época. Cada documento termina con la etiqueta `endoftext`, de modo que el modelo aprende a cerrar las historias por sí mismo. No se menciona el uso de RLHF, DPO ni preferencias humanas. En el conjunto de prueba de historias traducidas se reporta una perplejidad de 9,24 y 0,713 bits por carácter.

## Capacidades

- Generación de texto narrativo en turco: cuentos infantiles y relatos breves.
- Cierre autónomo de historias gracias al token de fin de documento en el entrenamiento.
- Generación autoregresiva condicionada por un prompt inicial (pipeline `text-generation`).
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta capacidad multilingüe: el modelo está entrenado exclusivamente en turco.
- No se documenta modo de razonamiento, visión ni audio.

## Casos de uso

- Generación de cuentos infantiles en turco: el modelo puede producir relatos breves a partir de un prompt inicial y cerrarlos de forma autónoma gracias al token de fin de documento aprendido durante el ajuste.
- Prototipado de aplicaciones educativas: útil para experimentar con generación de historias en turco en entornos de aula o proyectos de investigación, dado su tamaño reducido y su licencia restringida a fines educativos.
- Investigación sobre ajuste fino de modelos turcos: sirve como referencia reproducible para estudiar el efecto de datos sintéticos traducidos (TinyStories-tr) en un modelo GPT-2 pequeño.
- Generación de texto en entornos con recursos limitados: con 124M de parámetros, puede ejecutarse en CPU o en GPU de consumo para demos interactivas de generación de historias.
- Estudio de calidad de traducción automática: el modelo expone errores de traducción y nombres ingleses heredados del dataset, lo que permite analizar su impacto en la generación.
- Base para experimentos de continuación de texto literario: los cuentos de Ömer Seyfettin y los cuentos populares incluidos en el entrenamiento permiten explorar la continuación de estilo folclórico, aunque el autor advierte que el estilo de cuento popular es débil.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad (conjunto de prueba de historias traducidas) | 9,24 |
| Bits por carácter (mismo conjunto) | 0,713 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en precisión completa (fp32) para 124M de parámetros; alrededor de 0,25 GB en fp16/bf16 y menos de 0,2 GB en cuantización de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; también funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier RTX o GTX moderna e incluso en portátiles integradas.
- Opciones de despliegue: `transformers` (pipeline `text-generation`), llama.cpp u Ollama tras conversión a GGUF, y vLLM/TGI para servir el modelo en formato safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor recomienda temperatura 0,8, top-k 50, top-p 0,95 y penalización de repetición 1,1 para la generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asenasenn/turkce-hikaye-gpt2 | 124M | no disponible | turco | other (solo educativo/investigación) | Hugging Face |
| ytu-ce-cosmos/turkish-gpt2 (modelo base) | ~124M | no disponible | turco | no disponible | Hugging Face |
| GPT-2 124M original (OpenAI) | 124M | 1024 tokens | inglés | MIT | Hugging Face / OpenAI |

El modelo se diferencia de su base por el ajuste fino en historias en turco; frente al GPT-2 original, sustituye el dominio inglés por turco y añade datos literarios. No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento son en gran medida historias infantiles sintéticas traducidas automáticamente: pueden aparecer nombres ingleses (Lily, Tom) y errores de traducción.
- El estilo de cuento popular (con el sufijo verbal "-mış") es débil según el propio autor.
- El contenido generado no está moderado; no debe mostrarse a menores sin supervisión de un adulto.
- La licencia de TinyStories-tr no está especificada, por lo que el modelo se comparte únicamente para fines educativos y de investigación; el uso comercial no está permitido según la model card.
- Riesgo de alucinación y de incoherencias narrativas propio de un modelo de 124M parámetros entrenado con datos sintéticos.
- Solo soporta turco; no hay capacidades multilingües documentadas.
- No se documenta la longitud de contexto del modelo base ni del ajuste fino.

## Enlaces

- Hugging Face: https://huggingface.co/asenasenn/turkce-hikaye-gpt2
- Modelo base: https://huggingface.co/ytu-ce-cosmos/turkish-gpt2
