# mobilint/hrnet_w48_ssld_paddle_in1k

## Resumen

`mobilint/hrnet_w48_ssld_paddle_in1k` es un modelo de clasificacion de imagenes basado en HRNet-W48, redistribuido por Mobilint en formato ONNX y MXQ para su plataforma de aceleracion Aries-RB. Los pesos originales proceden de PaddleClas (HRNet-W48 destilado con SSLD sobre ImageNet-1k) y fueron convertidos previamente por el proyecto `timm` de Hugging Face; Mobilint publica ahora una version compilada y empaquetada para inferencia en su toolchain.

El modelo resuelve la tarea de clasificacion de imagenes en 1.000 clases de ImageNet, con una precision top-1 verificada de 0,84314 sobre las 50.000 imagenes de validacion. No es un modelo generativo ni multimodal: es un backbone convolucional de vision puro, pensado para integrarse en pipelines de inferencia de bajo nivel.

Su relevancia es practica: ofrece un checkpoint de HRNet-W48 con precision conocida, licencia MIT declarada en la model card y artefactos listos para despliegue en hardware especifico, lo que simplifica la evaluacion y el despliegue en entornos de produccion con aceleradores Aries-RB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HRNet-W48 (High-Resolution Network, convolucional) |
| Parametros totales | no disponible (tamano del artefacto: 90.653.370 bytes, ~90,7 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | MXQ (formato propietario de Mobilint, MXQv7); no se detallan niveles de cuantizacion |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | MIT declarada en la model card; codigo timm bajo Apache-2.0; PaddleClas Apache-2.0 |
| Formato de pesos | ONNX y MXQ (MXQv7); SHA-256 `3c7b3df7d706465f413c236154e245b084f906704e6d395b57b6e1f11fef1d5f` |

## Arquitectura y entrenamiento

HRNet-W48 es una red convolucional disenada para mantener representaciones de alta resolucion a lo largo de toda la red, combinando ramas paralelas de distinta resolucion mediante fusiones repetidas. La variante W48 se refiere al ancho de las ramas (48 canales en la rama de mayor resolucion). El checkpoint original fue entrenado por PaddleClas con destilacion SSLD (Self-Supervised Learning Distillation) sobre ImageNet-1k, una tecnica que mejora la precision del estudiante aprovechando las predicciones de un modelo maestro mas grande.

La version publicada por Mobilint no reentrena el modelo: toma los pesos convertidos por `timm` y los compila con su toolchain (hash `2ce0bc8a4676`, release check 1.5.1, run `20261205T111608Z-5dd7fb22`) en formato MXQv7. El artefacto soporta los modos de ejecucion `single`, `multi`, `global4` y `global8`, que corresponden a distintas configuraciones de reparto de computo en el acelerador Aries-RB. La retencion de precision respecto al modelo de referencia es del 99,80% en top-1.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales de alta resolucion (util como backbone para tareas derivadas como deteccion o segmentacion, aunque no se documenta explicitamente).
- Inferencia optimizada para hardware Aries-RB mediante el formato MXQ y los modos `single`, `multi`, `global4` y `global8`.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente de vision.
- No dispone de modo de razonamiento ni de capacidades de audio.

## Casos de uso

- Clasificacion de imagenes en produccion: el modelo puede etiquetar imagenes en 1.000 categorias con una precision top-1 de 0,843, adecuado para sistemas de moderacion de contenido o catalogacion automatica donde se requiera un backbone convolucional probado.
- Backbone para transfer learning: al ser un HRNet-W48 con pesos ImageNet, puede servir como extractor de caracteristicas congelado o ajustado finamente para tareas de vision especificas (deteccion, segmentacion, clasificacion de dominio).
- Despliegue en aceleradores Aries-RB: el formato MXQ y los modos de ejecucion predefinidos permiten integrar el modelo en pipelines de inferencia de borde o servidor sobre hardware Mobilint sin conversion adicional.
- Evaluacion comparativa de toolchains: el artefacto incluye metadatos de release check (precision, retencion, hashes), lo que facilita reproducir y auditar el rendimiento de la cadena de compilacion.
- Sistemas de analisis de imagen en tiempo real: al ser una red convolucional de ~90 MB, es viable en escenarios de baja latencia donde no se requiere un modelo generativo.
- Investigacion en destilacion y cuantizacion: el checkpoint permite estudiar el impacto de SSLD y de la compilacion MXQ sobre la precision top-1 (retencion del 99,80%).

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto |
|---|---|---|---|
| ImageNet | top-1 accuracy | 0,84314 | 50.000 muestras de validacion |
| ImageNet | retencion top-1 vs. referencia | 99,7988% | — |

No se han publicado resultados adicionales de benchmarks (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQ ocupa ~90,7 MB, por lo que el peso en memoria es reducido.
- GPU recomendadas: el modelo esta empaquetado para la plataforma Aries-RB de Mobilint; no se documentan requisitos para GPU convencionales (A100, H100, RTX 4090).
- Cabe en GPU consumer: no disponible (no se especifica compatibilidad con CUDA ni con GPUs de consumo).
- Opciones de despliegue: toolchain de Mobilint con formatos ONNX y MXQ; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/hrnet_w48_ssld_paddle_in1k | no disponible (~90,7 MB en MXQ) | imagen (clasificacion) | top-1 0,84314 en ImageNet | MIT (card) / Apache-2.0 (timm, PaddleClas) | Hugging Face, formato MXQ/ONNX |
| timm/hrnet_w48_ssld.paddle_in1k | no disponible | imagen | no disponible en esta ficha | MIT (card) | Hugging Face, pesos timm |
| Otras variantes HRNet-W48 en timm | no disponible | imagen | no disponible en esta ficha | Apache-2.0 (codigo) | Hugging Face / GitHub timm |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas como ResNet-50, EfficientNet o ConvNeXt; se indica "no disponible" para esos casos.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion de imagenes: no genera texto, codigo ni responde a prompts.
- Precision top-1 de 0,84314: implica un 15,7% de errores en ImageNet; no es adecuado para tareas que requieran precision muy alta sin ajuste fino.
- Sesgos conocidos: no se documentan, pero al entrenarse sobre ImageNet-1k hereda los sesgos de ese dataset (clases desbalanceadas, sesgos culturales y de representacion).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si puede producir clasificaciones erroneas con alta confianza en imagenes fuera de distribucion.
- Restricciones de licencia: la model card declara MIT, pero el codigo timm es Apache-2.0 y PaddleClas Apache-2.0; la publicacion no otorga derechos adicionales y conviene revisar los terminos del dataset ImageNet-1k para uso comercial.
- Dependencia de hardware: el formato MXQ y los modos `single`/`multi`/`global4`/`global8` estan orientados a Aries-RB; el despliegue en otras plataformas requeriria usar el artefacto ONNX o los pesos originales de timm.
- No se documentan requisitos de GPU, latencia ni throughput, lo que dificulta planificar capacidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/hrnet_w48_ssld_paddle_in1k
- Modelo upstream en timm: https://huggingface.co/timm/hrnet_w48_ssld.paddle_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/hrnet_w48_ssld_paddle_in1k
- README upstream (timm): https://huggingface.co/timm/hrnet_w48_ssld.paddle_in1k/blob/0ecdf9e767e41148730cbe9871b9b3221cc2ee03/README.md
