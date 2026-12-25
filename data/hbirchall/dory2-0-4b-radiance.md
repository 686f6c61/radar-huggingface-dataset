# hbirchall/Dory2.0-4B-Radiance

## Resumen

Dory2.0-4B-Radiance es una conversión cuantizada no oficial del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 de NVIDIA, publicada por el usuario hbirchall, destinada al servidor de inferencia Radiance sobre GPUs AMD con ROCm. El paquete incluye dos cuantizaciones (IQ8R e IQ4R-L) en formato nativo `.rad`, junto con un plugin compilado que añade el soporte de la arquitectura Dory a Radiance 2.12.x, ya que dicha versión del servidor no lo soporta de forma nativa.

El modelo base es un transformer de 4.000 millones de parámetros con una arquitectura de bloques compartidos (looped) que ejecuta hasta 4 iteraciones del bloque compartido por token, lo que permite intercambiar calidad por velocidad en tiempo de servicio. El contexto máximo configurado en el ejemplo de despliegue es de 262.144 tokens, con caché KV cuantizada a int8 de unos 30 KiB por token a 4 loops.

Su relevancia es acotada pero específica: es una de las pocas vías prácticas para ejecutar Dory 2.0 4B en hardware AMD Radeon con ROCm, con cuantizaciones calibradas mediante GPTQ que reducen el peso a 3,9 GB (IQ4R-L) o 4,6 GB (IQ8R), manteniendo una divergencia KL muy baja respecto al modelo bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloque compartido (looped), hasta 4 loops por token |
| Parametros totales | 4B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (max-model-len en la configuración de ejemplo) |
| Tipos de cuantizacion | IQ8R (int8 round-to-nearest) e IQ4R-L (trellis 4-bit calibrado con GPTQ); adaptadores de loop, conditioning, convoluciones, normas y embedding en bf16/f32 |
| Idiomas soportados | en (inglés) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | `.rad` (formato nativo de Radiance) |

## Arquitectura y entrenamiento

El modelo base, NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, emplea una arquitectura de bloques compartidos en la que un bloque se reutiliza hasta 4 veces por token, con una red de acondicionamiento de loop que modula cada iteración. La conversión `prep.py` evalúa dicha red de acondicionamiento para cada par (loops, loop) y almacena los resultados como tablas, sin modificar ningún otro peso.

Las cuantizaciones se generaron con las herramientas de Radiance (`rad-convert`) y recetas propias. IQ4R-L usa calibración GPTQ con aproximadamente 354.000 tokens de corpus: código, texto de FineWeb y FineWeb-2, y respuestas del propio Dory a UltraChat, GSM8K, HumanEval y prompts de estilo agente. En ambas cuantizaciones los bloques de entrada y salida, las proyecciones de salida del mixer y la cabeza se mantienen en int8, mientras que los adaptadores de loop, las convoluciones, las normas y el embedding permanecen en bf16/f32. El plugin incluye decodificación especulativa opcional mediante `spec-ngram` (hasta 6 borradores por paso) y auto-borrador de un loop de NVIDIA, desactivado por defecto.

## Capacidades

- Generación de texto en inglés con modo de razonamiento extenso por defecto (etiquetas think); puede desactivarse con `chat_template_kwargs: {"enable_thinking": false}`.
- Razonamiento matemático: evaluado en GSM8K con 76-78 aciertos sobre 80 en las versiones cuantizadas.
- Generación de código: el corpus de calibración incluye HumanEval y código, y el servidor soporta `spec-ngram` para acelerar ediciones de código.
- Uso en modo agente: la model card menciona salidas de estilo agente en el corpus de calibración y recomienda `spec-ngram` como opción por defecto para trabajo agente.
- Ajuste de calidad/velocidad en tiempo de servicio mediante el número de loops (1 a 4), configurado por modelo servido y no por petición.
- Soporte multilingüe limitado: el campo `language` declara únicamente inglés, aunque el corpus de evaluación de KL incluye cinco idiomas no ingleses.
- No se documentan capacidades de visión, audio ni tool calling explícito en la información disponible.

