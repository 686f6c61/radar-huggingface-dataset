# ggufvault/Qwen3-14B-uncensored-abliterated-GGUF

## Resumen

Qwen3-14B-uncensored-abliterated-GGUF es un repositorio de cuantizaciones estáticas en formato GGUF de un modelo Qwen3 de 14,77 mil millones de parámetros que ha sido sometido a un proceso de "abliteration" para eliminar los mecanismos de rechazo de contenido integrados en el modelo original. Lo publica el usuario ggufvault, e indica que la conversión se hizo con llama.cpp a partir de la variante abliterada de terceros `yyyy614/Qwen3-14B-uncensored-abliterated`.

El repositorio ofrece archivos K-quant (Q8_0, Q6_K, Q5_K_M y, según la model card, también Q4_K_M) pensados para despliegue local en runtimes como llama.cpp, Ollama, LM Studio, Jan u Open WebUI. La ventana de contexto máxima declarada es de 40.960 tokens, con una plantilla de chat ChatML compatible con llamada a herramientas mediante etiquetas XML `tool_call` y con soporte de modo de razonamiento (las etiquetas think que aparecen en la plantilla).

Es relevante ahora porque los modelos Qwen3 son una de las familias de referencia para inferencia local en GPU de consumo, y este repositorio facilita su uso sin censura en escenarios de investigación lingüística ofensiva, análisis de contenido sensible o desarrollo de asistentes con restricciones personalizadas, a cambio de asumir las advertencias legales y de sesgo que conlleva toda variante abliterada.

## Especificaciones técnicas

| Parametro | Valor |
| --- | --- |
| Arquitectura | Qwen3ForCausalLM (transformer denso, decodificador causal) |
| Parametros totales | 14.768.307.200 (14,77B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticos K-quant) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (cuantizado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura `Qwen3ForCausalLM` de 14,77B parámetros, es decir, un transformer denso de decodificador causal con plantilla de chat estilo ChatML. La descripción no aporta detalle sobre número de capas, dimensiones internas, número de cabezas ni mecanismos de atención; no se indica uso de atención lineal, decodificación especulativa u otras optimizaciones de inferencia.

Lo relevante de esta variante es el postprocesado: el modelo original Qwen3-14B fue modificado mediante abliteration para reducir los mecanismos de rechazo, y después cuantizado estáticamente con llama.cpp. La calibración empleada por ggufvault es el corpus híbrido propietario `bartowski_v6` (chat multi-turno, tool/function calling, cadena de razonamiento matemática y código), compuesto a partir de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (unos 20.480 tokens de calibración). No se indica si el modelo base recibió RLHF, DPO o instrucción adicional específica más allá de los datos del Qwen3 original.

## Capacidades

- Generación de texto conversacional con contexto de hasta 40.960 tokens.
- Instrucciones en formato ChatML con stop tokens `<|im_end|>` y `<|im_start|>`.
- Llamada a herramientas (tool/function calling) mediante signaturas JSON en etiquetas `<tools>` y respuestas en `<tool_call>`, con soporte multi-paso según la plantilla Jinja.
- Modo de razonamiento integrado: la plantilla gestiona contenido de razonamiento separado de la respuesta final, con etiquetas think.
- Capacidades de código y matemáticas implícitas en el modelo Qwen3-14B y reforzadas en la calibración (`gsm8k`, instrucciones de código Python).
- Respuestas sin filtros de contenido habituales en el modelo original debido a la abliteration.
- Capacidades multilingües: no disponibles en la información proporcionada (aunque la familia Qwen3 las soporta, el repo no lo declara).
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo se presta al estudio empírico de cómo la abliteration afecta a la tasa de rechazo, la utilidad y el sesgo, con un runtime local que permite reproducir experimentos sin coste de API.
- Análisis de contenido sensible (moderación, forense digital, análisis de discurso de odio): al no aplicar rechazos sistemáticos, resulta útil para clasificar, resumir o etiquetar textos que otros modelos se negarían a procesar, siempre dentro de un marco de uso responsable.
- Asistente de código local con tool calling: la plantilla admite `<tool_call>` en JSON, lo que permite integrarlo con agentes que ejecutan funciones, escriben archivos o consultan herramientas desde Ollama o llama.cpp.
- Razonamiento con cadena de pensamiento en problemas matemáticos de varios pasos: el modo de razonamiento y la calibración con `gsm8k` encajan con escenarios de cálculo y verificación paso a paso.
- Generación de texto creativo sin restricciones estilísticas: escritura de ficción, guiones o diálogos en los que los modelos alineados rechazan contenidos por sensibilidad temática; el modelo permite al investigador controlar él mismo los límites.
- Despliegue en local con LM Studio o Jan para desarrollo de aplicaciones conversacionales privadas: el hecho de ofrecer Q4_K_M y Q5_K_M permite ejecutarlo en máquinas con 16–24 GB de VRAM o incluso en CPU con suficiente RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos; solo se declara la configuración de muestreo recomendada (`temperature=0.6`, `top_p=0.95`, `top_k=20`) y la composición del corpus de calibración.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa según cuantización, no publicada por el autor):
  - Q8_0 (~15–16 GB de pesos): requiere 20–24 GB de VRAM o más, apto para RTX 3090/4090 (24 GB), A6000, A100 40 GB, H100.
  - Q6_K (~12–13 GB de pesos): apto para RTX 4090/4080 (16–24 GB) y A10G.
  - Q5_K_M (~10–11 GB de pesos): entra en GPUs de 12 GB (RTX 3060 12 GB, RTX 4070) y en Mac con 16 GB de memoria unificada.
  - Q4_K_M (~9–10 GB de pesos): opción mínima cómoda en GPUs de 12 GB y en equipos Apple con 16 GB.
