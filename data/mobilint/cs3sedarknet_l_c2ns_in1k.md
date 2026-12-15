# mobilint/cs3sedarknet_l_c2ns_in1k

## Resumen

cs3sedarknet_l_c2ns_in1k es un modelo de clasificacion de imagenes derivado del checkpoint `cs3sedarknet_l.c2ns_in1k` del repositorio timm (pytorch-image-models), republicado por Mobilint en formato MXQ v7 para su despliegue en la plataforma de aceleracion Aries-RB. La arquitectura subyacente es una CSPNet (Cross Stage Partial Network) de la familia CS3SE-Darknet-L, una red convolucional de vision clasica entrenada sobre ImageNet-1k.

El modelo no es un modelo de lenguaje ni un sistema multimodal generativo: es un clasificador de imagenes de 1000 clases. Su relevancia radica en que Mobilint publica el artefacto ya compilado y verificado contra el conjunto de validacion completo de ImageNet (50.000 muestras), con una precision top-1 de 0,81326, junto con metadatos reproducibles de compilacion, hash SHA-256 y modos de ejecucion soportados (`single`, `multi`, `global4`, `global8`).

El repositorio ocupa aproximadamente 0,0 GB (el fichero de pesos MXQ pesa 23.581.719 bytes, unos 22,5 MiB), lo que lo hace muy ligero para inferencia en dispositivos edge o aceleradores dedicados. La licencia declarada es Apache-2.0, heredada del checkpoint original de timm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CSPNet (familia CS3SE-Darknet-L, red convolucional) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible (artefacto MXQ v7; modos de ejecucion `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQ v7 (tamano 23.581.719 bytes; SHA-256 `e93c567894c27df341894c9dcf5c200fd1ec16e61ceb7b99bb95e05f09ba1684`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CS3SE-Darknet-L, una CSPNet (Cross Stage Partial Network) con modulos de atencion SE (Squeeze-and-Excitation) y escalado de canales, originalmente implementada en el repositorio timm de Hugging Face. Se trata de una red convolutional pura para clasificacion de imagenes, sin componentes de atencion tipo transformer ni mecanismos de lenguaje.

El entrenamiento se realizo sobre ImageNet-1k, segun la model card original de timm. No se dispone de informacion sobre el numero de tokens (no aplica), composicion detallada del dataset, tecnicas de aumento de datos, ni si hubo ajuste fino adicional. El artefacto publicado por Mobilint corresponde a una compilacion en MXQ v7 (variante `baseline-setcal`) generada con su toolchain (hash `2ce0bc8a4676`, release 1.5.1, run `20261205T111608Z-e1466559`), y se verifico con una retencion de precision top-1 del 99,45 % respecto al checkpoint original.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k.
- Inferencia optimizada para el acelerador Aries-RB de Mobilint en formato MXQ v7.
- Modos de ejecucion configurables: `single`, `multi`, `global4` y `global8` (modos de compilacion/ejecucion del toolchain de Mobilint).
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo de pensamiento (thinking mode), audio ni otras modalidades.

## Casos de uso

- Clasificacion de imagenes en dispositivos edge: el modelo pesa unos 22,5 MiB en formato MXQ v7 y esta compilado para el acelerador Aries-RB, por lo que es adecuado para inferencia de baja latencia en hardware embebido con presupuesto de memoria reducido.
- Filtrado y etiquetado automatico de conjuntos de imagenes: con una precision top-1 de 0,81326 sobre ImageNet-1k, puede usarse para preetiquetar grandes volumenes de imagenes en pipelines de curacion de datos.
- Moderacion de contenido visual basica: como clasificador de 1000 clases, puede integrarse en un pipeline previo para descartar o categorizar imagenes antes de un modelo mas costoso.
- Clasificacion en produccion con requisitos de licencia permisiva: la licencia Apache-2.0 permite uso comercial sin restricciones adicionales, lo que facilita su integracion en productos.
- Benchmarking y validacion de toolchains: al incluir metadatos de release check, hashes y conjunto de evaluacion reproducible, sirve como referencia para validar compiladores y despliegues en Aries-RB.
- Clasificacion de imagenes en pipelines de vision clasicos: al ser una CSPNet sin componentes generativos, es adecuada para tareas de clasificacion donde no se requiere descripcion textual ni razonamiento.
- Prototipado rapido de sistemas de vision: su tamano reducido y su formato compilado permiten desplegar un clasificador funcional sin necesidad de infraestructura GPU de gran escala.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto |
|---|---|---|---|
| ImageNet-1k | top-1 accuracy | 0,81326 | 50.000 muestras (val) |
| Retencion top-1 | porcentaje respecto al checkpoint original | 99,4546 % | 50.000 muestras (val) |

Datos procedentes del release check 1.5.1 (run `20261205T111608Z-e1466559`, toolchain `2ce0bc8a4676`). No se han publicado resultados de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero de pesos MXQ ocupa 23.581.719 bytes (aproximadamente 22,5 MiB), por lo que el requisito de memoria es muy reducido.
- GPU recomendadas: el artefacto esta compilado para el acelerador Aries-RB de Mobilint; no se especifican GPUs convencionales (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Compatibilidad con GPU de consumo: no disponible; el formato MXQ v7 es especifico del toolchain de Mobilint y no se indica soporte para GPUs consumer.
- Opciones de despliegue: plataforma Aries-RB de Mobilint con los modos `single`, `multi`, `global4` y `global8`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cs3sedarknet_l_c2ns_in1k (Mobilint, MXQ v7) | no disponible | no aplica | top-1 ImageNet 0,81326 | Apache-2.0 | Hugging Face (mobilint) |
| cs3sedarknet_l.c2ns_in1k (timm, checkpoint original) | no disponible | no aplica | no disponible en la informacion proporcionada | Apache-2.0 (declarada) | Hugging Face (timm) |
| Otras CSPNet / Darknet de timm | no disponible | no aplica | no disponible | Apache-2.0 (codigo timm) | Hugging Face (timm) |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la unica referencia directa es el checkpoint original de timm del que deriva este artefacto.

## Limitaciones y advertencias

- Es un clasificador de imagenes de 1000 clases de ImageNet-1k; no genera texto ni descripciones, y no debe usarse como modelo de lenguaje.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea fuera de la distribucion de ImageNet-1k.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al entrenarse sobre ImageNet-1k hereda los sesgos de ese dataset.
- Limitaciones de idioma: no aplica (modelo de vision).
- Restricciones de licencia: Apache-2.0 permite uso comercial; la model card indica que la licencia del codigo timm es Apache-2.0 y que el checkpoint declara apache-2.0, sin derechos adicionales otorgados por la publicacion.
- El formato MXQ v7 es especifico del toolchain de Mobilint y del acelerador Aries-RB; no se garantiza su portabilidad a otros runtimes.
- No se registraron terminos de dataset en el onboarding; el entrenamiento se realizo sobre ImageNet-1k segun la model card original.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/cs3sedarknet_l_c2ns_in1k
- Checkpoint original en timm: https://huggingface.co/timm/cs3sedarknet_l.c2ns_in1k/blob/ef38a554ad09dcb6f845da76bbf598e8698cc0a8/README.md
- Repositorio timm (pytorch-image-models): https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/cs3sedarknet_l_c2ns_in1k
