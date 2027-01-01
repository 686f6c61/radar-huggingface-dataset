# Mearman/willeme-weights

## Resumen

Willeme-weights es un repositorio de pesos derivado de TripoSR, el modelo de reconstruccion 3D a partir de una sola imagen desarrollado originalmente por Stability AI. Lo publica el usuario Mearman como parte de su proyecto photo-to-solid, que consume estos ficheros tras verificar cada fragmento contra un manifiesto propio. No es un modelo de lenguaje: es un conjunto de pesos de un modelo de vision para generacion de mallas 3D.

El contenido consiste en los pesos de `triposr` convertidos al formato del proyecto photo-to-solid, en dos precisiones (int8 y fp16), sin ningun reentrenamiento ni ajuste fino. Los ficheros provienen de la conversion a ONNX publicada por el usuario cgb en Hugging Face bajo el identificador `cgb/triposr-onnx-webgpu`. El repositorio tiene un tamano total de unos 1,4 GB.

La relevancia de este repositorio es limitada y de nicho: solo es util para quien ejecute el proyecto photo-to-solid, ya que la model card indica que los ficheros se leen unicamente desde esa herramienta. Para cualquier otro caso de uso de TripoSR, es preferible acudir a los pesos originales de Stability AI o a la conversion ONNX de cgb.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los pesos provienen de TripoSR; no se detalla la arquitectura en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no aplica (modelo de generacion 3D, no de lenguaje) |
| Tipos de cuantizacion | int8 y fp16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | formato propio del proyecto photo-to-solid, con ficheros `triplane` y `decoder` en int8 y fp16 |

Tamano de los ficheros publicados:

| Fichero | Bytes | SHA-256 |
|---|---|---|
| `triposr/triplane@int8` | 534518608 | `6c85196d2117f0d94eafc9f0b0a99ef4f3f788c2ab990d41b132a1ce3785ef84` |
| `triposr/decoder@int8` | 93704 | `9a1adf5b158b27bfdccae787f54a402162bdef85c43d4a016b262a82ff603746` |
| `triposr/triplane@fp16` | 845158736 | `5ffb030444d92a1df0ca835e494dcbe40523c75aa465af689f4ea6ff6f88f87f` |
| `triposr/decoder@fp16` | 93704 | `9a1adf5b158b27bfdccae787f54a402162bdef85c43d4a016b262a82ff603746` |

## Arquitectura y entrenamiento

Los pesos son una conversion, sin entrenamiento adicional, de `cgb/triposr-onnx-webgpu` al formato de weight del proyecto photo-to-solid. La model card no describe la arquitectura interna ni el proceso de entrenamiento. Por la procedencia declarada, el modelo deriva de `triposr-upstream` (Stability AI, MIT), que a su vez proviene de TripoSR; los componentes citados en la cadena de ascendencia incluyen el dataset objaverse y el modelo `dino-vitb16` de Facebook, junto con el dataset `imagenet-1k`.

No se indica en la informacion disponible ningun detalle sobre numero de tokens, composicion del dataset efectiva, uso de RLHF o DPO, ni innovaciones tecnicas especificas. La conversion mantiene la precision publicada y anade una variante en media precision (fp16), ademas de la version int8.

## Capacidades

- Reconstruccion 3D de objetos a partir de una sola imagen (generacion de malla), segun la ascendencia TripoSR.
- Salida en forma de triplano y decodificador, que el proyecto photo-to-solid convierte en solido.
- Dos niveles de precision para inferencia: int8 y fp16.
- Verificacion de integridad por manifiesto propio del proyecto consumidor.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues: es un modelo de vision 3D.
- No se mencionan modo thinking, vision general ni audio.

## Casos de uso

