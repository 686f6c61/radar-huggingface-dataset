# bonsaiai/FLUX.2-klein-4B

## Resumen

FLUX.2-klein-4B es un modelo de generacion de imagenes a partir de texto (text-to-image) desarrollado originalmente por Black Forest Labs. Esta ficha corresponde a la version cuantizada y empaquetada por bonsaiai, disenada especificamente para ejecutarse en unidades de procesamiento neuronal (NPU) de distintos fabricantes: AMD Ryzen AI (XDNA2), Apple Neural Engine y Qualcomm Hexagon.

El modelo base es un Diffusion Transformer (DiT) de aproximadamente 3.900 millones de parametros con la arquitectura de FLUX, que utiliza Qwen3-4B como codificador de texto para procesar el prompt y el VAE de FLUX.2 para la decodificacion latente. Genera imagenes en 4 pasos sin guidance, y soporta edicion y composicion a partir de imagenes de referencia.

La relevancia de esta version radica en que permite ejecutar un modelo de generacion de imagenes de alta calidad en hardware de consumo con NPU integrada, sin necesidad de GPUs dedicadas. La licencia Apache-2.0 facilita su uso comercial y modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con codificador de texto Qwen3-4B y VAE FLUX.2 |
| Parametros totales | 6.430.020.864 (pesos completos en metadatos del Hub); el DiT se describe como 3.9B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion especifica por plataforma NPU (LUT8 en Core AI; formatos propietarios en QNN y AMD XDNA2); GGUF en ggml-hexagon |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, formatos propietarios NPU (Core AI, QNN, IRON/AMD) |

## Arquitectura y entrenamiento

El modelo base FLUX.2-klein-4B emplea una arquitectura Diffusion Transformer (DiT) de aproximadamente 3.900 millones de parametros, con la forma caracteristica de la familia FLUX. El proceso de generacion combina un codificador de texto Qwen3-4B que interpreta el prompt, un DiT que realiza la difusion en el espacio latente y el VAE de FLUX.2 que decodifica las representaciones latentes en imagenes.

La generacion se realiza en 4 pasos sin guidance (sin classifier-free guidance), lo que reduce el coste computacional frente a enfoques que requieren decenas de pasos. El modelo soporta edicion y composicion a partir de imagenes de referencia, lo que permite tareas de image-to-image y composicion multi-referencia.

La version de bonsaiai no modifica la arquitectura del modelo, sino que convierte los pesos originales a formatos optimizados para NPUs. En Apple Neural Engine se aplica cuantizacion LUT8 (lookup table de 8 bits). Los detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en resoluciones de 512x512 y 1024x1024.
- Edicion de imagenes a partir de una o varias imagenes de referencia (soporte de 1 a 3 referencias).
- Composicion de multiples imagenes de referencia en una sola salida.
- Generacion en 4 pasos sin guidance, lo que reduce la latencia.
- Ejecucion en NPU de AMD Ryzen AI (XDNA2), Apple Neural Engine y Qualcomm Hexagon.
- No se ha documentado soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo text-to-image).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de imagenes en equipos sin GPU dedicada: el modelo se ejecuta en la NPU integrada de portatiles con AMD Ryzen AI (Strix Point o posteriores), Mac con Apple Neural Engine o dispositivos Windows on Arm con Qualcomm Snapdragon X/X2, permitiendo generar imagenes de 1024x1024 en aproximadamente 29-41 segundos.
- Edicion de imagenes en local para flujos de diseno: con soporte de edicion a partir de una imagen de referencia (aproximadamente 1 minuto en NPU AMD), se puede modificar una imagen existente sin enviar datos a servicios en la nube.
- Composicion multi-referencia para prototipado creativo: la capacidad de combinar 2 o 3 imagenes de referencia (47-56 segundos en NPU AMD a 512x512) permite crear composiciones visuales en local para exploracion de ideas.
- Generacion rapida de miniaturas y assets a 512x512: en Apple Neural Engine se generan imagenes de 512x512 en aproximadamente 11 segundos en un M1, adecuado para iteracion rapida en diseno.
- Prototipado de pipelines de generacion de imagenes en produccion: al ser Apache-2.0 y ejecutarse en NPU, se puede integrar en aplicaciones de escritorio o edge computing sin depender de APIs externas.
- Aplicaciones de privacidad en generacion de imagenes: al ejecutarse completamente en local en la NPU, los prompts e imagenes de referencia no salen del dispositivo, lo que es adecuado para entornos con requisitos de privacidad.
- Evaluacion de modelos text-to-image en hardware edge: util para investigadores que necesitan benchmarkear modelos de difusion en dispositivos con NPU sin acceso a GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son tiempos de inferencia por plataforma:

| Plataforma | Resolucion | Tiempo aproximado |
|---|---|---|
| AMD Ryzen AI NPU (XDNA2) | 1024x1024 | ~29 s |
| AMD Ryzen AI NPU (XDNA2) | Edicion desde 1 referencia | ~1 min |
| AMD Ryzen AI NPU (XDNA2) | Edicion desde 2-3 referencias (512) | 47-56 s |
| Apple Neural Engine (M1) | 1024x1024 | ~41 s |
| Apple Neural Engine (M1) | 512x512 | ~11 s |

## Requisitos de hardware

- Memoria minima de maquina: 8 GB (segun la tabla de plataformas de bonsaiai).
- Memoria en ejecucion: 3,9 GB en AMD XDNA2; 4,9 GB en Apple Neural Engine; 5,1 GB en Qualcomm Hexagon.
- Descarga por plataforma: 16 GB (AMD XDNA2), 7,87 GB (Apple Neural Engine), 16,85 GB (Qualcomm Hexagon QNN), 16,85 GB (Qualcomm Hexagon via ggml).
- Plataformas soportadas:
  - AMD Ryzen AI NPU (XDNA2: Strix Point y posteriores), Linux verificado; Windows a traves de XRT no verificado todavia.
  - Apple Neural Engine (cualquier Mac con Core AI), macOS 27 y posteriores; carpetas especificas por chip (h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y variantes c/s/d).
  - Qualcomm Hexagon NPU (qnn-v73: Snapdragon X; qnn-v81: Snapdragon X2), Windows on Arm.
  - Qualcomm Hexagon NPU via ggml (cualquier HTP, archivo GGUF), Windows on Arm.
- No cabe en GPU consumer convencional: este paquete esta disenado exclusivamente para NPUs y no es compatible con transformers, llama.cpp ni ONNX.
- Opciones de despliegue: exclusivamente mediante la libreria bonsaiai (https://github.com/shibukawa/bonsaiai). Comando: `bonsaiai-image generate -m FLUX.2-klein-4B`. Descarga selectiva por carpeta con `hf download bonsaiai/FLUX.2-klein-4B --include "amd-xdna2/*"`.
- Latencia y throughput: ver tabla de benchmarks (29-41 s para 1024x1024, 11 s para 512x512 en M1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2-klein-4B (bonsaiai, NPU) | 6.430.020.864 (pesos totales); DiT 3.9B | no disponible | 29-41 s a 1024x1024 en NPU | Apache-2.0 | Hugging Face, solo via bonsaiai |
| FLUX.2-klein-4B (Black Forest Labs, original) | ~3.9B (DiT) | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face (black-forest-labs/FLUX.2-klein-4B) |
| FLUX.1 (familia, referencia) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo original de Black Forest Labs, ya que no se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada. La diferencia principal entre la version de bonsaiai y la original es el formato de pesos y el runtime: la de bonsaiai solo funciona en NPUs mediante su libreria propietaria, mientras que la original esta pensada para GPUs y frameworks estandar.

## Limitaciones y advertencias

- Los archivos solo funcionan con la libreria bonsaiai; no son compatibles con transformers, llama.cpp ni ONNX. El `config.json` es una lista propia de bonsaiai, no una configuracion de transformers.
- La generacion de imagenes con modelos de difusion puede producir contenido sesgado o estereotipado segun los datos de entrenamiento del modelo base; no se dispone de informacion especifica sobre sesgos en esta ficha.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir imagenes que no corresponden fielmente al prompt o que contienen artefactos.
- La cuantizacion (LUT8 en Core AI, formatos propietarios en QNN y AMD) puede degradar la calidad de la imagen respecto al modelo original en precision completa; no se han publicado metricas comparativas.
- El soporte de Windows para AMD XDNA2 a traves de XRT no esta verificado todavia.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es de Black Forest Labs y los pesos derivados heredan la misma licencia.
- El modelo esta orientado exclusivamente a generacion de imagenes; no soporta texto, codigo, razonamiento ni otras tareas.
- La longitud de contexto y los idiomas soportados no estan documentados.
- Requiere hardware especifico (NPU AMD XDNA2, Apple Neural Engine o Qualcomm Hexagon); no es ejecutable en GPUs convencionales ni en CPUs sin NPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/FLUX.2-klein-4B
- Modelo base original: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Libreria bonsaiai: https://github.com/shibukawa/bonsaiai
- Commit del modelo base referenciado: e7b7dc27f91deacad38e78976d1f2b499d76a294
