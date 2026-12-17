# mitra-research/janus

## Resumen

JANUS es un sistema neuro-simbolico de clasificacion multi-etiqueta de tomografias computarizadas (TC) desarrollado por MITRA Research y presentado en MICCAI 2026 (arXiv:2605.13813). Combina representaciones visuales extraidas con un backbone DINOv3 ViT-B/16 en modo 2.5D o un I3ResNet152 3D con fenotipos anatomicos cuantitativos derivados de mascaras de organos (segmentacion automatica mediante TotalSegmentator) y escalares CT-IDP, fusionados mediante mecanismos de atencion enmascarada o compuertas elemento a elemento.

El modelo resuelve la clasificacion multi-etiqueta de hallazgos radiologicos sobre el conjunto de datos Stanford MERLIN, con 5.082 estudios en el split de test oficial. Su relevancia radica en que demuestra que integrar variables simbolicas interpretables (mascaras y escalares cuantitativos) junto con caracteristicas visuales mejora de forma medible el rendimiento frente a enfoques puramente visuales: la variante insignia `gated-fusion` alcanza un macro-AUROC de 0,8787 en test, frente a 0,8423 de la variante visual sin mascaras ni escalares (`gap`).

El repositorio publica seis checkpoints en formato safetensors (2,4 GB en total) bajo licencia Apache-2.0 para el codigo y la arquitectura, con restricciones adicionales derivadas de los pesos upstream de DINOv3. No es un modelo de lenguaje: no genera texto ni soporta conversacion, tool calling o agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (DINOv3 ViT-B/16, 2.5D) o CNN 3D (I3ResNet152) con cabezas de fusion neuro-simbolica (gated fusion, masked attention, scalar fusion, GAP) |
| Parametros totales | No disponible de forma desglosada; el repo ocupa 2,4 GB para 6 checkpoints |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision/clasificacion, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin versiones cuantizadas publicadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 para arquitectura, cabezas y codigo; variantes DINOv3 sujetas a Meta DINOv3 License; variantes `resnet3d-*` con pesos derivados de ResNet152 (BSD-3-Clause / Apache-2.0) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

JANUS propone una integracion neuro-simbolica en la que la rama visual procesa el volumen de TC y una rama simbolica aporta dos tipos de variables interpretables: mascaras de organos obtenidas con TotalSegmentator y escalares CT-IDP (fenotipos anatomicos cuantitativos derivados de la TC). Segun la variante, la fusion se realiza mediante compuertas elemento a elemento (`gated-fusion`), atencion enmascarada sobre las regiones segmentadas (`masked-attn`, `resnet3d-masked-attn`), concatenacion de escalares (`scalar-fusion`) o pooling global sin informacion simbolica (`gap`, `resnet3d-gap`).

El backbone visual es DINOv3 ViT-B/16 en configuracion 2.5D (cuatro de las seis variantes) o I3ResNet152 en 3D (dos variantes). La evaluacion se realiza sobre el split de test oficial de Stanford MERLIN con 5.082 estudios y un split de validacion con 5.018. No se detallan en la informacion disponible el numero de tokens o volumenes de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de ajuste fino supervisado especificas mas alla del entrenamiento de las cabezas de clasificacion.

## Capacidades

