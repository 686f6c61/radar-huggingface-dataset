# FortunatoC/ChemMind-V3

## Resumen

ChemMind V3.8.0 es un modelo de reconocimiento de entidades nombradas (NER) quimico de vocabulario abierto, desarrollado por FortunatoC y publicado en Hugging Face bajo licencia Apache-2.0. Etiqueta menciones de texto cientifico en cuatro clases: ORGANIC, INORGANIC, POLYMER y CHEM_OR_MAT, mediante un esquema de spans acotados y clasificacion multi-etiqueta orientado a literatura de quimica, biomateriales, ciencia de materiales y polimeros.

El modelo combina un codificador de subpalabras por hash (100.000 cubos sobre n-gramas xxhash de 3 a 6), un CharCNN de bytes con kernels de convolucion de tamano 2 a 5 y un contexto ID-CNN dilatado de 8 bloques, seguido de un constructor de spans de longitud 1 a 12 y un clasificador multi-etiqueta con temperatura y umbrales calibrados por clase. Cuenta con 17.280.777 parametros (12.800.000 filas de tabla hash y 4.480.777 en el backbone), muy por debajo de los modelos generativos, lo que permite inferencia en CPU a 12,7 ms de mediana por frase.

Su relevancia actual reside en que el paquete se distribuye como artefacto de despliegue doble: pesos maestros float32 en safetensors y un grafo ONNX autocontenido (opset 20, ejes dinamicos de batch, secuencia, subpalabras y bytes) que se ejecuta con onnxruntime sin necesidad de PyTorch. Esto lo hace adecuado para extraccion estructurada de entidades quimicas en pipelines documentales, con una puerta orientada a modelos por encima de las alternativas de extraccion por LLM en terminos de coste y latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de subpalabras por hash + CharCNN de bytes + ID-CNN dilatado + constructor de spans acotados + clasificador multi-etiqueta |
| Parametros totales | 17.280.777 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Campo receptivo de aproximadamente 40 o mas tokens; sin ventana de contexto declarada en tokens |
| Tipos de cuantizacion | No disponible (se distribuyen pesos float32; el grafo ONNX es eval/float32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (master float32) y ONNX (opset 20) |

## Arquitectura y entrenamiento

La arquitectura se articula en cinco etapas. El encoder de subpalabras por hash proyecta n-gramas xxhash de longitud 3 a 6 en 100.000 cubos con dimension d_w=128 y agregacion media enmascarada (padding_idx=0). El CharCNN de bytes opera sobre simbolos UTF-8 codificados en 257 valores, con kernels de convolucion (2, 3, 4, 5), hasta 24 bytes por token y dimension d_c=128. A continuacion, un ID-CNN dilatado de 8 bloques con dilataciones (1, 2, 4, 8, 1, 2, 4, 1), d_h=256, GELU exacta y LayerNorm proporciona el contexto de aproximadamente 40 o mas tokens.

El constructor de spans acotados evalua longitudes L=1 a 12 con las caracteristicas `[h_start ; h_end ; len_emb]` y una unica interaccion Conv2d de 3x3 sobre la rejilla (T, L). El clasificador multi-etiqueta tiene estructura 528→528→4 con temperatura y umbrales por clase definidos en `calib.json`. Se incluyen una cabeza auxiliar de "mentionness" y una cabeza residual PolyabsAdapter que enruta las filas de polymerabstracts y polydb-organic. El backbone fue preentrenado con aprendizaje autosupervisado sobre un corpus sin fugas y se emplean pesos EMA.

El modelo se entreno con los datasets `open-mixb/sofc-exp`, `lamm-mit/bio-materials-text-60K` y `Ayodele01/PolyDB-SFT-Open` (todos en ingles). No se especifica en la informacion disponible el numero total de tokens, la composicion detallada del dataset ni si hubo RLHF o DPO, dado que no es un modelo generativo y la senal de entrenamiento es supervision de etiquetas. El release es `v3.8.0+d20261227.01`, con commit git `2f06ebaf4b73` y snapshot de datos `data/processed/s14_2026.12.26_3142fc`.

## Capacidades

- Reconocimiento de entidades quimicas multi-etiqueta en cuatro clases: ORGANIC, INORGANIC, POLYMER y CHEM_OR_MAT.
- Vocabulario abierto mediante el mecanismo de hash, sin depender de un diccionario cerrado de entidades.
- Deteccion de menciones de longitud variable mediante spans acotados de 1 a 12 tokens.
- Fragmentacion y recomposicion de entidades mediante la funcion `chemmind.decoding.merge_adjacent_entities` para spans contiguos.
- Clasificacion calibrada por clase con temperatura y umbrales ajustables en `calib.json`.
- Filtrado de falsos positivos mediante lista de solventes (`stoplist.txt`) aplicada tras la decodificacion.
- Inferencia en CPU via onnxruntime y en GPU con latencias bajas (p50 4,7 ms en GPU).
- Enrutamiento especifico para documentos de polimeros mediante la cabeza PolyabsAdapter.
- Salida determinista en modo umbral, con poda de mentionness desactivada por defecto (epsilon=0).
- Solo procesa texto en ingles; no dispone de generacion, razonamiento, tool calling ni capacidades multimodales.

## Casos de uso

- Extraccion de entidades quimicas en revision sistematica de literatura: procesar articulos de quimica y materiales con el grafo ONNX en CPU para consolidar listados de compuestos ORGANIC e INORGANIC antes de una etapa de normalizacion o curado manual.
- Indexacion de repositorios de biomateriales: enriquecer bases de datos internas con campos estructurados de compuestos polimericos detectados en abstracts, usando la cabeza PolyabsAdapter para las fuentes de polymerabstracts y polydb-organic.
- Construccion de pipelines de mineria de datos quimicos: insertar el modelo en un ETL que consuma PDFs convertidos a texto y aplique normalizacion Unicode, tokenizacion y extraccion de features con `chemmind` para producir registros tabulares con entidades y confianza por clase.
- Analisis de patentes y documentos tecnicos: detectar sistematicamente menciones de materiales, solventes y polimeros en corpus extensos con la lista `stoplist.txt` para reducir falsos positivos de disolventes.
- Enriquecimiento de catalogos industriales: extraer compuestos quimicos de fichas tecnicas y hojas de datos de seguridad para completar taxonomias y detectar duplicados por sinonimos detectados en texto.
- Asistencia a curadores en laboratorios: generar sugerencias de entidades con probabilidad por clase y umbrales ajustables, de modo que el curador revise solo casos por encima del umbral configurado.
- Integracion en un asistente documental como DocuMind: ejecutar el grafo ONNX en proceso con onnxruntime, sin dependencia de PyTorch, para etiquetar menciones sin exponer datos en servicios externos.
- Clasificacion de subcorpus de polimeros: usar `polyabs_mask` para activar la cabeza residual en filas enrutadas y mejorar la extraccion en documentos de polymerabstracts.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Val macro-F1 | 0.8533 |
| Val NLL | 0.004627 |
| Test macro-F1 | 0.8268 |
| Golden-200 (Pareto 2026) — estricto | 0.7856 |
| Golden-200 (Pareto 2026) — relajado | 0.8352 |
| Golden-200 (Pareto 2026) — macro | 0.6583 |
| original5 macro-F1 | 0.5553 |
| polymerabstracts-ORGANIC estricto | 0.2764 |
| Latencia GPU p50 / p95 (golden-200, batch=1, frase unica) | 4,7 ms / 6,8 ms |
| Latencia CPU p50 (golden-200, batch=1, frase unica) | 12,7 ms |

No se han publicado en la informacion disponible resultados comparativos frente a modelos alternativos en MMLU, HumanEval o GSM8K, que no aplican a esta tarea. El unico dato comparativo externo citado en la model card es que Shetty et al. (RSC Advances, 2026-12-22) reportan un techo F1 de hasta el 37 % para SOTA de aprendizaje profundo hibrido sobre el subset polymerabstracts-ORGANIC.

## Requisitos de hardware

- VRAM estimada para inferencia: el grafo es float32 y el repo pesa 0,1 GB; el modelo cabe con amplitud en cualquier GPU consumer. No se especifica un requisito minimo de VRAM mas alla de esta cifra.
- GPU recomendadas: no se listan GPU recomendadas por el autor. Por tamano (17,3 M de parametros) cualquier GPU con al menos 1 GB libre puede ejecutarlo; con fines de referencia, H100, A100 o RTX 4090 son sobredimensionadas y su uso se justificaria solo por volumen agregado.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna con onnxruntime o PyTorch.
- Opciones de despliegue: onnxruntime (CPU o GPU, proveido oficial en la model card), safetensors con PyTorch y el pipeline `chemmind` para normalizacion, tokenizacion y extraccion de features. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de token-classification.
- Latencia y throughput estimados: latencia p50 de 4,7 ms en GPU y 12,7 ms en CPU por frase unica en batch=1 (golden-200). No se publica throughput agregado en peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ChemMind V3.8.0 | 17,28 M | NER quimico multi-etiqueta de vocabulario abierto | Campo receptivo ~40+ tokens | Test macro-F1 0.8268; golden-200 estricto 0.7856 | Apache-2.0 | Hugging Face, ONNX + safetensors |
| Hybrid-DL SOTA en polymerabstracts-ORGANIC (Shetty et al., 2026) | No disponible | Extraccion de datos de polimeros | No disponible | F1 <= 37 % en el mismo subset | No disponible | Referencia en articulo, no distribuido en el Hub segun la informacion disponible |
| Modelos de NER quimico basados en LLM | No disponible | Token classification via prompt | No disponible | No disponible | Variable | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar parametros, contexto y rendimiento frente a alternativas concretas del Hub como ChemDNER, BioBERT quimico o similares. La model card no incluye tabla comparativa con modelos de la misma categoria.

## Limitaciones y advertencias

- PolymerAbstracts ORGANIC es un subset con techo bajo: el propio autor cita un F1 SOTA de hasta 37 % en la literatura y reporta un estricto de 0.2764 para ChemMind V3.8.0. Los valores por debajo de 0,35 deben interpretarse como limite del dato, no como fallo del modelo.
- El subset original5 (heterogeneo y externo) obtiene un macro-F1 de 0.5553, notablemente inferior al del conjunto de validacion.
- Los spans estan limitados a L_max=12 tokens, por lo que macros ciclos IUPAC extremadamente largos quedan truncados y requieren recomposicion mediante `merge_adjacent_entities`.
- El modelo solo procesa texto en ingles; no hay soporte declarado de otros idiomas, lo que limita su uso en documentacion en castellano o multilingue.
- `model.onnx` es exclusivamente un grafo de inferencia (eval/float32, sin operaciones de entrenamiento); el entrenamiento y el ajuste fino viven en el repositorio `chemmind`.
- La decodificacion es determinista en modo umbral; la poda por mentionness esta desactivada por defecto (epsilon=0), por lo que el comportamiento depende de los umbrales de `calib.json`.
- Riesgo de alucinacion no aplica en el sentido generativo, pero existen riesgos de falsos positivos y falsos negativos en menciones ambiguas o abreviaturas no vistas en entrenamiento; la lista `stoplist.txt` solo mitiga disolventes.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales segun el texto de la licencia, siempre que se cumplan los requisitos de atribucion y aviso.
- En produccion conviene fijar los umbrales de `calib.json` sobre datos propios, dado que las metricas reportadas corresponden a los conjuntos de evaluacion del autor (val, test, golden-200 y original5).
- El modelo no genera texto, no admite tool calling ni razonamiento multi-paso: su salida es un conjunto de spans etiquetados con probabilidad, lo que exige etapas posteriores de post-procesado y agregacion.

## Enlaces

- Hugging Face: https://huggingface.co/FortunatoC/ChemMind-V3
- Repositorio `chemmind` (referenciado en la model card, sin URL explicita en la informacion disponible)
- Dataset `open-mixb/sofc-exp`: referenciado en la model card, URL no disponible en la informacion proporcionada
- Dataset `lamm-mit/bio-materials-text-60K`: referenciado en la model card, URL no disponible en la informacion proporcionada
- Dataset `Ayodele01/PolyDB-SFT-Open`: referenciado en la model card, URL no disponible en la informacion proporcionada
- Referencia a Shetty et al., RSC Advances, 2026-12-22, "Polymer data extraction using hybrid deep learning architectures": citada en la model card, URL no disponible en la informacion proporcionada
