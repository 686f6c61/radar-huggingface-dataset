# ducvh5/wan21-a5b5x4c5-tf-fm-tm-ln2-u5-split-qt

## Resumen

`ducvh5/wan21-a5b5x4c5-tf-fm-tm-ln2-u5-split-qt` es un checkpoint experimental derivado de Wan2.1-T2V-1.3B, el modelo de generacion de video texto-a-video de Alibaba (Wan-AI). El autor, ducvh5, ha reentrenado o adaptado el modelo base con una arquitectura que describe como "recurrent-transformer" y una reorganizacion de bloques (A5 → B5×4 → C5), lo que sugiere una modificacion estructural del transformer original para introducir recurrencia sobre bloques de atencion. El resultado son 15 bloques unicos que se ejecutan 30 veces en total, un esquema de comparticion de pesos entre pasos.

El modelo se distribuye como un snapshot de 182,1 GB que incluye 24 conjuntos de pesos (EMA y no-EMA) y un estado de entrenamiento (`step0011500/state.pt`), lo que indica que es un checkpoint intermedio de investigacion mas que un modelo listo para produccion. La model card documenta la funcion de perdida (TF+FM+TM, probablemente teacher forcing, flow matching y algo denominado TM), el esquema de muestreo de sigma (mezcla de log-normal y uniforme) y los datos de entrenamiento (captions QT con mezcla 50/50 VB/full), pero no aporta informacion sobre licencia, idiomas ni resultados de benchmarks.

Es relevante para investigadores que trabajan en arquitecturas recurrentes aplicadas a difusion de video, ya que propone una via para reducir el numero de parametros unicos manteniendo profundidad efectiva mediante reutilizacion de bloques, un enfoque poco comun en modelos texto-a-video. No obstante, al no haber descargas ni likes, y con una model card muy escueta, debe tratarse como material de exploracion, no como base para despliegues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente (recurrent-transformer) derivado de Wan2.1-T2V-1.3B; 15 bloques unicos ejecutados 30 veces (A5 → B5×4 → C5) |
| Parametros totales | No disponible (el modelo base Wan2.1-T2V-1.3B tiene 1,3 mil millones; el checkpoint derivado no declara recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/FP8) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria diffusers); incluye `state.pt` de entrenamiento |
| Tamano del repositorio | 182,1 GB (24 conjuntos de pesos EMA/no-EMA) |
| Modelo base | Wan-AI/Wan2.1-T2V-1.3B-Diffusers |
| Pipeline | text-to-video |

## Arquitectura y entrenamiento

El modelo parte de Wan2.1-T2V-1.3B, un difusor de video con backbone transformer y atencion espaciotemporal, y lo modifica con un esquema de recurrencia sobre bloques: la notacion A5 → B5×4 → C5 indica una etapa inicial de 5 bloques, una etapa intermedia de 5 bloques repetida 4 veces y una etapa final de 5 bloques, sumando 15 bloques unicos y 30 ejecuciones efectivas. Este patron de comparticion de pesos entre iteraciones busca aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros, una idea tomada de trabajos de transformers recurrentes aplicados a difusion.

El entrenamiento combina tres objetivos (TF+FM+TM, probablemente teacher forcing, flow matching y un tercer termino no especificado) y emplea un muestreo de sigma mixto: para TF y FM una log-normal truncada con p_LN2/q, y para TM una uniforme con p_U5/q, segun la notacion de la model card. Los datos son "OV" con captions QT en proporcion 50/50 entre VB y full, etiquetas que no se explican en la card y que probablemente corresponden a variantes de descripcion (breve/verbosa o similar). El snapshot corresponde al paso 1.150.000 y contiene tanto pesos EMA como no-EMA, lo que facilita evaluar la estabilidad del entrenamiento.

## Capacidades

- Generacion de video a partir de texto (text-to-video), heredada del pipeline de Wan2.1.
- Generacion condicionada por captions largas o detalladas, segun la mezcla 50/50 de captions VB/full del entrenamiento.
- Ejecucion con la libreria diffusers, lo que permite integrarlo en pipelines de inferencia estandar de difusion.
- Checkpoints EMA y no-EMA disponibles para comparar calidad y estabilidad.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento: es un modelo generativo de video, no un LLM de proposito general.
- Soporte multilingue: no disponible.