- Clasificacion multi-etiqueta de hallazgos radiologicos en TC a partir de estudios volumetricos (NIfTI, `.nii.gz`).
- Segmentacion automatica de organos integrada en el pipeline de inferencia (`--auto-segment` con TotalSegmentator) para las variantes que requieren mascaras.
- Extraccion y uso de fenotipos anatomicos cuantitativos (escalares CT-IDP) en las variantes `gated-fusion` y `scalar-fusion`.
- Inferencia sin mascaras en las variantes `gap` y `resnet3d-gap`, utiles cuando no se dispone de segmentacion.
- Procesamiento 2.5D (DINOv3) o 3D completo (I3ResNet152) segun la variante seleccionada.
- No soporta generacion de texto, razonamiento conversacional, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Triaje automatizado de TC toracicas o abdominales: el modelo puede priorizar estudios con mayor probabilidad de hallazgos multiples gracias a su clasificacion multi-etiqueta, usando la variante `gated-fusion` con segmentacion automatica para maximizar el macro-AUROC.
- Investigacion clinica retrospectiva: clasificacion masiva de cohortes de TC almacenadas en NIfTI para construir etiquetas debiles o estratificar pacientes en estudios epidemiologicos, aprovechando el pipeline de inferencia por lotes del repositorio.
- Validacion de pipelines de segmentacion: las variantes `masked-attn` y `resnet3d-masked-attn` permiten cuantificar el impacto de la calidad de las mascaras de organos en el rendimiento final, util para auditar herramientas como TotalSegmentator.
- Desarrollo de modelos neuro-simbolicos: el codigo Apache-2.0 y las seis variantes sirven como linea base reproducible para investigar fusion de caracteristicas visuales con variables simbolicas interpretables en imagen medica.
- Prototipado en entornos sin GPU de gran memoria: las variantes basadas en DINOv3 ViT-B/16 2.5D son mas ligeras que las 3D y permiten pruebas rapidas en GPUs de gama media.
- Demostraciones interactivas y docencia: el Space de Hugging Face permite probar la inferencia sobre estudios de ejemplo sin montar infraestructura local.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre Stanford MERLIN (macro-AUROC):

| Variante | Backbone | Mascaras | Escalares CT-IDP | Val (n=5.018) | Test (n=5.082) |
|---|---|---|---|---|---|
| `gated-fusion` (insignia) | DINOv3 ViT-B/16 2.5D | Si | Si (gate) | 0,8811 | 0,8787 |
| `masked-attn` | DINOv3 ViT-B/16 2.5D | Si | No | 0,8667 | 0,8604 |
| `resnet3d-masked-attn` | I3ResNet152 3D | Si | No | 0,8648 | 0,8480 |
| `gap` | DINOv3 ViT-B/16 2.5D | No | No | 0,8488 | 0,8423 |
| `scalar-fusion` | DINOv3 ViT-B/16 2.5D | Si | Si (concat) | 0,8332 | 0,8337 |
| `resnet3d-gap` | I3ResNet152 3D | No | No | 0,8318 | 0,8228 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo, AUPRC por etiqueta o comparativas con otros modelos de la literatura).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo completo ocupa 2,4 GB para seis checkpoints, lo que sugiere que cada variante individual es manejable en GPUs consumer, pero no se publican cifras de memoria en inferencia.
- GPU recomendadas: no disponible. Por el tamano del backbone (ViT-B/16 o ResNet152 inflado), es razonable esperar que funcione en GPUs consumer de gama media-alta, aunque el autor no lo confirma.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: inferencia via el repositorio oficial (`scripts/infer.py`) con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con modelos externos. Como referencia interna, la tabla de benchmarks muestra la progresion entre las seis variantes de JANUS, con una diferencia de 0,0564 puntos de macro-AUROC en test entre la variante insignia (`gated-fusion`, 0,8787) y la mas simple (`resnet3d-gap`, 0,8228).

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: el autor indica explicitamente que no esta aprobado para uso clinico diagnostico.
- Licencia mixta: aunque el codigo y la arquitectura son Apache-2.0, las variantes basadas en DINOv3 estan sujetas a la Meta DINOv3 License, que puede imponer restricciones adicionales para uso comercial; es necesario revisar sus terminos antes de desplegar.
- Dependencia de segmentacion: las variantes con mascaras requieren TotalSegmentator, lo que anade coste computacional y puede introducir errores propagados al clasificador.
- Riesgo de sesgo y alucinacion: no se documentan analisis de sesgo demografico ni de calibracion en la informacion disponible; como todo modelo de clasificacion medica, puede producir falsos positivos y negativos con impacto clinico.
- Dominio limitado: evaluado unicamente sobre Stanford MERLIN; el rendimiento fuera de ese dominio (otras instituciones, equipos o protocolos de TC) no esta caracterizado.
- Sin soporte de lenguaje: no debe usarse para generar informes radiologicos ni para tareas de texto.
- Repositorio recien creado (diciembre de 2026) con 0 descargas y 0 likes en el momento de la consulta; el ecosistema de terceros y el soporte comunitario son inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/mitra-research/janus
- Repositorio GitHub: https://github.com/mitra-research/janus
- Demo interactiva: https://huggingface.co/spaces/mitra-research/janus
- Paper (arXiv): https://arxiv.org/abs/2605.13813
- Licencia DINOv3 de Meta: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
