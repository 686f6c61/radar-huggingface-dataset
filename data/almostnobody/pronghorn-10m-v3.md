# AlmostNobody/Pronghorn-10M-V3

## Resumen

Pronghorn-10M-V3 es un modelo de lenguaje de 9.226.956 parametros entrenado desde cero por el autor independiente AlmostNobody, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un artefacto de investigacion experimental, no de un asistente utilizable: el propio autor lo etiqueta como "experimental research artifact" y advierte de que la perdida de validacion no mejoro despues del paso ~2.500, terminando en 5,25 frente a un minimo de 4,1069.

La arquitectura es un hibrido recurrente-atencion: cinco capas de Gated DeltaNet (una recurrencia lineal con regla delta) y una capa de self-attention causal convencional, dentro de un bloque de estilo Llama con pre-norm RMSNorm, SwiGLU y embeddings atados. El modelo tiene 6 capas, dimension 288, 6 cabezas de 48 dimensiones, contexto de 256 tokens y un vocabulario de 8.000 tokens BPE a nivel de byte.

Su relevancia es fundamentalmente metodologica: demuestra que una recurrencia lineal con regla delta puede implementarse de forma exacta en PyTorch puro mediante un algoritmo chunkwise (chunk de 64, con resolucion triangular por chunk), reduciendo el bucle Python de 256 iteraciones a 4 por capa en secuencias de 256 tokens. El entrenamiento se completo en pocas horas sobre 2x Tesla T4 en Kaggle, con un throughput sostenido de ~78k tokens/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido Gated DeltaNet + causal softmax attention (bloque estilo Llama) |
| Parametros totales | 9.226.956 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo consta de 6 capas: las capas 0, 1, 3, 4 y 5 son Gated DeltaNet y la capa 2 es atencion softmax causal. La dimension del modelo es 288, con 6 cabezas de 48 dimensiones, FFN SwiGLU de tamano oculto 864, pre-norm RMSNorm y embeddings de entrada/salida atados. Solo la capa de atencion usa RoPE; las capas recurrentes no necesitan codificacion posicional. El vocabulario es de 8.000 tokens BPE a nivel de byte.

Cada capa Gated DeltaNet sigue el diseno de Yang et al. (*Gated Delta Networks: Improving Mamba2 with Delta Rule*): proyeccion fusionada q/k/v, convolucion causal depthwise corta (kernel 4) con SiLU, normalizacion L2 de q y k, regla delta con compuerta, RMSNorm por cabeza, compuerta de salida SiLU y proyeccion de salida. La recurrencia mantiene una matriz de estado S de 48x48 por cabeza, con olvido dependiente de la entrada (g_t <= 0) y escritura solo del error de prediccion (beta_t). La recurrencia se calcula con un algoritmo chunkwise exacto en PyTorch puro (chunk de 64, resolucion triangular por chunk) en fp32 dentro de entrenamiento mixto fp16; el autor verifico la implementacion con error relativo maximo de 1,5e-15 en fp64 y 1,5e-06 en fp32 en GPU, y fuga de causalidad de 0,0.

El entrenamiento uso 750M tokens (45.776 pasos x 16.384 tokens = 749.993.984) del dataset AlmostNobody/Pronghorn-V3-Dataset, una mezcla del 70% Cosmopedia y 30% FineWeb-Edu, con un hold-out de validacion del 1% a nivel de documento basado en SHA-256. Se entreno sobre 2x NVIDIA Tesla T4 (sm_75) en Kaggle con PyTorch 2.11.0+cu130, DDP, micro-batch 32 por GPU sin acumulacion de gradientes, AdamW (beta 0,9/0,95), weight decay 0,1 solo en matrices 2-D, LR pico 3e-4 con decaimiento coseno a 3e-5 y warmup lineal del 2% (915 pasos), clipping de gradiente 1,0 y fp16 autocast con GradScaler. El benchmark previo al entrenamiento dio 195,5 ms por paso (83.802 tokens/s) y ~3,11 GB de memoria pico por GPU.

## Capacidades

