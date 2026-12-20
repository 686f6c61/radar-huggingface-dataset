# harsimran2004/whetstone-124m-continued-4b

## Resumen

Whetstone-124M Continued Pretraining (4B) es un modelo de lenguaje base de 123.694.080 parámetros desarrollado por el usuario harsimran2004. Se trata de un checkpoint obtenido mediante preentrenamiento continuado de Whetstone-124M-Base, un modelo previo entrenado con 2,5B de tokens, al que se han añadido 4,0B de tokens adicionales en una mezcla de texto educativo, código, matemáticas y PDF técnicos.

El modelo emplea una arquitectura transformer decoder-only estándar compatible con `LlamaForCausalLM` (RMSNorm pre-norm, SwiGLU, RoPE, sin sesgos y embeddings atados), con 14 capas, dimensión 768 y 12 cabezas de atención completa. Su ventana de contexto es de 2.048 tokens y su vocabulario de 32.007 tokens incluye tokens especiales de chat y etiquetas think, aunque el modelo no ha recibido ajuste de instrucciones ni entrenamiento de seguridad.

Su relevancia es principalmente investigadora: sirve como banco de pruebas para experimentos de preentrenamiento de modelos pequeños, estudios de escalado y fine-tuning, y permite comparar recetas de continuación de entrenamiento con un coste computacional muy bajo (una única A100 spot). No está pensado para uso en producción conversacional ni para responder preguntas factuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`LlamaForCausalLM`): RMSNorm pre-norm, SwiGLU, RoPE, sin sesgos, embeddings atados |
| Parametros totales | 123.694.080 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible en la model card; al ser pesos float32 en safetensors, admite cuantizacion estándar (GGUF, bitsandbytes, GPTQ, AWQ) mediante herramientas externas |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` en float32 (tamaño del repo: 0,5 GB) |

Otros datos técnicos: 14 capas, ancho 768, 12 cabezas (dimensión de cabeza 64, atención multi-cabeza completa), tamaño oculto del MLP 2.048, RoPE theta 10.000, vocabulario de 32.007 tokens (32.000 BPE a nivel de byte más `<bos>` 32000, `<eos>` 32001, `<pad>` 32002, `im_start` 32003, `im_end` 32004, etiquetas think 32005 y 32006).

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 123,7M de parámetros, sin mecanismos de atención lineal, mezcla de expertos ni decodificación especulativa. La arquitectura es idéntica a la del baseline Whetstone-124M-Base y no se modificó el tokenizador.

El baseline se entrenó con 2,5B de tokens. Este checkpoint se inicializó desde el paso 4.750 del baseline y se entrenó con 4,0B de tokens adicionales extraídos de 4,13B de tokens empaquetados. La mezcla de continuación fue: FineWeb-Edu (55%), github-code-clean con subconjunto permisivo MIT/Apache-2.0/BSD/ISC/CC0/Unlicense (20%), OpenWebMath (15%) y FinePDFs-edu filtrado por palabras clave en inglés (10%). Los documentos nuevos se deduplicaron contra el corpus original y entre sí. El entrenamiento usó AdamW (betas 0,9 y 0,95, weight decay 0,1, clipping de gradiente 1,0), precisión mixta bf16, tamaño de lote de 524.288 tokens y una única GPU A100 spot. El learning rate hizo warmup durante 200 pasos hasta 3e-4 y decayó de forma coseno hasta 3e-5. La ejecución se interrumpió por disco lleno cerca del paso 5.090, se reanudó desde el paso 5.088 y terminó en el paso 7.632. No hubo RLHF, DPO ni ajuste de instrucciones.

## Capacidades

- Generación de texto autoregresiva en inglés como predictor de siguiente token.
- Modelado de lenguaje y continuación de documentos; los documentos se separaron con `<eos>` (id 32001) y no se usó `<bos>`.
- Exposición de tokens especiales de chat (`im_start`, `im_end`) y etiquetas think en el vocabulario, aunque el modelo no está ajustado para seguirlos como instrucciones.
- Capacidad básica de código y matemáticas derivada de la mezcla de entrenamiento (20% código, 15% OpenWebMath), medida únicamente por pérdida en los conjuntos de validación.
- No dispone de tool calling, function calling, soporte de agentes, razonamiento multi-paso entrenado, visión, audio ni capacidades multilingües más allá del inglés.
- No es un modelo instructivo ni conversacional: no sigue instrucciones ni aplica filtros de seguridad.

## Casos de uso

- Investigación sobre preentrenamiento de modelos pequeños: el checkpoint permite reproducir y comparar recetas de continuación (mezcla de datos, learning rate, pasos) con un coste de una sola A100, sirviendo como referencia para estudios de escalado.
- Fine-tuning supervisado para tareas específicas del inglés: al ser un modelo base limpio y con licencia Apache-2.0, es adecuado como punto de partida para SFT en clasificación, resumen o generación de texto de dominio acotado.
- Experimentos de destilación y compresión: su tamaño de 124M lo hace manejable para probar técnicas de cuantizacion, poda o destilación desde modelos mayores y medir el impacto en perplejidad.
- Evaluación de pipelines de inferencia: sirve para validar integraciones con transformers, text-generation-inference o llama.cpp (tras conversión a GGUF) en entornos de desarrollo antes de pasar a modelos mayores.
- Análisis de contaminación y decontaminación de datasets: el autor documenta un escaneo de solapamientos verbatim de 13 palabras con conjuntos de test (0,4% en HellaSwag y ARC-Easy, 0,5% en PIQA, 6,7% en ARC-Challenge), lo que lo convierte en un caso de estudio metodológico.
- Generación de texto exploratoria en entornos educativos: para demostrar cómo un modelo base produce texto fluido pero poco fiable, útil en docencias sobre limitaciones de los LLM.
- Benchmarking de hardware y latencia: con 124M de parámetros en float32 (unos 0,5 GB), permite medir throughput y latencia en GPUs de consumo y comparar configuraciones de cuantizacion.

## Benchmarks y rendimiento

Evaluación de pérdida (nats/token, menor es mejor) en conjuntos held-out:

| Medida | Baseline | Continued |
|---|---:|---:|
| Original held-out (11.278 filas) | 1,6629 | 1,6198 |
| New-mix held-out (7.308 filas) | 1,8141 | 1,6917 |
| FineWeb-Edu | 1,963 | 1,846 |
| Code | 1,225 | 1,131 |
| OpenWebMath | 2,030 | 1,902 |
| Technical PDFs | 1,893 | 1,708 |

Evaluación zero-shot (log-likelihood de finales de respuesta):

| Modelo | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | Media |
|---|---:|---:|---:|---:|---:|
| Whetstone-124M baseline | 29,3 | 44,0 | 24,3 | 59,8 | 39,4 |
| Whetstone-124M continued | 30,6 | 49,0 | 24,5 | 60,0 | 41,0 |
| GPT-2 124M | 31,4 | 43,9 | 22,8 | 63,1 | 40,3 |

Errores estándar aproximados: 0,4 / 1,0 / 1,2 / 1,1 puntos respectivamente. El modelo continuado queda 9,5 puntos por debajo de SmolLM-135M en la media de estas cuatro tareas. No hay benchmark de código ni de conocimiento/QA.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, aproximadamente 0,5 GB de pesos más overhead de activaciones y KV cache; en cuantizacion de 8 bits, en torno a 0,15-0,2 GB; en 4 bits, menos de 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en A100, H100, RTX 4090, RTX 3090, RTX 3060 e incluso GPUs de gama baja.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna (incluso integradas con suficiente memoria compartida) y en CPU.
- Opciones de despliegue: `transformers` (compatible con `LlamaForCausalLM` sin `trust_remote_code`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles, y conversión a GGUF para llama.cpp, Ollama o LM Studio.
- Latencia y throughput: no se han publicado mediciones en la información disponible. Dado el tamaño (124M) y el contexto de 2.048 tokens, se espera throughput alto en GPU de consumo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media 4 tareas | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Whetstone-124M continued | 123,7M | 2.048 | 41,0 | Apache-2.0 | Hugging Face |
| Whetstone-124M baseline | 123,7M | 2.048 | 39,4 | Apache-2.0 | Hugging Face |
| GPT-2 124M | 124M | 1.024 | 40,3 | MIT (según publicación original) | Hugging Face |
| SmolLM-135M | 135M | No disponible en la información | 50,5 (implícito, 9,5 puntos por encima) | Apache-2.0 (según publicación original) | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros modelos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- No está ajustado a instrucciones ni entrenado en seguridad: no debe usarse en chat, respuesta factual ni aplicaciones donde un texto erróneo pueda causar daño.
- Riesgo alto de alucinación: puede generar falsedades fluidas y código incorrecto.
- Solo inglés y sesgo hacia texto web; no cubre otros idiomas ni dominios especializados.
- Resultados de un único entrenamiento y una única semilla; las diferencias cercanas al error estándar (0,4-1,2 puntos) son inciertas.
- No hay benchmark de código ni de conocimiento/QA; la evaluación se limita a pérdida y cuatro tareas de sentido común.
- Contaminación detectada: solapamientos verbatim de 13 palabras con conjuntos de test, incluido un 6,7% de ARC-Challenge (78 ítems) procedente de una página de OpenWebMath; al eliminarlos, ninguna ganancia cambia más de 0,1 puntos. La detección solo cubre solapamiento verbatim, no paráfrasis ni traducciones.
- Restricciones de datos: no se usó StarCoderData; las licencias por fichero de código no pueden auditarse tras el filtro permisivo; el texto derivado de PDF es ODC-By pero los documentos originales conservan sus derechos de autor.
- Licencia Apache-2.0 permite uso comercial, pero las limitaciones de calidad y fiabilidad desaconsejan su uso en producción sin fine-tuning y evaluación adicionales.
- El tokenizador no añade token BOS; para comportamiento de texto de corpus con cadenas de tokens especiales dentro de un documento, debe cargarse con `split_special_tokens=True`.

## Enlaces

- Hugging Face: https://huggingface.co/harsimran2004/whetstone-124m-continued-4b
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
