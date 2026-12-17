# mitra-research/ct-idp-dinov3-vitb16

## Resumen

`ct-idp-dinov3-vitb16` es un clasificador de tomografía computarizada (TC) desarrollado por mitra-research que actúa como comparador (*comparator*) dentro del estudio CT-IDP, publicado en *Radiology: Artificial Intelligence*. Se trata de un Vision Transformer DINOv3 ViT-B/16 afinado para clasificar 30 hallazgos radiológicos a partir de cortes axiales de TC, usando una formulación 2.5D de triple corte (*tri-slice*) en lugar de un modelo 3D explícito.

El modelo se inicializa desde los pesos preentrenados de Meta `facebook/dinov3-vitb16-pretrain-lvd1689m` y se distribuye con `85.683.492` parámetros en un único `model.safetensors` de `326,9 MB`, junto con `backbone_config.json` y `config.json`. Su propósito es servir de línea base neuronal frente al fenotipado físico 3D cuantitativo de CT-IDP en dos cohortes: MERLIN de Stanford (prueba interna) y AMOS-MM / FLARE24 (prueba externa).

Es relevante porque demuestra que un ViT 2.5D con agregación global y una cabeza lineal de 30 hallazgos alcanza un AUROC de `0,880` en MERLIN y `0,756` en AMOS-MM, quedando a entre `0,016` y `0,024` puntos del enfoque cuantitativo, sin necesidad de máscaras de segmentación de órganos y con una inferencia de aproximadamente `1,5 s` en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer DINOv3 ViT-B/16 (2.5D, triple corte axial) |
| Parametros totales | 85.683.492 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen: 224×224 por corte, 3 cortes; volumen estandarizado a 224×224×160) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de imagen médica, sin entrada de texto) |
| Licencia | dinov3 (Meta DINOv3 License, `license: other`) |
| Formato de pesos | safetensors (`model.safetensors`, 326,9 MB) |

## Arquitectura y entrenamiento

El modelo es un ViT-B/16 de DINOv3 con `85.683.492` parámetros. La entrada es un volumen de TC estandarizado a `[224, 224, 160]` con espaciado `[1,5, 1,5, 3,0] mm` y ventana de unidades Hounsfield `[-1000, +1000] HU`. Sobre las `D = 160` cortes axiales se construyen tripletes 2.5D interpolados bilinealmente a `224×224`. El backbone procesa cada triplete y la representación se agrega mediante *Global Average Pooling* excluyendo el token CLS y 4 tokens de registro (*register tokens*), a lo que se añade una cabeza lineal de 30 hallazgos.

El backbone se inicializa desde `facebook/dinov3-vitb16-pretrain-lvd1689m` y se afina de extremo a extremo para la tarea de clasificación multi-etiqueta. El diseño de "zero-gate runtime" permite instanciar `DINOv3ViTModel` de forma nativa desde el `backbone_config.json` incluido (requiere `transformers >= 4.56.0`) y cargar `model.safetensors` directamente, sin llamadas en tiempo de ejecución al repositorio restringido de Meta y sin máscaras de segmentación de órganos. No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Clasificación multi-etiqueta de 30 hallazgos radiológicos en TC a partir de volúmenes axiales.
- Inferencia 2.5D sobre tripletes de cortes con agregación global y cabeza lineal.
- Funcionamiento sin máscaras de segmentación de órganos (solo requiere el volumen de TC).
- Inferencia rápida: aproximadamente `1,5 s` en GPU según la model card.
- Integración con el paquete `ct-idp` mediante `predict_dinov3_from_ct` y `predict_head_to_head_from_ct`.
- Comparación directa (*head-to-head*) con el método cuantitativo CT-IDP en el mismo pipeline.
- No dispone de soporte de texto, tool calling, agentes, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en imagen médica: usar el modelo como línea base neuronal para comparar métodos cuantitativos de fenotipado en TC, replicando el diseño del estudio CT-IDP en cohortes propias.
- Cribado automatizado de hallazgos en TC abdominal: clasificar 30 hallazgos de forma multi-etiqueta sobre volúmenes axiales sin necesidad de segmentación previa, lo que simplifica el preprocesado.
- Validación externa de modelos: evaluar el rendimiento en cohortes como AMOS-MM o FLARE24 para medir generalización frente a datos internos.
- Aceleración de lectura radiológica: generar puntuaciones por hallazgo que prioricen estudios para revisión humana en flujos de trabajo de radiología.
- Prototipado de pipelines de TC: integrar el modelo con `ct-idp` para obtener en una sola llamada la predicción DINOv3 y la comparación con CT-IDP cuantitativo.
- Reproducibilidad científica: ejecutar inferencia offline sin acceso al repositorio restringido de Meta, útil en entornos clínicos con redes aisladas.
- Evaluación de arquitecturas 2.5D frente a 3D: medir la brecha de rendimiento entre un ViT 2.5D y un enfoque físico 3D en tareas de clasificación de hallazgos.

