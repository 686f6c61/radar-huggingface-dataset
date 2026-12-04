# bindx-dev/stable_diffusion_v2_1-sm8850

## Resumen

`bindx-dev/stable_diffusion_v2_1-sm8850` es un paquete de binarios de contexto QNN (Qualcomm Neural Network) para el DSP Hexagon HTP del SoC Snapdragon SM8850, compilado con QAIRT 2.52.1.261105. No es un modelo de difusion en el sentido habitual del ecosistema Hugging Face: se trata de artefactos precompilados que encapsulan el grafo de Stable Diffusion 2.1 optimizado para ejecutarse sobre la NPU Hexagon de un SoC movil concreto, en lugar de pesos en safetensors o GGUF.

El autor, bindx-dev, publica este tipo de packs "per-SoC" bajo el prefijo `bindx`, orientados a despliegue en dispositivo (on-device) sobre plataformas Snapdragon. El repositorio ocupa 1,3 GB, coherente con un conjunto de binarios de contexto serializados (uno o varios grafos compilados) mas que con los pesos completos de Stable Diffusion 2.1, que en fp16 rondan los 5 GB.

El interes practico es acotado pero especifico: permite a desarrolladores que trabajen con el SDK de Qualcomm AI Runtime ejecutar inferencia de difusion en la NPU del SM8850 sin recompilar el grafo, siempre que dispongan del hardware y la version de QAIRT exacta. La model card es minima (una sola linea descriptiva) y no aporta informacion sobre resolucion, pasos de muestreo, cuantizacion ni metricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion (Stable Diffusion 2.1) compilada como binario de contexto QNN para Hexagon HTP |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion texto-a-imagen) |
| Tipos de cuantizacion | no disponible (el pack es binario precompilado; el nivel de cuantizacion queda fijado en la compilacion) |
| Idiomas soportados | no disponible (el texto de condicionamiento depende del codificador de texto, no documentado aqui) |
| Licencia | openrail++ |
| Formato de pesos | binarios de contexto QNN (HTP), compilados con QAIRT 2.52.1.261105 |
| SoC objetivo | Snapdragon SM8850 |
| Tamano del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

El artefacto no contiene un entrenamiento propio: deriva de Stable Diffusion 2.1, un modelo de difusion latente con UNet, codificador de texto y VAE, cuya arquitectura y datos de entrenamiento corresponden al modelo original de Stability AI. Lo que aporta este repositorio es la compilacion del grafo para el backend Hexagon HTP mediante QAIRT 2.52.1.261105, que serializa la red en un formato de contexto ejecutable por el runtime de Qualcomm.

No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de destilacion, cuantizacion post-entrenamiento o pruning durante la conversion. Tampoco se especifica si el pack incluye todos los submodelos (UNet, VAE, text encoder) o solo alguno de ellos, ni la resolucion de salida soportada.

## Capacidades

- Generacion de imagenes a partir de prompts de texto, heredada de Stable Diffusion 2.1 (no verificada en este pack).
- Ejecucion en la NPU Hexagon HTP del Snapdragon SM8850 mediante el runtime QNN.
- Despliegue on-device sin recompilacion, siempre que se use la version de QAIRT 2.52.1.261105.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- No se documentan capacidades multilingues ni de audio.
- No se documenta soporte de image-to-image, inpainting ni controlnet en este pack.

## Casos de uso

- Prototipado de generacion de imagenes en dispositivo: desarrolladores con un SM8850 y QAIRT 2.52.1.261105 pueden cargar el binario de contexto y ejecutar inferencia sin pasar por la compilacion del grafo, acelerando la validacion de pipelines on-device.
- Aplicaciones moviles de edicion creativa offline: generacion de imagenes sin conexion en el propio telefono, evitando el coste y la latencia de enviar prompts a un servicio en la nube.
- Evaluacion comparativa de backends: util para medir el rendimiento de la NPU Hexagon frente a CPU o GPU en tareas de difusion, usando un grafo fijado y reproducible.
- Integracion en demos de hardware: kits de desarrollo y ferias donde se quiera mostrar difusion ejecutandose en un SoC movil concreto.
- Investigacion sobre cuantizacion y despliegue: analisis de como se comporta Stable Diffusion 2.1 compilado para HTP en terminos de calidad de imagen y latencia.
- Base para pipelines de generacion de assets en entornos con requisitos de privacidad, donde los prompts no deben salir del dispositivo.

En todos los casos, el requisito de hardware y version de QAIRT es estricto; sin el SM8850 y la toolchain indicada, el pack no es utilizable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- SoC: Snapdragon SM8850 (requisito imprescindible; el binario de contexto esta compilado para ese HTP concreto).
- Toolchain: QAIRT 2.52.1.261105, la version exacta con la que se compilo el pack.
- VRAM: no aplica; el consumo es de memoria del dispositivo (RAM compartida y memoria del DSP), no disponible en la informacion.
- GPU: no aplica; la ejecucion es sobre Hexagon HTP, no sobre GPU.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no, el formato QNN HTP no es ejecutable en GPU de escritorio.
- Opciones de despliegue: runtime QNN de Qualcomm; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | SoC objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|
| bindx-dev/stable_diffusion_v2_1-sm8850 | Binario de contexto QNN HTP | Snapdragon SM8850 | openrail++ | Hugging Face |
| Stable Diffusion 2.1 (original) | safetensors / diffusers | CPU/GPU generica | openrail++ | Hugging Face |
| Otros packs bindx per-SoC | Binario de contexto QNN HTP | Otros Snapdragon | openrail++ (presumible) | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card es practicamente vacia: no hay informacion sobre resolucion, pasos, scheduler, cuantizacion ni metricas de calidad.
- El pack esta atado a un SoC (SM8850) y a una version exacta de QAIRT; cualquier cambio de hardware o toolchain lo invalida.
- No es ejecutable en GPU de escritorio ni en runtimes estandar del ecosistema (diffusers, ComfyUI, etc.).
- Se heredan los sesgos y riesgos de alucinacion visual de Stable Diffusion 2.1, no documentados en este repositorio.
- La licencia openrail++ impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar sus terminos antes de produccion.
- Sin descargas ni likes, no hay evidencia de uso o validacion por parte de la comunidad.
- No se documenta si el pack incluye todos los componentes necesarios para generar imagenes de extremo a extremo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bindx-dev/stable_diffusion_v2_1-sm8850
- Stable Diffusion 2.1 original: https://huggingface.co/stabilityai/stable-diffusion-2-1
- Licencia OpenRAIL++: https://huggingface.co/spaces/CompVis/stable-diffusion-license
- Qualcomm AI Runtime (QAIRT): https://www.qualcomm.com/developer/software/qualcomm-ai-engine-direct
