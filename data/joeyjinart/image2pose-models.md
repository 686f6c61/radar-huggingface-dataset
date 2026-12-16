# JoeyJinArt/image2pose-models

## Resumen

`JoeyJinArt/image2pose-models` es un repositorio de redistribucion que contiene copias sin modificar de los pesos del modelo **SAM 3D Body (DINOv3)** de Meta Platforms, junto con un detector de personas RTMDet-m en formato ONNX. No es un modelo propio de JoeyJinArt: el repositorio actua como espejo de los ficheros oficiales de `facebook/sam-3d-body-dinov3` para que la aplicacion de escritorio image2pose pueda descargarlos automaticamente en su primer arranque.

El modelo resuelve el problema de la recuperacion de malla corporal humana 3D (human mesh recovery) a partir de una imagen: detecta personas y estima su pose y forma corporal tridimensional. La relevancia de esta copia radica en la verificacion de integridad (hashes SHA-256 identicos a los originales de Meta) y en que el detector RTMDet-m se distribuye bajo Apache 2.0, mientras que los pesos de SAM 3D Body quedan sujetos a la SAM License.

El repositorio ocupa 2,9 GB y se distribuye en formato PyTorch (`.ckpt` y `.pt`) mas un ONNX para el detector. No es un modelo de lenguaje: no tiene parametros de lenguaje, contexto textual ni capacidades de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 3D Body con backbone DINOv3 (vision) + detector RTMDet-m (COCO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch; ONNX sin cuantizar) |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | SAM License (pesos SAM 3D Body); Apache 2.0 (RTMDet-m) |
| Formato de pesos | PyTorch (`.ckpt`, `.pt`), ONNX (detector), YAML (configuracion) |

## Arquitectura y entrenamiento

El componente principal es SAM 3D Body con backbone DINOv3, orientado a la recuperacion de mallas humanas 3D. Se acompaña de `assets/mhr_model.pt`, el modelo corporal Momentum Human Rig (MHR) de Meta, distribuido bajo Apache 2.0 dentro del release de SAM 3D Body. El pipeline completo combina un detector de personas RTMDet-m (entrenado solo en COCO) que localiza a las personas en la imagen, incluidas las que se tocan entre si, y despues ejecuta el modelo de pose 3D sobre cada deteccion.

Los ficheros son copias byte a byte de los originales de Meta: `model.ckpt`, `assets/mhr_model.pt`, `model_config.yaml` y `LICENSE` mantienen los hashes SHA-256 oficiales. El ONNX del detector (`person_detector/rtmdet_m_coco.onnx`) procede del checkpoint oficial `rtmdet_m_8xb32-300e_coco_20220719_112220-229f527c.pth` exportado con MMDeploy incluyendo NMS; se verifico que las 122 convoluciones del checkpoint oficial (con BatchNorm plegada) estan contenidas sin cambios en el ONNX. No se dispone de datos sobre el numero de tokens, composicion del dataset ni si hubo RLHF/DPO, al no ser un modelo de lenguaje.

## Capacidades

- Deteccion de personas en imagen mediante RTMDet-m (COCO), incluyendo personas en contacto fisico.
- Recuperacion de malla corporal humana 3D (human mesh recovery) a partir de imagen.
- Estimacion de pose 3D por persona detectada.
- Uso del modelo corporal MHR (Momentum Human Rig) para representar la forma humana.
- Ejecucion en escritorio mediante la aplicacion image2pose (descarga automatica de pesos).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Captura de pose para animacion 3D: el pipeline detecta personas con RTMDet-m y extrae la malla corporal con SAM 3D Body para retargetear la pose a un rig en herramientas de animacion.
- Reconstruccion de avatares: a partir de una foto se obtiene una malla humana 3D que puede usarse como base para avatares en entornos de realidad virtual o videojuegos.
- Analisis biomecanico y deportivo: estimacion de pose 3D por persona para medir angulos articulares en imagenes de entrenamiento o rehabilitacion.
- Pruebas de realidad aumentada: superponer elementos virtuales alineados con el cuerpo estimado en 3D a partir de una imagen fija.
- Investigacion en vision por computador: banco de pruebas reproducible con hashes verificados para comparar metodos de human mesh recovery.
- Aplicaciones de escritorio offline: image2pose descarga estos pesos en el primer arranque para ofrecer conversion imagen-a-pose sin depender de servicios en la nube.
- Generacion de datasets de pose: procesar lotes de imagenes para obtener poses 3D etiquetadas que alimenten modelos posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 2,9 GB, por lo que se requiere al menos esa capacidad de almacenamiento y VRAM proporcional para cargar los pesos completos en punto flotante.
- GPU recomendadas: no disponible. El modelo usa PyTorch y puede ejecutarse en GPU NVIDIA con CUDA; el detector ONNX puede ejecutarse en CPU o GPU segun el runtime.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el tamano de 2,9 GB sugiere que puede caber en GPUs de consumo con VRAM suficiente, pero no hay datos oficiales.
- Opciones de despliegue: aplicacion de escritorio image2pose (flujo previsto por el autor); inferencia PyTorch para los pesos SAM 3D Body; runtime ONNX para el detector RTMDet-m. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de human mesh recovery ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Los pesos de SAM 3D Body estan sujetos a la SAM License, no a una licencia permisiva; cualquier uso debe cumplir sus terminos y Meta puede actualizarla.
- Restricciones de trade controls: el uso debe cumplir controles de exportacion de EE. UU., ONU, UE y Reino Unido; prohibido para fines militares, nucleares, espionaje o desarrollo de armas (seccion 1.b.v de la SAM License).
- El detector RTMDet-m se entreno solo en COCO, por lo que su precision puede degradarse en dominios fuera de distribucion.
- El repositorio no es oficial de Meta y no esta afiliado ni respaldado por Meta; es una copia mantenida por JoeyJin.
- No es un modelo de lenguaje: no soporta texto, contexto, tool calling ni agentes.
- Riesgo de alucinacion en el sentido de estimaciones de pose incorrectas en oclusiones, personas parcialmente visibles o imagenes de baja calidad; no hay metricas publicadas aqui para cuantificarlo.
- Los ficheros se proporcionan "AS IS", sin garantia de ningun tipo (secciones 3 y 4 de la SAM License).
- No se dispone de informacion sobre sesgos del modelo ni sobre su comportamiento en distintos grupos demograficos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JoeyJinArt/image2pose-models
- Modelo original de Meta: https://huggingface.co/facebook/sam-3d-body-dinov3
- Repositorio y paper de SAM 3D Body: https://github.com/facebookresearch/sam-3d-body
- Modelo corporal MHR: https://github.com/facebookresearch/MHR
- Detector RTMDet (MMDetection): https://github.com/open-mmlab/mmdetection
- Copia ONNX de RTMDet: https://huggingface.co/bukuroo/RTMDet-ONNX
