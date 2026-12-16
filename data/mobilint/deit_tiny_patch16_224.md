# mobilint/DeiT_Tiny_Patch16_224

## Resumen

DeiT_Tiny_Patch16_224 es una version cuantizada del modelo de clasificacion de imagenes DeiT-Tiny (Data-efficient image Transformer) publicado por mobilint dentro de su catalogo de modelos para su toolchain de compilacion e inferencia en aceleradores de la familia Aries. El modelo original proviene de `timm/deit_tiny_patch16_224.fb_in1k`, un Vision Transformer de 16x16 patches y 224x224 de resolucion entrenado sobre ImageNet-1k.

La relevancia de esta ficha no esta en el modelo en si, sino en el artefacto: mobilint distribuye un fichero en formato propietario MXQv7 (aproximadamente 9,9 MB) generado con su toolchain, acompanado de un informe de release check que documenta la precision top-1 sobre las 50.000 imagenes de validacion de ImageNet. El modelo actua como referencia de despliegue de un clasificador ViT compacto en hardware de inferencia dedicado, con modos de ejecucion configurables (`single`, `multi`, `global4`, `global8`).

El repo ocupa 0,1 GB y esta bajo licencia Apache-2.0. No es un modelo de lenguaje: no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DeiT-Tiny, patch 16x16, resolucion 224x224) |
| Parametros totales | No disponible en la informacion proporcionada (DeiT-Tiny base: aproximadamente 5,7 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no secuencial) |
| Tipos de cuantizacion | Cuantizacion propietaria del toolchain de mobilint (formato MXQv7); no se detallan esquemas (INT8/INT4) |
| Idiomas soportados | No disponible (modelo de clasificacion de imagenes, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de mobilint); tag `onnx` en el repo |
| Tamano del artefacto | 9.917.845 bytes (aproximadamente 9,9 MB) |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 | `b2d53ddf986470a456f2342617ebba1546b29a9a74d6786c0a997694c6e45228` |

## Arquitectura y entrenamiento

El modelo base es DeiT-Tiny, un Vision Transformer que divide la imagen de entrada en parches de 16x16 pixeles (196 tokens para 224x224) y los procesa con un encoder de atencion completa. DeiT se entreno con destilacion desde un modelo CNN (RegNet) para reducir la dependencia de grandes volumenes de datos etiquetados, y la variante `fb_in1k` de `timm` corresponde al checkpoint entrenado sobre ImageNet-1k.

Sobre ese checkpoint, mobilint aplica un proceso de cuantizacion y compilacion con su toolchain (hash `2ce0bc8a4676`, release 1.5.1) para producir el artefacto MXQv7 ejecutable en sus aceleradores. El informe de release check indica que la retencion de precision top-1 tras la cuantizacion es del 99,85 % respecto al modelo de referencia, es decir, una perdida marginal de aproximadamente 0,15 puntos porcentuales. No se documentan en la informacion disponible detalles sobre el dataset de calibracion, el esquema de cuantizacion por capa ni el pipeline de compilacion.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k.
- Inferencia sobre imagenes de 224x224 pixeles con normalizacion estandar de ImageNet.
- Ejecucion en cuatro modos de core (`single`, `multi`, `global4`, `global8`) que permiten ajustar el reparto de computo en el acelerador.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision generativa.
- No soporta tool calling, function calling ni flujos de agentes.
- No tiene capacidades multilingues ni modo de pensamiento.
- No incluye deteccion de objetos, segmentacion ni captioning: unicamente etiquetado top-k de clase.

## Casos de uso

