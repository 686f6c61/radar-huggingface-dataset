# LiamCarter/Llama-3-8B-SliceGPT-20pct-aligned-20261218

## Resumen

Llama-3-8B-SliceGPT-20pct-aligned-20261218 es un checkpoint derivado de meta-llama/Meta-Llama-3-8B al que se ha aplicado una poda estructurada del 20 % mediante el metodo SliceGPT. Lo publica el usuario LiamCarter en Hugging Face y su proposito es ofrecer una version reducida del modelo base de Meta que conserve la mayor parte del comportamiento original con un 20,0050 % menos de parametros (6.423.804.928 parametros restantes). Es relevante porque la poda estructurada de este tipo permite reducir memoria y computo de forma real, sin necesidad de kernels dispersos, algo que interesa a quien despliega modelos de 8B en hardware limitado.

El checkpoint se distribuye como diccionario de estado de SliceGPT junto con un fichero de configuracion de recorte, no como pesos estandar de transformers. La carga requiere reproducir el proceso de SliceGPT con una tasa de dispersión de 0,2881 y un intervalo de redondeo de 8, restaurando las dimensiones recortadas y los atajos residuales a partir de los ficheros adjuntos. El repositorio ocupa 12,8 GB.

No hay informacion publicada sobre datos de entrenamiento adicional, evaluacion ni benchmarks en la model card, por lo que las secciones correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), podado con SliceGPT (poda estructurada) |
| Parametros totales | 6.423.804.928 (reduccion del 20,0050 % respecto a Meta-Llama-3-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha (heredada del modelo base, no confirmada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | Diccionario de estado de SliceGPT (.pt) y configuracion de recorte (.json) |

## Arquitectura y entrenamiento

El modelo parte de Meta-Llama-3-8B, un transformer decoder-only de 8.000 millones de parametros. Sobre esa base se aplica SliceGPT, una tecnica de poda estructurada que elimina filas y columnas de las matrices de pesos tras aplicar transformaciones ortogonales a las activaciones, de modo que la reduccion de dimensiones se puede materializar en tensores densos convencionales. El checkpoint corresponde a la variante "original baseline" con objetivo del 20 %, ajuste nativo `native_ratio=0.2881` e intervalo de redondeo 8.

La carga requiere usar la implementacion de SliceGPT con sparsity 0,2881 y round interval 8, restaurar las dimensiones recortadas y los atajos residuales desde `Meta-Llama-3-8B_0.2881.json`, y cargar `Meta-Llama-3-8B_0.2881.pt`. No se documenta en la informacion proporcionada ningun entrenamiento adicional, ajuste fino, RLHF ni DPO tras la poda; tampoco se detallan los datos de entrenamiento originales de Llama 3 en esta ficha.

## Capacidades

- Generacion de texto autoregresiva heredada de Llama 3 8B (capacidades no verificadas tras la poda).
- Razonamiento y generacion de codigo: capacidades esperables del modelo base, sin evaluacion publicada en esta ficha.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas del modelo base no se detallan aqui).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue en GPU de gama media con restricciones de VRAM: al reducir un 20 % los parametros, el checkpoint permite cargar el modelo en configuraciones donde el 8B original no cabe con la misma cuantizacion, manteniendo la interfaz de Llama 3.
- Investigacion en poda estructurada: sirve como punto de comparacion reproducible para medir el impacto de SliceGPT al 20 % frente al modelo base y a otros niveles de sparsity.
- Evaluacion de degradacion de calidad: util para estudiar como afecta la poda a tareas concretas (razonamiento, codigo, matematicas) si se dispone de un arnes de evaluacion propio.
- Prototipado de asistentes conversacionales en entornos con presupuesto de memoria ajustado, siempre que se valide la calidad tras la poda.
- Base para experimentos de destilacion o ajuste fino posterior sobre un modelo mas pequeno derivado de Llama 3.
- Benchmarking de pipelines de inferencia (vLLM, llama.cpp) comparando el rendimiento del modelo podado frente al original en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 6.423.804.928 parametros, en FP16 rondaria los 12,8 GB de pesos, y en cuantizacion de 4 bits aproximadamente 3,2-4 GB, aunque estos calculos no estan confirmados en la ficha.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; por tamano de parametros seria compatible con GPUs de 16-24 GB en FP16 y con GPUs de 8-12 GB en cuantizacion baja, sujeto a validacion.
- Opciones de despliegue: requiere cargar el checkpoint mediante SliceGPT (state dict + configuracion de recorte); no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-SliceGPT-20pct-aligned-20261218 | 6.423.804.928 | no disponible | no disponible | llama3 | Hugging Face (repo de LiamCarter) |
| meta-llama/Meta-Llama-3-8B | 8.000 millones (aprox.) | no disponible en esta ficha | no disponible | llama3 | Hugging Face (oficial de Meta) |
| Otros checkpoints podados de Llama 3 | no disponible | no disponible | no disponible | llama3 | no disponible |

## Limitaciones y advertencias

- La poda estructurada del 20 % puede degradar el rendimiento en tareas sensibles a la capacidad del modelo; no hay evaluacion publicada que cuantifique esta perdida.
- El checkpoint no se distribuye en formato estandar de transformers: requiere la implementacion de SliceGPT y los ficheros de configuracion de recorte para cargarse correctamente.
- La licencia llama3 impone restricciones de uso comercial y obligaciones de atribucion y politica de uso aceptable; hay que revisar LICENSE, Notice y USE_POLICY.md del repositorio.
- No se documentan idiomas soportados ni longitud de contexto en la ficha; deben verificarse contra el modelo base.
- Riesgo de alucinacion y sesgos: heredados del modelo base, no evaluados en esta version podada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- La model card incluye texto en chino en algunos campos; no afecta a la carga pero conviene tenerlo en cuenta al interpretar metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/LiamCarter/Llama-3-8B-SliceGPT-20pct-aligned-20261218
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Ficheros citados en la model card: `provenance.json`, `SHA256SUMS`, `LICENSE`, `Notice`, `USE_POLICY.md` (dentro del repositorio del checkpoint)
- Paper de SliceGPT: no disponible en la informacion proporcionada
- Blog o repositorio de SliceGPT: no disponible en la informacion proporcionada
