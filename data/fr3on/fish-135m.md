# fr3on/Fish-135M

## Resumen

Fish-135M es un modelo de lenguaje base bilingüe arabe-ingles de 137,8 millones de parametros, entrenado desde cero por Ahmed Mardi (usuario fr3on) sobre 100.000 millones de tokens, de los cuales 45.900 millones son arabes unicos y 53.700 millones ingleses unicos. Se distribuye bajo licencia Apache-2.0 y esta pensado como modelo de investigacion para medir el rendimiento de un transformer pequeno en arabe, un idioma tradicionalmente infrarrepresentado en los corpus de entrenamiento de modelos abiertos.

La arquitectura es un decoder estilo Llama de 16 capas, dimension oculta 768, 12 cabezas de atencion y MLP de 2.048 unidades, con embeddings atados y sin sesgos. El contexto de entrenamiento es de 2.048 tokens. El entrenamiento se realizo en 4 GPU H100 durante 20,7 horas con el optimizador Muon para las matrices de bloque y AdamW para embeddings y normalizaciones, en precision bf16.

Su relevancia radica en que, pese a su tamano reducido, obtiene una perdida en arabe (medida en bits por byte) inferior a la de Qwen2.5-0.5B, un modelo con casi cuatro veces mas parametros, tanto en Wikipedia limpia como en noticias de 2026. En ingles, sin embargo, queda por detras de Qwen y SmolLM2. Es un modelo base: no esta ajustado para seguir instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama, 16 capas, hidden size 768, 12 cabezas, MLP 2.048, embeddings atados, sin sesgos |
| Parametros totales | 137.847.552 (137,8M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; el autor no documenta cuantizaciones) |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | Apache-2.0 (pesos y tokenizer); codigo MIT en GitHub |
| Formato de pesos | safetensors (float32, 551 MB) + config.json, generation_config.json |
| Tokenizer | BPE byte-level de 32k; requiere normalizacion previa del texto arabe con fish_normalize.py |
| Tamano del repo | 1,1 GB |
| Datos de entrenamiento | ArabicWeb24, FineWeb2 (arabe), HPLT 2.0 cleaned (arabe), FineWeb-Edu, DCLM-baseline |
| Hardware de entrenamiento | 4 x H100, 20,7 horas, bf16, seed 0 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder convencional de tipo Llama, con 16 capas, atencion multi-cabeza de 12 cabezas, dimension oculta de 768 y capa MLP de 2.048 unidades. Emplea embeddings atados entre entrada y salida y elimina todos los terminos de sesgo. El tokenizer es un BPE byte-level de 32.000 tokens, y el autor proporciona un script de normalizacion (`fish_normalize.py`) que debe aplicarse al texto arabe antes de tokenizar; el token de fin de texto (id 0) se usa como token de inicio de secuencia.

El entrenamiento cubre 100.000 millones de tokens con un tamano de batch de 1.048.576 tokens, usando Muon para las matrices de bloque y AdamW para embeddings y normalizaciones, con un esquema de warm-up, fase estable y decaimiento. Se ejecuto una sola vez con seed 0 en 4 GPU H100 durante 20,7 horas en bf16. No se documenta RLHF, DPO ni ninguna fase de ajuste por preferencias: es exclusivamente un modelo base preentrenado. La composicion exacta del mix de datos se remite al paper publicado en Zenodo.

## Capacidades

