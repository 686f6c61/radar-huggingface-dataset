# mobilint/CoAtNet_0_RW_224

## Resumen

CoAtNet_0_RW_224 es una version cuantizada y compilada del modelo de clasificacion de imagenes timm/coatnet_0_rw_224.sw_in1k, publicada por mobilint dentro de su catalogo de modelos optimizados para su runtime NPU Aries-RB. El modelo original es una red CoAtNet (hibrida de convoluciones y atencion) preentrenada en ImageNet-1k con 224x224 de resolucion de entrada, y aqui se distribuye en formato propietario MXQv7 junto con un paquete ONNX.

La relevancia de esta ficha radica en que no se trata de un modelo fundacional nuevo, sino de una compilacion verificada y reproducible para despliegue en hardware de mobilint: la model card documenta el hash de la toolchain, el run de validacion y la retencion de precision tras la cuantizacion (99,93 % de la exactitud top-1 original). Es util para equipos que evaluan modelos de vision compactos para inferencia en el borde con aceleracion NPU.

El modelo resuelve clasificacion de imagenes en 1.000 clases de ImageNet, con un artefacto de 43,8 MB (frente a los 0,4 GB del repositorio completo), lo que lo hace adecuado para escenarios de inferencia de baja latencia y bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CoAtNet (hibrida convolution + self-attention, timm coatnet_0_rw_224) |
| Parametros totales | no disponible (el modelo base coatnet_0 tiene ~23,7 M; no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 224x224) |
| Tipos de cuantizacion | Cuantizacion incluida en la compilacion MXQv7; esquemas de cuantizacion concretos no disponibles |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | MXQv7 (runtime mobilint), ONNX; repositorio de 0,4 GB |
| Modelo base | timm/coatnet_0_rw_224.sw_in1k (relacion: quantized) |
| Modos de nucleo soportados | single, multi, global4, global8 |
| Tamano del artefacto MXQ | 43.841.760 bytes (SHA-256 f6ce76bf...c4062) |
| Dataset de evaluacion | ImageNet, 50.000 muestras (val/all-50000) |

## Arquitectura y entrenamiento

CoAtNet combina bloques convolucionales (MBConv) en las etapas iniciales con bloques de self-attention en las etapas finales, buscando un equilibrio entre la eficiencia inductiva de las convoluciones para patrones locales y la capacidad de modelado global de la atencion. La variante `coatnet_0_rw_224` de timm emplea pesos preentrenados en ImageNet-1k con resolucion 224x224; la model card no detalla el numero de tokens, la composicion del dataset ni si hubo fases de ajuste fino adicionales.

Sobre esa base, mobilint aplica un proceso de cuantizacion y compilacion con su toolchain (hash `2ce0bc8a4676`, release 1.5.1, run `20261205T091500Z-26088402`), generando el artefacto MXQv7 y un paquete ONNX. La model card reporta una retencion de exactitud top-1 del 99,9345 % respecto al modelo sin cuantizar, lo que indica una perdida minima de precision. No se documentan innovaciones de decodificacion especulativa ni tecnicas de atencion lineal; el foco esta en la portabilidad y verificacion del despliegue.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet a resolucion 224x224.
- Inferencia optimizada para el runtime NPU Aries-RB de mobilint, con cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`).
- Exportacion a ONNX para integracion en pipelines de inferencia genericos.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling ni agentes.
- No tiene capacidades multilingues ni modo de pensamiento.
- No se documentan capacidades de deteccion, segmentacion ni vision-lenguaje.

## Casos de uso

- Clasificacion de imagenes en el borde: el artefacto de 43,8 MB y los modos de ejecucion de Aries-RB permiten desplegar el modelo en dispositivos con NPU de baja potencia para etiquetado en tiempo real de camaras o sensores.
- Filtrado y triaje de imagenes en pipelines de datos: usar la salida top-1 para descartar o enrutar imagenes antes de etapas mas costosas (por ejemplo, modelos generativos o de vision-lenguaje).
- Modulo de vision en sistemas de inspeccion industrial: clasificacion de piezas o defectos en 1.000 categorias como etapa base, con ajuste fino posterior si las clases no coinciden.
- Prototipado rapido con ONNX: validar la arquitectura CoAtNet_0 en entornos sin hardware mobilint antes de portar el modelo al runtime MXQ.
- Benchmarking de cuantizacion: comparar la retencion de exactitud (99,93 %) frente a otras tecnicas de cuantizacion en modelos de vision compactos.
- Clasificacion de contenido en aplicaciones moviles: integrar el modelo como componente de moderacion o categorizacion de imagenes en apps con recursos limitados.
- Investigacion en eficiencia de modelos hibridos: usar la variante cuantizada como referencia reproducible (hash de toolchain y run documentados) en estudios de compresion.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---|---|
| Top-1 accuracy | 0,8235 (82,35 %) | ImageNet, 50.000 muestras (val/all-50000) |
| Retencion top-1 tras cuantizacion | 99,9345 % | Respecto al modelo base timm/coatnet_0_rw_224.sw_in1k |
| Release check | 1.5.1, run 20261205T091500Z-26088402 | Toolchain 2ce0bc8a4676 |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQ ocupa 43,8 MB, por lo que la huella de memoria es reducida y compatible con dispositivos de borde.
- GPU recomendadas: no aplica para el runtime MXQ (disenado para NPU Aries-RB de mobilint). Para la version ONNX, cualquier GPU con soporte ONNX Runtime es valida; no se especifican modelos concretos.
- Cabe en GPU de consumo: si, en el caso de la version ONNX, al tratarse de un modelo de ~24 M de parametros; no se confirma en la informacion disponible.
- Opciones de despliegue: runtime mobilint (MXQv7) y ONNX Runtime; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de clasificacion de imagenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|
| mobilint/CoAtNet_0_RW_224 | no disponible (~23,7 M en el base) | 224x224 | 0,8235 | apache-2.0 | MXQv7, ONNX |
| timm/coatnet_0_rw_224.sw_in1k | no disponible (~23,7 M) | 224x224 | no disponible en la informacion | apache-2.0 | PyTorch (safetensors) |
| Otras variantes CoAtNet de timm (coatnet_1, coatnet_2) | no disponible | 224x224 | no disponible | apache-2.0 | PyTorch |

La comparativa se limita al modelo base y a variantes de la misma familia; no se dispone de datos de benchmarks de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de clasificacion de imagenes: no genera texto ni razona; no debe usarse para tareas fuera de la clasificacion.
- Sesgos conocidos: no documentados en la model card; al estar entrenado en ImageNet-1k hereda los sesgos de clases y distribucion de ese dataset.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la clasificacion puede ser erronea en imagenes fuera de distribucion o con clases ambiguas.
- Limitaciones de contexto o idioma: no aplica; la entrada esta fijada a 224x224 y a las 1.000 clases de ImageNet.
- Restricciones de licencia: apache-2.0, permite uso comercial con atribucion; el modelo base timm tambien es apache-2.0.
- Dependencia de hardware: el artefacto MXQv7 requiere el runtime y la NPU Aries-RB de mobilint; fuera de ese entorno debe usarse la version ONNX.
- La model card no detalla el esquema de cuantizacion (por ejemplo, INT8 o mixto), lo que limita reproducir la compilacion sin la toolchain concreta.
- El repositorio tiene muy pocas descargas (2) y likes (0), por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/CoAtNet_0_RW_224
- Modelo base: https://huggingface.co/timm/coatnet_0_rw_224.sw_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Carpeta de archivo del modelo: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/CoAtNet_0_RW_224
