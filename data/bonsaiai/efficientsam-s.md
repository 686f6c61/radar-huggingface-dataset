# bonsaiai/EfficientSAM-S

## Resumen

EfficientSAM-S es un modelo de segmentacion de imagenes (mask generation) desarrollado originalmente por Yunyang Xiong y colaboradores (repositorio `yunyangx/EfficientSAM`), y empaquetado en este repositorio por `bonsaiai` como una conversion cuantizada orientada a unidades de procesamiento neuronal (NPU) y CPU. Se trata de una variante "pequena" (ViT-Small) de la familia EfficientSAM, disenada para producir mascaras de segmentacion cercanas a las de SAM con aproximadamente tres veces menos coste computacional que el modelo base.

El modelo resuelve la tarea de segmentacion de imagenes a partir de indicaciones (puntos, cajas o mascaras), generando mascaras de alta calidad sin necesidad de reentrenamiento. Su relevancia actual radica en que esta empaquetado para ejecutarse en hardware heterogeneo: NPU AMD Ryzen AI (XDNA2), Apple Neural Engine via Core AI, Qualcomm Hexagon via ggml, y CPU via Core ML. El repositorio ocupa 0,2 GB y los pesos completos declarados en los metadatos del Hub suman 23.850.880 parametros.

Es importante senalar que estos archivos solo funcionan con la libreria `bonsaiai`, no con transformers, llama.cpp ni ONNX, y que el `config.json` incluido es la lista de contenidos de bonsaiai, no una configuracion de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-Small (encoder de EfficientSAM, basado en segmentacion con indicaciones tipo SAM) |
| Parametros totales | 23.850.880 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | cuantizacion para NPU (formatos propietarios por backend: IRON para AMD, Core AI fp16, Core ML fp16, ggml-hexagon); no se detallan esquemas numericos concretos |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | formatos especificos de bonsaiai: `amd-xdna2` (IRON), `coreai`/`coreai-<chip>`, `coreml` (.mlpackage + .onnxpart), `ggml-hexagon` (GGUF) |

## Arquitectura y entrenamiento

EfficientSAM-S emplea un backbone ViT-Small dentro del esquema de segmentacion con indicaciones de SAM (encoder de imagen + decoder de mascaras). El modelo original `yunyangx/EfficientSAM` fue entrenado mediante destilacion desde SAM, de modo que el estudiante pequeno reproduce las mascaras del modelo grande con un coste mucho menor. La model card de este repositorio no aporta detalles sobre el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF/DPO (no aplicables a un modelo de vision de este tipo).

La innovacion relevante en este repositorio no es arquitectonica sino de despliegue: `bonsaiai` convierte los pesos originales a formatos ejecutables directamente sobre NPU sin conversion previa por parte del usuario. Se incluyen exportaciones para AMD XDNA2 (IRON), Apple Neural Engine (Core AI, con variantes compiladas por chip `coreai-h13g` a `coreai-h17g` y sus variantes c/s/d), Qualcomm Hexagon via ggml (GGUF) y CPU via Core ML. El modelo base fue fijado en el commit `1cf49585c39567bfc49e991ab8eb31f491ad4877`.

## Capacidades

- Generacion de mascaras de segmentacion de imagenes a partir de indicaciones (puntos, cajas, mascaras), tarea `mask-generation`.
- Segmentacion de objetos con calidad cercana a SAM usando un ViT-Small, con aproximadamente 3 veces el trabajo del modelo EfficientSAM mas pequeno.
- Ejecucion en NPU: AMD Ryzen AI (XDNA2, Strix Point y posteriores), Apple Neural Engine (macOS 27+), Qualcomm Hexagon (Windows on Arm) y CPU en cualquier sistema operativo soportado por bonsaiai.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision para segmentacion.
- No se menciona modo de razonamiento ni etiquetas think en la informacion disponible.

## Casos de uso