- Generacion de mallas 3D en el proyecto photo-to-solid: es el unico consumidor previsto segun la model card; el modelo convierte una foto en un objeto solido verificando cada fragmento de peso contra el manifiesto.
- Prototipado de activos 3D para videojuegos o AR: a partir de una imagen de referencia se obtiene una malla base que despues se retoca en un editor 3D.
- Creacion rapida de maquetas para impresion 3D: el modelo genera la geometria inicial y el usuario limpia y exporta a STL.
- Catalogacion y visualizacion 3D de productos: digitalizar un articulo a partir de una fotografia para mostrarlo en una tienda online con visor 3D.
- Educacion y demostraciones de reconstruccion 3D: el modelo sirve para ensenar el flujo imagen-a-malla en un entorno web con WebGPU.
- Integracion en pipelines internos de photo-to-solid con verificacion criptografica: los SHA-256 publicados permiten auditar que los pesos no se han alterado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo pesa 1,4 GB en total, con ficheros triplane de 534 MB (int8) y 845 MB (fp16); el decodificador es de 93 KB en ambas precisiones.
- GPU recomendadas: no disponibles en la informacion proporcionada. La conversion base apunta a ONNX con WebGPU, por lo que el objetivo declarado es ejecucion en navegador.
- Cabe en GPU de consumo: si, previsiblemente, dado que los pesos en int8 ocupan unos 534 MB y en fp16 unos 845 MB, aunque no se especifica la VRAM adicional necesaria para activaciones.
- Opciones de despliegue: el proyecto https://github.com/Mearman/photo-to-solid; la conversion base es ONNX con WebGPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo 3D).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mearman/willeme-weights | no disponible | no aplica | no disponible | MIT | Hugging Face, formato propio de photo-to-solid |
| cgb/triposr-onnx-webgpu | no disponible | no aplica | no disponible | no disponible en la informacion | Hugging Face, ONNX |
| stabilityai/TripoSR | no disponible | no aplica | no disponible en la informacion | MIT | Hugging Face, pesos originales |

No hay datos de benchmarks para comparar el rendimiento entre las tres variantes. La diferencia principal es el formato: el modelo de Mearman esta empaquetado para un consumidor concreto con verficacion de manifiesto; el de cgb es ONNX para WebGPU; el de Stability AI es el upstream original.

## Limitaciones y advertencias

- Consumidor unico: la model card indica que los ficheros se leen solo desde https://github.com/Mearman/photo-to-solid; fuera de ese proyecto no son directamente utilizables.
- Sin reentrenamiento: es una conversion de pesos, por lo que hereda las limitaciones de TripoSR sin mejora alguna.
- Licencia efectiva: el repo declara MIT, pero la cadena de procedencia incluye datos y componentes con restricciones: `imagenet-1k` bajo terminos de acceso solo para investigacion y educacion no comercial; `objaverse` con objetos bajo multiples licencias, algunas NC; `dino-vitb16` bajo Apache-2.0. Para uso comercial hay que revisar estas condiciones, que pueden prevalecer sobre el MIT declarado.
- Sin datos de idiomas ni de sesgos: no disponibles.
- Riesgo de alucinacion geometrica: no se documenta, pero cualquier reconstruccion 3D a partir de una sola imagen incurre en partes no observadas.
- Repositorio de 0 descargas y 0 likes en el momento de la consulta: probablemente poco testeado por terceros.
- Los SHA-256 publicados permiten verificar integridad, pero no hay informacion sobre compatibilidad futura con versiones del consumidor.

## Enlaces

- Hugging Face: https://huggingface.co/Mearman/willeme-weights
- Proyecto consumidor: https://github.com/Mearman/photo-to-solid
- Conversion base ONNX: https://huggingface.co/cgb/triposr-onnx-webgpu/tree/6f63d20348a169e9a2f04bdd8c520816dd3200e0
- Upstream TripoSR: https://huggingface.co/stabilityai/TripoSR/tree/5b521936b01fbe1890f6f9baed0254ab6351c04a
- Dataset objaverse: https://huggingface.co/datasets/allenai/objaverse
- Modelo dino-vitb16: https://huggingface.co/facebook/dino-vitb16/tree/f205d5d8e640a89a2b8ef0369670dfc37cc07fc2
- Dataset ImageNet: https://www.image-net.org/
