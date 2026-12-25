# JinyuLiu/MobileI2V-1.3B

## Resumen

MobileI2V-1.3B es un paquete de pesos para generacion de video a partir de texto e imagen (text-to-video y first-frame image-to-video) distribuido por el usuario JinyuLiu bajo licencia Apache 2.0. El componente principal es un transformer de video denso de 1.300 millones de parametros (2,79 GB en safetensors) que se usa junto a DiffSynth-Studio, la libreria de ModelScope, en lugar de un pipeline autonomo de Diffusers.

El repositorio no contiene un modelo original: segun la propia model card, se trata de un reempaquetado de un checkpoint preexistente con todos los tensores de pesos sin modificar, acompanado de sus dependencias (un VAE de video de 0,51 GB, el codificador de texto Qwen3-VL-4B-Instruct en dos shards de 8,88 GB y el procesador/tokenizer). El conjunto ocupa 12,2 GB.

Su interes practico es que reduce el coste de generacion de video a un presupuesto de memoria y computo propio de un modelo de 1,3B, mientras delega la comprension semantica del prompt en un encoder multimodal de 4B. La configuracion de referencia del autor es 832x480 pixeles, 81 fotogramas, 40 pasos de muestreo, CFG 3,0 y shift 3,0. El modelo apenas tiene traccion en el Hub (0 descargas, 0 likes en el momento de la consulta) y no se publican idiomas ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de video denso (DiT) para difusion, ejecutado con DiffSynth-Studio; no es MoE |
| Parametros totales | 1.3B en el transformer de video; el paquete completo anade Qwen3-VL-4B-Instruct (codificador de texto) y un VAE de video |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica en sentido estricto; la ventana temporal de generacion es de 81 fotogramas) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors sin cuantizar; no se publican GGUF/FP8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformer 2,79 GB; codificador 8,88 GB en dos shards; VAE 0,51 GB; procesador y tokenizer 12 MB) |

## Arquitectura y entrenamiento

El paquete esta disenado para DiffSynth-Studio y sigue el esquema de un transformer de difusion de video denso al que se le condiciona con embeddings de texto e, opcionalmente, con un primer fotograma RGB. La condicion de texto la genera Qwen3-VL-4B-Instruct, un modelo vision-lenguaje de 4B, que ademas habilita el modo text-to-video. El decodificador latente es un VAE de video especifico, necesario porque la salida del transformer esta en espacio latente temporal, no en pixeles.

No hay informacion sobre datos de entrenamiento: la model card no indica numero de tokens, composicion del dataset, resolucion de preentrenamiento ni si se aplico RLHF, DPO u otra etapa de alineacion. Tampoco se documenta ninguna innovacion tecnica propia (atencion lineal, decodificacion especulativa, destilacion de pasos). Lo unico que se afirma es que todos los tensores proceden de un checkpoint existente reempaquetado, y que las revisiones exactas y creditos upstream estan en el archivo NOTICE.md del repositorio.

## Capacidades

- Generacion de video a partir de texto (text-to-video) mediante prompt textual codificado con Qwen3-VL-4B-Instruct.
- Generacion de video a partir de imagen (image-to-video) condicionada con un primer fotograma en RGB.
- Salida de 81 fotogramas a 832x480 pixeles con la configuracion de referencia (40 pasos, CFG 3,0, shift 3,0).
- Codificacion textual multimodal potencial via Qwen3-VL-4B, aunque la model card no documenta si se usan caracteristicas visuales mas alla del primer fotograma.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo de pensamiento ni salida de audio.
- Idiomas soportados no disponibles.

## Casos de uso