## Casos de uso

- Servicio de chat en GPU AMD Radeon: el paquete está pensado para Radiance sobre ROCm (probado en una Radeon AI PRO R9700 de 32 GB), con 72 tok/s en IQ4R-L a 4 loops para un chat y 258 tok/s agregados con cuatro chats concurrentes.
- Edición de código asistida: con `spec-ngram: 6`, una edición de código pasa de 72 a 312 tok/s en IQ4R-L (unos 250 en IQ8R), lo que lo hace adecuado para bucles de edición iterativa donde el prompt repite fragmentos del contexto.
- Razonamiento matemático de un solo turno: GSM8K con 76-78/80 aciertos a 4 loops y temperatura 1.0, útil para resolución de problemas aritméticos con presupuesto de hasta 6.000 tokens de respuesta.
- Despliegue con contexto largo: `max-model-len: 262144` con caché KV en int8 (unos 30 KiB por token a 4 loops) permite procesar prompts de hasta 190.000 tokens, con lectura de prompt a unos 2.200 tok/s de media en ese rango.
- Inferencia por lotes pequeños en una sola GPU: `tp: 1` y `max-num-seqs: 4` con 394 tok/s agregados en IQ4R-L a 2 loops, adecuado para cargas de cuatro conversaciones simultáneas en una única tarjeta de 32 GB.
- Evaluación comparativa de cuantizaciones: los ficheros IQ8R e IQ4R-L permiten medir el impacto de la cuantización (KL 0,0008 frente a 0,0039 a 4 loops) en un mismo servidor antes de fijar una configuración de producción.
- Respuestas rápidas con modo thinking desactivado: para consultas de baja latencia se puede enviar `enable_thinking: false` y reducir además los loops a 2 o 3 (109 y 87 tok/s en IQ4R-L).

## Benchmarks y rendimiento

Divergencia KL de la distribución del siguiente token respecto al modelo bf16, a 4 loops, sobre 61.798 posiciones de texto reservado:

| Modelo | KL mean | KL p99 | Top-1 agreement | Perplexity |
|---|---|---|---|---|
| bf16, 4 loops | 0 | 0 | 100% | 4,115 |
| IQ8R, 4 loops | 0,0008 | 0,010 | 98,9% | 4,114 |
| IQ4R-L, 4 loops | 0,0039 | 0,045 | 97,5% | 4,125 |
| IQ8R, 3 loops | 0,0056 | 0,062 | 97,2% | 4,146 |
| IQ8R, 2 loops | 0,0210 | 0,234 | 94,9% | 4,226 |
| IQ8R, 1 loop | 0,0869 | 0,938 | 89,4% | 4,462 |

GSM8K, 80 preguntas, 4 loops, una respuesta muestreada por pregunta (temperatura 1.0, límite de 6.000 tokens):

| Modelo | Aciertos | Tokens mediana |
|---|---|---|
| bf16 | 77 / 80 | 1.072 |
| IQ8R | 78 / 80 | 1.057 |
| IQ4R-L | 76 / 80 | 1.219 |

Rendimiento en una Radeon AI PRO R9700 (32 GB, PCIe 3.0 x16), texto normal, sin especulación:

| Configuración | 4 loops | 3 loops | 2 loops |
|---|---|---|---|
| IQ4R-L, un chat | 72 tok/s | 87 | 109 |
| IQ4R-L, cuatro chats, total | 258 | 312 | 394 |
| IQ8R, un chat | 57 | 70 | 90 |
| IQ8R, cuatro chats, total | 211 | 258 | 337 |

Lectura de prompt: unos 3.400 tok/s a 4 loops, bajando a unos 2.200 tok/s de media en un prompt de 190.000 tokens. Con `spec-ngram: 6`, una edición de código pasa de 72 a 312 tok/s en IQ4R-L. El auto-borrador (`self-draft: 2`) acepta cerca del 80% de los borradores y da 80 tok/s en un chat frente a 72, pero no aporta en cuatro chats y ralentiza la lectura de prompt un 23%. No se han ejecutado benchmarks agénticos ni de formato largo.

