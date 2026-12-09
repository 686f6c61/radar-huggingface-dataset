# gatilin/Qwen4-35B-A3B-URRA

## Resumen

Qwen4-35B-A3B-URRA es un fine-tune experimental del modelo Qwen4-35B-A3B publicado por el usuario gatilin en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversion de arquitectura sin entrenamiento adicional (zero-training) que aplica varias tecnicas de compresion y modificacion estructural sobre los pesos del modelo base de Qwen. El resultado es un modelo que reduce el uso de memoria KV, el numero de expertos activos y el consumo de RAM en tiempo de ejecucion, a costa de una degradacion moderada en algunas metricas.

La propuesta tecnica combina cinco intervenciones: una auditoria geometrica denominada ConeFisher sobre las capas de atencion dispersa (QSA), la conversion del 50% de esas capas a sliding-window attention con ventana de 128 tokens y 4 tokens sink, el bucleo de tres capas GatedDeltaNet con Hyper-Connections de 4 flujos, la compresion del Top-K de expertos activos de 8 a 6, y un cargador streaming INT8 con mmap para reducir la RAM necesaria de 113,6 GB a 37,93 GB.

El modelo es relevante como experimento de investigacion sobre eficiencia en arquitecturas MoE hibridas con atencion lineal y dispersa, pero su adopcion en produccion es cuestionable: solo 6 descargas, 0 likes, sin datos de idiomas declarados y con una model card que mezcla notacion matematica con resultados de benchmarks medidos en un Apple M3 Max en lugar de GPUs de datacenter. Los parametros reales en safetensors ascienden a 56.823.261.843, muy por encima de los 35B que sugiere el nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con Qwen Sparse Attention (QSA), GatedDeltaNet y sliding-window attention; modificado con looped-transformer y Hyper-Connections |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre indica 35B |
| Parametros activos | no disponible (el nombre indica A3B, ~3B activos; la model card menciona Top-K de expertos reducido de 8 a 6) |
| Longitud de contexto | hasta 1M tokens (se menciona en la tabla de benchmarks con "1M KV+State") |
| Tipos de cuantizacion | GGUF disponible en repositorio separado; INT8 para el cargador MoE streaming; pesos base en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura MoE que combina capas de atencion dispersa Qwen Sparse Attention (QSA) con capas GatedDeltaNet (atencion lineal con estado recurrente). Sobre esa base, el autor aplica intervenciones sin entrenamiento adicional. La primera es una "auditoria geometrica ConeFisher 50D→10D" sobre las 10 capas QSA, que segun la model card verifica una singularidad de cono de rango 10/50 y un "curvature cliff" de 17,2x. A partir de esa auditoria, convierte las 5 capas de menor curvatura (indices 7, 15, 19, 27, 35) a sliding-window attention con ventana de 128 tokens y 4 tokens sink, protegiendo las 5 de mayor curvatura (3, 11, 23, 31, 39). Esto reduce el KV global de 20,51 GB a 10,27 GB a 1M de contexto.

La segunda intervencion envuelve tres capas GatedDeltaNet consecutivas (L16-L18) en Hyper-Connections de 4 flujos de 8192 dimensiones, con un factor de repeticion R=2 o R=4, sin anadir KV cache extra. La tercera reduce el numero de expertos activos por token de 8 a 6, un 25% menos de expertos enrutados, fijado en config.json. La cuarta implementa un cargador streaming INT8 con mmap que reduce la RAM de ejecucion local de 113,6 GB a 37,93 GB. No se especifica el volumen de tokens de entrenamiento porque no hay entrenamiento: todas las modificaciones son estructurales o de configuracion sobre pesos preexistentes.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento image-text-to-text, segun los tags del repositorio (capacidad multimodal heredada del base).
- Razonamiento matematico y logico: la model card reporta mejoras de hasta +16,66 puntos en la categoria "Math & Logic" con la variante MoE Top-6.
- Soporte de contexto largo: la tabla de benchmarks incluye evaluacion con Passkey a T=1024 y estado KV a 1M de contexto.
- Capacidad de procesamiento de entrada multimodal (imagenes y texto) por herencia del modelo base.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta declarado.

## Casos de uso

- Investigacion sobre eficiencia de atencion: el modelo sirve como banco de pruebas para estudiar el impacto de convertir capas QSA a sliding-window attention en la calidad de salida, con metricas de perplejidad y retencion de benchmarks en la model card.
- Despliegue con restricciones severas de RAM: el cargador streaming INT8 con mmap permite ejecutar un modelo de 113,6 GB en un entorno con 37,93 GB de RAM, util para estaciones de trabajo o servidores con memoria limitada.
- Evaluacion de compresion MoE: la reduccion de Top-K de 8 a 6 expertos permite medir empiricamente el trade-off entre velocidad de inferencia y calidad en tareas de razonamiento, con datos de referencia en la model card.
- Procesamiento de documentos largos con contexto de hasta 1M tokens: la reduccion del KV cache a 10,27 GB facilita manejar entradas muy largas en hardware de gama alta, aunque con perdida de rendimiento en Passkey (75% frente a 100% del baseline).
- Prototipado de arquitecturas hibridas: el bucleo de capas GatedDeltaNet con Hyper-Connections sirve para experimentar con tecnicas de looped-transformer sin reentrenar.
- Benchmarking comparativo de tecnicas de eficiencia: util como referencia para comparar contra el modelo base Qwen4-35B-A3B en tareas de razonamiento y modelado de lenguaje (WT103, PTB).

