# mobilint/repghostnet_058_in1k

## Resumen

repghostnet_058_in1k es una versión compilada y empaquetada del modelo de clasificación de imágenes RepGhostNet 0.58, originalmente publicado por el equipo de timm (PyTorch Image Models) de Hugging Face. El repositorio, mantenido por Mobilint, redistribuye el checkpoint en formato MXQv7, un formato propietario orientado a la aceleración de inferencia en el hardware NPU Aries-RB de Mobilint. El modelo está entrenado sobre ImageNet-1k y realiza clasificación de imágenes en 1.000 categorías.

La relevancia de esta ficha es limitada pero concreta: no se trata de un modelo nuevo, sino de una compilación de un modelo de visión ya existente (RepGhostNet) para un backend de inferencia específico. RepGhostNet es una familia de redes neuronales convolucionales ligeras que reemplaza las conexiones residuales con operaciones de "re-parametrización fantasma" (ghost), reduciendo el coste computacional y el número de parámetros manteniendo una precisión competitiva en tareas de visión por computador.

El checkpoint reporta una precisión top-1 de 0,67746 sobre las 50.000 muestras de validación de ImageNet, con una retención del 98,27 % respecto al modelo original, lo que indica que la compilación a MXQv7 introduce una pérdida mínima de precisión. El tamaño del artefacto es de aproximadamente 4,4 MB (4.398.614 bytes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RepGhostNet (CNN con bloques ghost y re-parametrización) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario; modos single, multi, global4, global8) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes) |
| Licencia | MIT (checkpoint); código timm bajo Apache-2.0 |
| Formato de pesos | MXQv7 (tamaño 4.398.614 bytes; SHA-256 b5a0850a835be551fa62fca4898e9db9719f6ae462f6ea080f8cd4266ebc3911) |

## Arquitectura y entrenamiento

RepGhostNet es una arquitectura de red neuronal convolucional (CNN) diseñada para clasificación de imágenes con un presupuesto computacional reducido. Su rasgo distintivo es el bloque RepGhost, que sustituye las conexiones residuales convencionales por operaciones de re-parametrización que fusionan ramas de convolución en tiempo de inferencia, de modo que el modelo desplegado tiene una estructura más simple y eficiente que durante el entrenamiento. La variante "058" hace referencia a un punto concreto de la familia de escalado de RepGhostNet (distintos anchos y profundidades).

El entrenamiento se realizó sobre el conjunto de datos ImageNet-1k (1.000 clases, aproximadamente 1,28 millones de imágenes de entrenamiento). No se dispone de información sobre el número exacto de tokens o épocas, la composición detallada del dataset, ni si se aplicaron técnicas de ajuste fino como RLHF o DPO, que no son habituales en modelos de visión. La compilación a MXQv7 se realizó con el toolchain de Mobilint (hash 2ce0bc8a4676, release check 1.5.1, run 20261205T111608Z-5cef80fa) y soporta cuatro modos de ejecución: single, multi, global4 y global8.

## Capacidades

- Clasificación de imágenes en 1.000 categorías de ImageNet-1k.
- Inferencia optimizada para el hardware NPU Aries-RB de Mobilint mediante el formato MXQv7.
- Soporte de múltiples modos de ejecución (single, multi, global4, global8) para adaptarse a distintos presupuestos de cómputo y precisión.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con NPU Aries-RB: el modelo está compilado específicamente para este hardware, por lo que su uso principal es la inferencia de bajo consumo en cámaras inteligentes, sensores industriales o dispositivos IoT que requieran etiquetar imágenes en 1.000 categorías.
- Filtrado y organización automática de imágenes en pipelines de datos: con 4,4 MB de peso y una precisión top-1 del 67,7 %, puede usarse para pre-etiquetar grandes volúmenes de imágenes antes de un etiquetado humano o de un modelo más grande.
- Control de calidad en líneas de producción: clasificación de defectos o categorías visuales en tiempo real sobre hardware embebido, aprovechando los modos global4/global8 para ajustar latencia y precisión.
- Prototipado de sistemas de visión en entornos con recursos limitados: al ser un modelo ligero con licencia MIT, es adecuado para validar ideas de clasificación antes de invertir en modelos mayores.
- Clasificación de contenido en aplicaciones móviles o de escritorio: el tamaño reducido del artefacto permite incluirlo en aplicaciones que necesiten categorizar imágenes localmente sin conexión.
- Benchmarking de hardware NPU: el repositorio incluye métricas de release check (precisión top-1 y retención) que permiten evaluar el rendimiento del toolchain de Mobilint sobre un modelo de referencia conocido.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Dataset | ImageNet (val, 50.000 muestras) |
| Top-1 accuracy | 0,67746 |
| Retención top-1 respecto al original | 98,27 % |
| Protocolo | imagenet/imagenet-top1@1 |
| Release check | 1.5.1, run 20261205T111608Z-5cef80fa |
| Toolchain hash | 2ce0bc8a4676 |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto pesa 4,4 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: el modelo está compilado para el NPU Aries-RB de Mobilint; no se especifican GPU convencionales compatibles.
- Cabe en GPU consumer: no disponible (el formato MXQv7 es propietario y no se indica soporte en CUDA).
- Opciones de despliegue: runtime de Mobilint para Aries-RB; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión en MXQv7).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| repghostnet_058_in1k (Mobilint, MXQv7) | no disponible | no aplica | 0,67746 | MIT | Hugging Face (mobilint) |
| repghostnet_058.in1k (timm, original) | no disponible | no aplica | no disponible en esta ficha | MIT (checkpoint) | Hugging Face (timm) |
| Otras variantes RepGhostNet (timm) | no disponible | no aplica | no disponible en esta ficha | MIT (checkpoint) | Hugging Face (timm) |

La comparativa se limita a las variantes de la misma familia, ya que no se proporcionan datos de modelos alternativos de clasificación de imágenes en la información disponible.

## Limitaciones y advertencias

- Modelo de clasificación de imágenes exclusivamente; no genera texto ni soporta tareas de lenguaje.
- Precisión top-1 del 67,7 %, inferior a la de modelos de visión más grandes; adecuado solo para tareas donde ese nivel de precisión sea aceptable.
- El formato MXQv7 es propietario de Mobilint y está orientado al NPU Aries-RB; la portabilidad a otros backends no está garantizada.
- La licencia del checkpoint es MIT, pero el código de timm subyacente es Apache-2.0; deben respetarse ambas condiciones.
- No se registraron términos específicos del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que puede afectar a usos comerciales que requieran verificación de licencias de datos.
- Sesgos conocidos: no disponibles en la información proporcionada; ImageNet-1k tiene sesgos documentados en la literatura (representación de clases, etiquetado), pero no se detallan aquí.
- Riesgo de alucinación: no aplica a un clasificador, aunque sí existe riesgo de clasificación errónea en clases ambiguas o fuera de distribución.
- No se especifican limitaciones de idioma porque el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/repghostnet_058_in1k
- Repositorio de modelos Mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/repghostnet_058_in1k
- Modelo original en timm: https://huggingface.co/timm/repghostnet_058.in1k/blob/edefd85dd1c7ca3dfed046499e0184cda3adb78c/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
