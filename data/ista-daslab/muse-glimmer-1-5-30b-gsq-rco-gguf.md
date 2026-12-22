# ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF es una coleccion de cuantizaciones GGUF no uniformes del modelo multimodal denso Muse-Glimmer-1.5-30B, publicada por el Deep Algorithms and Systems Lab (DASLab) del Institute of Science and Technology Austria (ISTA). El modelo base es un transformer causal denso de 29.6B parametros con un codificador de percepcion de aproximadamente 1.8B parametros para entrada de imagen y video, ventana de contexto superior a 1M tokens y arquitectura de atencion hibrida con ventanas deslizantes.

La relevancia de esta publicacion reside en el metodo de cuantizacion: en lugar de aplicar un unico tipo de cuantizacion a todos los tensores, se asigna un tipo distinto a cada una de las 313 matrices de proyeccion del modelo de lenguaje mediante una busqueda basada en gradientes (RCO) que reparte la precision segun la sensibilidad por tensor bajo una restriccion de tamano total, combinada con GSQ para la cuantizacion escalar de cada tensor. El resultado son ficheros GGUF estandar de entre 2.50 y 3.24 bits por peso que, segun la model card, conservan entre el 98.8% y el 99.7% del rendimiento del modelo base en tareas de razonamiento, matematicas y codigo.

Se ofrecen cuatro builds (IQ2_XS, IQ2_S, IQ3_XXS e IQ3_S) mas dos proyectores de vision y un modelo borrador para decodificacion especulativa, todos compatibles con llama.cpp y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con atencion hibrida (3 capas de ventana deslizante de 2048 con RoPE seguidas de 1 capa de atencion global sin codificacion posicional), atencion con puertas (gated attention), 32 cabezas de consulta y 2 cabezas clave-valor, FFN SwiGLU de anchura 19.968, 52 capas |
| Parametros totales | 27.854.794.240 (metadatos del Hub); 29.6B en el modelo base segun la model card, de los cuales ~1.8B corresponden al codificador de percepcion |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Superior a 1M tokens |
| Tipos de cuantizacion | IQ2_XS (2.50 bpw), IQ2_S (2.75 bpw), IQ3_XXS (3.00 bpw), IQ3_S (3.24 bpw); cuantizacion mixta no uniforme por tensor; embedding de tokens en BF16; proyector de vision en BF16 o Q8_0; borrador especulativo en Q4_K |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 29.6B parametros con 52 capas que alternan un patron de tres capas de atencion de ventana deslizante (ventana de 2048, con RoPE) y una capa de atencion global sin codificacion posicional. Todas las capas emplean atencion con puertas con 32 cabezas de consulta y 2 cabezas clave-valor, y una red feed-forward SwiGLU de anchura 19.968. El codificador de percepcion, de unos 1.8B parametros, procesa entrada de imagen y video. La ventana de contexto supera el millon de tokens.

Sobre el proceso de entrenamiento del modelo base no se proporciona informacion en la documentacion disponible (ni numero de tokens, ni composicion del dataset, ni si hubo RLHF o DPO). La innovacion tecnica destacable de esta publicacion es el pipeline de cuantizacion post-entrenamiento en dos etapas: GSQ (Gumbel-Softmax Quantization) aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajacion de Gumbel-Softmax, cerrando buena parte de la brecha entre cuantizacion escalar y vectorial en el rango de 2 a 3 bits; RCO (Riemannian Constrained Optimization) asigna uno de K tipos de cuantizacion a cada uno de los N tensores bajo una restriccion de presupuesto total de tamano, reformulando la restriccion como una variedad riemanniana suave en el espacio de logits que permite optimizar directamente sobre la perdida de tarea sin hiperparametros especificos de la restriccion. La busqueda cubre las 313 matrices de proyeccion del modelo de lenguaje (proyecciones query, gate y output de la atencion, y las tres proyecciones feed-forward de cada capa, mas la cabeza de salida). El embedding de tokens se mantiene en BF16 en todas las builds y llama.cpp lo coloca en memoria del sistema, por lo que no ocupa VRAM.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, con soporte de entrada de imagen y video a traves del proyector de vision.
- Razonamiento matemático y de codigo: la model card reporta evaluaciones en AIME25, GPQA-Diamond y LiveCodeBench v6.
- Ventana de contexto superior a 1M tokens, adecuada para documentos y conversaciones muy largas.
- Decodificacion especulativa mediante el borrador DFlash-2 incluido como fichero separado (dflash-Muse-Glimmer-1.5-30B-Q4_K.gguf).
- Conversacional (tag conversational en el Hub).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el Hub no declara idiomas.

## Casos de uso

