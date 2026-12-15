# ayuX/diplomatic-edit-c2-siglip2-router

## Resumen

Diplomatic-Edit C2 es un modelo especializado en correccion post-OCR de transcripciones diplomaticas, desarrollado por el usuario ayuX sobre el proyecto hiroshi75/diplomatic. Combina una cabeza Transformer de edicion paralela de grafemas de 9,76 millones de parametros con el backbone visual congelado google/siglip2-base-patch16-naflex, formando un sistema de deteccion de errores y enrutamiento visual para OCR.

El modelo resuelve dos problemas concretos: por un lado, reduce la tasa de error de caracteres (CER) en transcripciones diplomaticas mediante edicion paralela en una sola pasada; por otro, actua como router de coste cero que identifica que lineas son inciertas para delegarlas a un VLM mas pesado (GLM-OCR o Qwen3-VL-4B/8B). Es relevante porque alcanza 150-189 lineas por segundo en Apple M5 Ultra MPS con restauracion inversa sin perdida del 100 %, lo que permite filtrar grandes volumenes de documentos historicos antes de invocar modelos multimodales costosos.

El modelo se entreno sobre el dataset BLN600 (pykale/bln600-img-patch, CC-BY-NC-ND-4.0) y su licencia es apache-2.0-weights-nc-data, con restriccion no comercial derivada de los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de edicion paralela de grafemas (cabeza) + SigLIP 2 NaFlex congelado (backbone visual) |
| Parametros totales | 9,76 M (cabeza de edicion); backbone SigLIP 2 base congelado no cuantificado en la ficha |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-weights-nc-data (codigo y pesos Apache-2.0; datos CC-BY-NC-ND-4.0) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La cabeza de edicion es un Transformer de edicion paralela de grafemas de 9,76 millones de parametros que opera en una sola pasada sobre la transcripcion OCR, prediciendo ediciones de caracteres de forma paralela en lugar de autoregresiva. El backbone visual es google/siglip2-base-patch16-naflex (revision @b53b807d) congelado, que aporta las caracteristicas visuales de la imagen del documento para guiar la deteccion de errores. El modelo se entreno sobre BLN600 (pykale/bln600-img-patch), un corpus de imagenes de documentos historicos con transcripciones diplomaticas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion detallada del dataset, ni si se aplico RLHF o DPO. La innovacion tecnica destacable es la edicion paralela con restauracion inversa sin perdida (100 % en val y test), que permite revertir las ediciones aplicadas y mantener trazabilidad completa, ademas del uso de umbrales de enrutamiento derivados de validacion (expected_edits) para el router C4.

## Capacidades

- Correccion post-OCR de transcripciones diplomaticas mediante edicion paralela de grafemas en una sola pasada.
- Deteccion de errores visuales en lineas de documento a partir de caracteristicas SigLIP 2.
- Enrutamiento zero-touch (C4): clasifica lineas como inciertas segun umbrales de expected_edits para derivarlas a un VLM mas pesado.
- Restauracion inversa sin perdida del 100 % de las ediciones aplicadas.
- Procesamiento a alta velocidad: 150,4 lineas/s en val y 189,0 lineas/s en test sobre Apple M5 Ultra MPS con batch 16.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, tool calling ni agentes multi-paso.

## Casos de uso

- Correccion masiva de transcripciones OCR de documentos historicos: el modelo reduce el CER de 7,05 % a 6,66 % en test (reduccion del 5,52 %) procesando 189 lineas/s, adecuado para digitalizar corpus diplomaticos de gran tamano en una pasada.
- Filtrado previo a VLM costoso: usando los umbrales C4 (por ejemplo val_top_25pct = expected_edits >= 8,378218), solo las lineas inciertas se envian a GLM-OCR o Qwen3-VL-4B/8B, reduciendo el coste computacional del pipeline.
- Auditoria y trazabilidad de ediciones: la restauracion inversa sin perdida del 100 % permite reconstruir la transcripcion OCR original a partir de la corregida, util en proyectos de humanidades digitales que exigen verificar cada cambio.
- Despliegue en estaciones de trabajo Apple Silicon: con 150-189 lineas/s en M5 Ultra MPS, es viable procesar lotes documentales en local sin GPU dedicada.
- Deteccion de lineas problematicas para revision humana: el router C4 prioriza las lineas con mayor expected_edits (top 10 %, 25 %, 50 %) para que un transcriptor humano revise solo los casos criticos.
- Integracion en pipelines de digitalizacion de archivos: el modelo actua como etapa intermedia entre el OCR bruto y la publicacion final, corrigiendo grafemas sin alterar el contenido diplomatico.

## Benchmarks y rendimiento

| Split | N | CER OCR bruto | CER C2 (reduccion) | Red. WER | Velocidad E2E (MPS b16) | Restauracion inversa |
|---|---:|---:|---:|---:|---:|---:|
| val | 1280 | 6,68 % | 6,39 % (+4,34 %) | +2,22 % | 150,4 l/s | 100,0 % |
| test (bloqueado) | 2379 | 7,05 % | 6,66 % (+5,52 %) | +2,57 % | 189,0 l/s | 100,0 % |

Umbrales C4 derivados de val:

| Umbral | Valor |
|---|---|
| val_top_10pct | expected_edits >= 15,109068 |
| val_top_25pct | expected_edits >= 8,378218 |
| val_top_50pct | expected_edits >= 4,435869 |
| val_top_75pct | expected_edits >= 2,010059 |
| val_top_90pct | expected_edits >= 1,001459 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo se ejecuta en Apple M5 Ultra MPS con batch 16.
- GPU recomendadas: no se especifican GPU NVIDIA; el rendimiento reportado es sobre Apple M5 Ultra MPS.
- Cabe en GPU consumer: no disponible; el dato de referencia es Apple Silicon (M5 Ultra).
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el uso se describe mediante scripts src/eval_c2_on_split.py y src/eval_c4_cascade.py del repositorio hiroshi75/diplomatic.
- Latencia y throughput: 150,4 lineas/s en val y 189,0 lineas/s en test en M5 Ultra MPS con batch 16.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. El modelo se plantea como etapa previa a GLM-OCR y Qwen3-VL-4B/8B, pero no se aportan metricas de esos sistemas para comparar.

## Limitaciones y advertencias

- Licencia apache-2.0-weights-nc-data: los pesos son Apache-2.0, pero el entrenamiento usa BLN600 con CC-BY-NC-ND-4.0, lo que restringe el uso comercial de los datos derivados.
- El backbone visual SigLIP 2 esta congelado; no se ha ajustado con los datos del corpus.
- El modelo esta especializado en transcripcion diplomatica; no se documentan capacidades generales de generacion, razonamiento ni multilingues.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni comportamiento fuera del dominio BLN600.
- Los umbrales C4 estan fijados a partir de val; su transferencia a otros dominios o corpus no esta validada.
- El tamano del repositorio es 0,0 GB, por lo que no se confirma la disponibilidad efectiva de los pesos en Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/ayuX/diplomatic-edit-c2-siglip2-router
- Repositorio del proyecto: https://github.com/hiroshi75/diplomatic
- Backbone visual: google/siglip2-base-patch16-naflex (revision @b53b807d)
- Dataset: pykale/bln600-img-patch
