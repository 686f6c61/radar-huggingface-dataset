# At1uri/sparse-autoencoder-superposition-engine

## Resumen

El modelo `At1uri/sparse-autoencoder-superposition-engine` es un autoencoder disperso (SAE) de tipo Top-K, sobredimensionado, desarrollado por Ramprasad Atluri bajo el alias `At1uri`. No es un modelo generativo de lenguaje, sino una herramienta de investigación en interpretabilidad mecanicista: su función es descomponer activaciones densas y polisemánticas de una red neuronal en un diccionario disperso de latentes monosemánticos. Concretamente, proyecta un cuello de botella de dimensión 32 hacia un espacio sobredimensionado de 128 latentes (factor de expansión 4x) imponiendo una dispersión exacta de como máximo K=2 latentes activos por muestra.

El modelo aborda el problema de la superposición, el fenómeno por el cual las redes neuronales almacenan más conceptos que dimensiones disponibles mediante geometría casi ortogonal (Equiangular Tight Frame, ETF). El SAE intenta separar esas activaciones superpuestas en características interpretables e independientes, siguiendo la línea de trabajos como Bricken et al. (Anthropic, 2023) y Gao et al. (OpenAI, 2024).

Es relevante por su carácter de utilidad de investigación reproducible: incluye métricas verificables de reconstrucción (R² = 0.9249), dispersión media (L0 = 1.87) y fidelidad de descomposición (MMCS = 0.9976). Su tamaño es mínimo (12.448 parámetros en safetensors) y su licencia MIT permite uso libre, incluido comercial, aunque su aplicación es exclusivamente analítica, no de despliegue en producción como modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder disperso Top-K (Top-K Sparse Autoencoder, SAE) sobredimensionado |
| Parametros totales | 12.448 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF/cuantizadas publicadas) |
| Idiomas soportados | No disponible (no procesa lenguaje natural; opera sobre vectores de activacion) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) |

Dimensiones internas declaradas en la model card: `d_model = 32`, `n_latents = 128` (factor de expansion 4x), `K = 2`, error de norma unitaria del decodificador `2.17e-08`, MSE de reconstruccion `3.85e-03`.

## Arquitectura y entrenamiento

La arquitectura es un autoencoder disperso Top-K con decodificador de atomos de norma unitaria. La codificacion se define como `z = TopK(ReLU(W_enc (h - b_dec) + b_enc), K)` y la reconstruccion como `h_hat = W_dec^T z + b_dec`, con la restriccion de que cada columna del decodificador tenga norma L2 igual a 1. El codificador mapea de 32 a 128 dimensiones y el decodificador vuelve de 128 a 32. La dispersion es exacta por construccion (Top-K), no aproximada mediante penalizacion L1, lo que garantiza un limite duro de `L0 <= 2`.

El modelo esta disenado para disentanglar activaciones superpuestas que siguen geometria ETF, es decir, conceptos almacenados de forma casi ortogonal en cuellos de botella de baja dimension. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). Tampoco se especifica el procedimiento de optimizacion ni el numero de pasos. La innovacion tecnica destacable es la combinacion de Top-K con normalizacion unitaria del decodificador y la evaluacion mediante MMCS (Mean Max Cosine Similarity) para medir la fidelidad de la descomposicion monosemantica.

## Capacidades

- Descomposicion de activaciones densas en latentes dispersos monosemanticos con limite exacto de K=2 activos.
- Reconstruccion de activaciones de entrada con R² = 0.9249 y MSE = 3.85e-03.
- Identificacion de indices de latentes activos y sus magnitudes a partir de una activacion de entrada.
- Recuperacion de caracteristicas de verdad fundamental (ground truth) en escenarios controlados de superposicion.
- Analisis de geometria ETF y separacion de conceptos casi ortogonales en cuellos de botella de 32 dimensiones.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision ni audio.
- Uso como componente de analisis en pipelines de interpretabilidad mecanicista sobre activaciones de otras redes.

## Casos de uso