- Segmentacion interactiva en herramientas de edicion de imagen: el modelo genera mascaras a partir de clics o cajas del usuario, ejecutandose en la NPU del portatil (Ryzen AI o Mac con Neural Engine) sin enviar imagenes a la nube.
- Recorte automatico de sujetos en aplicaciones de fotografia: con 0,06-0,07 GB de descarga y menos de 0,5 GB de memoria en ejecucion, cabe en equipos de 16 GB y permite segmentar sujetos en local en tiempo casi interactivo.
- Anotacion asistida de datasets de vision: el modelo pre-segmenta objetos para acelerar el etiquetado manual en pipelines de entrenamiento de otros modelos.
- Procesamiento en el borde (edge) en Windows on Arm: mediante el paquete `ggml-hexagon` (GGUF, 0,03 GB) se ejecuta en la NPU Hexagon de portatiles Snapdragon, util para aplicaciones de vision en campo sin conexion.
- Segmentacion en pipelines medicos o industriales con requisitos de privacidad: al ejecutarse en CPU via Core ML o en NPU local, los datos de imagen no salen del dispositivo.
- Integracion en flujos de automatizacion de escritorio en macOS: la exportacion Core AI compilada por chip (`coreai-h13g` a `coreai-h17g`) permite invocar la segmentacion desde herramientas nativas con arranque rapido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo original `yunyangx/EfficientSAM` para conocer su rendimiento, pero no incluye cifras propias.

## Requisitos de hardware

- Memoria en ejecucion: 0,45 GB en AMD Ryzen AI NPU (XDNA2), 0,5 GB en Apple Neural Engine, 0,55 GB en Qualcomm Hexagon; en CPU no se especifica.
- Descarga por maquina: 0,07 GB (AMD XDNA2), 0,06 GB (Apple), 0,05 GB (Hexagon); el repositorio completo ocupa 0,2 GB.
- Memoria minima de maquina: 16 GB en los tres backends NPU documentados.
- GPUs: no se mencionan GPUs dedicadas (A100, H100, RTX 4090); el diseno apunta a NPU integradas y CPU.
- Cabe en equipos consumer con NPU: portatiles AMD Ryzen AI Strix Point o posteriores, cualquier Mac con Core AI (macOS 27+) y equipos Windows on Arm con Hexagon.
- Opciones de despliegue: exclusivamente la libreria `bonsaiai` (comando `bonsaiai-image segment -m EfficientSAM-S`); no es compatible con vLLM, llama.cpp, Ollama, TGI, transformers ni ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientSAM-S (este repo) | 23,85 M | Mask generation (ViT-Small) | no aplica | apache-2.0 | Solo via bonsaiai, formatos NPU/CPU |
| EfficientSAM (original, `yunyangx/EfficientSAM`) | no disponible en la informacion | Mask generation | no aplica | apache-2.0 | Pesos originales para frameworks de vision |
| EfficientSAM variante pequena (referida en la card) | no disponible | Mask generation (menos trabajo, ~1/3) | no aplica | apache-2.0 | Via bonsaiai |
| SAM (Segment Anything) | no disponible en la informacion | Mask generation | no aplica | no disponible | Pesos originales |

La comparativa se limita a lo documentado: este repositorio es una conversion cuantizada del EfficientSAM original para NPU, no un modelo nuevo. No hay datos de benchmarks ni de parametros de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Los archivos solo funcionan con la libreria `bonsaiai`; no son compatibles con transformers, llama.cpp ni ONNX, y el `config.json` no es una configuracion de transformers.
- Al ser una conversion cuantizada, puede haber perdida de precision en las mascaras respecto a los pesos originales en fp32; no se documenta el impacto numerico.
- La model card no detalla sesgos, tasa de alucinacion (no aplica en sentido estricto, pero si errores de segmentacion en objetos ambiguos) ni limitaciones de resolucion.
- La ejecucion en Windows mediante XRT para AMD XDNA2 no estaba verificada en el momento de publicar la card; solo Linux estaba comprobado.
- Las variantes `coreai-<chip>` requieren compilacion previa o compilacion en el primer uso si el chip no tiene carpeta dedicada.
- Licencia apache-2.0: permite uso comercial, pero el aviso de la card indica que el contenido derivado de los pesos cuantizados queda bajo la misma licencia.
- No hay datos de latencia ni throughput, por lo que no se puede garantizar rendimiento en produccion sin medirlo.
- El modelo no procesa texto ni idiomas; cualquier expectativa de capacidades linguisticas es erronea.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/EfficientSAM-S
- Modelo base: https://huggingface.co/yunyangx/EfficientSAM
- Repositorio de la libreria bonsaiai: https://github.com/shibukawa/bonsaiai
- Repositorio EfficientSAM y licencia: https://github.com/yformer/EfficientSAM/blob/main/LICENSE
