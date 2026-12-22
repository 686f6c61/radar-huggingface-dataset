# MOSAICResearchGroup/DiME-TGF

## Resumen

DiME-TGF es un modelo de generacion de texto a partir de imagenes (image-to-text) especializado en *change captioning* sobre imagenes de teledeteccion. Desarrollado por el MOSAIC Research Group de la Universidad Tecnica de Yildiz, genera una frase que describe el cambio ocurrido entre un par de imagenes bitemporales (pre-evento y post-evento) combinando datos de Sentinel-2 (multiespectral, 10 bandas) y Sentinel-1 (SAR, 2 bandas VH y VV) a 480 x 480 px.

El modelo se publica junto al articulo *Change Captioning Meets SAR Imagery: A Multimodal Dataset and Bitemporal Modeling Framework* (IEEE GRSL, 2026) y al dataset MOSAIC-SEN12-CC. Su relevancia radica en que aborda una tarea poco cubierta: describir automaticamente cambios en la superficie terrestre a partir de pares de imagenes satelitales heterogeneas (opticas y radar), lo que resulta util para monitorizacion de desastres, seguimiento de cultivos o analisis de cambios urbanos.

Arquitectonicamente, emplea un backbone ResNet-101 preentrenado en BigEarthNet para codificar cada fecha, un modulo de codificacion de cambio Direction-Magnitude Encoding (DiME) y una fusion temporal con puertas (Temporal Gated Fusion, TGF), seguido de un decodificador transformer con busqueda por haz. Cuenta con 82,62 M de parametros (17,99 M en el codificador de cambio) y requiere 149,34 GFLOPs por inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-101 (BigEarthNet) + DiME + Temporal Gated Fusion + decodificador transformer |
| Parametros totales | 82,62 M (17,99 M en el codificador de cambio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (las leyendas se generan en ingles segun el dataset) |
| Licencia | MIT (pesos); dataset CC BY 4.0 |
| Formato de pesos | safetensors (351 MB inferencia; 852 MB con estados de optimizador) |

## Arquitectura y entrenamiento

El modelo procesa una pila de 12 bandas de Sentinel-2 y Sentinel-1 (B02, B03, B04, B05, B06, B07, B08, B11, B12, B8A, VH, VV) a 480 x 480 px. Cada fecha se codifica con un ResNet-101 preentrenado en BigEarthNet. Sobre las representaciones de ambas fechas se aplica Direction-Magnitude Encoding (DiME), que captura la direccion y magnitud del cambio, y Temporal Gated Fusion (TGF), que combina las caracteristicas temporales con puertas aprendidas. Un decodificador transformer genera la leyenda mediante busqueda por haz (beam size 5 en evaluacion).

Se entrena sobre el dataset MOSAIC-SEN12-CC, compuesto por pares bitemporales Sentinel-1/Sentinel-2 con leyendas de cambio. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Se publican tres ejecuciones (seeds) del articulo; el checkpoint liberado corresponde al seed 1, el de mayor S*m en TEST. El repositorio incluye tambien un checkpoint de reanudacion con los tres estados de Adam y los contadores de epoca.

## Capacidades

- Generacion de leyendas de cambio entre un par de imagenes bitemporales (pre y post evento).
- Procesamiento conjunto de imagenes opticas multiespectrales (Sentinel-2, 10 bandas) y radar SAR (Sentinel-1, VH y VV).
- Codificacion explicita del cambio mediante DiME y fusion temporal con TGF.
- Decodificacion autoregresiva con busqueda por haz (beam search).
- Evaluacion con metricas estandar de captioning: BLEU-1 a BLEU-4, METEOR, ROUGE-L, CIDEr-D, SPICE y S*m.
- No soporta tool calling, function calling, agentes ni modo de razonamiento explicito.
- No dispone de capacidades de vision general fuera del dominio de teledeteccion Sentinel-1/Sentinel-2.

## Casos de uso

- Monitorizacion de desastres naturales: dado un par pre/post de un incendio, inundacion o terremoto, el modelo genera una frase que describe el cambio observado, aprovechando la combinacion de optico y SAR para condiciones de nubosidad.
- Seguimiento de cambios urbanos: comparando pares Sentinel-2 de distintas fechas se obtienen descripciones automaticas de nuevas construcciones o expansion de infraestructura.
- Analisis de cambios agricolas: el modelo puede describir cambios en parcelas (cosecha, barbecho, regadio) a partir de las bandas multiespectrales y SAR.
- Generacion de informes automaticos de teledeteccion: integrado en pipelines que procesan grandes volumenes de pares bitemporales y producen resumenes textuales para analistas.
- Apoyo a sistemas de alerta temprana: las leyendas generadas pueden alimentar clasificadores o sistemas de triaje que prioricen pares con cambios relevantes.
- Investigacion en change captioning multimodal: el checkpoint y el dataset MOSAIC-SEN12-CC sirven como linea base reproducible para comparar nuevos metodos de fusion SAR-optico.
- Fine-tuning sobre dominios especificos: al liberarse el checkpoint de reanudacion con estados de Adam, es posible continuar el entrenamiento con datos propios de una region o tipo de evento.

## Benchmarks y rendimiento

Resultados en el split TEST (509 pares, beam size 5), ejecucion seed 1:

| Metrica | Valor |
|---|---|
| BLEU-1 | 83,81 |
| BLEU-2 | 74,71 |
| BLEU-3 | 67,22 |
| BLEU-4 | 60,38 |
| METEOR | 38,61 |
| ROUGE-L | 74,46 |
| CIDEr-D | 149,69 |
| SPICE | 28,06 |
| S*m | 70,24 |

S*m es la media de BLEU-4, METEOR, ROUGE-L, CIDEr-D y SPICE. La media de S*m sobre las tres ejecuciones del articulo en el split TEST liberado es 70,00. No se han publicado en la informacion disponible resultados comparativos frente a otros modelos de change captioning.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint de inferencia ocupa 351 MB en safetensors; con 82,62 M de parametros y 149,34 GFLOPs por par de imagenes, la inferencia cabe holgadamente en GPUs consumer de 8 GB o menos.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; para procesar lotes grandes o entrenamiento se recomienda A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4070 y superiores.
- Opciones de despliegue: el modelo se ejecuta con el codigo del repositorio GitHub (scripts `test/eval.py` y `train/train.py`); no se publican integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: la inferencia no requiere descargar el backbone BigEarthNet.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de change captioning SAR-optico con los que establecer una comparativa cuantitativa. Como referencia de categoria, el modelo se situa en el nicho de image-to-text especializado en teledeteccion bitemporal, frente a modelos generalistas de vision-lenguaje que no procesan pilas SAR ni bandas multiespectrales de Sentinel.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DiME-TGF | 82,62 M | no disponible | MIT | Hugging Face + GitHub |
| Alternativas de change captioning | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: solo procesa pilas de 12 bandas Sentinel-1/Sentinel-2 a 480 x 480 px; no es un modelo de vision-lenguaje general.
- Dependencia critica del word map: debe usarse exclusivamente el `WORDMAP_MOSAIC-SEN12-CC_5_cap_per_img_5_min_word_freq.json` del repositorio, que difiere del generado por `tools/create_input_files.py` aunque comparta nombre.
- Idioma de salida: las leyendas se generan en ingles segun el dataset; no se documenta soporte multilingue.
- Riesgo de alucinacion: como todo modelo generativo de texto, puede producir descripciones plausibles pero incorrectas sobre cambios no presentes en la imagen.
- Sesgos: el dataset MOSAIC-SEN12-CC condiciona la distribucion de tipos de cambio y regiones cubiertas; el rendimiento fuera de esa distribucion no esta documentado.
- Licencia: pesos bajo MIT, lo que permite uso comercial; el dataset asociado es CC BY 4.0 y requiere atribucion.
- Repositorio con 0 descargas y 2 likes en el momento de la consulta: ecosistema limitado y poca validacion independiente.
- No se documentan tecnicas de cuantizacion ni formatos alternativos (GGUF, ONNX), lo que limita el despliegue en entornos sin PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/MOSAICResearchGroup/DiME-TGF
- GitHub (codigo, preparacion del dataset e instrucciones): https://github.com/ChangeCapsInRS/MOSAIC-SEN12-CC
- Dataset MOSAIC-SEN12-CC en Zenodo: https://zenodo.org/records/25238716 (DOI 10.5281/zenodo.25238716)
- Articulo (DOI): https://doi.org/10.1109/LGRS.2026.3687910
- MOSAIC Research Group, Yildiz Technical University: https://avesis.yildiz.edu.tr/arastirma-grubu/mosaic
