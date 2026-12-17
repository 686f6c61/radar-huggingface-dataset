# AyedaOk/okeinla

## Resumen

Okeinla 1.1 es un modelo de restauracion de imagen RAW desarrollado por Ayeda Okambawa (usuario AyedaOk en Hugging Face) que realiza de forma conjunta el denoising y el demosaicing de imagenes RAW con patron Bayer. El modelo parte de los pesos de Okeinla 1.0 (`iter_2940000.pt`) y su estado de Adam, y se ha ajustado finamente durante 100.000 actualizaciones del optimizador sobre los conjuntos RawNIND y Okeinla, con el termino perceptual VGG fijado a cero.

La arquitectura se basa en NAFNet, una red de restauracion de imagenes sin normalizacion por lotes, y se distribuye en formato PyTorch y ONNX (opset 20, float32), ademas de un paquete listo para usar en darktable. El repositorio ocupa 1,3 GB e incluye los pesos, el estado del optimizador, metadatos del adaptador RAW y configuraciones de entrenamiento.

Su relevancia radica en que integra en un unico modelo dos etapas tradicionalmente separadas del pipeline RAW (reduccion de ruido y demosaicing), lo que simplifica el procesado fotografico y permite desplegarlo en herramientas de revelado open source como darktable. La licencia GPL-3.0-only condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NAFNet (red de restauracion de imagen basada en bloques sin normalizacion por lotes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en float32) |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | GPL-3.0-only |
| Formato de pesos | PyTorch (`.pt`), ONNX (opset 20, float32), paquete darktable (`.dtmodel`) |

## Arquitectura y entrenamiento

Okeinla emplea la arquitectura NAFNet (Chen et al., ECCV 2022), un diseno de restauracion de imagen que prescinde de capas de normalizacion por lotes y utiliza bloques de atencion simplificada. El modelo toma imagenes RAW con patron Bayer como entrada y produce una salida conjunta de denoising y demosaicing en una sola pasada.

El entrenamiento parte de los pesos de Okeinla 1.0 (`iter_2940000.pt`) y su estado de Adam, con 100.000 actualizaciones adicionales del optimizador sobre los datos de RawNIND y el conjunto propio de Okeinla. El paso final de Adam es 111.425. La receta de perdidas proviene de RawForge/Restorer; en versiones anteriores se usaba VGG16 de torchvision con pesos de ImageNet como termino perceptual, pero el ajuste fino de la version 1.1 elimino ese termino. El repositorio incluye `training/args.yaml` con la configuracion de arquitectura para exportacion y `training/configs/` con las configuraciones de ajuste fino.

## Capacidades

- Denoising de imagenes RAW con ruido real (basado en RawNIND).
- Demosaicing de patrones Bayer, integrado en la misma inferencia que el denoising.
- Procesado conjunto denoising + demosaicing en una sola pasada.
- Exportacion a ONNX (opset 20, float32) para despliegue fuera de PyTorch.
- Integracion directa en darktable mediante el paquete `.dtmodel`.
- Reanudacion de entrenamiento con el estado de Adam incluido.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Revelado fotografico en darktable: el paquete `okeinla.dtmodel` permite aplicar denoising y demosaicing conjuntos dentro del flujo de revelado RAW de darktable, sustituyendo dos pasos separados por uno solo.
- Pipelines de fotografia computacional en Python: los pesos PyTorch permiten integrar el modelo en scripts de procesado por lotes de archivos RAW Bayer antes de la conversion a RGB.
- Despliegue en produccion con ONNX Runtime: el modelo `model_bayer.onnx` (opset 20, float32) se puede ejecutar en entornos C++, movil o servidor sin dependencia de PyTorch.
- Investigacion en restauracion de imagen: el codigo y las configuraciones de entrenamiento permiten reproducir o extender el ajuste fino sobre RawNIND y otros conjuntos RAW.
- Mejora de imagenes de camaras con sensores pequenos: el denoising aprendido sobre ruido real de RawNIND es adecuado para fotografia con ISO alto donde el ruido del sensor degrada el demosaicing.
- Preprocesado para vision por computador: reducir ruido y reconstruir color antes de tareas posteriores (deteccion, segmentacion) en imagenes RAW de alta relacion senal-ruido.
- Evaluacion comparativa de metodos JDDC (joint denoising, demosaicing and compression): el modelo sirve como referencia open source frente a propuestas de la literatura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,3 GB e incluye pesos PyTorch, estado de Adam, ONNX y paquete darktable, por lo que los pesos de inferencia son una fraccion de ese total.
- GPU recomendadas: no disponible; al ser un modelo NAFNet de restauracion de imagen, es compatible con GPU consumer y profesionales, pero no se especifican modelos concretos.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: PyTorch, ONNX Runtime (opset 20), darktable (`.dtmodel`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Okeinla 1.1 | NAFNet, denoising + demosaicing RAW Bayer | no disponible | no aplica | GPL-3.0-only | Hugging Face, ONNX, darktable |
| NAFNet (original) | NAFNet, restauracion de imagen general | no disponible | no aplica | MIT (arquitectura) | GitHub megvii-research |
| RawForge / Restorer | Restauracion RAW | no disponible | no aplica | no disponible | GitHub rymuelle/Restorer |
| RawNIND (metodo de referencia) | JDDC sobre RAW | no disponible | no aplica | dataset CC BY-SA 4.0 | paper arXiv:2501.08924 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia GPL-3.0-only: el uso en productos propietarios o distribuidos sin liberar codigo fuente queda restringido por las obligaciones copyleft.
- Los datasets RawNIND y Okeinla se distribuyen bajo CC BY-SA 4.0, con obligaciones de atribucion y compartir igual.
- El modelo esta especializado en imagenes RAW con patron Bayer; no se documenta soporte para otros patrones de sensor (X-Trans, Foveon, etc.).
- No se han publicado metricas de calidad (PSNR, SSIM) en la informacion disponible, por lo que el rendimiento real frente a alternativas no esta cuantificado.
- El ajuste fino 1.1 elimino el termino perceptual VGG; no se documenta el impacto de esa decision en la fidelidad perceptual.
- No se especifican sesgos, limitaciones de resolucion de entrada ni requisitos de normalizacion de los datos RAW.
- El modelo no tiene capacidades linguisticas ni de generacion de texto; no debe evaluarse con benchmarks de LLM.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema de usuarios muy reducido y soporte comunitario limitado.

## Enlaces

- Hugging Face: https://huggingface.co/AyedaOk/okeinla
- Paper RawNIND: https://arxiv.org/abs/2501.08924
- Codigo RawNIND: https://github.com/trougnouf/rawnind_jddc
- Dataset RawNIND: https://doi.org/10.14428/DVN/DEQCIM
- Codigo NAFNet: https://github.com/megvii-research/NAFNet
- Codigo RawForge / Restorer: https://github.com/rymuelle/Restorer
