# aleksanderhan/semanticlens-models

## Resumen

SemanticLens-models es un repositorio de grafos ONNX en FP16 publicados por el usuario aleksanderhan para alimentar una demo de segmentacion semantica de vocabulario abierto que se ejecuta en el navegador mediante WebGPU. No se trata de un modelo de lenguaje generativo, sino de un conjunto de codificadores visuales y de texto empaquetados para inferencia en cliente: cada subdirectorio corresponde a un codificador y contiene un `manifest.json` con los SHA-256 de cada fichero y un `NOTICE` con las fuentes y modificaciones aplicadas.

El repositorio incluye dos conjuntos. El primero, `radseg-b16`, combina el codificador visual C-RADIOv3-B de NVIDIA con el modelo de texto SigLIP 2 So400m patch16 naflex de Google. El segundo, `radseg-so400m16`, emplea C-RADIOv4-SO400M junto con SigLIP 2 giant-opt patch16-384. Ambos se exportaron mediante la herramienta `tools/export_radseg.py` y siguen el metodo RADSeg de Alama et al.

La relevancia actual del repositorio radica en su enfoque de despliegue: segmentacion abierta en el navegador sin servidor, con pesos ONNX cuantizados a FP16 y aceleracion WebGPU. Es un artefacto de distribucion (pesos exportados) mas que una investigacion original, y su licencia es mixta, heredada de los componentes de NVIDIA, Google y Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual C-RADIO (v3-B y v4-SO400M) + codificador de texto SigLIP 2 + decodificador de mascaras Segment Anything |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | FP16 (grafos ONNX) |
| Idiomas soportados | no disponibles (el componente de texto es SigLIP 2, multilingue segun su model card original) |
| Licencia | mixta: NVIDIA Open Model License (C-RADIO), Apache-2.0 (SigLIP 2 y SAM), MIT (metodo RADSeg) |
| Formato de pesos | ONNX (FP16) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos nuevos: exporta a ONNX un pipeline de segmentacion de vocabulario abierto. La arquitectura subyacente combina un codificador de imagen C-RADIO de NVIDIA (variantes B y SO400M), un codificador de texto SigLIP 2 de Google que proyecta las consultas textuales al mismo espacio latente, y un decodificador de mascaras basado en Segment Anything de Meta. El metodo RADSeg de Alama et al. define como se combinan estas piezas para producir mascaras a partir de prompts de texto arbitrarios.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO, ya que el autor no entrena los componentes y la model card solo documenta la exportacion. La innovacion tecnica destacable es el propio formato de distribucion: grafos ONNX en FP16 con manifiesto de integridad (SHA-256 por fichero) y fichero `NOTICE` de atribucion, pensados para ejecutarse en WebGPU dentro del navegador. La exportacion se realiza con `tools/export_radseg.py`.

## Capacidades

- Segmentacion semantica de vocabulario abierto: genera mascaras a partir de prompts de texto, sin clases predefinidas.
- Procesamiento de imagen y texto conjuntamente mediante el espacio latente compartido de C-RADIO y SigLIP 2.
- Inferencia en navegador con WebGPU a partir de grafos ONNX FP16.
- Dos niveles de capacidad segun el conjunto: `radseg-b16` (codificador B, mas ligero) y `radseg-so400m16` (codificador SO400M, mayor capacidad).
- Verificacion de integridad de los pesos mediante manifiestos SHA-256.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- Capacidades multilingues del codificador de texto: no disponibles en la informacion proporcionada.

## Casos de uso

- Demo de segmentacion en navegador: cargar los grafos ONNX con WebGPU para ofrecer segmentacion por texto sin backend, adecuado para prototipos y demostraciones publicas.
- Herramientas de anotacion asistida: usar las mascaras generadas a partir de prompts de texto para preetiquetar imagenes antes de la revision humana en flujos de etiquetado.
- Edicion de imagen en cliente: integrar la segmentacion en aplicaciones web de retoque para aislar objetos descritos por el usuario sin enviar la imagen a un servidor.
- Investigacion en segmentacion abierta: comparar las dos variantes (B frente a SO400M) para estudiar el compromiso entre coste computacional y calidad de mascara.
- Procesamiento con privacidad: al ejecutarse en el navegador, la imagen no sale del dispositivo, lo que encaja en escenarios con requisitos de confidencialidad.
- Catalogacion y busqueda visual: generar mascaras y regiones etiquetadas por texto para indexar contenido visual en aplicaciones de archivo o comercio electronico.
- Educacion y divulgacion: servir como ejemplo reproducible de exportacion ONNX y despliegue WebGPU de un pipeline multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma desglosada; el repositorio completo ocupa 4,2 GB en FP16, repartidos entre los dos conjuntos.
- GPU recomendadas: no disponibles en la informacion proporcionada; el destino declarado es WebGPU en navegador, lo que depende de la GPU del cliente.
- Compatibilidad con GPU de consumo: no confirmada; al ejecutarse en navegador, la viabilidad depende del soporte WebGPU del dispositivo.
- Opciones de despliegue: ONNX Runtime con backend WebGPU; otros runtimes ONNX no estan documentados en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SemanticLens-models (este) | Pipeline ONNX de segmentacion abierta | no disponible | no aplica | Mixta (NVIDIA Open Model, Apache-2.0, MIT) | Hugging Face, 0 descargas |
| C-RADIOv3-B / v4-SO400M (NVlabs/RADIO) | Codificadores visuales | no disponible | no aplica | NVIDIA Open Model License | Hugging Face |
| SigLIP 2 (google/siglip2-*) | Codificador texto-imagen | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Segment Anything (Meta) | Decodificador de mascaras | no disponible | no aplica | Apache-2.0 | Hugging Face |

La comparativa directa con otros pipelines de segmentacion abierta empaquetados para navegador no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta agentes ni tool calling.
- La licencia es mixta y condicionada: el uso comercial de los componentes C-RADIO queda sujeto a la NVIDIA Open Model License, que puede imponer restricciones adicionales.
- La model card declara explicitamente que no existe respaldo de NVIDIA, Google ni Meta; no debe presentarse como producto oficial de esas entidades.
- Riesgo de mascaras imprecisas en escenarios fuera de distribucion; no se han publicado evaluaciones cuantitativas que lo acoten.
- Sesgos: no documentados en la informacion disponible; al heredar los codificadores originales, podrian reproducir sesgos de sus datasets de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en un margen de minutos; no hay evidencia de uso o validacion por terceros.
- La fecha de creacion indicada (2026-12-03) es posterior a la actual, lo que sugiere un posible error de metadatos; conviene verificar la integridad antes de confiar en el artefacto.
- El rendimiento en navegador depende del soporte WebGPU del cliente y puede variar de forma significativa entre dispositivos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aleksanderhan/semanticlens-models
- C-RADIO (NVlabs/RADIO): https://huggingface.co/nvidia/RADIO
- SigLIP 2 (Google): https://huggingface.co/google/siglip2-so400m-patch16-naflex
- Segment Anything (Meta): https://github.com/facebookresearch/segment-anything
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Metodo RADSeg (Alama et al.): no disponible en la informacion proporcionada.
