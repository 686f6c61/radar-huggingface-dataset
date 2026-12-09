# ElytronSystems/Qwen4-35B-A3B-pulsar-k4

## Resumen

Qwen4-35B-A3B-pulsar-k4 es un contenedor de inferencia listo para servir publicado por ElytronSystems. No es un modelo entrenado desde cero, sino una cuantizacion del checkpoint Qwen/Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del nombre) empaquetada en formato EXL3 y pensada exclusivamente para el motor de inferencia pulsar del mismo autor. El paquete incluye el modelo cuantizado a unos 4,1 bits por peso, el modulo MTP original de Qwen conservado como drafter para decodificacion especulativa y la torre de vision en BF16.

La relevancia de esta publicacion es de infraestructura mas que de modelado: demuestra que un MoE multimodal de 35.000 millones puede servirse en una unica GPU Turing de 24 GB (Quadro RTX 6000) con una ventana de 32.768 tokens y 21,7 GiB de VRAM ocupada, gracias a una combinacion de cuantizacion selectiva (expertos en 4 bits, lineales densos en 5 bits), decodificacion especulativa con el drafter MTP y una tabla n-gram PLE servida desde disco.

El contenedor ocupa unos 62 GB en total: 21 GB de pesos (0,9 GB de ellos la torre de vision) y 41 GB de un fichero de filas n-gram PLE que debe residir junto al contenedor en NVMe local. Es un artefacto de nicho, con 39 descargas y 0 likes en el momento de la consulta, orientado a quien ya opera pulsar o quiere evaluar despliegues de Qwen4 en hardware antiguo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) con torre de vision ViT de 27 bloques y modulo MTP; cuantizado en formato EXL3 |
| Parametros totales | 35.000 millones (heredados del modelo base, segun nomenclatura) |
| Parametros activos | 3.000 millones (heredados del modelo base, segun nomenclatura) |
| Longitud de contexto | 32.768 tokens (banco KV configurado en la medicion; `--ctx 32768`) |
| Tipos de cuantizacion | EXL3 K4 (~4 bpw) en expertos enrutados y modulo MTP; EXL3 K5 (~5 bpw) en lineales densos y cabeza de salida; BF16 en pares gated-residual de bajo rango, proyecciones de puerta DeltaNet, claves/valores PLE, embeddings, normas, router y torre de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor propietario de pulsar (safetensors EXL3 + `model-qhead.safetensors` + `ple-l1.rows`); no compatible con Transformers, vLLM ni llama.cpp |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un MoE de Qwen con 256 expertos enrutados por capa de los que se activan 8, y con componentes propios de las arquitecturas hibridas recientes de Qwen: pares gated-residual de bajo rango, proyecciones de puerta DeltaNet y un mecanismo PLE (tabla n-gram) que en este contenedor se sirve desde un fichero de filas en disco en lugar de residir en VRAM. La torre de vision es un ViT de 27 bloques con su merger, mantenido en BF16 tal como lo distribuye Qwen.

ElytronSystems no ha entrenado ni ajustado el modelo: la model card describe unicamente el proceso de cuantizacion. Los expertos enrutados se cuantizaron a EXL3 K4 con puerta y up fusionadas; los lineales densos y la cabeza de salida a EXL3 K5; el resto de tensores sensibles se dejaron en BF16. La receta se identifica como `qwen4-35b-turing-e4-d5` sobre la revision `849378c8db0d4537b7c6731738147378729d8920`, usando exllamav3 1.7.0. La tabla n-gram PLE se dejo sin cuantizar durante la calibracion porque pulsar la lee del fichero de filas. En tarjetas Turing, que carecen de tensor cores BF16, pulsar reescribe en el dispositivo los 230 lineales BF16 como F16 al cargar el contenedor, sin modificar nada en disco.

