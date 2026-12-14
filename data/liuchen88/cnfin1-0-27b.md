# liuchen88/CnFin1.0-27B

## Resumen

CnFin1.0-27B es un modelo de lenguaje especializado en credito empresarial y operativa financiera en el mercado chino, desarrollado por el usuario liuchen88. Se construye mediante un ajuste fino LoRA sobre Qwen3.8-27B, un transformer hibrido de 27.000 millones de parametros que combina 48 capas de atencion lineal/SSM con 16 capas de atencion completa, y una ventana de contexto nativa de 262.144 tokens. El modelo se distribuye exclusivamente en formato GGUF (F16) para el ecosistema llama.cpp, Ollama y LM Studio, e incorpora una torre de vision derivada de Qwen3-VL para procesar imagenes.

El problema que aborda es la automatizacion del dictamen crediticio corporativo: el modelo emite un veredicto estructurado en tres estados (aprobacion, aprobacion condicionada o rechazo) acompanado de un documento de opinion de comite de credito con condiciones previas y requisitos de seguimiento posterior. Ademas cubre conocimiento financiero amplio: credito minorista, microcredito, descuento de efectos, liquidacion, leasing y factoring, sindicacion, banca de inversion, custodia, gestion de activos deteriorados, cumplimiento normativo y prevencion de fraude.

Es relevante por tres motivos: aplica un dominio vertical muy concreto sobre una arquitectura de contexto largo, anade capacidad multimodal para extraer datos de estados financieros, licencias comerciales o titulos de credito, y se publica como GGUF listo para desplegar en hardware de consumo alto o estaciones de trabajo. Su licencia Apache 2.0 facilita la integracion en productos comerciales, si bien el propio autor la limita a funciones de apoyo a la decision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (hibrida: 48 capas SSM/atencion lineal + 16 capas de atencion completa, intervalo 1:4) |
| Parametros totales | 27B (no verificado por el recuento de parametros de Hugging Face) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | F16 (torre de texto), BF16 (torre de vision); el autor no publica otras cuantizaciones |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto + mmproj); no se distribuyen safetensors |

Otras especificaciones tecnicas declaradas:

| Parametro | Valor |
|---|---|
| Dimension oculta | 5.120 |
| Capas | 64 (48 SSM/lineales + 16 full attention) |
| Vocabulario | 248.320 tokens |
| Cabezas de atencion | 24 Q / 4 KV (GQA), head_dim 256 |
| MLP intermedio | 17.408 (SwiGLU) |
| RoPE | theta = 10.000.000, mrope sections [11, 11, 10, 0] |
| Torre de vision | ViT de 27 capas, 1.152 dim, patch 16, merge 2 |
| Proyector | Qwen3VL Merger (MLP de 2 capas, 4.608 a 5.120) |
| Tamano de pesos | ~50 GB (texto F16) + ~888 MB (mmproj BF16) |
| Metodo de ajuste | LoRA, rank 32, alpha 1024, dropout 0.2, checkpoint 2250 |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido con atencion lineal/SSM en 48 de sus 64 capas y atencion completa en las 16 restantes, intercaladas cada cuatro capas. Esta distribucion reduce drasticamente el coste del KV cache: solo las 16 capas de atencion completa requieren cache, lo que permite mantener 262.144 tokens de contexto con unos 17,2 GB de KV cache en F16 (16 capas x 4 KV heads x 256 head_dim x 2 x 2 bytes x 262.144). La torre de vision emplea un ViT de 27 capas con patches de 16 y merge 2, conectado mediante un merger MLP que proyecta de 4.608 a 5.120 dimensiones.

El ajuste fino se realizo con LoRA sobre la version bfloat16 completa del modelo base, usando mlx-lm sobre Apple Silicon. El adaptador se aplica unicamente a las 16 ultimas capas (48 a 63) con 124 modulos objetivo: proyecciones gate, up y down del MLP en las 16 capas; proyecciones in_proj_a, in_proj_b, in_proj_qkv, in_proj_z y out_proj en las 12 capas SSM de ese rango; y proyecciones q, k, v y o en las 4 capas de atencion completa del intervalo. Los hiperparametros clave son rank 32, alpha 1024, dropout 0.2, learning rate 1,4e-6 con decaimiento coseno (281 actualizaciones del optimizador, 15 de warmup), 2.250 iteraciones con batch efectivo de 16 y longitud de secuencia de entrenamiento de 1.536 tokens. La mascara de prompt esta activa, de modo que solo los tokens de respuesta contribuyen a la perdida de entropia cruzada. El conjunto de entrenamiento son instrucciones de aprobacion crediticia empresarial con dictamenes en tres estados. No se documenta el volumen de tokens ni la composicion completa del dataset, ni se menciona RLHF o DPO.

## Capacidades

