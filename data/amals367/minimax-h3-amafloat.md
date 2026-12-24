# AmaLS367/MiniMax-H3-AmaFloat

## Resumen

MiniMax-H3-AmaFloat es una redistribucion cuantizada, en formato propietario AmaFloat, del transformer de MiniMax H3, un modelo de difusion texto-a-video con audio generado por MiniMaxAI. El repositorio, publicado por el usuario AmaLS367, solo contiene la particion `transformer` empaquetada como `transformer.amaf.safetensors`, con 45,97 GB en disco frente a los pesos BF16 originales, lo que supone una reduccion del 30,6 %. El objetivo es mantener los pesos comprimidos en VRAM y restaurar cada capa a sus valores BF16 exactos justo antes de ejecutarse.

El transformer tiene 33 000 millones de parametros y genera video con sonido a partir de prompts estructurados en tres campos (`integrated_multimodal_description`, `overall_soundscape` y `non_diegetic_music`). Segun el autor, la compresion es sin perdida y se verificaron 638 tensores. Se ejecuta con Diffusers sobre GPU NVIDIA y, junto a los VAE, alcanza 56,8 GB de VRAM en el ejemplo de generacion.

La relevancia de esta ficha es fundamentalmente practica: reduce el consumo de memoria del modelo base sin alterar los pesos efectivos, pero introduce una dependencia de un formato custom y una licencia comunitaria de MiniMax H3 que excluye expresamente uso en la Union Europea, Reino Unido, Corea del Sur y Estados Unidos. Este ultimo punto condiciona cualquier evaluacion desde Espana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para generacion conjunta de video y audio (text-to-audio-video) |
| Parametros totales | 33 000 millones (transformer) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | AmaFloat; pesos almacenados comprimidos y restaurados a BF16 exacto en tiempo de ejecucion; precision nominal BF16 |
| Idiomas soportados | No disponible |
| Licencia | minimax-h3-community-license-agreement (etiquetada como `other`) |
| Formato de pesos | Safetensors con extension `.amaf` (`transformer.amaf.safetensors`), particion transformer; el resto de componentes proviene del repo original en BF16 |

Otros datos del repositorio:

| Campo | Valor |
|---|---|
| Tamano del repo | 46,0 GB |
| Modelo base | MiniMaxAI/MiniMax-H3 |
| Relacion con el base | Quantized |
| Libreria | diffusers (>=0.43) |
| Pipeline | text-to-video |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-24 |
| Fecha de actualizacion | 2026-12-24 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del transformer de MiniMax H3 (tipo de atencion, capas, dimensiones) ni sobre el regimen de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF o DPO. La model card solo indica que se trata de un transformer de difusion para texto-a-audio-video, con la descripcion estructurada en tres bloques (escena visual, paisaje sonoro y musica no diegetica), lo que implica una formulacion conjunta de las modalidades de imagen y audio.

La aportacion especifica de este repositorio es AmaFloat, un formato de compresion sin perdida para pesos BF16. Segun el autor, los tensores se almacenan comprimidos (30,6 % menos de espacio, 45,97 GB frente a los pesos BF16 equivalentes) y se descomprimen capa por capa a los valores BF16 originales antes de ejecutar cada capa. Se declaran 638 tensores verificados. El repositorio incluye unicamente la particion `transformer`, destinada a text-to-video y generacion con primer y ultimo fotograma; la particion `transformer_ref` para reference-to-video no esta incluida.

## Capacidades

- Generacion de video a partir de texto en resolucion 960 x 544, con clips de 124 fotogramas a 24 fps y 49 pasos de denoising (configuracion usada en los ejemplos de la model card).
- Generacion conjunta de audio: paisaje sonoro y musica no diegetica definidos en el prompt.
- Generacion con primer y ultimo fotograma (first/last-frame) mediante la particion `transformer` incluida.
- Condicionamiento por prompts detallados y estructurados en tres campos, permitiendo controlar escena, sonido y musica por separado.
- Despliegue sobre Diffusers con aceleracion CUDA.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, codigo, matematicas, vision de entrada, ni soporte multilingue.

## Casos de uso

- Prototipado de cortos de animacion o b-roll: generar clips de 124 fotogramas a 24 fps (aproximadamente 5 segundos) con audio sincronizado a partir de un prompt estructurado, util para previsualizaciones antes de produccion real.
- Generacion de fondos y transiciones para piezas audiovisuales: el control separado de `overall_soundscape` y `non_diegetic_music` permite reutilizar el video con distintos disenos sonoros.
- Animacion entre fotogramas: usar el modo first/last-frame para interpolar movimientos entre dos imagenes fijas en flujos de storyboard.
- Investigacion en generacion multimodal: el formato AmaFloat permite estudiar eficiencia de memoria con pesos restaurados a BF16 exacto, lo que interesa a quien evalua compresion sin perdida en modelos de difusion.
- Pruebas de prompt engineering audiovisual: iterar sobre los tres campos del prompt para evaluar como cambia el resultado visual y sonoro con 49 pasos de denoising.
- Generacion de lede o material de ejemplo en entornos de investigacion de video sintetico con audio, siempre que la licencia lo permita en el territorio de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son de generacion, no de calidad: en una A100 80 GB, los clips de 960 x 544, 124 fotogramas, 24 fps y 49 pasos tardaron unos 6 minutos cada uno con el transformer, y el ejemplo de Diffusers completo (incluidos VAE) alcanza un pico de 56,8 GB de VRAM. El autor indica 47,0 GB de VRAM en la fase de denoising frente a 50,5 GB en BF16, un 29,2 % menos.