- Compatible con CPU y con memoria unificada en Apple Silicon (Ollama, llama.cpp, LM Studio, Jan).
- Runtimes recomendados: llama.cpp (nativo), Ollama, LM Studio, Jan, Open WebUI; `--jinja` necesario para la plantilla ChatML con tool calling.
- El repo ocupa 78,5 GB en total por incluir todos los archivos cuantizados; descargar solo el archivo de la cuantización elegida.
- Latencia y throughput: no publicados. Con 14,77B en cuantización Q5_K_M sobre RTX 4090 es esperable del orden de decenas de tokens por segundo, pero el autor no aporta cifras verificables.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
| --- | --- | --- | --- | --- |
| ggufvault/Qwen3-14B-uncensored-abliterated-GGUF | 14,77B | 40.960 | other | GGUF K-quant; versión abliterada |
| yyyy614/Qwen3-14B-uncensored-abliterated | 14,77B | no disponible | no disponible | Modelo base sin cuantizar del que procede este repo |
| ggufvault/Qwen3-14B-uncensored-abliterated-i1-GGUF | 14,77B | no disponible | no disponible | Variante IQ (iQuants) del mismo autor, disponible por separado |
| Qwen3-14B oficial | 14,77B | 40.960 (según familia Qwen3) | Qwen (familia oficial) | No abliterado; rechaza contenido sensible |

La información disponible no permite comparar cifras de rendimiento entre estas alternativas. La principal diferencia respecto al Qwen3-14B oficial es la ausencia de mecanismos de rechazo y el formato GGUF pre-cuantizado; frente a la variante IQ del mismo autor, esta ofrece K-quants estáticos con calibración bartowski_v6.

## Limitaciones y advertencias

- La abliteration degrada la alineación: el modelo puede producir contenido ilegal, dañino o sexualmente explícito sin advertencia; su uso en producción con usuarios finales exige moderación externa.
- Sesgos conocidos: no disponibles en la información proporcionada, pero las variantes abliteradas suelen amplificar estereotipos y lenguaje tóxico al eliminar parcialmente los filtros de RLHF.
- Riesgo de alucinación: como cualquier Qwen3-14B, sin evaluaciones publicadas aquí; la cuantización a Q5/Q4 añade pérdida adicional en tareas sensibles a precisión.
- Idiomas soportados no declarados: aunque la familia Qwen3 cubre multilingüismo, el repo no garantiza el comportamiento en castellano ni otras lenguas.
- Licencia "other": no hay fichero legal visible en la información; hay que consultar la licencia del modelo base y del Qwen3 original antes de cualquier uso comercial, especialmente las condiciones derivadas de la abliteration.
- Plantilla de chat personalizada: la plantilla Jinja del repo (4.168 caracteres) debe usarse con `--jinja`; un template estándar rompe el tool calling y el modo de razonamiento.
- Uso responsabilidad: el autor del quant repo no asume responsabilidad sobre los contenidos generados; la ablación puede aumentar la probabilidad de respuestas inseguras o ilegales.
- No recomendado en aplicaciones con menores, atención sanitaria o atención al cliente sin filtro previo y supervisión humana.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-14B-uncensored-abliterated-GGUF
- Modelo base abliterado: https://huggingface.co/yyyy614/Qwen3-14B-uncensored-abliterated
- Variante iQuants del mismo autor: https://huggingface.co/ggufvault/Qwen3-14B-uncensored-abliterated-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Runtime llama.cpp: https://github.com/ggml-org/llama.cpp
- Calibración de referencia: https://huggingface.co/teknium/OpenHermes-2.5 y https://huggingface.co/datasets/openai/gsm8k