- Prototipado de generacion de video en local: el transformer de 1,3B permite iterar con prompts en una GPU de consumo, usando 832x480 y 81 fotogramas como punto de partida; util para explorar ideas de anuncios o piezas cortas antes de pasar a modelos mayores.
- Animacion de imagenes fijas de producto: tomando una fotografia de catalogo como primer fotograma, el modelo genera un clip de ~3 segundos a 480p que se puede montar en piezas de e-commerce y redes sociales.
- Previsualizacion de storyboards en produccion audiovisual: convertir bocetos o keyframes en clips de 81 fotogramas para validar ritmo y encuadre con el equipo de realizacion antes del render final.
- Generacion de fondos y transiciones para videojuegos o motion graphics: clips cortos de 480p reescalables que sirven como texturas animadas, pantallas de carga o planos de ambiente.
- Investigacion en modelos de difusion de video: como baseline ligero para comparar estrategias de muestreo (pasos, CFG, shift) o para estudiar transferencia desde un encoder multimodal de 4B hacia un transformer de video de 1,3B.
- Datos sinteticos para entrenamiento: generar pares imagen-primer-fotograma y video resultante para tareas de interpolacion, prediccion de movimiento o etiquetado automatico.
- Automatizacion de contenido vertical u horizontal en pipelines batch: al ser pesos safetensors cargables desde disco, se integran en scripts que recorren un directorio de imagenes y producen clips de forma desatendida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el conjunto completo (transformer 2,79 GB + codificador 8,88 GB + VAE 0,51 GB) pesa 12,2 GB en disco; en precision nativa (bf16/fp16) los pesos suman unos 12,2 GB, por lo que la VRAM necesaria ronda los 14-16 GB con activaciones, latentes temporales y el grafo de 81 fotogramas.
- Si se pretende reutilizar un Qwen3-VL-4B ya cargado o precachear los embeddings de texto, la VRAM del pico de muestreo baja al rango de 5-7 GB, donde entra el transformer y el VAE.
- GPU recomendadas: A100, H100 o L40S para el flujo completo y lotes grandes; RTX 4090 (24 GB) para el flujo completo sin problemas; RTX 3090 (24 GB) igualmente valida.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080, 4090, 5070 Ti). En tarjetas de 8-12 GB habria que descargar el codificador de texto y ejecutarlo por separado o en CPU, ya que no se publican pesos cuantizados.
- Opciones de despliegue: DiffSynth-Studio (ruta oficial documentada, con su cargador de componentes). El paquete no tiene punto de entrada de pipeline en Diffusers, asi que no se puede usar directamente con `DiffusionPipeline`. No se publican pesos GGUF, por lo que llama.cpp u Ollama no son aplicables. No hay datos de vLLM ni TGI (no son motores de difusion).
- Latencia y throughput: no disponibles; la model card no reporta tiempos de generacion por imagen ni por segundo de video.
- Verificacion de integridad: los cuatro archivos de pesos se pueden comprobar con `sha256sum -c SHA256SUMS` desde el directorio de descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileI2V-1.3B | 1.3B (transformer de video) + encoder Qwen3-VL-4B + VAE | 81 fotogramas a 832x480 | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 12,2 GB, via DiffSynth-Studio |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos verificables sobre modelos comparables (parametros, contexto, benchmarks o licencia), por lo que no se establece comparativa numerica.

## Limitaciones y advertencias

- Validacion practica inexistente: 0 descargas y 0 likes en el Hub; es un reempaquetado sin comunidad asociada y sin documentacion de calidad de salida.
- No es un modelo original: los tensores son los de un checkpoint previo, por lo que los sesgos y el rendimiento reales dependen del modelo upstream, cuyos creditos y revisiones solo se detallan en NOTICE.md.
- Riesgo de alucinacion visual y temporal: como modelo de difusion generativa no tiene mecanismo de verificacion; puede producir incoherencias entre fotogramas, artefactos en movimiento y objetos mal formados.
- Sin benchmarks: no hay MMLU, HumanEval, GSM8K, FVD o VBench publicados, de modo que cualquier comparacion de calidad con otros generadores queda en el terreno de la anecdota.
- Sin cuantizaciones publicadas: los 12,2 GB en bf16 imponen un suelo real de memoria en torno a 16 GB, lo que descarta despliegue en tarjetas de 8-12 GB sin soluciones externas.
- Sin soporte de pipeline Diffusers estandar: la integracion exige DiffSynth-Studio como motor, con la dependencia de mantenimiento que ello implica.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, pero al ser un reempaquetado hay que revisar lo que declaren las licencias de los componentes upstream (codificador de texto y VAE) antes de redistribuir o desplegar en produccion.
- Idiomas y alcance no disponibles: no se documenta el soporte multilingue del prompt, y la configuracion de referencia solo cubre 832x480 y 81 fotogramas; no hay datos sobre resoluciones mayores o clips mas largos.
- Unicidad de la configuracion: los parametros 40 pasos, CFG 3,0 y shift 3,0 son recomendacion del autor para un primer arranque; desviarse sin validar puede degradar gravemente la calidad.
- Requiere primer fotograma RGB valido para el modo image-to-video; no se documenta que ocurre con entradas fuera de rango dinamico, formatos raros o resoluciones distintas de la nominal.

## Enlaces

- Hugging Face: https://huggingface.co/JinyuLiu/MobileI2V-1.3B
- Pesos del transformer de video: https://huggingface.co/JinyuLiu/MobileI2V-1.3B/resolve/main/MobileI2V-1.3B.safetensors
- DiffSynth-Studio (revision referenciada en la model card): https://github.com/modelscope/DiffSynth-Studio/tree/7e0e5171c47404a6d1fc26f994253f7bd1adf2f3
- Nota de creditos upstream: https://huggingface.co/JinyuLiu/MobileI2V-1.3B/blob/main/NOTICE.md
- Licencia: https://huggingface.co/JinyuLiu/MobileI2V-1.3B/blob/main/LICENSE
- Checksums: https://huggingface.co/JinyuLiu/MobileI2V-1.3B/blob/main/SHA256SUMS
- Paper: no disponible
- Blog o demo: no disponible