## Benchmarks y rendimiento

Resultados reportados en la model card, medidos en Apple M3 Max, zero-shot, 112 items de razonamiento y Passkey a T=512/1024:

| Variante | WT103 T=256 | WT103 T=512 | PTB OOD | Precision all-112 (retencion) | Math & Logic | McNemar p | Passkey T=1024 | KV+State a 1M |
|---|---|---|---|---|---|---|---|---|
| Baseline (top_k=8, 10 QSA completas) | 4,079 | 3,128 | 21,272 | 75,89% (100,0%) | 66,67% | 1,0000 | 100,0% | 20,51 GB |
| URRA-Looped L16-18 (R=2) | 4,078 | 3,162 | 21,330 | 75,89% (100,0%) | 75,00% (+8,33) | 1,0000 | 100,0% | 20,51 GB (+0 MB) |
| URRA-Looped L16-18 (R=4) | 4,020 | 3,224 | 20,900 | 75,00% (98,8%) | 75,00% (+8,33) | 1,0000 | 100,0% | 20,51 GB (+0 MB) |
| ConeFisher-SWA-5 (-50% KV) | 4,014 | 3,136 | 21,776 | 75,00% (98,8%, 111/112 empates) | 66,67% | 1,0000 | 75% (95% tok) | 10,27 GB |
| MoE Top-6 (-25% expertos) | 4,586 | 3,558 | 23,755 | 72,32% (95,3%) | 83,33% (+16,66) | 0,3877 | 100,0% | 20,51 GB |
| URRA compuesto (CF-SWA-5+MoE6+Loop R2) | 4,621 | 3,456 | 23,964 | 73,21% (96,5%) | 75,00% (+8,33) | 0,5811 | 75% (95% tok) | 10,27 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas de la tabla son de modelado de lenguaje (perplejidad en WikiText-103 y Penn Treebank) y de un conjunto propio de 112 items de razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. El modelo completo en BF16 ocupa 113,7 GB en disco; con el cargador streaming INT8 la RAM requerida baja a 37,93 GB. El KV cache a 1M de contexto es de 10,27 GB en la variante ConeFisher-SWA-5.
- GPU recomendadas: no especificadas en la informacion. Por tamano, un modelo de 56,8B parametros en BF16 requiere GPUs con 80 GB o multiples GPUs (A100 80GB, H100 80GB). La reduccion a INT8 con streaming podria permitir GPUs de 48 GB.
- Cabe en consumer GPU: no en el rango RTX 4090 (24 GB) con precision completa. Con cuantizacion GGUF agresiva (Q4) y el repositorio GGUF separado, podria ser viable en GPUs de 24-32 GB, aunque no hay datos confirmados.
- Opciones de despliegue: transformers (libreria declarada); se requiere `load_urra.py` y `urra_config.json` para cargar las modificaciones estructurales. Compatible con endpoints segun el tag `endpoints_compatible`. vLLM, llama.cpp, Ollama y TGI no estan confirmados.
- Latencia y throughput: no disponibles. Los benchmarks se midieron en Apple M3 Max, no en GPU, por lo que no hay cifras de throughput en hardware de datacenter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-URRA | 56,8B totales (A3B activos) | 1M | apache-2.0 | Hugging Face (6 descargas) | Fine-tune experimental con compresion KV y MoE |
| Qwen4-35B-A3B (base) | 35B nominales | no disponible | apache-2.0 | Hugging Face | Modelo original de Qwen; referencia de calidad |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con modelos de terceros de la misma categoria y tamano.

## Limitaciones y advertencias

- Modelo experimental con 6 descargas y 0 likes: no ha pasado por validacion comunitaria ni revision por pares.
- La model card mezcla notacion matematica no estandar ("ConeFisher 50D→10D", "curvature cliff") sin referencias a papers, lo que dificulta verificar las afirmaciones.
- Los benchmarks se midieron en Apple M3 Max, no en GPU, y sobre un conjunto propio de 112 items, no en benchmarks estandar (MMLU, HumanEval, GSM8K).
- La variante compuesta degrada la perplejidad de 4,079 a 4,621 en WT103 T=256 y de 3,128 a 3,456 en T=512 respecto al baseline.
- El Passkey a T=1024 cae del 100% al 75% en las variantes con ConeFisher-SWA-5, lo que indica perdida de recuperacion en contexto largo.
- La precision en el conjunto de 112 items baja del 75,89% al 73,21% en la variante compuesta (retencion del 96,5%).
- No se declaran idiomas soportados, lo que impide evaluar cobertura multilingue.
- No hay informacion sobre sesgos, alineacion, RLHF o filtros de seguridad; el modelo base Qwen4-35B-A3B podria tener sus propias limitaciones no documentadas aqui.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y las tecnicas aplicadas podrian estar sujetas a condiciones adicionales no detalladas.
- El modelo requiere scripts de carga personalizados (`load_urra.py`, `urra_config.json`); no es plug-and-play con transformers estandar.
- Riesgo de alucinacion: no cuantificado; al ser un fine-tune sin entrenamiento adicional, hereda el comportamiento del base, pero las modificaciones estructurales podrian alterar la coherencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gatilin/Qwen4-35B-A3B-URRA
- Repositorio GGUF: https://huggingface.co/gatilin/Qwen4-35B-A3B-URRA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Script de carga: `load_urra.py` (incluido en el repositorio)
- Configuracion: `urra_config.json` (incluido en el repositorio)
