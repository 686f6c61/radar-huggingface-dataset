# ingenix/Thalamus-Decision-9B

## Resumen

Thalamus-Decision-9B es un modelo de lenguaje de 9.190.797.824 parametros (aproximadamente 9,2 mil millones) desarrollado por ingenix, un laboratorio que se presenta como creador de un "motor de razonamiento" basado en un enfoque propio denominado Modality Fusion. El modelo es un ajuste fino (finetune) del checkpoint ingenix/Thalamus-Reasoning-9B y esta especializado en tareas de decision y clasificacion de texto en el dominio de la biologia y la medicina, con enfasis en datos de transcriptomica, expresion genica, celula unica, RNA-seq y datos omicos multimodales.

A diferencia de un modelo conversacional generico, el pipeline declarado en Hugging Face es text-classification, y las etiquetas incluyen conceptos como decision-making, calibration y depmap (Cancer Dependency Map). Esto sugiere que el modelo esta orientado a emitir decisiones calibradas sobre datos biomedicos, probablemente clasificando o priorizando hipotesis, dianas terapeuticas o estados celulares, mas que a generar prosa libre.

Es relevante ahora porque combina tres tendencias: modelos de razonamiento de tamano medio (9B) desplegables en hardware asequible, especializacion vertical en dominios cientificos y un enfasis explicito en calibracion de decisiones. Su licencia Apache 2.0 y su publicacion en la region EU lo hacen atractivo para equipos europeos de investigacion. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Thalamus-Reasoning-9B; sin detalle publico de la arquitectura interna) |
| Parametros totales | 9.190.797.824 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | en, pl |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |

## Arquitectura y entrenamiento

No se dispone de informacion publica detallada sobre la arquitectura interna del modelo base Thalamus-Reasoning-9B ni sobre el proceso de ajuste fino que produce Thalamus-Decision-9B. El modelo se distribuye como un checkpoint de transformers con codigo personalizado (custom_code), lo que implica que la clase del modelo y posiblemente capas especificas deben cargarse con trust_remote_code. El tamano de parametros (9,19B) es coherente con una familia de transformers densos de ~9B, pero no se confirma si incorpora componentes hibridos, atencion lineal u otras variantes.

En cuanto al entrenamiento, las etiquetas del repositorio apuntan a un ajuste orientado a tareas de decision y clasificacion sobre datos biologicos: transcriptomica, expresion genica, celula unica, RNA-seq, datos omicos multimodales y DepMap. Tambien aparecen terminos como calibration y decision-making, lo que sugiere que el entrenamiento pudo incluir objetivos de calibracion de probabilidades o de seleccion entre alternativas. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF, DPO o aprendizaje por preferencias. La empresa declara un enfoque de "Modality Fusion" y de IA mediada por humanos, pero no hay detalle tecnico publicado.

## Capacidades

- Clasificacion de texto en dominio biomedico: el pipeline declarado es text-classification, orientado a etiquetar o decidir sobre entradas textuales y posiblemente datos asociados.
- Razonamiento especializado en biologia y medicina: las etiquetas biology y medicine indican entrenamiento o ajuste en vocabulario y tareas de ciencias de la vida.
- Analisis de datos omicos: soporte declarado para transcriptomica, expresion genica, celula unica (single-cell) y RNA-seq.
- Integracion multimodal de datos omicos: la etiqueta multimodal y omics sugiere capacidad de combinar modalidades biologicas, aunque no se detalla el mecanismo.
- Toma de decisiones calibrada: etiquetas decision-making y calibration apuntan a salidas probabilisticas calibradas para seleccion entre opciones.
- Uso en contextos de dependencias geneticas: referencia a DepMap, base de datos de lineas celulares y dependencias, lo que sugiere aplicaciones en descubrimiento de dianas.
- Capacidades multilingues limitadas: solo ingles (en) y polaco (pl) declarados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado; el modelo base se denomina Reasoning, pero no se detalla.
- Modo thinking o vision/audio: no disponible en la informacion proporcionada.

## Casos de uso