## Casos de uso

- Investigacion en arquitecturas recurrentes para difusion de video: comparar la calidad de este checkpoint con el Wan2.1-1.3B original para medir el efecto de la comparticion de bloques en la fidelidad temporal.
- Experimentos de ablacion sobre objetivos de entrenamiento: el esquema TF+FM+TM y el muestreo de sigma documentado permiten reproducir y variar condiciones controladas.
- Generacion de clips cortos de prototipo: usar el pipeline text-to-video de diffusers para producir borradores visuales en fases de preproduccion, aceptando la calidad propia de un checkpoint de investigacion.
- Estudio de eficiencia parametrica: evaluar si 15 bloques unicos ejecutados 30 veces ofrecen un compromiso mejor entre VRAM y calidad que un transformer denso de profundidad equivalente.
- Analisis de estabilidad EMA vs no-EMA: comparar ambos conjuntos de pesos en la misma semilla y prompt para estudiar la convergencia del entrenamiento.
- Docencia y divulgacion: ilustrar como se modifica un difusor de video existente para introducir recurrencia, usando el `state.pt` como ejemplo de estado intermedio reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad de video (FVD, CLIP-score, VBench) ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia, el Wan2.1-T2V-1.3B original en precision completa requiere del orden de 8-12 GB para inferencia en resoluciones bajas; este checkpoint, al mantener el mismo orden de parametros pero con 30 ejecuciones de bloque, puede incrementar el coste de computo sin aumentar necesariamente la memoria de pesos.
- GPU recomendadas: no disponible en la documentacion. Por tamano del modelo base, una RTX 4090 (24 GB) o A100/H100 son opciones razonables para pruebas, pero no hay datos oficiales.
- Cabe en GPU de consumo: probablemente si, en el rango de 16-24 GB, aunque no esta confirmado por el autor.
- Opciones de despliegue: diffusers (libreria declarada). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un difusor de video.
- Latencia y throughput: no disponibles. El repositorio de 182,1 GB incluye multiples checkpoints, por lo que la descarga y carga inicial seran costosas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|
| ducvh5/wan21-a5b5x4c5-tf-fm-tm-ln2-u5-split-qt | No disponible (base 1,3B) | No disponible | No disponible | Hugging Face, 0 descargas |
| Wan-AI/Wan2.1-T2V-1.3B-Diffusers | 1,3 mil millones | No disponible en esta ficha | No disponible en esta ficha | Hugging Face, modelo base oficial |
| Otros T2V de ~1-2B (p. ej. variantes de AnimateDiff o ModelScope) | ~1-2B | Variable | Variable | Hugging Face |

La comparacion cuantitativa con alternativas no esta disponible porque el autor no publica metricas. La unica comparacion fiable es estructural: este checkpoint reutiliza bloques (15 unicos, 30 ejecutados) frente al backbone denso del Wan2.1 original.

## Limitaciones y advertencias

- Modelo experimental sin descargas ni validacion de la comunidad: no hay evidencia externa de calidad ni de reproducibilidad.
- La model card es muy escueta y usa notacion no explicada (OV, QT, VB, TF, FM, TM), lo que dificulta la reproducibilidad.
- Licencia no declarada: no puede asumirse uso comercial; hay que contactar con el autor o consultar la licencia del modelo base Wan2.1.
- Idiomas no declarados: se desconoce el soporte multilingue de los captions de entrenamiento.
- Riesgo de alucinacion visual y artefactos temporales propio de un checkpoint intermedio (paso 1.150.000) sin evaluacion publicada.
- El repositorio de 182,1 GB contiene 24 conjuntos de pesos y un `state.pt`; el almacenamiento y la transferencia son costosos y pueden complicar el despliegue en entornos con cuotas.
- No hay garantia de compatibilidad futura con versiones de diffusers, dado que la arquitectura modificada puede requerir codigo personalizado no incluido en el repositorio.
- Sesgos conocidos: no documentados; al derivar de Wan2.1, hereda los sesgos de los datos de entrenamiento del modelo base, no auditados en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/ducvh5/wan21-a5b5x4c5-tf-fm-tm-ln2-u5-split-qt
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Repositorio de diffusers: https://github.com/huggingface/diffusers
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