- Analisis de interpretabilidad en modelos pequenos: usar el SAE para descomponer las activaciones de un cuello de botella de 32 dimensiones de una red auxiliar y estudiar que conceptos se almacenan de forma superpuesta, aprovechando la dispersion exacta K=2.
- Validacion de hipotesis de superposicion: generar activaciones sinteticas a partir de caracteristicas de verdad fundamental y comprobar si el SAE recupera los indices correctos, gracias a la metrica MMCS de 0.9976.
- Docencia e investigacion reproducible: servir como ejemplo minimo (12.448 parametros) de SAE Top-K para cursos de interpretabilidad, con licencia MIT y pesos en safetensors de facil carga.
- Benchmarking de metodos de disentanglamiento: emplear el modelo como linea base en el dataset `At1uri/superposition-monosemantic-benchmarks` para comparar nuevas tecnicas de dictionary learning.
- Prototipado de pipelines de monosemanticidad: integrar el SAE como primer paso en un flujo que detecte caracteristicas interpretables antes de escalar a modelos mayores con SAEs de mayor dimension.
- Estudio de geometria ETF: analizar como la restriccion de norma unitaria del decodificador (error 2.17e-08) afecta a la separacion de conceptos casi ortogonales en espacios de baja dimension.
- Auditoria de representaciones internas: inspeccionar que combinaciones de como maximo dos latentes explican una activacion dada, util para diagnosticar colapso de caracteristicas en redes pequenas.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Tarea / dataset | Valor |
|---|---|---|
| Mean Max Cosine Similarity (MMCS) | Superposition Dictionary Disentanglement / `At1uri/superposition-monosemantic-benchmarks` | 0.9976 |
| Explained Variance (R²) | Superposition Dictionary Disentanglement / `At1uri/superposition-monosemantic-benchmarks` | 0.9249 |
| Mean L0 Active Latents | Superposition Dictionary Disentanglement / `At1uri/superposition-monosemantic-benchmarks` | 1.87 |
| Activation Reconstruction MSE | Declarado en model card | 3.85e-03 |
| Decoder Unit-Norm Error | Declarado en model card | 2.17e-08 |

No se han publicado resultados comparativos con otros SAE en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; el modelo tiene 12.448 parametros y el repositorio ocupa 0.0 GB.
- GPU recomendadas: cualquiera, incluida CPU. No requiere GPU dedicada; una RTX 4090, A100 o H100 estan sobredimensionadas para este modelo.
- Cabe en cualquier GPU consumer, e incluso en entornos sin GPU.
- Opciones de despliegue: carga directa con `safetensors` y NumPy segun el quickstart de la model card (`SparseAutoencoder.from_pretrained(".")`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles de forma oficial; por el tamano (12.448 parametros) la inferencia es practicamente instantanea en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `At1uri/sparse-autoencoder-superposition-engine` | 12.448 | No aplica | SAE Top-K, d=32, n=128, K=2 | MIT | Hugging Face |
| SAE de Anthropic (Bricken et al., 2023) | No disponible | No aplica | SAE sobre activaciones de modelos grandes | No disponible | Referencia en paper |
| SAE de OpenAI (Gao et al., 2024) | No disponible | No disponible | SAE Top-K escalable | No disponible | Referencia en paper |

No se dispone de datos numericos comparables de parametros, contexto ni rendimiento de las alternativas en la informacion proporcionada; la comparativa se limita a la referencia bibliografica citada por el autor.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas ni procesa lenguaje natural. Cualquier uso como chatbot o asistente es inviable.
- Dominio muy restringido: solo opera sobre activaciones de 32 dimensiones con hasta 2 conceptos superpuestos; no escala directamente a cuellos de botella mayores sin reentrenamiento.
- Metricas no verificadas: los valores de MMCS, R² y L0 estan declarados por el autor con `verified: false` en el model-index.
- Sesgos conocidos: no disponibles; al no entrenarse con texto, no aplican sesgos linguisticos, pero el dataset sintetico de evaluacion podria introducir sesgos de seleccion no documentados.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la interpretacion de latentes activos puede inducir a conclusiones erroneas si se asume monosemanticidad perfecta.
- Limitaciones de contexto o idioma: no disponibles porque no procesa secuencias ni idiomas.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales.
- Caveat para produccion: el modelo esta pensado para investigacion; su integracion en produccion requeriria validacion adicional y no sustituye a herramientas de interpretabilidad mas maduras.
- Dependencia de la implementacion: el quickstart asume un modulo `sae_model` no incluido en el repositorio de pesos, lo que puede complicar la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/At1uri/sparse-autoencoder-superposition-engine
- Dataset de benchmarks: https://huggingface.co/datasets/At1uri/superposition-monosemantic-benchmarks
- Paper de referencia (Bricken et al., Anthropic 2023): no disponible en la informacion proporcionada
- Paper de referencia (Gao et al., OpenAI 2024): no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
