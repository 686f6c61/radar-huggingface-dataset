# Nekodeus/ltx-video-openvino

## Resumen

`Nekodeus/ltx-video-openvino` es una conversion a OpenVINO IR del modelo de generacion de video `Lightricks/LTX-Video`, un diffusion transformer de aproximadamente 2.000 millones de parametros, con cuantizacion INT8 solo de pesos (weight-only) mediante NNCF. La conversion se realizo en un entorno sin GPU (kernel de Kaggle) usando `optimum-cli` de `optimum-intel 2.4.0`, `openvino 2026.5.1` y `diffusers 0.42.0`.

El paquete incluye todos los componentes necesarios para inferencia: transformer, codificador de texto T5, encoder y decoder VAE, tokenizer y scheduler, con un tamano total de repositorio de 7,1 GB. Resuelve el problema de ejecutar generacion de video texto-a-video e imagen-a-video en hardware modesto: segun el autor, es el unico modelo de video abierto de calidad que cabe en una GPU de 8 GB de VRAM (clase Intel Arc A750 o RTX 4060) cuando esta cuantizado, y es el modelo que respalda el pipeline `ov::genai::Text2VideoPipeline` / `openvino_genai.Text2VideoPipeline` de OpenVINO GenAI.

Su relevancia actual radica en que permite inferencia local de video generativo en CPU o en GPU Intel Arc sin necesidad de GPUs de datacenter, a costa de una licencia "other" heredada del modelo base y de una precision reducida a INT8 en pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (LTX-Video, ~2B parametros) |
| Parametros totales | Aproximadamente 2.000 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 weight-only (NNCF); activaciones segun el trazado |
| Idiomas soportados | No disponible |
| Licencia | other (heredada de `Lightricks/LTX-Video`) |
| Formato de pesos | OpenVINO IR (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es LTX-Video de Lightricks, un diffusion transformer de aproximadamente 2.000 millones de parametros orientado a generacion de video. Esta conversion mantiene la arquitectura del modelo original pero transforma los pesos a formato OpenVINO IR con cuantizacion INT8 solo en pesos, aplicada con NNCF. El paquete exportado contiene el transformer, el codificador de texto T5, el encoder y decoder del VAE, el tokenizer y el scheduler.

No se dispone de informacion sobre el numero de tokens o horas de video empleados en el entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card de esta conversion remite a la del modelo base para esos detalles. La innovacion tecnica destacable de esta version es la propia conversion a OpenVINO IR con cuantizacion INT8, que reduce el peso total a unos 7,1 GB y habilita inferencia en CPU y en GPUs Intel Arc de 8 GB de VRAM. El mismo conjunto de pesos sirve para texto-a-video y para imagen-a-video mediante condicionamiento por primer fotograma.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con resoluciones configurables, por ejemplo 512x768 y 121 fotogramas.
- Generacion de video a partir de una imagen (image-to-video) usando la imagen como primer fotograma de condicionamiento.
- Generacion de video de formato largo mediante encadenamiento de fragmentos: se genera el fragmento N, se toma su ultimo fotograma como condicionamiento del fragmento N+1, con solapamiento de 1-2 fotogramas y mezcla en la union, sin VRAM adicional.
- Inferencia en CPU y en GPU Intel Arc (seleccionando el dispositivo `"CPU"` o `"GPU"` en el pipeline de OpenVINO GenAI).
- Integracion con el pipeline `openvino_genai.Text2VideoPipeline` de OpenVINO GenAI.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada arbitraria, audio ni modo de pensamiento.

## Casos de uso

- Prototipado de video generativo en estaciones de trabajo sin GPU dedicada: al ejecutarse en CPU mediante OpenVINO, permite generar clips de 121 fotogramas a 512x768 en equipos convencionales, util para validar prompts y estilos antes de escalar a infraestructura mayor.
- Generacion local en GPUs de 8 GB: en una Intel Arc A750 o una RTX 4060 (via OpenVINO con dispositivo GPU Intel) se pueden producir clips cortos con el modelo cuantizado a INT8, algo inviable con el modelo base en precision completa.
- Creacion de videos largos por encadenamiento de fragmentos: el flujo de generar el fragmento N y reutilizar su ultimo fotograma como condicionamiento del fragmento N+1 permite construir secuencias mas alla de los 121 fotogramas sin aumentar la VRAM, adecuado para animaticos o storyboards.
- Animacion de imagenes fijas (image-to-video): a partir de una ilustracion o fotografia se genera una animacion tomando la imagen como primer fotograma, util para marketing, redes sociales o previsualizacion de conceptos.
- Integracion en pipelines de OpenVINO GenAI: al ser el modelo que respalda `Text2VideoPipeline`, encaja directamente en aplicaciones Python que ya usan `openvino_genai`, sin necesidad de convertir formatos adicionales.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir la perdida de calidad de INT8 weight-only frente al modelo original en tareas de generacion de video, en entornos de investigacion con recursos limitados.
- Generacion de material de previsualizacion en entornos educativos o de demostracion: el requisito de hardware reducido facilita talleres y demos en portatiles o equipos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que el modelo cuantizado cabe en una GPU de 8 GB de VRAM (clase Intel Arc A750 o RTX 4060). El repositorio ocupa 7,1 GB en disco.
- GPU recomendadas: Intel Arc A750 o superior para aceleracion con el dispositivo `"GPU"` de OpenVINO; tambien puede ejecutarse en CPU sin GPU.
- Cabe en GPU de consumo: si, en GPUs de 8 GB de VRAM o mas cuando se usa la version INT8.
- Opciones de despliegue: OpenVINO GenAI (`openvino_genai.Text2VideoPipeline` en Python y `ov::genai::Text2VideoPipeline` en C++), con seleccion de dispositivo `"CPU"` o `"GPU"`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Cuantizacion | Licencia | Requisito de VRAM destacado |
|---|---|---|---|---|---|---|
| Nekodeus/ltx-video-openvino | ~2B (base) | OpenVINO IR | No disponible | INT8 weight-only | other | 8 GB (segun autor) |
| Lightricks/LTX-Video | ~2B | Diffusers / safetensors | No disponible | No especificada | other | No disponible |
| Otros modelos de video abiertos | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es frente al modelo base `Lightricks/LTX-Video`: misma arquitectura y mismos pesos de origen, pero en formato OpenVINO IR con cuantizacion INT8 y un tamano de 7,1 GB, lo que reduce los requisitos de hardware. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es "other" y se hereda del modelo base `Lightricks/LTX-Video`; es necesario consultar la model card del modelo base para conocer los terminos de uso y las restricciones comerciales antes de desplegarlo en produccion.
- La cuantizacion INT8 weight-only puede degradar la calidad visual y la fidelidad al prompt respecto al modelo en precision completa; no se han publicado metricas que cuantifiquen esa perdida.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni evaluaciones de seguridad del modelo base en la informacion disponible.
- El modelo es de generacion de video, por lo que puede producir contenido visual no fiel al prompt o con artefactos; se recomienda revision humana en aplicaciones publicas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria amplia de su funcionamiento.
- La generacion de video largo depende de un esquema manual de encadenamiento de fragmentos con solapamiento de 1-2 fotogramas y mezcla en la union; las costuras pueden ser visibles si no se ajusta el blending.
- No se documentan requisitos de contexto ni limites de longitud de prompt mas alla de los del codificador T5 del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Nekodeus/ltx-video-openvino
- Modelo base: https://huggingface.co/Lightricks/LTX-Video
