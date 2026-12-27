# dmztheone/transformer-forge-gpt2-mini

## Resumen

Transformer Forge · GPT-2 Mini es un modelo de lenguaje pequeno de tipo decoder-only, desarrollado por dmztheone dentro del proyecto educativo Transformer Forge. No es un modelo pensado para produccion, sino un banco de pruebas reproducible para estudiar decisiones de arquitectura en transformers: normalizacion pre-norm frente a post-norm, inicializacion de las proyecciones residuales y uso de posiciones rotatorias (RoPE) frente a posiciones aprendidas.

El modelo tiene 2.692.736 parametros en FP32, dos bloques pre-norm con cuatro cabezas cada uno, anchura 64, una capa feed-forward GELU de 256 canales y una ventana de contexto de solo 32 tokens. Se publican cuatro checkpoints equivalentes: variantes Python y Rust, cada una con posiciones aprendidas y con posiciones rotatorias. Su interes actual es metodologico: permite comparar dos implementaciones del mismo entrenamiento (Python y Rust) y medir el efecto de cambios arquitectonicos con un presupuesto de calculo minimo.

Los checkpoints se entrenaron desde cero durante 400 pasos de Adam, con 51.200 objetivos de exposicion total por ejecucion. El propio autor advierte de que el texto generado presenta repeticiones frecuentes y resultados poco fiables, y que para el experimento de continuacion sobre cuatro fuentes debe usarse el modelo GPT-1 mas entrenado del mismo proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-norm, con cabeza de prediccion atada a los embeddings |
| Parametros totales | 2.692.736 (FP32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (10,77 MB por checkpoint) |

## Arquitectura y entrenamiento

La arquitectura sigue la referencia del articulo de GPT-2: dos bloques decoder con normalizacion previa al mecanismo de atencion y al feed-forward, cuatro cabezas de atencion, dimension de modelo 64, capa feed-forward GELU de 256 canales y una LayerNorm final. Los pesos de salida estan atados a los embeddings de tokens. Las proyecciones residuales de salida se inicializan con desviacion estandar 0,01. La variante rotatoria elimina la tabla de posiciones aprendidas y rota canales adyacentes de queries y keys. Se conserva el vocabulario BPE de GPT-1; los checkpoints originales de GPT-2 y sus identificadores de token son incompatibles.

El entrenamiento es extremadamente corto y controlado: cada ejecucion parte de cero con semilla 73, batch de 4, dropout 0,1 y 400 actualizaciones de Adam, con warmup de cinco pasos hasta una tasa de aprendizaje de 0,001 y decaimiento coseno. Los datasets declarados en la model card son TinyStories, Wikipedia, English-PD y FineWeb-Edu, aunque la model card no detalla la mezcla exacta ni el numero de tokens. Se comparan seis configuraciones (post-norm, pre-norm, escalado residual, posiciones rotatorias, bucle de bloques y curriculum de ordenacion) en doce ejecuciones, con un tiempo total de 16 minutos y 7 segundos de CPU.

## Capacidades

- Generacion de texto autoregresiva en ingles a partir de un prompt, con continuaciones de hasta 16 tokens en los ejemplos documentados.
- Continuacion de texto como tarefa principal, con calidad limitada tras solo 400 pasos de entrenamiento.
- Experimentacion comparativa de arquitectura: permite medir el efecto de pre-norm, escalado residual, posiciones rotatorias y repeticion de bloques.
- Verificacion cruzada de implementaciones: los backend Python y Rust produjeron 597 de 600 continuaciones identicas en la muestra evaluada.
- Sin soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidades multilingues no disponibles: solo ingles.
- Capacidad especial: tarea sintetica de ordenacion incluida en el curriculum, con 51,17% de acierto y solo 3 de 128 pares invertidos resueltos.

## Casos de uso

- Estudio didactico de normalizacion: el modelo permite comparar post-norm y pre-norm con el mismo presupuesto de calculo y observe diferencias de perdida de test (7,321 frente a 7,218).
- Validacion de implementaciones en dos lenguajes: sirve para comprobar que un backend Rust reproduce fielmente la inferencia de un backend Python, con 597 de 600 continuaciones coincidentes.
- Investigacion sobre codificacion posicional: las variantes con RoPE y con posiciones aprendidas permiten medir el impacto de la codificacion posicional en un entorno controlado, con la variante rotary-rust como menor perdida de validacion (7,323).
- Docencia de entrenamiento desde cero: con 2,7 millones de parametros y 16 minutos de CPU total, es viable ejecutar el ciclo completo en un portatil para demonstrar el pipeline de entrenamiento.
- Pruebas de infraestructura de inferencia: el formato safetensors de 10,77 MB y el cargador con verificacion SHA-256 permiten probar pipelines de carga, checksums y descarga sin coste de GPU.
- Evaluacion de inicializacion residual: comparar el control (7,226) con la linea base pre-norm (7,218) ilustra como el escalado de inicializacion afecta a la convergencia en modelos pequenos.
- Generacion de continuaciones muy cortas en demostraciones interactivas: el playground del proyecto permite transmitir tokens en vivo desde el navegador.

## Benchmarks y rendimiento

| Ejecucion | Val | Test | Top-1 | P95 generacion | Ordering | Both |
|---|---:|---:|---:|---:|---:|---:|
| postnorm-python | 7,432 | 7,321 | 5,44% | 147,7 ms | no disponible | no disponible |
| prenorm (control) | no disponible | 7,218 | no disponible | no disponible | no disponible | no disponible |
| control con escalado residual | no disponible | 7,226 | no disponible | no disponible | no disponible | no disponible |
| rotary (mejor test) | no disponible | 7,185 | no disponible | no disponible | no disponible | no disponible |
| segunda pasada | no disponible | 7,200 | 6,88% | no disponible | 51,17% | 3 de 128 |
| rotary-rust | 7,323 | no disponible | no disponible | no disponible | no disponible | no disponible |

Datos adicionales de la model card: la ejecucion inicial de GPT-1 obtuvo 7,321 de perdida de test; la diferencia maxima de perdida entre Python y Rust fue de 0,0000141 o menos; las mediciones son de una sola prueba bajo carga variable de CPU y cada P95 cubre 100 peticiones con 16 tokens. No se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en FP32 (2,69 millones de parametros, aproximadamente 10,8 MB de pesos mas estado de inferencia y tokenizador). Cabe en cualquier GPU consumer, incluso en iGPU.
- GPU recomendadas: no requiere GPU; el proyecto mide ejecuciones en CPU. Cualquier RTX o A100 esta sobredimensionada para este modelo.
- Despliegue: el proyecto proporciona su propio cargador (`python -m gpt.generate hf:<checkpoint>`) y un backend Rust compilado con cargo. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y los nombres de tensor y el tokenizador son especificos de Forge.
- Latencia: P95 de 147,7 ms para 100 peticiones en caliente generando 16 tokens en el backend Python, medido en CPU bajo carga variable.
- Entrenamiento: 16 minutos y 7 segundos de tiempo total de worker en CPU para doce ejecuciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---:|---|---|
| Transformer Forge GPT-2 Mini | 2,69 M | 32 | no disponible | Hugging Face, 4 checkpoints | Objetivo educativo; 400 pasos de entrenamiento |
| Transformer Forge GPT-1 2.7M | 2,7 M | no disponible | no disponible | Hugging Face | Recomendado por el autor para el experimento de cuatro fuentes |
| GPT-2 original (117M) | 117 M | 1024 | no disponible | Hugging Face | Incompatible con los IDs de token de Forge |

## Limitaciones y advertencias

- El propio autor advierte de repeticiones frecuentes y texto poco fiable tras solo 400 pasos de entrenamiento.
- Perdida de test de 7,185-7,321 y precision top-1 de en torno al 5-7%: el modelo no produce texto coherente de forma general.
- Contexto de solo 32 tokens, muy inferior al de cualquier modelo utilizable en produccion.
- Solo ingles; sin capacidades multilingues documentadas.
- La licencia no esta disponible, por lo que no se puede asumir uso comercial sin contactar con el autor.
- Los datasets declarados incluyen fuentes como Wikipedia y FineWeb-Edu, pero no se documenta la mezcla ni posibles sesgos heredados de esos corpus.
- Riesgo alto de alucinacion y de derivas repetitivas por el escaso entrenamiento.
- Incompatibilidad con checkpoints y tokenizadores originales de GPT-2: requiere el cargador especifico del proyecto.
- Las mediciones son de una sola prueba bajo carga variable de CPU, por lo que no deben interpretarse como cifras estables de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/dmztheone/transformer-forge-gpt2-mini
- Repositorio de codigo Python y Rust: https://github.com/dmoliveira/transformer-forge-llms-from-scratch
- Documentacion de arquitectura: https://dmoliveira.github.io/transformer-forge-llms-from-scratch/#gpt2
- Comparativa interactiva de benchmarks: https://dmoliveira.github.io/transformer-forge-llms-from-scratch/benchmarks.html?experiment=paired-004
- Playground online: https://dmoliveira.github.io/transformer-forge-llms-from-scratch/playground.html?model=gpt2-python
- Metricas y configuracion (paired-004.json): https://huggingface.co/dmztheone/transformer-forge-gpt2-mini/resolve/main/paired-004.json?download=true
- Sumas de verificacion SHA-256: https://huggingface.co/dmztheone/transformer-forge-gpt2-mini/resolve/main/SHA256SUMS
- Articulo de GPT-2: https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf
- Modelo GPT-1 2.7M del mismo proyecto: https://huggingface.co/dmztheone/transformer-forge-gpt1-2.7m