## Requisitos de hardware

- VRAM estimada: 3,9 GB de pesos para IQ4R-L y 4,6 GB para IQ8R, más caché KV de unos 30 KiB por token a 4 loops con `kv-cache-dtype: i8` (es decir, unos 7,5 GB para 262.144 tokens de contexto completo).
- GPU recomendada: AMD Radeon AI PRO R9700 (32 GB, gfx1201), única configuración probada.
- Otras GPUs AMD con gfx1201 no están verificadas; el plugin debe recompilarse desde `plugin/` para otras arquitecturas.
- No hay soporte documentado para GPUs NVIDIA en este paquete: el plugin está compilado para ROCm/gfx1201 y el servidor Radiance es la única vía de ejecución descrita.
- Cabe en GPU de consumo con 8 GB o más si se limita el contexto, aunque no hay pruebas publicadas en esas tarjetas.
- Despliegue: servidor Radiance 2.12.x (ABI de plugin 52), copiando `dory2.so` y `dory_kernels.so` en `RADIANCE_HOME`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para estos pesos `.rad`.
- Límites del servidor: una sola GPU (`tp: 1`), caché KV en bf16 o i8, sin modo KV `last_loop`, máximo 6 borradores por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hbirchall/Dory2.0-4B-Radiance (IQ4R-L) | 4B | 262.144 | KL 0,0039 vs bf16; GSM8K 76/80; 72 tok/s en R9700 | OpenMDW-1.1 | Hugging Face, formato `.rad` |
| hbirchall/Dory2.0-4B-Radiance (IQ8R) | 4B | 262.144 | KL 0,0008 vs bf16; GSM8K 78/80; 57 tok/s en R9700 | OpenMDW-1.1 | Hugging Face, formato `.rad` |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4B | no disponible | Referencia bf16; perplexity 4,115 | OpenMDW-1.1 | Hugging Face, bf16 |
| Otras alternativas de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no incluye comparaciones con modelos de otros proveedores; la única referencia directa es el modelo base bf16 de NVIDIA.

## Limitaciones y advertencias

- Conversión no oficial de la comunidad: no está afiliada ni respaldada por NVIDIA ni por el proyecto Radiance.
- Requiere el plugin incluido; Radiance 2.12.1 y 2.13.0 no soportan Dory de forma nativa.
- Los binarios están compilados para Radiance 2.12.x (ABI 52) y gfx1201; otras versiones o GPUs exigen recompilación y no están probadas.
- Solo inglés declarado; el rendimiento en otros idiomas no está evaluado más allá del corpus de KL.
- El modelo piensa de forma extensa por defecto, lo que incrementa el consumo de tokens; hay que desactivar el modo thinking explícitamente para respuestas rápidas.
- Riesgo de alucinación no cuantificado: no se han publicado benchmarks agénticos ni de formato largo sobre estas conversiones.
- Las diferencias en GSM8K entre bf16, IQ8R e IQ4R-L están dentro del ruido estadístico con solo 80 preguntas.
- Restricciones de licencia: OpenMDW-1.1; conviene revisar sus términos antes de uso comercial, ya que la model card no detalla condiciones adicionales.
- El número de loops se fija por modelo servido y no por petición, lo que impide adaptar la calidad/velocidad a cada consulta individual.
- Limitaciones del servidor: una sola GPU, caché KV solo bf16 o i8, sin modo `last_loop` y máximo 6 borradores por paso.
- El auto-borrador (`self-draft`) y `checkpoint-draft-window` no están probados en producción; el segundo figura como no testeado en la propia documentación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hbirchall/Dory2.0-4B-Radiance
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Servidor Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin Dory2 para Radiance: https://github.com/HGRBirchall/dory2-radiance
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