## Benchmarks y rendimiento

Resultados publicados en la Tabla 3 del manuscrito CT-IDP:

| Cohorte | Hallazgos | Estudios | CT-IDP cuantitativo AUROC (AP) | DINOv3 ViT-B/16 AUROC (AP) | ΔAUROC pareado (CT-IDP − DINOv3) |
|---|---:|---:|---:|---:|---|
| Stanford MERLIN (prueba interna) | 22 | 5.082 | 0,897 (0,713) | 0,880 (0,685) | +0,0164 (IC +0,0074 a +0,0252) |
| AMOS-MM / FLARE24 (prueba externa) | 8 | 1.107 | 0,780 (0,399) | 0,756 (0,348) | +0,0242 (IC +0,0067 a +0,0436) |

No se han publicado en la información disponible otros benchmarks (MMLU, HumanEval, GSM8K u otros), al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con `85,7 M` parámetros en fp32 (aproximadamente `343 MB` de pesos) más activaciones de un ViT-B/16 sobre tripletes `224×224`, el consumo cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; la model card reporta aproximadamente `1,5 s` de inferencia en GPU.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, aunque no se detallan requisitos mínimos exactos.
- Opciones de despliegue: paquete `ct-idp` con `predict_dinov3_from_ct` y `predict_head_to_head_from_ct`; carga nativa de `DINOv3ViTModel` con `transformers >= 4.56.0`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de imagen).
- Latencia y throughput: aproximadamente `1,5 s` por estudio en GPU según la model card; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mitra-research/ct-idp-dinov3-vitb16` | 85,7 M | Volumen TC 224×224×160, tripletes 2.5D | MERLIN AUROC 0,880; AMOS-MM 0,756 | DINOv3 (Meta) | Hugging Face, pesos abiertos |
| CT-IDP cuantitativo (`mitra-research/ct-idp`) | no disponible | Requiere segmentación de órganos y máscaras | MERLIN AUROC 0,897; AMOS-MM 0,780 | Apache-2.0 | Hugging Face |
| `facebook/dinov3-vitb16-pretrain-lvd1689m` | ViT-B/16 (~86 M) | Imagen 2D genérica | Preentrenamiento general, sin cabeza de hallazgos | DINOv3 (Meta) | Hugging Face (repositorio restringido) |

No se dispone de comparativas con otros clasificadores de TC en la información proporcionada.

## Limitaciones y advertencias

- Licencia DINOv3 de Meta, distinta de Apache-2.0: es necesario revisar los términos del enlace de licencia antes de cualquier uso comercial.
- El modelo está diseñado como comparador de investigación; no se indica validación regulatoria ni uso clínico aprobado.
- Riesgo de alucinación o falsos positivos/negativos en hallazgos: los AUROC de 0,756 en prueba externa indican degradación al cambiar de cohorte.
- Dependencia de un preprocesado específico (espaciado `[1,5, 1,5, 3,0] mm`, reescalado a `[224, 224, 160]`, ventana `[-1000, +1000] HU`); desviaciones pueden afectar al rendimiento.
- La formulación 2.5D con tripletes axiales puede perder información volumétrica frente a modelos 3D.
- No se han publicado datos sobre sesgos demográficos, equidad entre subpoblaciones ni comportamiento en anatomías atípicas.
- No hay información sobre cuantizaciones ni despliegue en entornos de bajos recursos más allá de la carga en safetensors.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que refleja una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mitra-research/ct-idp-dinov3-vitb16
- Repositorio CT-IDP cuantitativo (Apache-2.0): https://huggingface.co/mitra-research/ct-idp
- Space interactivo del paper: https://huggingface.co/spaces/mitra-research/ct-idp
- Repositorio GitHub: https://github.com/mitra-research/ct-idp
- Backbone upstream (DINOv3 ViT-B/16): https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Licencia DINOv3: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m/blob/main/LICENSE.md
