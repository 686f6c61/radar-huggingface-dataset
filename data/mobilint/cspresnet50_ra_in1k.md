# mobilint/cspresnet50_ra_in1k

## Resumen

`cspresnet50_ra_in1k` es un modelo de clasificacion de imagenes basado en la arquitectura CSPResNet-50, publicado por Mobilint como artefacto compilado en formato MXQv7 para su plataforma de aceleracion hardware Aries-RB. El modelo deriva del checkpoint original de `timm` (`cspresnet50.ra_in1k`), entrenado sobre ImageNet-1k con la receta de aumento de datos y regularizacion de `timm` (RandAugment + Mixup/CutMix, de ahi el sufijo `ra`).

El paquete que distribuye Mobilint no contiene pesos en safetensors ni GGUF, sino un binario MXQ de 21.301.292 bytes (aproximadamente 20,3 MiB) con hash SHA-256 `59e2162c...caeadd`, generado por su toolchain de compilacion (release check 1.5.1, run `20261205T111608Z-a4cf37da`). Soporta cuatro modos de ejecucion en el core: `single`, `multi`, `global4` y `global8`.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de despliegue de un backbone CNN clasico de ~50 capas sobre el acelerador Aries-RB, con una precision top-1 verificada de 0,79116 sobre las 50.000 imagenes de validacion de ImageNet y una retencion del 99,43 % respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CSPResNet-50 (CNN con Cross Stage Partial connections) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible (artefacto precompilado en MXQv7; no se detallan niveles de cuantizacion) |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (binario propietario de Mobilint, 21.301.292 bytes) |
| Entrada | Imagen RGB (resolucion no especificada en la model card) |
| Salida | 1.000 clases de ImageNet-1k |
| Modos de ejecucion | `single`, `multi`, `global4`, `global8` |
| SHA-256 del artefacto | `59e2162c1ecc7c2bbaeabf45f60cf8f1fe42f7de5ceec886af6df3f6c2caeadd` |

## Arquitectura y entrenamiento

CSPResNet-50 es una variante de ResNet-50 en la que los bloques residuales emplean conexiones Cross Stage Partial (CSPNet): la activacion de entrada se divide en dos ramas, una de las cuales pasa por las convoluciones del bloque mientras la otra se concatena directamente a la salida. Esto reduce el coste computacional y el trafico de memoria respecto a un ResNet-50 estandar manteniendo una capacidad de representacion comparable. El modelo sigue un esquema puramente convolucional, sin atencion ni componentes transformer.

El checkpoint original de `timm` se entreno sobre ImageNet-1k con la receta `ra_in1k` (RandAugment, Mixup, CutMix y regularizacion estocastica de profundidad). La model card no detalla el numero exacto de epochs, el tamano de lote ni el optimizador empleados. Mobilint no reentrena el modelo: toma el checkpoint de `timm`, lo compila con su toolchain (hash `2ce0bc8a4676`) a formato MXQv7 para el acelerador Aries-RB y publica el resultado junto con una verificacion de release. La unica innovacion tecnica documentada es la compilacion multi-modo del grafo (`single`, `multi`, `global4`, `global8`), que permite ejecutar el modelo con distintas estrategias de reparto de trabajo en el core.

## Capacidades

