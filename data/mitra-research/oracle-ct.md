# mitra-research/oracle-ct

## Resumen

ORACLE-CT es un conjunto de 13 checkpoints preentrenados para clasificación multi-etiqueta de enfermedades en TC (tomografía computarizada) 3D, desarrollado por MITRA Research. El modelo resuelve el problema de la clasificación de patologías radiológicas en volúmenes de TC abdominal mediante un mecanismo de atención enrutada por órganos ("organ-routed attention"), que incorpora máscaras de segmentación anatómica para guiar la agregación de características por órgano. La propuesta central es que la atención enrutada por órganos mejora la AUROC macro de forma consistente frente a pooling global (GAP) y pooling de atención sin máscaras.

El repositorio incluye variantes sobre cuatro backbones distintos (Pillar-0 3D, DINOv3 ViT-B/16 en 2.5D, Merlin-I3D y ResNet3D), lo que permite comparar el efecto del mecanismo de enrutamiento por órganos independientemente del extractor de características. Los pesos están verificados sobre el split de test oficial de Stanford MERLIN (n = 5.082), con AUROC macro de test entre 0,8003 y 0,8579 según variante. El modelo se distribuye bajo licencia Apache-2.0 para la arquitectura y el código, con atribuciones específicas para los pesos de los backbones derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador multi-etiqueta 3D con atención enrutada por órganos sobre backbone (Pillar-0, DINOv3 ViT-B/16 2.5D, Merlin-I3D o ResNet3D) |
| Parametros totales | No disponible (depende de la variante; el repo completo ocupa 6,5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión 3D, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de imagen médica) |
| Licencia | Apache-2.0 (arquitectura y código); pesos de backbones con licencias upstream (ECL-2.0, MIT, BSD-3-Clause/Apache-2.0, Meta DINOv3 License) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

ORACLE-CT es un clasificador multi-etiqueta de patologías sobre volúmenes de TC. El componente distintivo es un módulo de atención enrutada por órganos: en lugar de agregar las características espaciales con un pooling global (GAP) o con atención unaria sin restricciones espaciales, el modelo utiliza máscaras de segmentación anatómica para restringir la atención a regiones correspondientes a órganos concretos. Las variantes `masked-attn` incorporan estas máscaras, mientras que las variantes `unary-attn` y `gap` actúan como ablaciones sin máscaras. Algunas variantes (`masked-attn-scalar`) añaden además escalares por órgano a la representación agregada.

Los backbones evaluados son cuatro: Pillar-0 (volumen 384³ con 11 ventanas), DINOv3 ViT-B/16 en configuración 2.5D, Merlin-I3D (I3ResNet152) y ResNet3D (I3ResNet152). El entrenamiento se evalúa sobre el split oficial de Stanford MERLIN, con 5.018 volúmenes de validación y 5.082 de test. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF/DPO (no aplica en un clasificador). La segmentación automática de órganos para inferencia con máscaras se realiza mediante TotalSegmentator, según el script de ejemplo del repositorio.

## Capacidades

- Clasificación multi-etiqueta de enfermedades en TC abdominal 3D.
- Atención enrutada por órganos con máscaras de segmentación anatómica (variantes `masked-attn`).
- Modo sin máscaras (`gap`, `unary-attn`) para inferencia sin segmentación previa.
- Segmentación automática de órganos integrada mediante TotalSegmentator (`--auto-segment`).
- Evaluación sobre el split oficial de Stanford MERLIN (n = 5.082 en test).
- Cuatro backbones alternativos para ajustar el compromiso entre precisión y coste computacional.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling ni razonamiento multi-paso.

## Casos de uso

- Triaje radiológico automatizado: el modelo puede priorizar estudios de TC abdominal con mayor probabilidad de hallazgos patológicos, usando la variante `pillar-masked-attn-scalar` (AUROC macro de test 0,8579) para maximizar la sensibilidad en la cola de revisión.
- Investigación en imagen médica: comparar el efecto del enrutamiento por órganos frente a pooling global usando las ablaciones `masked-attn` vs `unary-attn` vs `gap` sobre el mismo backbone, con diferencias de AUROC de hasta ~0,06 puntos (0,8579 vs 0,8003 en Pillar-0).
- Detección multi-patología en cohortes de screening: clasificar simultáneamente múltiples hallazgos por volumen, aprovechando la naturaleza multi-etiqueta del modelo y la agregación por órgano.
- Pipeline de preprocesado con segmentación automática: integrar `--auto-segment` con TotalSegmentator para obtener máscaras de órganos y alimentar las variantes `masked-attn` sin anotación manual.
- Benchmarking de backbones 3D: usar los 13 checkpoints como referencia reproducible sobre MERLIN para evaluar nuevos extractores de características en clasificación de TC.
- Prototipado en demo interactiva: emplear el Space de Hugging Face para validar el comportamiento del modelo sobre volúmenes de ejemplo antes de integrarlo en un entorno local.
- Selección de variante según recursos: usar `dinov3-gap` (AUROC 0,8380, sin máscaras) en entornos con menos cómputo y `dinov3-masked-attn` (AUROC 0,8576) cuando se dispone de segmentación.

## Benchmarks y rendimiento

Resultados de AUROC macro sobre el split oficial de Stanford MERLIN (validación n = 5.018; test n = 5.082):