La innovacion operativa es el uso del modulo MTP del propio Qwen como drafter de decodificacion especulativa, con su cabeza de borrador (vocabulario de 82.304 filas) en un safetensors aparte. Segun las mediciones del autor, esto eleva la decodificacion de 86 a 117 tok/s en la RTX 6000.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (`image-text-to-text`): la torre de vision acepta PNG y JPEG y rechaza imagenes de mas de 4.096 tokens (aproximadamente 2048 x 2048 pixeles).
- Tool calling y function calling: el autor reporta 97/100 en la suite corta de `tool-eval-bench`.
- Decodificacion especulativa integrada mediante el drafter MTP, activable o desactivable.
- Capacidades multilingues: no disponible (la model card no las detalla).
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE de 35.000 millones en una unica GPU de 24 GB: el contenedor permite servir texto con 32.768 tokens de contexto en una Quadro RTX 6000 (Turing, sm_75) con 21,7 GiB de VRAM, un escenario inviable con el checkpoint BF16.
- Asistentes conversacionales de contexto largo: la ventana de 32k tokens y los 2.550 tok/s de prefill con prompts de 13k permiten mantener historiales extensos o documentos largos en memoria sin trocear.
- Automatizacion con herramientas: la puntuacion de 97/100 en la suite corta de tool-eval-bench lo hace apto para agentes que invocan APIs y ejecutan flujos multi-paso.
- Procesamiento de documentos con imagen: la torre de vision en BF16 permite extraer informacion de capturas, formularios o figuras, con la salvedad de que el texto pequeno en imagenes de 350 a 600 pixeles es un punto debil del propio modelo base.
- Evaluacion de cuantizacion y motores de inferencia: util para investigadores que quieran medir el impacto de EXL3 K4/K5 frente a BF16 (perplejidad 7,493 frente a 7,480 en wikitext) o comparar kernels de prefill y decode.
- Prototipado en hardware legacy: equipos con GPUs Turing pueden validar cargas de trabajo multimodales y de agentes antes de migrar a Ampere, Hopper o Blackwell.
- Serving de baja latencia en una sola tarjeta: los 117 tok/s de decodificacion con drafter activo son suficientes para chat interactivo en produccion ligera.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Decodificacion con drafter MTP | 117 tok/s |
| Decodificacion sin drafter | 86 tok/s |
| Prefill con prompt de 13k tokens | ~2.550 tok/s |
| VRAM con banco de 32k y `--no-vision` | 21,7 GiB |
| tool-eval-bench, suite corta | 97 / 100 |
| Perplejidad BF16 (wikitext, 100 filas de 2.048 tokens) | 7,480 |
| Perplejidad EXL3 | 7,493 |
| Etiqueta en top-1, BF16 vs EXL3 | 56,5 % vs 56,5 % |
| KL(BF16 ‖ EXL3), media / mediana por token | 0,045 / 0,016 |
| Acuerdo top-1 BF16 vs EXL3 | 91,3 % |
| Lectura de codigo de cuatro digitos en 52 imagenes de 350-600 px | 18 aciertos (contenedor) vs 17 (BF16 en Transformers) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras de velocidad corresponden a una Quadro RTX 6000 en modo greedy.

## Requisitos de hardware

- VRAM: 21,7 GiB con banco KV de 32k tokens y sin torre de vision; la torre anade unos 0,9 GB. El total del contenedor en disco es de aproximadamente 62 GB, de los que 41 GB son la tabla PLE.
- GPU validadas: Quadro RTX 6000 (Turing, sm_75, 24 GB) para texto; DGX Spark (GB10, sm_120f) para comprobacion de imagenes. El autor no ha servido imagenes aun en la RTX 6000.
- Cabe en GPU de consumo de 24 GB con arquitectura Turing o superior, siempre que se disponga de NVMe local para el fichero de filas PLE.
- Despliegue: exclusivamente mediante el motor pulsar, en una version posterior a v0.5.5. No es compatible con Transformers, vLLM, llama.cpp, Ollama ni TGI.
- Compilacion: `make pulsar-server CUDA_ARCH=sm_75` para Turing; arranque con `./pulsar-server -m /ruta/contenedor --host 0.0.0.0 --port 8000 --ctx 32768`.
- Latencia y throughput: 117 tok/s de decodificacion con drafter y ~2.550 tok/s de prefill con 13k tokens en la RTX 6000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| ElytronSystems/Qwen4-35B-A3B-pulsar-k4 | 35B totales, 3B activos | 32.768 | Apache-2.0 | Contenedor pulsar EXL3 | Cuantizado a ~4,1 bpw; vision incluida; solo pulsar |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales, 3B activos | no disponible | Apache-2.0 | Safetensors | Referencia sin cuantizar; requiere mucha mas VRAM |
| Alternativas cuantizadas del mismo base en otros formatos (GGUF, EXL3 para otros motores) | 35B totales, 3B activos | no disponible | Apache-2.0 | GGUF / EXL3 | No disponibles en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor pulsar: el contenedor no se puede cargar con Transformers, vLLM ni llama.cpp, lo que limita la portabilidad y ata el despliegue al mantenimiento de un motor de nicho.
- Requiere una version de pulsar posterior a v0.5.5 y mantener la carpeta completa, incluido el fichero de 41 GB `ple-l1.rows`, en NVMe local junto al contenedor.
- La cuantizacion introduce divergencia respecto a BF16: KL media de 0,045 por token y acuerdo top-1 del 91,3 %; el autor no ha evaluado la salida de los kernels de pulsar frente a una referencia BF16.
- Prefill y decode usan kernels distintos y el enrutamiento de expertos esta casi empatado en muchas posiciones, por lo que la misma prompt puede dar resultados diferentes segun el camino (KL en torno a 0,01).
- Punto debil del modelo base en vision: texto grande en imagenes de 350 a 600 pixeles se lee mal (18 de 52 aciertos); las imagenes de mas de 4.096 tokens se rechazan.
- Idiomas soportados no documentados; no se puede confirmar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no documentados en la model card; aplican los del modelo base Qwen4-35B-A3B.
- Licencia Apache-2.0, que permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion ni sobre la estabilidad del motor pulsar.
- Ecosistema muy reducido (39 descargas, 0 likes) y sin validacion independiente de las metricas reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ElytronSystems/Qwen4-35B-A3B-pulsar-k4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor pulsar: https://github.com/tylerwagler/pulsar
- Licencia Apache-2.0: https://huggingface.co/ElytronSystems/Qwen4-35B-A3B-pulsar-k4/blob/main/LICENSE