- Clasificacion de imagenes en el borde (edge): el artefacto de 9,9 MB cabe en memoria de aceleradores embebidos y permite etiquetar frames de camara en tiempo real sin conexion a la nube.
- Filtrado previo en pipelines de vision: usar DeiT-Tiny como primera etapa para descartar imagenes irrelevantes antes de pasar a modelos mayores (deteccion, OCR o VLM), reduciendo coste computacional.
- Moderacion de contenido basica: clasificacion rapida de categorias visuales en plataformas de contenido, combinada con reglas de negocio por clase.
- Clasificacion de productos en retail: etiquetado automatico de articulos en catalogos fotograficos usando las clases de ImageNet como proxy o tras fine-tuning.
- Monitorizacion industrial: deteccion de categorias visuales de estado (piezas, defectos gruesos, presencia/ausencia) en lineas de produccion con latencia baja.
- Validacion de toolchain y benchmarking de hardware: el repo incluye un release check reproducible (run `20261205T091500Z-a1436968`) que sirve para verificar que un acelerador Aries ejecuta correctamente el modelo y mantiene la precision esperada.
- Prototipado de clasificadores: punto de partida cuantizado para equipos que quieran evaluar el flujo completo de mobilint antes de invertir en modelos mayores.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,72066 (72,07 %) | ImageNet val | 50.000 |
| Retencion top-1 vs. modelo base | 99,85 % | ImageNet val | 50.000 |

Datos del release check 1.5.1, run `20261205T091500Z-a1436968`, toolchain `2ce0bc8a4676`, protocolo `imagenet/imagenet-top1@1`. No se han publicado resultados adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto pesa 9,9 MB, por lo que el modelo cabe holgadamente en cualquier acelerador con decenas de MB de memoria.
- GPU recomendadas: el formato MXQv7 esta pensado para aceleradores de mobilint (familia Aries); no se indica compatibilidad con GPU NVIDIA o AMD.
- Cabe en GPU consumer: no se documenta soporte para RTX 4090, RTX 3090 u otras GPU consumer; el tag `onnx` sugiere que existe un grafo ONNX exportable, pero no se detalla el flujo de ejecucion en ONNX Runtime.
- Opciones de despliegue: runtime `mobilint` (libreria declarada en el repo) sobre hardware Aries; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/DeiT_Tiny_Patch16_224 (MXQv7) | No disponible (base DeiT-Tiny, aprox. 5,7 M) | Imagen 224x224 | 72,07 % (release check) | Apache-2.0 | Hugging Face, formato propietario |
| timm/deit_tiny_patch16_224.fb_in1k | Aprox. 5,7 M | Imagen 224x224 | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face / timm, safetensors |
| ViT-Tiny / Swin-Tiny | No disponible | Imagen 224x224 | No disponible en la informacion proporcionada | Variable | Hugging Face / timm |

La comparativa se limita al modelo base y a la familia de ViT compactos; no se dispone de cifras verificadas de los alternativas en la informacion proporcionada, por lo que no se incluyen numeros que no esten documentados.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion de imagenes: no genera texto ni mantiene conversaciones; cualquier caso de uso linguistico queda fuera de su alcance.
- La precision top-1 de 72,07 % es propia de un ViT-Tiny; es insuficiente para tareas que requieran alta exactitud (diagnostico medico, control de calidad fino) sin fine-tuning o modelos mayores.
- Sesgos heredados de ImageNet-1k: el conjunto de clases y su distribucion introducen sesgos de dominio (fotografia web, categorias occidentales) y pueden degradar el rendimiento en imagenes fuera de distribucion.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza: el modelo siempre asigna una de las 1.000 clases, incluso ante imagenes que no pertenecen a ninguna.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el formato MXQv7 y el runtime `mobilint` pueden estar sujetos a condiciones adicionales del fabricante no detalladas en la model card.
- Dependencia de hardware: el artefacto esta compilado para aceleradores Aries; no es portable a GPU generica sin recompilacion o exportacion a ONNX.
- El repo tiene 10 descargas y 0 likes; es un artefacto de referencia de release check, no un modelo con comunidad ni soporte documentado.
- No se documentan datos de calibracion de la cuantizacion, lo que dificulta evaluar el comportamiento en dominios distintos de ImageNet.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/DeiT_Tiny_Patch16_224
- Repositorio de artefactos mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/DeiT_Tiny_Patch16_224
- Modelo base en timm: https://github.com/huggingface/pytorch-image-models
- Modelo base en Hugging Face: https://huggingface.co/timm/deit_tiny_patch16_224.fb_in1k