- Clasificacion de imagenes en 1.000 categorias de ImageNet-1k.
- Extraccion de caracteristicas visuales intermedias (backbone CNN) para tareas downstream como deteccion, segmentacion o retrieval, si el runtime de Mobilint expone las activaciones.
- Inferencia sobre el acelerador Aries-RB en cuatro modos de ejecucion configurables.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni capacidades multimodales mas alla de la vision.
- No dispone de tool calling, function calling, modo agente ni razonamiento multi-paso.
- No tiene capacidades multilingues: es un modelo puramente visual sin tokenizador de texto.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware Aries-RB: el modelo esta compilado especificamente para ese acelerador, con un top-1 de 0,79116 verificado sobre 50.000 muestras, lo que permite desplegar un clasificador de 1.000 clases con precision conocida y sin necesidad de recompilar.
- Filtrado y moderacion de contenido visual: como clasificador ImageNet-1k puede usarse como primera etapa para descartar o etiquetar imagenes por categoria antes de pasar a un modelo mas costoso.
- Etiquetado automatico de datasets: generar pseudo-etiquetas a escala sobre grandes volumenes de imagenes para preentrenar o refinar otros modelos, aprovechando el throughput del acelerador.
- Backbone para transfer learning: los pesos CSPResNet-50 son un punto de partida razonable para tareas de vision especificas (clasificacion de defectos industriales, inspeccion, clasificacion medica) cuando se necesita una CNN ligera y bien conocida.
- Verificacion de pipelines de despliegue: al publicarse con hash SHA-256, run ID y toolchain hash, sirve como caso de prueba reproducible para validar que un entorno Aries-RB ejecuta correctamente el runtime y el compilador.
- Clasificacion en el borde (edge) con requisitos de latencia estrictos: al ser una CNN de ~50 capas compilada a un formato de 20,3 MiB, el modelo cabe en memoria reducida y es adecuado para dispositivos con presupuesto de VRAM limitado.
- Benchmark interno de cuantizacion y modos de ejecucion: comparar `single`, `multi`, `global4` y `global8` sobre el mismo artefacto para medir el compromiso entre latencia y throughput en el acelerador.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Top-1 accuracy | 0,79116 | ImageNet-1k val (50.000 muestras) | Release check 1.5.1, run `20261205T111608Z-a4cf37da` |
| Retencion top-1 | 99,43 % | ImageNet-1k val | Respecto al checkpoint original de `timm` |
| Protocolo | `imagenet/imagenet-top1@1` | `imagenet/val/all-50000` | Annotation SHA-256 `f80f13d5...fb80673` |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El artefacto MXQv7 ocupa 21.301.292 bytes (~20,3 MiB), por lo que el peso en memoria es muy reducido; el consumo real depende del runtime de Aries-RB y del tamano de lote.
- GPU recomendadas: el modelo esta compilado para el acelerador Aries-RB de Mobilint. No se documenta compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) ni con CPU.
- Cabe en GPU consumer: no disponible. El formato MXQv7 no es un formato generico; no hay evidencia de que pueda ejecutarse en GPUs de consumo sin el runtime propietario.
- Opciones de despliegue: runtime de Mobilint para Aries-RB (libreria `mobilint`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un clasificador de imagenes.
- Latencia y throughput estimados: no disponibles. La model card solo reporta precision, no tiempos de ejecucion por modo (`single`, `multi`, `global4`, `global8`).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet-1k | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| `mobilint/cspresnet50_ra_in1k` | no disponible (~50 capas CNN) | Imagen RGB | 0,79116 (verificado en release check) | Apache-2.0 | MXQv7 para Aries-RB |
| `timm/cspresnet50.ra_in1k` | no disponible (~50 capas CNN) | Imagen RGB | no disponible en la informacion proporcionada | Apache-2.0 | PyTorch / safetensors en Hugging Face |
| ResNet-50 (referencia clasica) | ~25,6 M | Imagen 224x224 | ~0,76-0,80 segun receta | BSD-3 / Apache-2.0 segun implementacion | Multiples formatos (PyTorch, ONNX, GGUF) |

La comparativa con otros backbones de la misma familia (ResNet-50, ResNeXt-50, CSPDarknet) no puede completarse con datos verificados: la model card solo aporta la precision del artefacto compilado y no incluye cifras de los modelos de referencia. La unica comparacion directa posible es con el checkpoint original de `timm`, del que se conserva el 99,43 % de la precision top-1 tras la compilacion.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Al entrenarse sobre ImageNet-1k hereda los sesgos de ese dataset (desequilibrio de clases, sesgos geograficos y culturales en las categorias).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea con alta confianza en imagenes fuera de distribucion o de clases no representadas en ImageNet-1k.
- Limitaciones de contexto o idioma: no hay componente textual ni ventana de contexto. La resolucion de entrada no se especifica en la model card, lo que impide confirmar el preprocesado exacto esperado.
- Restricciones de licencia: Apache-2.0 en el checkpoint original de `timm`; la publicacion de Mobilint no concede derechos adicionales. El uso comercial esta permitido por la licencia, pero el formato MXQv7 y el runtime asociado pueden estar sujetos a condiciones propias de Mobilint no detalladas aqui.
- Caveat de produccion: el artefacto solo es ejecutable en hardware Aries-RB con la libreria `mobilint`; no hay pesos en safetensors, ONNX ni GGUF en este repositorio, por lo que no se puede desplegar en infraestructura estandar sin el toolchain del fabricante.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el campo de idiomas no esta disponible; no hay evidencia de uso comunitario ni de soporte activo.
- No se documentan los terminos del dataset de entrenamiento (ImageNet-1k); la model card indica que no se registro un hallazgo de terminos de dataset en el onboarding.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/cspresnet50_ra_in1k
- Checkpoint original de `timm`: https://huggingface.co/timm/cspresnet50.ra_in1k/tree/7718c2df3464843cd9df0025d6e24293020d8904
- Model card original de `timm`: https://huggingface.co/timm/cspresnet50.ra_in1k/blob/7718c2df3464843cd9df0025d6e24293020d8904/README.md
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/cspresnet50_ra_in1k