- Priorizacion de dianas terapeuticas: el modelo puede clasificar y ordenar candidatos a partir de datos de dependencia genetica (DepMap) y expresion genica, emitiendo decisiones calibradas sobre que genes o vias presentan mayor evidencia de vulnerabilidad en un linaje celular concreto.
- Anotacion de tipos celulares en single-cell: dado un perfil de expresion de celula unica, el modelo puede asignar etiquetas celulares o estados funcionales, aprovechando su ajuste en transcriptomica y su pipeline de clasificacion.
- Clasificacion de muestras de RNA-seq: en pipelines de diagnostico o investigacion, puede etiquetar muestras segun subtipos moleculares o estados patologicos, integrandose como etapa de decision tras el preprocesamiento bioinformatico.
- Triaje de literatura biomedica: clasificacion de resumenes o articulos por relevancia clinica, mecanismo de accion o nivel de evidencia, usando su vocabulario medico y su capacidad de clasificacion.
- Soporte a la decision clinica asistida: como componente de un sistema humano-en-el-bucle que proponga categorias diagnosticas o de riesgo a partir de descripciones textuales y datos omicos, con la calibracion como criterio de confianza.
- Analisis de datos multimodales en investigacion traslacional: combinacion de texto (informes, historiales) con perfiles de expresion para generar decisiones o etiquetas en estudios de asociacion, aprovechando la etiqueta multimodal y el enfoque Modality Fusion declarado por el fabricante.
- Filtrado y curación de datasets omicos: clasificacion automatica de muestras o registros para descartar entradas de baja calidad o inconsistentes antes de analisis posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 18-19 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para inferencia comoda.
- VRAM estimada en cuantizacion de 8 bits: del orden de 9-10 GB para pesos, con margen adicional para contexto.
- VRAM estimada en cuantizacion de 4 bits: del orden de 5-6 GB para pesos, aunque no se confirman cuantizaciones oficiales publicadas.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en produccion con lotes y contexto largo; RTX 4090 (24 GB) viable en fp16 para inferencia individual; RTX 3090 (24 GB) similar; GPUs de 16 GB solo con cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con fp16 y en GPUs de 8-16 GB con cuantizacion, siempre que se generen pesos cuantizados (no confirmados oficialmente).
- Opciones de despliegue: transformers con trust_remote_code (obligatorio por custom_code); vLLM, TGI, llama.cpp u Ollama no estan confirmados para esta arquitectura personalizada y requeririan conversion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Acceso |
|---|---|---|---|---|---|
| Thalamus-Decision-9B | 9,19B | no disponible | Biologia/medicina, clasificacion y decision | Apache 2.0 | Gated |
| Thalamus-Reasoning-9B (base) | ~9B (no confirmado) | no disponible | Razonamiento general | no disponible | no disponible |
| BioMistral-7B | ~7B | 2.048-32.768 (segun variante) | Biomedico, generacion | Apache 2.0 | Abierto |
| Meditron-7B | ~7B | 4.096-8.192 | Medico, generacion | Llama 2 (restrictiva) | Abierto con condiciones |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo de ingenix que permitan una comparacion cuantitativa con alternativas biomedicas como BioMistral o Meditron. La diferencia principal es que Thalamus-Decision-9B se posiciona como clasificador/decision engine y no como generador conversacional, y que su acceso esta restringido.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated; es necesario aceptar condiciones en Hugging Face antes de descargar pesos, lo que puede limitar la reproducibilidad y el despliegue automatizado.
- Cobertura linguistica muy limitada: solo ingles y polaco; no hay soporte declarado de castellano.
- Riesgo de alucinacion y falsos positivos: aunque el pipeline sea de clasificacion, un uso generativo o fuera de distribucion puede producir etiquetas o decisiones incorrectas con aparente confianza.
- Calibracion no verificada externamente: la etiqueta calibration indica intencion, pero no se han publicado metricas de calibracion (ECE, Brier) que permitan validarla.
- Sesgos de dominio: entrenado sobre datos biomedicos y omicos, puede no generalizar a otras areas; los sesgos de las bases de datos de origen (DepMap, cohortes clinicas) pueden propagarse.
- Requiere codigo personalizado: la carga exige trust_remote_code, lo que implica revisar el codigo del repositorio por motivos de seguridad antes de ejecutarlo en produccion.
- Falta de documentacion tecnica: no hay informacion publica sobre contexto maximo, datos de entrenamiento ni evaluacion, lo que dificulta estimar su robustez.
- Uso clinico: no debe emplearse como dispositivo medico ni para decision clinica autonoma sin validacion regulatoria y supervision humana.
- Licencia Apache 2.0: permite uso comercial, pero el acceso gated puede imponer terminos adicionales que conviene revisar.
- Madurez baja: 15 descargas y 1 like en el momento de la consulta, lo que indica escasa validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ingenix/Thalamus-Decision-9B
- Modelo base: https://huggingface.co/ingenix/Thalamus-Reasoning-9B
- Homepage de ingenix: https://ingenix.ai/
- Pagina de equipo y filosofia de ingenix: https://ingenix.ai/people/