- Generacion de dictamenes crediticios en tres estados: aprobado, aprobado con condiciones y rechazado, con estructura de documento de comite (resumen de solicitud, opinion de revision, aprobacion de credito, condiciones previas y gestion posterior).
- Conocimiento financiero sectorial: credito personal, microcredito, descuento de efectos, liquidacion, leasing y factoring, sindicacion de prestamos, banca de inversion, custodia, gestion de activos deteriorados, planificacion patrimonial, banca digital, cumplimiento regulatorio y antifraude.
- Entrada multimodal: extraccion estructurada de tablas desde capturas o paginas renderizadas de estados financieros, identificacion de campos en licencias de actividad, verificacion de importes y fechas en recibos y titulos bancarios, y extraccion de causa, importe y partes en documentos judiciales.
- Razonamiento multi-paso orientado a la evaluacion de solvencia y a la construccion de condiciones de credito.
- Generacion de texto y respuesta a instrucciones en chino e ingles.
- No se documenta soporte explicito de tool calling ni de function calling.
- No se documenta modo de razonamiento extendido (etiquetas think) en la informacion disponible, aunque el modelo base Qwen3 lo incorpora habitualmente.

## Casos de uso

- Pre-evaluacion de solicitudes de credito corporativo: el modelo recibe los datos financieros de la empresa (ratio de endeudamiento, ratio de liquidez, cobertura de intereses, historial) y emite un dictamen preliminar con justificacion, lo que permite filtrar expedientes antes de la revision humana.
- Extraccion de datos de estados financieros: a partir de una captura o PDF renderizado, el modelo extrae tablas estructuradas y las incorpora al analisis, reduciendo la transcripcion manual en el alta de expedientes.
- Verificacion documental de licencias y titulos: la torre de vision identifica campos clave de licencias de actividad, recibos bancarios y titulos de credito, y el modelo cruza esos datos con la solicitud declarada.
- Generacion de condiciones previas y seguimiento posterior: el modelo redacta condiciones de aprobacion condicionada (reduccion de limite, garantias adicionales, pago directo, supervision de cuenta, desembolso por tramos) y requisitos de seguimiento adaptados al perfil de riesgo.
- Analisis de documentacion judicial y contenciosa: extrae causa, importe y partes de demandas y sentencias para alimentar la evaluacion de riesgo legal y de impago del solicitante.
- Formacion y simulacion de comites de credito: permite generar dictamenes de ejemplo sobre casos sinteticos para entrenar a analistas, con la ventaja de que el modelo opera en local y no expone datos de clientes.
- Asistencia en cumplimiento normativo: responde consultas sobre requisitos regulatorios bancarios chinos y ayuda a redactar informes de adecuacion, siempre como apoyo documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: ~71 GB con F16 y contexto completo de 262.144 tokens con Flash Attention activado (53,8 GB de pesos + 17,2 GB de KV cache). Con contexto de 32.768 tokens el KV cache baja proporcionalmente a unos 2,1 GB.
- El autor advierte que el indicador de ~137 GB que muestra LM Studio es un error del estimador; la ocupacion real con Flash Attention es de ~71 GB.
- GPU recomendadas: NVIDIA con 80 GB de VRAM (A100 80 GB, H100) para F16 completo; en Apple Silicon se necesita un Mac con al menos 64 GB de memoria unificada.
- No cabe en GPU de consumo de 24 GB (RTX 4090) ni de 48 GB en F16; el autor no publica cuantizaciones menores (Q8, Q4) que podrian reducir el requisito.
- Opciones de despliegue: llama.cpp (CPU, Metal, CUDA, Vulkan), Ollama y LM Studio. La inferencia nativa en PyTorch requiere reconvertir a safetensors, no incluido en el repositorio.
- En LM Studio se recomienda activar Flash Attention, fijar n_ctx a 32.768 y descargar todas las capas a GPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| CnFin1.0-27B | 27B | 262.144 | Finanzas y credito (zh/en) + vision | Apache 2.0 | GGUF |
| Qwen3.8-27B (base) | 27B | 262.144 (segun model card) | Proposito general, multilingue | no disponible en la informacion | safetensors / GGUF |
| Alternativas de dominio financiero chino | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoria en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- El modelo solo esta validado para empresas bajo jurisdiccion china; su aplicabilidad a otras jurisdicciones o a sectores especiales (financiero, militar, tabaco) no esta verificada.
- No modela explicitamente shocks macroeconomicos ni cambios regulatorios abruptos.
- Riesgo de alucinacion en la extraccion de datos de imagenes y en la interpretacion de normativa; toda salida debe verificarse contra el documento original.
- El autor declara explicitamente que el modelo es solo un apoyo a la decision y no puede sustituir al puesto de aprobacion humano.
- Requiere hardware de gama alta: al menos 64 GB de memoria unificada en Mac o 80 GB de VRAM en NVIDIA para F16.
- La multimodalidad exige los cuatro archivos (texto, mmproj y dos ficheros de preprocesado); si falta alguno, la entrada de imagen no funciona.
- El repositorio no incluye safetensors ni cuantizaciones ligeras, lo que limita el despliegue en GPU de consumo.
- Solo soporta chino e ingles; no hay soporte declarado de castellano.
- Uso comercial permitido por Apache 2.0, pero sujeto al cumplimiento de la normativa bancaria china citada por el autor (gestion de capital de bancos comerciales, gestion de prestamos de capital circulante).
- El recuento de parametros de Hugging Face no esta verificado; el tamano real de pesos y los requisitos de memoria deben tomarse de la model card, no del conteo de parametros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liuchen88/CnFin1.0-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- mlx-lm: https://github.com/ml-explore/mlx-lm
- No se han encontrado en la informacion disponible papers, blogs ni demos adicionales del autor.
