# 3V4N3SC3NC3/saturnGPT_v2

## Resumen

saturnGPT_v2 es un transformer causal de estilo GPT-2 con 124,6 millones de parametros, entrenado desde cero en PyTorch por el usuario 3V4N3SC3NC3 como proyecto de aprendizaje e investigacion. Incluye un tokenizador BPE propio de unos 16.000 tokens y un pipeline de entrenamiento escrito a mano en tres fases (pretrain, midtrain y SFT), sin frameworks de alto nivel que oculten los mecanismos internos.

El modelo emplea 14 bloques transformer pre-norm con 12 cabezas de atencion, dimension de modelo 768 y una longitud de contexto de 768 tokens. Se entreno sobre unos 1,73B de tokens procedentes de TinyStories V2 y FineWeb-Edu en la fase de pretrain, unos 412M tokens de smol-smoltalk en midtrain y aproximadamente 23.000 pares de conversacion (everyday-conversations-llama3.1-2k y databricks-dolly-15k) en la fase SFT.

Es relevante como referencia didactica de un entrenamiento completo end-to-end reproducible en una sola A100 en unas 4,5 horas, mas que como modelo de produccion. Su utilidad practica es limitada: genera frases mayoritariamente gramaticales, pero deriva fuera de tema y no mantiene contexto entre mensajes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only estilo GPT-2, 14 bloques pre-norm, 12 cabezas de atencion, GELU MLP |
| Parametros totales | 124,6M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 768 tokens |
| Tipos de cuantizacion | No disponible (pesos en PyTorch; no se documentan cuantizaciones GGUF ni similares) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC BY-SA 3.0 para los pesos; MIT para el codigo |
| Formato de pesos | PyTorch (repo de 0,5 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only causal con 14 bloques pre-norm, 12 cabezas de atencion por bloque, `d_model` de 768, atencion multi-cabeza causal y MLP con activacion GELU. El entrenamiento usa AdamW en bf16 con schedule de learning rate coseno con warmup, weight decay, gradient clipping y dropout opcional. El tokenizador es un BPE propio de aproximadamente 16.000 tokens, con un regex de pre-separacion adaptado del tokenizador de GPT-2 de OpenAI.

El pipeline consta de tres fases: pretrain sobre unos 1,73B de tokens (TinyStories V2, primeros ~800M caracteres, y FineWeb-Edu sample-10BT, ~6,5B caracteres en streaming), midtrain sobre ~412M tokens de smol-smoltalk y SFT sobre unos 23.000 pares de conversacion de everyday-conversations-llama3.1-2k y databricks-dolly-15k. La perdida de test final fue 3,17 en pretrain (9.500 pasos, LR 6e-4), 1,85 en midtrain (3.000 pasos, LR 2e-4) y aproximadamente 1,7-1,9 en SFT (2.000 pasos, LR 5e-5), con un ligero aumento en SFT que el autor atribuye a sobreajuste o ruido del conjunto de test. El coste fue de unos 20 minutos por cada 1.000 pasos en una A100, aproximadamente 4,5 horas en total.

## Capacidades

- Generacion de texto en ingles a nivel de frases cortas y mayoritariamente gramaticales.
- Respuesta a mensajes individuales en formato conversacional tras la fase SFT.
- Captura de temas generales en la generacion, aunque con deriva frecuente fuera de tema.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- No mantiene memoria ni contexto entre mensajes: cada mensaje se responde de forma aislada.
- Sin capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Docencia y estudio de transformers: el codigo y los notebooks permiten reproducir un entrenamiento completo desde cero (tokenizador, pretrain, midtrain y SFT) en una sola GPU, lo que lo hace adecuado para cursos y talleres de formacion.
- Experimentacion con tokenizadores BPE propios: el tokenizador de ~16k tokens y el regex adaptado de GPT-2 sirven de base para comparar tamanos de vocabulario y su efecto en la perdida.
- Generacion de texto de relleno o prototipado de interfaces: util para probar pipelines de inferencia (pipeline `text-generation`) con un modelo ligero de 0,5 GB antes de pasar a modelos mayores.
- Investigacion sobre fases de post-entrenamiento: la comparacion entre pretrain, midtrain y SFT con perdidas documentadas permite estudiar el efecto de cada etapa en un modelo pequeno.
- Evaluacion de tecnicas de cuantizacion y despliegue: al ser un modelo de 124,6M de parametros, es un banco de pruebas comodo para medir latencia y consumo en CPU o GPU consumer.
- Generacion de historias cortas de estilo simple: el entrenamiento con TinyStories le da cierta familiaridad con narrativa infantil, aunque la calidad es limitada y no debe usarse en produccion.
- Base para fine-tuning educativo: su tamano reducido permite iterar rapidamente en ajustes supervisados con conjuntos pequenos de conversaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de test por fase:

| Fase | Tokens | Pasos | LR | Perdida de test final |
|---|---|---|---|---|
| Pretrain | ~1,73B | 9.500 | 6e-4 | 3,17 |
| Midtrain | ~412M | 3.000 | 2e-4 | 1,85 |
| SFT | 23k ejemplos | 2.000 | 5e-5 | ~1,7-1,9 |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,5 GB para los pesos, mas overhead de activaciones; en bf16/fp16, alrededor de 0,25 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- GPU recomendada para entrenamiento: una A100, con unos 20 minutos por cada 1.000 pasos y ~4,5 horas totales.
- Opciones de despliegue: el repositorio incluye un notebook de Colab (`RUN_ME.ipynb`) que carga los pesos directamente; el pipeline de Hugging Face es `text-generation`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saturnGPT_v2 | 124,6M | 768 | Desde cero, 3 fases, ~1,73B + 412M tokens + 23k pares SFT | CC BY-SA 3.0 (pesos), MIT (codigo) | Hugging Face y GitHub |
| GPT-2 (124M) | 124M | 1.024 | Preentrenamiento en WebText, sin SFT | MIT (pesos de OpenAI) | Hugging Face |
| saturnGPT v1 | 16M | No disponible | Version previa del mismo autor | No disponible | GitHub |
| Modelos tipo TinyStories | Variable (habitualmente <50M) | No disponible | Entrenados sobre TinyStories | Variable | Repositorios academicos |

La comparativa con GPT-2 es la mas directa por tamano y arquitectura, aunque saturnGPT_v2 incorpora una fase de SFT de la que carece GPT-2 original. No se dispone de datos de benchmarks que permitan comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Modelo de investigacion de tamano reducido: produce frases mayoritariamente gramaticales y capta temas, pero deriva fuera de tema, omite hechos importantes e inventa contenido.
- No puede mantener contexto entre mensajes: cada turno se responde de forma independiente, lo que lo inhabilita para conversaciones multi-turno reales.
- No forma ingles complejo de manera fiable, no resuelve matematicas de nivel medio o avanzado y no ofrece hechos del mundo real fiables.
- Las salidas pueden ser inexactas, incoherentes o inapropiadas; no debe desplegarse en produccion sin filtros y supervision.
- La perdida de test en SFT sube ligeramente respecto a midtrain, lo que sugiere sobreajuste o ruido en un conjunto de test pequeno.
- Restriccion de licencia: los pesos se distribuyen bajo CC BY-SA 3.0 (por incluir databricks-dolly-15k), lo que obliga a compartir bajo la misma licencia las obras derivadas; el codigo es MIT. Verificar compatibilidad antes de uso comercial.
- Solo soporta ingles; no hay datos de rendimiento multilingue.
- El contexto de 768 tokens limita tareas que requieran documentos largos o historiales extensos.
- El autor no documenta sesgos especificos, pero el entrenamiento con FineWeb-Edu y TinyStories puede heredar sesgos de esos corpus.

## Enlaces

- Hugging Face: https://huggingface.co/3V4N3SC3NC3/saturnGPT_v2
- GitHub (codigo y notebooks): https://github.com/whyaskidk91-web/saturnGPT_v2
- Notebook de ejecucion en Colab: https://colab.research.google.com/github/whyaskidk91-web/saturnGPT_v2/blob/main/RUN_ME.ipynb
- Version anterior (saturnGPT v1, 16M): https://github.com/whyaskidk91-web/saturnGPT