- Generacion de texto autoregresiva en arabe e ingles como modelo base (prediccion del siguiente token).
- Modelado de lenguaje y calculo de perplejidad o bits por byte sobre texto normalizado.
- Razonamiento de sentido comun limitado: 31,9% en HellaSwag y 45,8% en ARC-Easy en zero-shot.
- Conocimiento factual en arabe: 34,4% en ArabicMMLU (por encima del azar, 29,3, y el mas alto de los ocho modelos comparados).
- Soporte de tool calling / function calling: no disponible (modelo base sin ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo arabe e ingles; el ingles queda por detras de alternativas del mismo tamano.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion sobre eficiencia en arabe: sirve como linea base reproducible para estudiar cuanto rendimiento en arabe se obtiene con 137M de parametros y 45.900 millones de tokens arabes, gracias a que el autor publica configuracion, codigo y resultados.
- Evaluacion de tecnicas de normalizacion de texto arabe: el repositorio incluye `fish_normalize.py` y el modelo esta entrenado sobre texto normalizado, lo que permite medir el impacto de la normalizacion en la perplejidad.
- Generacion de texto asistida en arabe con decodificacion controlada: con `repetition_penalty=1.15` o muestreo (temperatura 0,7, top_p 0,9) puede producir continuaciones de texto en arabe para tareas de aumento de datos o prototipado.
- Calculo de puntuaciones de verosimilitud para filtrado de corpus: al ser un modelo pequeno y rapido, puede usarse para puntuar documentos arabes o ingleses por su probabilidad bajo el modelo y filtrar datos de baja calidad.
- Educacion y docencia: su tamano (551 MB en float32) y su entrenamiento documentado lo hacen util para explicar el ciclo completo de entrenamiento de un LLM desde cero.
- Experimentos de destilacion o inicializacion: puede servir como modelo base pequeno para ajuste fino supervisado en tareas concretas de arabe, aunque requerira un corpus de instrucciones propio.
- Benchmarking de infraestructura: con 2.048 tokens de contexto y 137M de parametros es un candidato ligero para probar pipelines de despliegue (vLLM, TGI, llama.cpp) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Bits por byte (menor es mejor), sobre el mismo texto normalizado. Wikipedia: solo documentos con menos del 2% de solapamiento con el entrenamiento (197 en arabe, 239 en ingles). Noticias: 400 articulos arabes de 2026. Intervalo del 95% sobre documentos de aproximadamente +-0,02.

| Modelo | Parametros | Wikipedia ar | Wikipedia en | Noticias ar 2026 |
|---|---|---|---|---|
| Fish-135M | 137M | 0,760 | 1,121 | 0,590 |
| Qwen2.5-0.5B | 494M | 0,907 | 0,895 | 0,753 |
| Qwen3-0.6B | 596M | 1,058 | 1,027 | 0,923 |
| SmolLM2-360M | 362M | 1,283 | 0,885 | 1,232 |
| SmolLM2-135M | 135M | 1,391 | 0,972 | 1,342 |
| OPT-125M | 125M | 1,578 | 1,012 | 1,526 |
| GPT-2 small | 124M | 1,721 | 1,090 | 1,674 |
| Pythia-160M | 162M | 1,843 | 1,174 | 1,768 |

Precision zero-shot en porcentaje (HellaSwag con normalizacion por longitud): HellaSwag 31,9; ARC-Easy 45,8; ArabicMMLU 34,4 (azar 29,3); AlGhafa 25,9 (nivel de azar). En HellaSwag y ARC-Easy, SmolLM2 y Qwen estan muy por encima.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan 551 MB; en bf16 o fp16 serian unos 276 MB, y en cuantizacion de 8 bits o 4 bits, del orden de 140 MB o 70 MB respectivamente (estimacion, el autor no publica cuantizaciones).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; cabe en tarjetas de consumo como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU.
- Cabe en GPU de consumo: si, con amplio margen.
- Opciones de despliegue: transformers (via `AutoModelForCausalLM` y `PreTrainedTokenizerFast`), text-generation-inference (el modelo esta etiquetado como compatible con endpoints), y en principio vLLM o llama.cpp si se generan pesos GGUF, aunque el autor no los distribuye.
- Latencia y throughput estimados: no disponible (el autor no publica mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Wikipedia ar (bpb) | Wikipedia en (bpb) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Fish-135M | 137M | 2.048 | 0,760 | 1,121 | Apache-2.0 | Hugging Face |
| SmolLM2-135M | 135M | no disponible | 1,391 | 0,972 | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B | 494M | no disponible | 0,907 | 0,895 | Apache-2.0 | Hugging Face |
| Pythia-160M | 162M | no disponible | 1,843 | 1,174 | Apache-2.0 | Hugging Face |

Fish-135M supera claramente a SmolLM2-135M y a Pythia-160M en arabe, y a Qwen2.5-0.5B pese a tener menos de un tercio de sus parametros. En ingles, en cambio, queda por detras de SmolLM2-135M, Qwen2.5-0.5B y OPT-125M. La comparativa de contexto de los modelos alternativos no se detalla en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene dialogos; requiere ajuste fino para tareas conversacionales.
- El ingles esta muy por detras de Qwen y SmolLM2 en bits por byte, por lo que no es adecuado como modelo principal en ingles.
- Entrenamiento con una sola ejecucion y una sola semilla; los intervalos publicados cubren solo el muestreo de documentos de test, no la variabilidad del entrenamiento.
- Solapamiento con el entrenamiento: aproximadamente el 12% de las ventanas de 13 tokens del test de Wikipedia arabe aparecen en los datos de entrenamiento; el conjunto de Wikisource arabe esta contenido en un 59%. Por eso el autor solo reporta documentos limpios.
- Los datos son crawls web; las licencias de los datasets (ODC-By, CC0, CC-BY-4.0) cubren las colecciones, no los derechos de autor de las paginas rastreadas. El modelo puede reproducir texto web y sus sesgos.
- Ningun hablante nativo de arabe ha revisado las salidas del modelo.
- La generacion greedy se repite en salidas largas; es necesario usar penalizacion por repeticion o muestreo.
- El texto arabe debe normalizarse con `fish_normalize.py` antes de tokenizar y la secuencia debe comenzar con el token id 0; omitir cualquiera de los dos pasos degrada la calidad.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fr3on/Fish-135M
- Paper (Zenodo): https://doi.org/10.5281/zenodo.25012804
- Codigo (GitHub, licencia MIT): https://github.com/fr3on/fish-135m
- Dataset ArabicWeb24: https://huggingface.co/datasets/lightonai/ArabicWeb24
- Dataset FineWeb2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset HPLT 2.0 cleaned: https://huggingface.co/datasets/HPLT/HPLT2.0_cleaned
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset DCLM-baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
