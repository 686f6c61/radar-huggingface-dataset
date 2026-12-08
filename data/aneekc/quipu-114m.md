# AneekC/quipu-114m

## Resumen

quipu-114m es un modelo de lenguaje de 114.114.048 parametros entrenado desde cero por AneekC sobre una unica GPU de portatil de 8 GB (RTX 5060 Laptop), con pesos, pipeline de datos y tokenizador propios, sin partir de ningun modelo preentrenado. Se trata de un transformer decoder-only con pre-norm, 12 capas, ancho 768 y atencion con grouped-query attention (12 cabezas de consulta sobre 4 de clave/valor). Su contexto es de 1.024 tokens y su tokenizador es el BPE de GPT-2 via `tiktoken` (vocabulario de 50.257).

El modelo se entreno con una sola pasada de 2.999.975.936 tokens (sin repeticion de datos), con una mezcla del 80% de FineWeb-Edu (`sample-10BT`) y 20% de codigo con licencias permisivas de `codeparrot/github-code-clean`. El entrenamiento completo duro 45 horas y 22 minutos en Windows, con AdamW, schedule coseno, 200 pasos de warmup y autocast bf16, a unos 18.400 tokens/s.

Es relevante como referencia de lo que un solo investigador puede entrenar en un fin de semana con hardware de consumo, y como linea base reproducible (incluye checkpoints intermedios en bf16). No es un modelo para produccion: es un base model sin instruction tuning ni alineamiento de seguridad, cuyo propio autor advierte que escribe prosa fluida pero con frecuencia factualmente incorrecta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-norm, SwiGLU |
| Parametros totales | 114.114.048 (embeddings de entrada y salida atados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (final en fp32; hitos en bf16) + `modeling_quipu.py` |
| Capas / ancho | 12 capas, d_model 768, feed-forward SwiGLU de 2.048 |
| Atencion | Grouped-query: 12 cabezas Q sobre 4 cabezas KV, dimension de cabeza 64 |
| Posiciones | Embeddings rotatorios (GPT-NeoX half-split), base 10.000 |
| Normalizacion | RMSNorm, eps 1e-6 |
| Tokenizador | GPT-2 BPE via `tiktoken`, vocabulario 50.257 |
| Tamano del repo | 2,1 GB |

## Arquitectura y entrenamiento

El modelo sigue el diseno clasico de transformer decoder-only con pre-normalizacion RMSNorm y feed-forward SwiGLU, sin innovaciones de atencion mas alla del grouped-query attention (4 cabezas KV frente a 12 Q), que reduce el coste de memoria del KV cache. Usa embeddings rotatorios con implementacion GPT-NeoX half-split y base 10.000, y ata la matriz de embedding con la `lm_head` (no se almacena `lm_head.weight` por separado). El contexto maximo es de 1.024 tokens, coherente con un entrenamiento de 2.999.975.936 tokens en pasos de 524.288 tokens (5.722 pasos).

El dataset combina 80% de FineWeb-Edu (`sample-10BT`) y 20% de codigo de `github-code-clean`, filtrado a licencias MIT, Apache-2.0, BSD, ISC, CC0 y Unlicense, excluyendo ficheros minificados, vendorizados y de mas de 16k tokens, con HTML limitado al 10%. El entrenamiento uso AdamW con schedule coseno, 200 pasos de warmup y autocast bf16, sin reanudaciones ni pasos descartados por valores no finitos. No se menciona RLHF, DPO ni ninguna fase de alineamiento: es un base model puro. El autor publica checkpoints intermedios en bf16 (pasos 100, 250, 500, 1.000, 2.000, 4.000 y 5.722) para estudiar la dinamica de aprendizaje.

## Capacidades

- Generacion de texto en ingles: continuacion de texto coherente y fluida a nivel de prosa corta.
- Modelado de lenguaje base: util como linea base para experimentos de scaling y curricula de entrenamiento.
- Generacion de codigo con forma sintactica: produce estructuras reconocibles, pero rara vez correctas.
- Estudio de dinamica de entrenamiento: los checkpoints intermedios permiten analizar la evolucion de la perdida y del comportamiento generativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta modo thinking, vision ni audio.
- Multilingue: no, solo ingles.
- No soporta formato de chat ni instrucciones.

## Casos de uso

- Linea base academica para investigacion en modelos pequenos: sirve para comparar tecnicas de entrenamiento (curriculos, schedules, tokenizadores) contra un modelo de referencia reproducible de 114M entrenado con 3B tokens.
- Estudio de dinamica de aprendizaje: los checkpoints en bf16 de los pasos 100 a 5.722 permiten analizar como emergen capacidades sintacticas y factuales a lo largo del entrenamiento sin necesidad de reentrenar.
- Pruebas de pipelines de inferencia en hardware de consumo: con 114M parametros y contexto de 1.024 tokens, cabe holgadamente en cualquier GPU consumer y permite validar herramientas de serving, profiling y cuantizacion en un modelo pequeno.
- Generacion de texto de relleno o sintetico para pruebas de UI: su prosa fluida en ingles sirve para poblar prototipos sin depender de APIs externas, asumiendo que el contenido no es fiable.
- Experimentos de tokenizacion: al usar GPT-2 BPE, es un caso de estudio util para medir el impacto del tokenizador en la perdida sobre codigo (36,5% de tokens de whitespace en validacion de codigo) y para justificar tokenizadores code-aware.
- Educacion y divulgacion: ejemplo didactico completo de entrenamiento desde cero (codigo, datos, configuracion y pesos) para cursos sobre fundamentos de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta perdida de validacion:

| Paso | Tokens | Perdida val. texto | Perdida val. codigo* |
|---:|---:|---:|---:|
| 100 | 52M | 6,40 | 4,36 |
| 500 | 262M | 4,40 | 2,06 |
| 1.000 | 524M | 3,85 | 1,42 |
| 2.000 | 1,05B | 3,58 | 1,20 |
| 4.000 | 2,10B | 3,38 | 1,02 |
| 5.722 | 3,00B | 3,31 | 0,97 |

\* La perdida de codigo esta favorecida por el tokenizador: el 36,5% de los tokens de validacion de codigo son whitespace puro (frente al 2,0% en texto), lo que baja el promedio. No es comparable con modelos que usan tokenizadores code-aware. La perdida de texto tampoco es directamente comparable con otros modelos pequenos por la mezcla de datos y el conjunto de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32 los pesos ocupan unos 456 MB (114M × 4 bytes); en bf16 unos 228 MB. El KV cache es minimo por el contexto de 1.024 tokens y las 4 cabezas KV.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el modelo se entreno en una RTX 5060 Laptop de 8 GB, por lo que GPUs como RTX 3060, RTX 4060, RTX 4090 o A100 lo ejecutan sin problema.
- Cabe en cualquier GPU consumer, incluidas integradas con suficiente memoria compartida, y en CPU.
- Opciones de despliegue: no es un modelo `transformers` (no hay clase `AutoModel`); se carga con `modeling_quipu.py` incluido en el repo, que requiere `torch`, `safetensors`, `tiktoken` y `huggingface_hub`. No se documenta soporte oficial para vLLM, llama.cpp, Ollama ni TGI; al no haber pesos GGUF publicados, habria que convertirlos manualmente.
- Latencia y throughput: no se publican mediciones de inferencia. Solo se conoce el throughput de entrenamiento (~18.400 tokens/s en una RTX 5060 Laptop).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| quipu-114m | 114M | 1.024 | Apache-2.0 | Hugging Face, pesos safetensors + codigo propio | Base model, solo ingles, entrenado desde cero en 1 GPU consumer |
| GPT-2 small | 124M | 1.024 | MIT | Muy extendida, integrado en `transformers` | Base model, solo ingles; referencia historica de tamano similar |
| Pythia-160m | 160M | 2.048 | Apache-2.0 | Hugging Face, `transformers` | Suite de checkpoints para investigacion, entrenado con The Pile |
| SmolLM-135M | 135M | 2.048 | Apache-2.0 | Hugging Face, `transformers` | Entrenado con muchos mas tokens (600B), mejor rendimiento esperado |

No se dispone de datos de benchmarks comparativos publicados para quipu-114m, por lo que la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Base model sin instruction tuning, sin safety tuning y sin formato de chat: no sigue instrucciones ni responde preguntas.
- Alucinacion frecuente y segura: el autor documenta ejemplos de prosa fluida con hechos falsos (por ejemplo, atribuir la imprenta a 1848 y a un impresor ficticio).
- Generacion de codigo poco fiable: sintacticamente plausible pero rara vez correcta; con decodificacion greedy degenera en secuencias de espacios por el tokenizador GPT-2 BPE.
- Solo ingles y contexto de 1.024 tokens, insuficiente para tareas de contexto largo.
- Sesgos heredados del texto web de FineWeb-Edu, sin mitigacion.
- La decodificacion greedy tiende a repetirse; el autor recomienda sampling (temperatura 0,8, top-k 50).
- Licencia Apache-2.0 para pesos y codigo, lo que permite uso comercial del modelo; los datos de entrenamiento tienen sus propias licencias (FineWeb-Edu bajo ODC-By 1.0, codigo con licencias MIT, Apache-2.0, BSD, ISC, CC0 y Unlicense).
- No apto para produccion ni para uso como fuente de informacion; su valor es como linea base y registro de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AneekC/quipu-114m
- Pagina del proyecto: https://quipulm.dev
- Codigo fuente: https://github.com/Aneek1/quipu
- Dataset de texto: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de codigo: https://huggingface.co/datasets/codeparrot/github-code-clean
