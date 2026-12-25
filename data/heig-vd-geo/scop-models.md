# heig-vd-geo/scop-models

## Resumen
SCOP models es un catálogo de pesos y modelos en formato ONNX mantenido por HEIG-VD (INSIT) para el proyecto SCOP, una herramienta de fotogrametría de código abierto. Repositorio con 1,5 GB de modelos preentrenados destinados a tareas de segmentación semántica e image retrieval en pipelines fotogramétricos. Incluye UperNet+Swin-T exportado a ONNX a 576 px (clase "sky" a partir de ADE20K) y una versión rápida a 384 px, además de MegaLoc exportado a ONNX para recuperación de imágenes con descriptores de 8448 valores y entrada de 518 px.

Su relevancia radica en que actúa como espejo centralizado de pesos sin otra fuente pública y publícalos bajo licencia MIT, ofreciendo verificación SHA-256 de cada archivo y un esquema de contratos versionados (`models.json`, schema 1) que evita rupturas de compatibilidad entre versiones de SCOP. El catálogo se actualiza solo cuando el usuario lo solicita explícitamente; nunca de forma silenciosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ONNX exportado: UperNet+Swin-T (segmentación) y MegaLoc (image retrieval) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no MoE) |
| Longitud de contexto | no disponible (modelos de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
Los modelos incluidos son exportaciones ONNX de redes de visión preexistentes. UperNet+Swin-T proviene de `openmmlab/upernet-swin-tiny`, entrenado sobre ADE20K (segmentación semántica), exportado a 576 px con la softmax integrada en el grafo; SCOP conserva únicamente la clase `sky`. Existe una variante `_fast` a 384 px con aproximadamente el doble de velocidad en CPU. MegaLoc (de `gmberton/MegaLoc`) se exporta a ONNX con entrada de 518 px y produce un descriptor de 8448 valores, ejecutado con onnxruntime en CPU.

Los datos de entrenamiento de ADE20K están licenciados para investigación y educación, por lo que su uso comercial requiere verificar compatibilidad. MegaLoc está orientado a recuperación de imágenes entre pares para mejoras de vinculación, según el contexto de fotogrametría de la herramienta. No se reportan detalles adicionales sobre recintos de entrenamiento, tokens ni métodos de alineación (RLHF/DPO) en la información disponible.

## Capacidades
- Segmentación semántica de imágenes (clase cielo en UperNet+Swin-T exportado).
- Recuperación de imágenes mediante descriptores globales de 8448 dimensiones (MegaLoc).
- Ejecución en CPU mediante onnxruntime, sin requerir GPUs dedicadas.
- Verificación de integridad mediante SHA-256 de cada archivo descargado.
- Gestión de versiones mediante contratos (`contract`) que definen compatibilidad de entradas/salidas.
- Actualización explícita bajo demanda mediante `scop.utils.models.check_updates()` o la opción "Check for updates" en el diálogo "Models and caches".
- Uso en flujos de fotogrametría: enmascarado de cielo y emparejamiento de imágenes para comprobar/reconstruir correspondencias.

## Casos de uso
- Enmascarado de cielo en conjuntos de imágenes aéreas o terrestres: usar `sky.upernet_swin_t_ade.onnx` en el pipeline de SCOP para generar máscaras de cielo a 576 px antes de la reconstrucción, evitando puntos espurios en la nube o en el horizonte.
- Aplicación con recursos limitados de CPU: emplear la variante `sky.upernet_swin_t_ade_fast.onnx` a 384 px cuando el cómputo es limitado, obteniendo ~2x de velocidad a cambio de menor resolución de máscara.
- Emparejamiento de imágenes para reconstrucción 3D: usar `megaloc.onnx` con entrada de 518 px para obtener descriptores de 8448 valores y localizar pares visualmente cercanos en grandes colecciones, mejorando la inicialización de correspondencias entre vistas.
- Despliegue integrado en SCOP: el diálogo de "Models and caches" descarga y valida los modelos bajo demanda (SHA-256), ideal para equipos que necesitan reproducibilidad y actualizaciones controladas.
- Automatización de pipelines de fotogrametría en servidores: ejecutar los ONNX con onnxruntime en CPU dentro de scripts de procesamiento por lotes sin acceso a GPU.
- Auditoría de integridad y licencias: usar `models.json` para inventariar todos los modelos, sus licencias (MIT y restricciones de ADE20K) y tamaños antes de desplegar en entornos corporativos.
- Selección de modelo por componente: filtrar entradas de `models.json` por `contract` para asegurar que la versión de SCOP utilizada y el modelo instalado comparten interoperabilidad de entradas/salidas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma numérica; los modelos se ejecutan con onnxruntime en CPU según la documentación.
- GPU recomendadas: no disponible; el diseño prioriza ejecución en CPU.
- Compatibilidad con GPU de consumo: no disponible explícitamente; al ser modelos ONNX de visión con entrada hasta 576 px, se espera que funcionen en GPUs de consumo mediante onnxruntime con CUDA, pero no hay cifras confirmadas.
- Opciones de despliegue: onnxruntime (CPU), integrado en SCOP; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos de visión).
- Latencia y throughput: se indica que la variante `_fast` a 384 px es aproximadamente 2x más rápida que la versión a 576 px en CPU; no se dan valores absolutos.

## Comparativa con modelos similares
No disponible en la información proporcionada. Los modelos son exportaciones de `openmmlab/upernet-swin-tiny` y `gmberton/MegaLoc`; la diferencia frente a las fuentes originales es el empaquetado ONNX y la gestión centralizada vía `models.json`.

| Modelo | Formato | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SCOP sky (UperNet+Swin-T) | ONNX | 576 px | máscara (clase sky) | MIT (datos ADE20K con restricciones de investigación/educación) | Hugging Face (heig-vd-geo/scop-models) |
| SCOP sky fast | ONNX | 384 px | máscara (clase sky) | MIT | Hugging Face (heig-vd-geo/scop-models) |
| SCOP pairs (MegaLoc) | ONNX | 518 px | descriptor 8448 valores | MIT | Hugging Face (heig-vd-geo/scop-models) |

## Limitaciones y advertencias
- Los datos de entrenamiento de ADE20K tienen licencia para investigación y educación; verificar compatibilidad antes de uso comercial de las segmentaciones, aunque el empaquetado del modelo sea MIT.
- Los modelos sirven tareas de visión (segmentación y recuperación de imágenes); no son modelos de lenguaje y no aplican métricas de contexto/idiomas.
- La actualización de modelos nunca es silenciosa; requiere invocación explícita, lo que puede llevar a modelos desactualizados si no se revisa el catálogo.
- Los contratos (`contract`) limitan la compatibilidad: una versión concreta de SCOP solo usa entradas compatibles con su contrato, por lo que actualizar SCOP puede requerir actualizar modelos.
- El catálogo apunta en su mayoría a fuentes externas (Ultralytics en SWITCHdrive, LCD en GitHub, skyseg en Hugging Face); la disponibilidad depende de esos orígenes.
- No se reportan sesgos, tasas de alucinación ni evaluación cuantitativa de precisión.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/heig-vd-geo/scop-models
- Proyecto SCOP (código fuente): https://git.cephee.ch/adrien/scop
- UperNet+Swin-T (openmmlab): https://huggingface.co/openmmlab/upernet-swin-tiny
- MegaLoc (repositorio): https://github.com/gmberton/MegaLoc
- MegaLoc (pesos): https://huggingface.co/gberton/MegaLoc
- Referencia a skyseg en Hugging Face: no se proporciona URL concreta en la información disponible