| Variante | Backbone | Máscaras | Val Macro-AUROC | Test Macro-AUROC |
|---|---|---|---|---|
| `pillar-masked-attn-scalar` | Pillar-0 (384³, 11-window) | Sí (+ escalares) | 0,8628 | 0,8579 |
| `pillar-masked-attn` | Pillar-0 (384³, 11-window) | Sí | 0,8627 | 0,8578 |
| `pillar-unary-attn` | Pillar-0 (384³, 11-window) | No | 0,8528 | 0,8473 |
| `pillar-gap` | Pillar-0 (384³, 11-window) | No | 0,8078 | 0,8003 |
| `dinov3-masked-attn` | DINOv3 ViT-B/16 (2.5D) | Sí | 0,8642 | 0,8576 |
| `dinov3-masked-attn-scalar` | DINOv3 ViT-B/16 (2.5D) | Sí (+ escalares) | 0,8607 | 0,8551 |
| `dinov3-unary-attn` | DINOv3 ViT-B/16 (2.5D) | No | 0,8496 | 0,8428 |
| `dinov3-gap` | DINOv3 ViT-B/16 (2.5D) | No | 0,8477 | 0,8380 |
| `merlin-masked-attn` | Merlin-I3D (I3ResNet152) | Sí | 0,8601 | 0,8541 |
| `merlin-unary-attn` | Merlin-I3D (I3ResNet152) | No | 0,8419 | 0,8351 |
| `merlin-gap` | Merlin-I3D (I3ResNet152) | No | 0,8338 | 0,8229 |
| `resnet3d-masked-attn` | ResNet3D (I3ResNet152) | Sí | 0,8545 | 0,8482 |
| `resnet3d-gap` | ResNet3D (I3ResNet152) | No | 0,8356 | 0,8288 |

La ganancia de `masked-attn` sobre `gap` en test es de +0,0576 en Pillar-0, +0,0196 en DINOv3, +0,0312 en Merlin y +0,0194 en ResNet3D. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) por tratarse de un modelo de imagen médica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repo completo ocupa 6,5 GB, pero el tamaño por checkpoint individual no se detalla.
- GPU recomendadas: no disponible. Los backbones 3D (Pillar-0 con volumen 384³) y los basados en I3ResNet152 son intensivos en memoria, por lo que se espera que requieran GPU con VRAM alta (A100/H100 o similar) para las variantes 3D completas; las variantes DINOv3 2.5D son más ligeras al operar sobre cortes 2D.
- GPU de consumo: no disponible. Las variantes 2.5D (DINOv3 ViT-B/16) son las candidatas más plausibles para GPU de consumo, pero no se confirma en la información.
- Opciones de despliegue: inferencia vía el repositorio oficial (`scripts/infer.py`), con soporte de `--auto-segment` mediante TotalSegmentator. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Test Macro-AUROC (MERLIN) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ORACLE-CT (`pillar-masked-attn-scalar`) | Clasificador TC 3D | Pillar-0 | 0,8579 | Apache-2.0 (arquitectura); ECL-2.0 (backbone) | Hugging Face + GitHub |
| ORACLE-CT (`dinov3-masked-attn`) | Clasificador TC 3D | DINOv3 ViT-B/16 2.5D | 0,8576 | Apache-2.0; Meta DINOv3 License | Hugging Face + GitHub |
| ORACLE-CT (`merlin-masked-attn`) | Clasificador TC 3D | Merlin-I3D | 0,8541 | Apache-2.0; MIT (backbone) | Hugging Face + GitHub |
| ORACLE-CT (`resnet3d-masked-attn`) | Clasificador TC 3D | ResNet3D | 0,8482 | Apache-2.0; BSD-3-Clause/Apache-2.0 | Hugging Face + GitHub |
| Pillar-0 (`YalaLab/Pillar0-AbdomenCT`) | Backbone TC 3D | — | No disponible | ECL-2.0 | Hugging Face |
| Merlin (`stanfordmimi/Merlin`) | Backbone TC 3D | — | No disponible | MIT | Hugging Face |

No se dispone en la información proporcionada de resultados de otros clasificadores de TC abdominal comparables sobre el mismo split de MERLIN. La comparativa interna entre variantes de ORACLE-CT es la única disponible.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: el modelo no está aprobado para uso diagnóstico clínico ("Research Use Only: Not cleared for clinical diagnostic use").
- Licencias upstream: las variantes `pillar-*` derivan de `YalaLab/Pillar0-AbdomenCT` (ECL-2.0); `merlin-*` de `stanfordmimi/Merlin` (MIT); `resnet3d-*` de torchvision ImageNet ResNet152 (BSD-3-Clause/Apache-2.0); `dinov3-*` están sujetas a la Meta DINOv3 License. La licencia Apache-2.0 del repo no sustituye a estas restricciones.
- Dependencia de segmentación: las variantes `masked-attn` requieren máscaras de órganos; sin ellas hay que recurrir a TotalSegmentator o a las variantes `gap`/`unary-attn`, con pérdida de AUROC (hasta ~0,06 puntos en Pillar-0).
- Sesgos conocidos: no disponibles en la información proporcionada. Al entrenarse sobre MERLIN, el rendimiento puede degradarse en distribuciones de TC distintas (otros escáneres, protocolos o poblaciones).
- Riesgo de falsos positivos/negativos: al ser un clasificador multi-etiqueta, no se reportan métricas de calibración ni umbrales operativos; la AUROC no informa del rendimiento a un punto de operación concreto.
- Limitaciones de idioma: no aplica (modelo de imagen).
- No se dispone de información sobre cuantización, latencia ni requisitos de memoria por variante, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mitra-research/oracle-ct
- GitHub: https://github.com/mitra-research/oracle-ct
- Demo interactiva: https://huggingface.co/spaces/mitra-research/oracle-ct
- Backbone Pillar-0: https://huggingface.co/YalaLab/Pillar0-AbdomenCT
- Backbone Merlin: https://huggingface.co/stanfordmimi/Merlin
- Licencia DINOv3: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
