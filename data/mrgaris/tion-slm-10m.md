# MrGaris/Tion-SLM-10M

## Resumen

Tion-SLM-10M es un modelo de lenguaje de pequeno tamano (SLM) de arquitectura Llama entrenado desde cero por el autor independiente MrGaris. Con 9,48 millones de parametros, esta disenado como una prueba de concepto de entrenamiento completo de un transformer tipo Llama desde cero sobre datos publicos de calidad educativa (FineWeb-Edu), narrativa infantil (TinyStories) y aritmetica paso a paso.

El modelo emplea los componentes clasicos de la familia Llama: embeddings atados, RoPE, RMSNorm, SwiGLU y atencion con GQA de 8 cabezas de consulta y 4 de clave/valor. Su tokenizador BPE de vocabulario muy reducido (8192 tokens, con digitos individuales) lo hace especialmente adecuado para tareas aritmeticas de digitos unicos y para entornos de recursos extremadamente limitados.

Su relevancia actual radica en que demuestra que es posible entrenar y publicar un modelo Llama funcional con menos de 10 millones de parametros en un repositorio de 0,2 GB, lo que facilita experimentacion educativa, prototipado local en CPU y estudio de dinamicas de entrenamiento de transformers pequenos. El estado del entrenamiento se reporta como completado (50000/50000 pasos) con perdida de entrenamiento aproximada de 3,025 y de validacion de 2,996.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only con RoPE, RMSNorm, SwiGLU y GQA 8/4, embeddings atados) |
| Parametros totales | 9.475.328 (aproximadamente 9,48 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Tion-SLM-10M utiliza una arquitectura transformer decoder-only de tipo Llama con 9,48 millones de parametros. Emplea RoPE (rotary positional embeddings) para la codificacion posicional, RMSNorm para la normalizacion, activaciones SwiGLU en el bloque feed-forward, atencion con GQA (grouped-query attention) con 8 cabezas de consulta y 4 de clave/valor, y embeddings atados entre la capa de entrada y la de salida. El tokenizador es un BPE de 8192 tokens con digitos individuales, lo que reduce el vocabulario y facilita el modelado de aritmetica simbolica.

El entrenamiento se realizo desde cero sobre una mezcla de FineWeb-Edu (texto educativo web filtrado), TinyStories (narrativa infantil sintetica) y datos de aritmetica paso a paso "honesta". El autor reporta el entrenamiento completado a 50000 pasos con perdida de entrenamiento aproximada de 3,025 y de validacion aproximada de 2,996. No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de texto en ingles.
- Razonamiento aritmetico de digitos unicos paso a paso, segun la composicion declarada del dataset de entrenamiento.
- Generacion de narrativa breve y texto de estilo educativo, derivado de TinyStories y FineWeb-Edu.
- Modelo base (no instruct), sin ajuste por instrucciones documentado.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- Sin capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Prototipado educativo de transformers: sirve para ensenar el ciclo completo de entrenamiento e inferencia de un modelo tipo Llama con menos de 10 M de parametros, inspeccionando pesos y configuracion en un repositorio de 0,2 GB.
- Generacion de historias cortas para pruebas de pipeline: la mezcla con TinyStories permite generar narrativa breve en ingles para validar rapidamente pipelines de text-generation sin coste de GPU.
- Demostracion de aritmetica de digitos unicos: el tokenizador con digitos individuales y el dataset aritmetico permiten experimentar con tareas de suma/resta simple y estudiar como un modelo pequeno representa operaciones.
- Evaluacion de tokenizadores BPE pequenos: con 8192 tokens, es un banco de pruebas para comparar eficiencia de tokenizacion frente a vocabularios mayores en tareas acotadas.
- Test de integracion con text-generation-inference y endpoints compatibles: el modelo esta etiquetado como endpoints_compatible, por lo que puede usarse para validar despliegues de API sin consumir recursos significativos.
- Investigacion de dinamicas de entrenamiento: los valores de perdida reportados (train ~3,025, val ~2,996) sirven como referencia para experimentos de escalado y comparacion de hiperparametros en modelos de juguete.
- Inferencia en CPU y dispositivos de borde: por su tamano, puede ejecutarse en equipos sin GPU para pruebas locales de generacion de texto en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 38 MB solo de pesos (9,48 M x 4 bytes), mas activaciones y cache KV; en la practica cabe en cualquier GPU consumer con varios GB de VRAM.
- VRAM estimada en FP16/BF16: aproximadamente 19 MB de pesos, mas overhead de runtime.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en GPUs integradas y en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) sobrada de recursos.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, incluida ejecucion en CPU.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles segun las etiquetas del Hub; no se documenta soporte de llama.cpp, Ollama ni TGI mas alla de las etiquetas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tion-SLM-10M | 9,48 M | no disponible | no disponible | Hugging Face (MrGaris/Tion-SLM-10M) | Llama from-scratch, ingles, BPE 8192 |
| TinyStories-1M (alternativa tipica) | ~1 M | no disponible | no disponible | Hugging Face | Narrativa infantil, arquitectura GPT-Neo |
| Modelos SLM de ~10 M tipo pythia-14m | ~14 M | no disponible | no disponible | Hugging Face | Base en ingles, entrenamiento en The Pile |

Los datos de los modelos comparables no estan verificados en la informacion proporcionada; se listan como referencias de categoria y deben confirmarse en sus respectivas model cards.

## Limitaciones y advertencias

- Tamano muy reducido: con 9,48 M de parametros, la calidad de generacion es limitada y no es comparable a modelos de miles de millones de parametros.
- Solo ingles: no hay soporte multilingue declarado.
- Modelo base sin alineacion: no se documenta ajuste por instrucciones, RLHF ni DPO, por lo que no debe esperarse comportamiento de asistente.
- Riesgo de alucinacion alto en tareas fuera de la distribucion de entrenamiento (texto educativo, narrativa infantil y aritmetica simple).
- Longitud de contexto no documentada: no se puede asumir una ventana concreta sin consultar la configuracion del repositorio.
- Licencia no disponible: la ausencia de licencia explicita impide confirmar condiciones de uso comercial; debe consultarse al autor antes de cualquier despliegue en produccion.
- Cuantizaciones no publicadas: no hay GGUF ni formatos cuantizados oficiales en la informacion disponible.
- Uso en produccion no recomendado para tareas criticas: se trata de un modelo experimental de investigacion y aprendizaje.

## Enlaces

- Hugging Face: https://huggingface.co/MrGaris/Tion-SLM-10M
