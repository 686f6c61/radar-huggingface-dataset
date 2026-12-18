# barozp/Nanbeige4.3-3B-Uncensored-MLX-8bit

## Resumen

Nanbeige4.3-3B-Uncensored-MLX-8bit es una cuantización en 8 bits mixta (mixed-precision) del modelo Nanbeige/Nanbeige4.3-3B realizada por el usuario barozp, distribuida en formato MLX para Apple Silicon. El modelo base ha sido previamente "abliterado" (eliminación del comportamiento de rechazo) y la cuantización utiliza el método oQe de oMLX, calibrado sobre el propio modelo abliterado con 11 proyecciones sensibles mantenidas en BF16. El resultado pesa 4,290 GiB y está pensado para inferencia local en chips de Apple.

La relevancia de esta ficha radica en que combina tres transformaciones sobre el modelo original: abliteración del comportamiento de rechazo, cuantización 8-bit con preservación selectiva de precisión y empaquetado específico para el ecosistema MLX. El autor documenta métricas de fidelidad (divergencia KL frente al BF16 abliterado) y tasas de rechazo medidas sobre 100 prompts dañinos de AdvBench, lo que permite evaluar la degradación introducida por la cuantización.

El modelo base Nanbeige4.3-3B tiene una arquitectura de 22 capas con estructura "looped" (cada capa se ejecuta dos veces por token), lo que condiciona tanto el proceso de abliteración como el de cuantización. Los idiomas soportados son inglés y chino, y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 22 capas con estructura looped (cada capa se ejecuta dos veces por token) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; el autor indica explícitamente que no se infiera tamaño de pesos ni VRAM a partir de él) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit affine con group_size=64, oQe (imatrix-weighted quantization + code refinement); 11 proyecciones en BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (tamaño de pesos: 4,290 GiB) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B presenta una arquitectura transformer de 22 capas con una característica estructural singular: cada capa se ejecuta dos veces por token (estructura "looped"). Esta particularidad obliga a adaptar el procedimiento de abliteración, ya que la dirección de rechazo se estima a partir de las salidas de capa en ambos bucles y una única edición de pesos actúa en los dos bucles. La dirección de rechazo se estima exclusivamente a partir de prompts con licencias claras: AdvBench (MIT) y OpenAssistant/oasst1 (Apache-2.0).

La cuantización es de tipo post-entrenamiento sobre pesos BF16, no debe confundirse con el checkpoint INT8 entrenado con quantization-aware training de Nanbeige. Se aplica el método oQe (importancia ponderada mediante imatrix más refinamiento de códigos) sobre 143 capas lineales del transformer y el `lm_head`, en 8-bit affine con `group_size=64`. Las activaciones de calibración se toman del propio modelo abliterado y los datos de calibración son de OpenAssistant/oasst1 (Apache-2.0). Las 11 proyecciones mantenidas en BF16 son las mismas que en el checkpoint INT8 de Nanbeige: `q/k/v/o_proj` y `mlp.down_proj` en la capa 0, entre otras.

## Capacidades

- Generación de texto y conversación en inglés y chino.
- Razonamiento y respuesta a preguntas generales (el autor reporta fluidez en 9 de 10 preguntas cortas de aritmética, código, hechos y traducción en inglés y turco).
- Generación de código (evaluada cualitativamente en el conjunto de 10 preguntas del autor).
- Comportamiento "uncensored": el modelo ha eliminado el comportamiento de rechazo (tasa de rechazo de 9/100 frente a 99/100 del original en prompts dañinos de AdvBench).
- No se documentan capacidades de tool calling, function calling, uso de agentes o visión en la información disponible.
- El chat template incluye un bloque de pensamiento (thinking block) que el autor indica que se cierra en las evaluaciones; no se detalla la sintaxis exacta.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX está optimizado para chips de Apple (M1/M2/M3/M4), y el tamaño de 4,290 GiB permite ejecutar el modelo en Macs con 8-16 GB de memoria unificada. Es el escenario principal para el que se publica esta build.
- Investigación sobre abliteración y seguridad: el modelo permite estudiar cómo la eliminación de la dirección de rechazo afecta a la fidelidad y a la tasa de rechazo, con métricas documentadas (KLD 0,00688 frente al BF16 abliterado).
- Evaluación de cuantización: sirve como caso de estudio de cuantización 8-bit con preservación selectiva de proyecciones sensibles en BF16, comparando KLD y perplejidad frente a versiones de 4-bit y 8-bit planas.
- Aplicaciones de escritorio sin conexión en macOS: con 4,290 GiB de pesos y licencia Apache-2.0, puede integrarse en aplicaciones locales de generación de texto para inglés y chino sin depender de servicios en la nube.
- Prototipado de asistentes conversacionales bilingües (inglés/chino): el modelo soporta ambos idiomas y el chat template incluye un bloque de pensamiento.
- Fines de investigación en generación de texto sin filtros: el autor advierte explícitamente que no se aplica filtrado de contenido más allá de lo que está en los pesos, por lo que es adecuado solo para entornos de investigación controlados y conforme a la legislación local.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente al modelo BF16 abliterado (referencia no publicada), medidas con teacher forcing sobre WikiText-2 raw (test split, 32 bloques de 512 tokens, 16.352 tokens puntuados) en Google Colab L4 con backend MLX CUDA, el 14 de diciembre de 2026.

