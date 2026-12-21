# mitra-research/ct-idp-dinov3-vitb16

## Resumen

`mitra-research/ct-idp-dinov3-vitb16` es un clasificador de tomografia computarizada (TC) basado en un Vision Transformer DINOv3 ViT-B/16, entrenado como comparador ("comparator") dentro del estudio CT-IDP publicado en *Radiology: Artificial Intelligence*. El modelo toma cortes axiales de TC estandarizados y produce predicciones sobre 22 hallazgos prespecificados de fenotipado corporal y organico, sin necesidad de mascaras de segmentacion de organos en tiempo de inferencia.

El modelo se inicializa a partir de `facebook/dinov3-vitb16-pretrain-lvd1689m` de Meta y se afina sobre datos de TC. Su relevancia radica en que sirve como linea base end-to-end (2.5D tri-slice) frente al enfoque cuantitativo fisico 3D del estudio CT-IDP: en el conjunto interno Stanford MERLIN obtiene un AUROC medio de 0.880 frente a 0.897 del enfoque cuantitativo, y en el conjunto externo AMOS-MM / FLARE24 obtiene 0.756 frente a 0.780.

Cuenta con 85.683.492 parametros, un repositorio de 0,3 GB y una licencia DINOv3 de Meta (distinta de la licencia Apache-2.0 de los pesos lineales cuantitativos de CT-IDP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer DINOv3 ViT-B/16 (2.5D tri-slice) |
| Parametros totales | 85.683.492 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 224x224 en 3 cortes axiales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen medica, sin capacidades de texto) |
| Licencia | DINOv3 (Meta DINOv3 License, `license: other`) |
| Formato de pesos | safetensors (`model.safetensors`, 326,9 MB) |

## Arquitectura y entrenamiento

El modelo es un ViT-B/16 de la familia DINOv3 con 85,68 millones de parametros. La entrada consiste en tri-slices 2.5D: tres cortes axiales redimensionados bilinealmente a 224x224, extraidos de volumenes de D = 160 cortes axiales tras estandarizacion espacial `[1.5, 1.5, 3.0] mm` y `[224, 224, 160]`, con ventana de unidades Hounsfield `[-1000, +1000] HU`. Sobre la salida del transformer se aplica Global Average Pooling excluyendo el token CLS y los 4 tokens de registro, y una cabeza de clasificacion produce las predicciones para los 22 hallazgos prespecificados de CT-IDP.

El backbone se inicializa desde los pesos preentrenados de Meta `facebook/dinov3-vitb16-pretrain-lvd1689m` y se afina para la tarea de clasificacion de hallazgos en TC. El repositorio incluye `backbone_config.json`, lo que permite instanciar `DINOv3ViTModel` de forma nativa con `transformers >= 4.56.0` y cargar `model.safetensors` directamente, sin llamada en tiempo de ejecucion al repositorio restringido de Meta y sin mascaras de segmentacion de organos. El detalle del dataset de afinado, el numero de tokens o imagenes de entrenamiento y si se emplearon tecnicas de RLHF/DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Clasificacion de imagenes de TC en 22 hallazgos prespecificados de fenotipado corporal y organico (estudio CT-IDP).
- Inferencia end-to-end sin mascaras de segmentacion de organos.
- Procesamiento 2.5D tri-slice a partir de volumenes NIfTI de TC.
- Modo comparador head-to-head frente al enfoque cuantitativo fisico 3D de CT-IDP.
- Inferencia rapida: aproximadamente 1,5 s en GPU segun la model card.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agentes ni soporte multilingue: es un modelo exclusivamente de vision medica.

## Casos de uso

- Fenotipado corporal automatizado en cohortes de TC: el modelo predice los 22 hallazgos prespecificados directamente desde el volumen NIfTI, sin pipeline de segmentacion, lo que simplifica el procesado de grandes cohortes retrospectivas.
- Linea base de comparacion metodologica: sirve como referencia end-to-end para evaluar si un enfoque de Vision Transformer iguala al fenotipado fisico cuantitativo 3D en estudios de validacion.
- Investigacion en imagen medica: permite reproducir la Tabla 3 del manuscrito CT-IDP con `predict_dinov3_from_ct` y `predict_head_to_head_from_ct` sobre conjuntos como Stanford MERLIN o AMOS-MM / FLARE24.
- Triaje o cribado poblacional sobre TC abdominal: al no requerir segmentacion, puede ejecutarse sobre volumenes completos en ~1,5 s por examen en GPU, facilitando el procesado de miles de examenes.
- Validacion externa de modelos: su evaluacion en AMOS-MM / FLARE24 (1.107 examenes, 8 hallazgos, AUROC 0.756) lo hace util como punto de partida para estudiar generalizacion entre dominios.
- Docencia y demostracion: la Space interactiva del proyecto permite ilustrar la comparacion entre enfoques cuantitativos y basados en aprendizaje profundo sobre casos concretos.