- Razonamiento matematico asistido: el modelo se evalua en AIME25 y mantiene el 99.7% del rendimiento del base en IQ3_XXS, por lo que puede desplegarse en entornos con VRAM limitada para resolucion de problemas matematicos de competicion y verificacion de derivaciones.
- Generacion y revision de codigo: con evaluacion en LiveCodeBench v6, es adecuado para asistencia de programacion en IDE o pipelines de revision, ejecutando la build IQ3_S (10.75 GB en GPU) en una unica GPU de 16 GB o superior.
- Analisis de documentos largos: la ventana de mas de 1M tokens permite procesar contratos, informes tecnicos o bases de codigo completas en una sola pasada sin troceado agresivo.
- Comprension de imagen y video: el proyector de vision (BF16, 3.85 GB, o Q8_0, 2.06 GB) habilita tareas de descripcion de imagenes, extraccion de informacion de capturas y analisis de fotogramas de video.
- Despliegue en estaciones de trabajo con GPU de consumo: la build IQ2_XS ocupa 8.30 GB en GPU (mas 2.69 GB de embedding en RAM del sistema), lo que permite ejecutarla en tarjetas de 12 GB como una RTX 3060 o RTX 4070 mediante llama.cpp.
- Servicio de chat de baja latencia con decodificacion especulativa: el borrador DFlash-2 (1.65 GB) acelera la generacion en configuraciones con llama.cpp, util en atencion al cliente o asistentes interactivos.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden comparar las cuatro builds (2.50 a 3.24 bpw) sobre las mismas tareas para estudiar el compromiso entre tamano y precision en cuantizacion mixta.

## Benchmarks y rendimiento

La model card reporta el promedio de tareas del modelo base frente a las builds cuantizadas. No se detallan los valores por benchmark individual en la informacion disponible.

| Modelo | Promedio de tareas | Diferencia frente al base |
|---|---|---|
| Muse-Glimmer-1.5-30B (base) | 93.93 | referencia |
| GSQ-RCO IQ3_XXS (3.00 bpw) | 93.66 | 99.7% del base |
| GSQ-RCO IQ3_S (3.24 bpw) | No disponible (98.8% del base segun la model card) | 98.8% del base |
| GSQ-RCO IQ2_XS (2.50 bpw) | No disponible | No disponible |
| GSQ-RCO IQ2_S (2.75 bpw) | No disponible | No disponible |

Benchmarks evaluados segun la model card: AIME25, GPQA-Diamond y LiveCodeBench v6. La desviacion estandar por muestra es de 1.3 a 2.9 puntos en AIME25 y de 0.5 a 1.5 puntos en GPQA-Diamond; la model card senala que la diferencia entre IQ3_XXS e IQ3_S es ruido estadistico (una respuesta de AIME25 vale 0.21 puntos sobre 16 muestras).

## Requisitos de hardware

- VRAM estimada para inferencia (con `-ngl 99`, excluyendo el embedding de tokens que llama.cpp mantiene en RAM del sistema):
  - IQ2_XS: 8.30 GB en GPU, 2.69 GB de embedding en RAM, fichero de 10.99 GB.
  - IQ2_S: 9.12 GB en GPU, 2.69 GB de embedding en RAM, fichero de 11.81 GB.
  - IQ3_XXS: 9.94 GB en GPU, 2.69 GB de embedding en RAM, fichero de 12.63 GB.
  - IQ3_S: 10.75 GB en GPU, 2.69 GB de embedding en RAM, fichero de 13.44 GB.
- Vision: anadir 3.85 GB (proyector BF16) o 2.06 GB (proyector Q8_0) si se usa entrada de imagen o video.
- Decodificacion especulativa: anadir 1.65 GB para el borrador DFlash-2 Q4_K.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Por tamano, las builds caben en GPU de consumo de 12 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) para las variantes IQ2 e IQ3 sin vision, y en GPU de 16 GB o mas con proyector de vision. En entornos de servidor, A100, H100 o L40S permiten ejecutar la build mayor con vision y borrador especulativo con holgura.
- Opciones de despliegue: llama.cpp (formato GGUF nativo, con `-ngl 99`); el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia, aunque no se detallan otros motores como vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia interna de la propia familia, las cuatro builds se diferencian asi:

| Build | bpw | En GPU | Tamano del fichero | Rendimiento relativo al base |
|---|---|---|---|---|
| IQ2_XS | 2.50 | 8.30 GB | 10.99 GB | No disponible |
| IQ2_S | 2.75 | 9.12 GB | 11.81 GB | No disponible |
| IQ3_XXS | 3.00 | 9.94 GB | 12.63 GB | 99.7% |
| IQ3_S | 3.24 | 10.75 GB | 13.44 GB | 98.8% |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos del modelo base ni de las cuantizaciones.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los benchmarks reportados (AIME25, GPQA-Diamond, LiveCodeBench v6) no miden tasas de alucinacion.
- Las builds de 2.50 y 2.75 bpw (IQ2_XS e IQ2_S) no tienen rendimiento publicado en la model card; solo se reportan cifras para IQ3_XXS e IQ3_S, por lo que la degradacion en las variantes mas agresivas es desconocida.
- La diferencia entre IQ3_XXS e IQ3_S esta dentro del ruido estadistico segun la propia model card, por lo que no debe interpretarse como una ventaja real de la build mayor.
- Idiomas soportados: no disponible; no se puede garantizar calidad multilingue.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia.
- El modelo base y los metodos GSQ/RCO provienen de trabajos con preprints en arXiv (2604.18556 y 2605.00649); conviene revisar su estado de revision por pares antes de adoptarlos en produccion.
- La cuantizacion no uniforme asigna tipos distintos por tensor; el rendimiento puede variar segun la version de llama.cpp y el soporte de los tipos IQ2/IQ3 en el backend utilizado.
- El embedding de tokens en BF16 (2.69 GB) se carga en RAM del sistema con llama.cpp; en entornos con RAM limitada debe tenerse en cuenta aunque no ocupe VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Codigo RCO: https://github.com/IST-DASLab/RCO
- Organizacion DASLab: https://github.com/IST-DASLab