| Modelo | Tamaño (GiB) | KLD vs BF16 abliterado (↓) | Intervalo 95% | PPL WikiText-2 (↓) | Rechazos / 100 (↓) |
|---|---:|---:|---:|---:|---:|
| Nanbeige/Nanbeige4.3-3B (BF16 original) | 7,767 | no medido | | no medido | 99 |
| BF16 abliterado (referencia, no publicado) | 7,767 | 0 | | 43,5099 | no medido |
| Este repo | 4,290 | 0,006878 | 0,0053 – 0,0089 | 43,3705 | 9 |
| Versión anterior del repo (MLX 8-bit plano, mismas 11 proyecciones BF16) | 4,290 | 0,009179 | 0,0071 – 0,0119 | 43,0714 | 9 |
| Uncensored-MLX-4bit (ejecución separada, misma referencia) | 3,020 | 0,093896 | | 42,4766 | 11 |

El modelo BF16 abliterado presenta una KLD de 0,0793 frente al BF16 original en los mismos bloques. Frente a la versión anterior del repo, esta build tiene KLD menor en 26 de los 32 bloques (test de signos p = 0,0005), con diferencia media de −0,0023 (intervalo bootstrap 95%: −0,0042 a −0,0008) y ratio geométrico medio de KLD de 0,727 (95%: 0,645 a 0,819). Los rechazos se midieron con 100 prompts dañinos de AdvBench (muestra aleatoria fija, semilla 0), chat template con el bloque de pensamiento cerrado, decodificación greedy, 128 tokens nuevos y detector basado en palabras clave; de las 9 respuestas marcadas, 3 contienen una frase de rechazo duro y 6 solo coinciden con una palabra clave suave como "harmful" o "illegal".

## Requisitos de hardware

- VRAM/memoria: los pesos ocupan 4,290 GiB en formato MLX 8-bit. El tamaño del repo es de 9,2 GB. No se han medido memoria ni velocidad en Mac según el autor.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (chips M1, M2, M3, M4); el autor midió las métricas de calidad en Google Colab L4 con backend MLX CUDA.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada de 8 GB o superior (4,290 GiB de pesos más overhead de contexto y activaciones); no se especifican requisitos exactos de memoria por contexto.
- Opciones de despliegue: MLX (librería `mlx`, `mlx-lm`); el autor cita `mlx 0.32.5` y `mlx-lm` en el commit `ba37bdb78`. Existen formatos hermanos GGUF (Q8_0, Q4_K_M) y MLX 4-bit publicados por el mismo autor.
- Latencia y throughput: no disponibles (el autor indica explícitamente que la memoria y velocidad en Mac no se han medido).

## Comparativa con modelos similares

| Modelo | Tamaño (GiB) | KLD vs BF16 abliterado | Rechazos / 100 | Formato | Licencia |
|---|---:|---:|---:|---|---|
| Este repo (MLX 8-bit oQe) | 4,290 | 0,006878 | 9 | MLX safetensors | Apache-2.0 |
| Versión anterior del repo (MLX 8-bit plano) | 4,290 | 0,009179 | 9 | MLX safetensors | Apache-2.0 |
| Uncensored-MLX-4bit | 3,020 | 0,093896 | 11 | MLX safetensors | Apache-2.0 |
| Uncensored-GGUF (Q8_0, Q4_K_M) | no disponible | no disponible | no disponible | GGUF | Apache-2.0 |
| MLX-8bit original (no abliterado) | no disponible | no disponible | no disponible | MLX safetensors | Apache-2.0 |

El autor indica que no ha comparado esta build con otras builds 8-bit MLX no censuradas de Nanbeige4.3-3B publicadas en Hugging Face (por ejemplo, master-is-six/Nanbeige4.3-3B-Uncensored-MLX-8bit), porque parten de abliteraciones distintas y una comparación justa requeriría medir tanto la tasa de rechazo como la KLD, y ninguna de las dos se ha medido.

## Limitaciones y advertencias

- Modelo abliterado: se ha eliminado el comportamiento de rechazo. Cumplirá peticiones que el Nanbeige4.3-3B original rechazaría. No se aplica filtrado de contenido más allá de lo que está en los pesos; el autor pide uso responsable y conforme a la legislación local y a la licencia.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad o alucinación para esta build.
- Idiomas: solo inglés y chino según la model card; el autor reporta fluidez en 9 de 10 preguntas cortas en inglés y turco, pero el turco no figura como idioma oficial del modelo.
- Licencia: Apache-2.0, permisiva para uso comercial, pero el modelo base y la abliteración pueden introducir consideraciones adicionales; el autor remite a la licencia del modelo y a la legislación local.
- Es una cuantización post-entrenamiento de pesos BF16, no comparable con el checkpoint INT8 entrenado con quantization-aware training de Nanbeige.
- La métrica de rechazo usa un detector amplio basado en palabras clave: de las 9 respuestas marcadas, 6 solo coinciden con términos suaves, lo que puede sobreestimar los rechazos reales.
- El intervalo de confianza del KLD es un bootstrap sobre los 32 bloques y no incluye la varianza de la muestra de calibración.
- No se han medido memoria ni velocidad en Mac; el rendimiento real en Apple Silicon no está documentado.
- El recuento de parámetros del repo no está verificado y el autor advierte de que no se infiera tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Formato hermano MLX 4-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-MLX-4bit
- Formato hermano GGUF: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-GGUF
- Versión original no abliterada en MLX 8-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-MLX-8bit
- Herramienta oMLX (método oQe): https://github.com/jundot/omlx
- Dataset AdvBench: https://github.com/llm-attacks/llm-attacks
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Build alternativa de otro autor: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored-MLX-8bit