## Benchmarks y rendimiento

Resultados de la Tabla 3 del manuscrito CT-IDP (22 hallazgos prespecificados):

| Cohorte | Hallazgos | Examenes | CT-IDP cuantitativo AUROC (AP) | DINOv3 ViT-B/16 AUROC (AP) | Delta AUROC pareado (CT-IDP - DINOv3) |
|---|---:|---:|---:|---:|---:|
| Stanford MERLIN (test interno) | 22 | 5.082 | 0.897 (0.713) | 0.880 (0.685) | +0.0164 (+0.0073 a +0.0253) |
| AMOS-MM / FLARE24 (test externo) | 8 | 1.107 | 0.780 (0.399) | 0.756 (0.348) | +0.0242 (+0.0067 a +0.0436) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 85,68 millones de parametros y pesos safetensors de 326,9 MB, la huella en FP32 ronda los 0,35 GB solo en pesos, mas activaciones de un ViT-B/16 a 224x224.
- GPU recomendadas: no disponible; la model card solo indica inferencia en GPU de aproximadamente 1,5 s por examen.
- Compatibilidad con GPU de consumo: previsiblemente si (el tamano de pesos es inferior a 1 GB), aunque no se confirma en la informacion proporcionada.
- Opciones de despliegue: libreria `ct-idp` (funciones `predict_dinov3_from_ct` y `predict_head_to_head_from_ct`) con `transformers >= 4.56.0` para instanciar `DINOv3ViTModel` desde `backbone_config.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~1,5 s por examen en GPU segun la model card; no se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | AUROC interno (MERLIN) | AUROC externo (AMOS-MM/FLARE24) | Licencia |
|---|---:|---|---:|---:|---|
| CT-IDP cuantitativo (`mitra-research/ct-idp`) | no disponible | Fenotipado fisico 3D con segmentacion | 0.897 | 0.780 | Apache-2.0 |
| CT-IDP DINOv3 ViT-B/16 (este modelo) | 85.683.492 | 2.5D tri-slice ViT, sin segmentacion | 0.880 | 0.756 | DINOv3 (Meta) |
| DINOv3 ViT-B/16 base (`facebook/dinov3-vitb16-pretrain-lvd1689m`) | no disponible | Backbone preentrenado sin cabeza de clasificacion CT | no aplica | no aplica | DINOv3 (Meta) |

No se dispone de otros comparadores de clasificacion de TC con los que contrastar en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia DINOv3 de Meta: no es Apache-2.0 y puede imponer restricciones al uso comercial; es necesario revisar el enlace de licencia antes de desplegar en produccion.
- Rendimiento inferior al enfoque cuantitativo CT-IDP en ambas cohortes (delta AUROC de +0.0164 interno y +0.0242 externo a favor del cuantitativo), por lo que no debe asumirse equivalencia.
- Evaluado en un subconjunto de 8 hallazgos en la cohorte externa frente a 22 en la interna; la generalizacion a otros hallazgos y centros no esta establecida.
- Depende de un preprocesado especifico (estandarizacion `[1.5, 1.5, 3.0] mm`, volumen `[224, 224, 160]`, ventana `[-1000, +1000] HU`); desviaciones en la preparacion de la imagen pueden degradar las predicciones.
- Modelo de investigacion en imagen medica: no se documentan validacion regulatoria, sesgos poblacionales ni riesgos de alucinacion (no genera texto).
- El repositorio tiene 56 descargas y 0 likes, lo que indica una adopcion muy limitada y poca validacion independiente hasta la fecha.
- No se proporcionan datos sobre cuantizacion, latencia en CPU ni soporte en frameworks distintos de `ct-idp` y `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/mitra-research/ct-idp-dinov3-vitb16
- Repositorio CT-IDP cuantitativo (Apache-2.0): https://huggingface.co/mitra-research/ct-idp
- Space interactivo del paper: https://huggingface.co/spaces/mitra-research/ct-idp
- Repositorio GitHub: https://github.com/mitra-research/ct-idp
- Backbone DINOv3 ViT-B/16 de Meta: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Licencia DINOv3: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m/blob/main/LICENSE.md