- Generacion de texto a nivel de caracteres y palabras en ingles, limitada por un contexto de solo 256 tokens.
- Modelado de lenguaje de dominio general sobre la mezcla Cosmopedia/FineWeb-Edu.
- Razonamiento de corto alcance dentro de ventanas de 256 tokens; no hay evidencia de capacidades de razonamiento multi-paso.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No dispone de modo thinking, vision, audio ni capacidades multimodales.
- No es un asistente conversacional: el autor lo describe explicitamente como artefacto de investigacion no utilizable como asistente.

## Casos de uso

- Investigacion de arquitecturas recurrentes lineales: el modelo sirve como referencia reproducible de una implementacion exacta de Gated DeltaNet en PyTorch puro, util para validar algoritmos chunkwise antes de escalar.
- Experimentos academicos de bajo coste: con 9,2M de parametros y ~3,1 GB de VRAM por GPU durante el entrenamiento, permite reproducir el pipeline completo en hardware gratuito o de gama baja (Kaggle T4).
- Estudio de dinamicas de sobreajuste: la divergencia entre perdida de entrenamiento (1,58) y validacion (5,25) tras el paso 2.500 lo convierte en un caso de estudio sobre regularizacion y capacidad en modelos pequenos.
- Prototipado de tokenizadores BPE a nivel de byte: el tokenizer de 8.000 tokens y el dataset en uint16 permiten ensayar pipelines de tokenizacion y preprocesado a escala reducida.
- Benchmarking de kernels de atencion lineal: la verificacion de causalidad y el error numerico documentado permiten usar el modelo como test de correctitud para nuevas implementaciones de la regla delta.
- Educacion y divulgacion: por su tamano y la documentacion detallada de la trayectoria de entrenamiento, es adecuado para explicar el entrenamiento de un transformer hibrido paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son las perdidas de entrenamiento y validacion:

| Metrica | Valor |
|---|---|
| Perdida final de entrenamiento (paso 45.776) | 1,5820 (perplejidad ~4,9) |
| Perdida final de validacion (paso 45.776) | 5,2525 (perplejidad ~191) |
| Mejor perdida de validacion | 4,1069 en el paso 2.500 (perplejidad ~61) |
| Throughput sostenido | ~78k tokens/s en 2x T4 |
| Throughput en benchmark previo | 83.802 tokens/s (195,5 ms/paso) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 para los 9,2M de parametros; el repo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se hizo en 2x NVIDIA Tesla T4 (sm_75).
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia.
- Opciones de despliegue: al ser pesos safetensors de PyTorch, requiere cargar el modelo con la implementacion del autor; no hay versiones GGUF publicadas para llama.cpp u Ollama, ni integracion documentada con vLLM o TGI.
- Latencia y throughput de inferencia: no disponibles; el dato de ~78k tokens/s corresponde al entrenamiento, no a la inferencia.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoria (hibridos recurrentes-atencion de ~10M de parametros) en la informacion disponible.

## Limitaciones y advertencias

- El autor declara explicitamente que es un artefacto de investigacion experimental y no un asistente utilizable.
- Sobreajuste severo: la perdida de validacion no mejoro tras el paso ~2.500 y termino en 5,2525 frente a un minimo de 4,1069, mientras la de entrenamiento bajo a 1,5820.
- Contexto muy limitado de 256 tokens, insuficiente para la mayoria de aplicaciones practicas.
- Solo soporta ingles.
- Riesgo elevado de alucinacion y generacion incoherente dado el sobreajuste y el tamano reducido.
- No hay informacion sobre sesgos conocidos; el dataset Cosmopedia/FineWeb-Edu puede introducir sesgos de dominio que no se han evaluado.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la baja calidad hacen desaconsejable cualquier uso en produccion.
- La evaluacion de validacion se hizo sobre una muestra fija pequena (~328k tokens), por lo que las diferencias pequenas de perdida deben interpretarse con cautela.
- No se documentan kernels optimizados (Triton/CUDA); la implementacion es PyTorch puro y puede tener latencia alta en inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlmostNobody/Pronghorn-10M-V3
- Dataset: https://huggingface.co/datasets/AlmostNobody/Pronghorn-V3-Dataset
- Paper de referencia Gated DeltaNet (Yang et al., *Gated Delta Networks: Improving Mamba2 with Delta Rule*): no disponible en la informacion proporcionada.