## Requisitos de hardware

- VRAM estimada: 50,5 GB en BF16 durante el denoising; 47,0 GB con AmaFloat en la misma fase; 56,8 GB de pico en el ejemplo completo de Diffusers con los VAE en GPU.
- GPU recomendada: A100 80 GB (configuracion probada por el autor). No se documentan pruebas en H100, RTX 4090 ni otras GPU; por el pico de 56,8 GB, las GPU de consumo con 24 GB no pueden ejecutar el ejemplo tal cual.
- Memoria de sistema: el autor recomienda unos 75 GB de RAM, ya que el ejemplo codifica el prompt en CPU.
- Entorno: Linux x86-64 o Windows, NVIDIA driver 550 o superior, PyTorch con CUDA, Diffusers 0.43 o superior, transformers, accelerate y el wheel de AmaFloat para el sistema operativo elegido.
- Despliegue: Diffusers con el wheel de AmaFloat. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son runtimes no orientados a difusion, salvo integraciones especificas de TGI no recogidas en la model card).
- Descarga adicional: el text encoder y los VAE provienen del repositorio original MiniMaxAI/MiniMax-H3, unos 78 GB adicionales.
- Latencia y throughput: unos 6 minutos por clip de 124 fotogramas y 49 pasos en una A100 80 GB.

## Comparativa con modelos similares

No se han publicado comparativas oficiales ni datos comparativos con otros modelos de generacion de video y audio en la informacion disponible. La unica comparacion que aporta el autor es frente a la variante BF16 del propio MiniMax-H3:

| Modelo | Parametros | Formato de pesos | Tamano | Contexto | Licencia | Evidencia comparativa disponible |
|---|---|---|---|---|---|---|
| MiniMax-H3-AmaFloat (esta ficha) | 33 000 millones (transformer) | Safetensors `.amaf` (AmaFloat) | 45,97 GB en disco | No disponible | minimax-h3-community-license-agreement | 638 tensores verificados; 47,0 GB de VRAM en denoising |
| MiniMaxAtt-H3 (BF16 original) | 33 000 millones (transformer) | Safetensors BF16 | No disponible | No disponible | minimax-h3-community-license-agreement | 50,5 GB de VRAM en denoising segun la model card |
| Otros modelos de texto-a-video con audio | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Restriccion licencia critica: la licencia comunitaria de MiniMax H3 no cubre uso en la Union Europea, Reino Unido, Corea del Sur ni Estados Unidos. Esto aplica tanto a los pesos como a los videos generados con ellos, por lo que su uso desde Espana no esta permitido segun la model card.
- Formato de pesos propietario: requiere el wheel de AmaFloat, dependencia externa que puede no estar en PYPI y que debe obtenerse desde las releases de GitHub del autor.
- Repositorio parcial: solo contiene el transformer; obliga a descargar unos 78 GB adicionales del repositorio original para el text encoder y los VAE. No incluye la particion `transformer_ref` de reference-to-video.
- Alto consumo de memoria: 56,8 GB de VRAM en el ejemplo de Diffusers y unos 75 GB de RAM. No cabe en GPU de consumo sin un ejemplo de despliegue alternativo que no se documenta.
- Verificacion limitada: la afirmacion de compresion sin perdida se respalda con 638 tensores verificados y con la descripcion del autor; no hay un informe de terceros ni metricas de calidad de video o audio.
- Sin benchmarks: no hay datos de evaluacion de calidad (FVD, CLAP, evaluacion humana) ni comparativas con otros modelos.
- Sesgos y alucinaciones: no se documentan sesgos ni tasas de fallo; al ser un modelo generativo de video y audio, existe riesgo de artefactos visuales, incoherencias de movimiento y desajustes entre audio y escena, especialmente con prompts poco estructurados.
- Dependencia del formato de prompt: el modelo espera la descripcion estructurada en tres campos, lo que limita la calidad si se usan prompts libres.
- Idiomas: no se declara soporte multilingue ni lista de idiomas.
- Sin actividad de la comunidad: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion ni soporte por parte de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmaLS367/MiniMax-H3-AmaFloat
- Peso principal: https://huggingface.co/AmaLS367/MiniMax-H3-AmaFloat/resolve/main/transformer.amaf.safetensors
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Repositorio de AmaFloat: https://github.com/AmaLS367/AmaFloat
- Release del wheel de AmaFloat: https://github.com/AmaLS367/AmaFloat/releases/download/torch-v0.2.0/
- Licencia en el repositorio: https://huggingface.co/AmaLS367/MiniMax-H3-AmaFloat/blob/main/LICENSE
