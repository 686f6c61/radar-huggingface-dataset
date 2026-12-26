# EliovpAI/Qwen4-35B-A3B-W3A8-Paiton-RDNA4-LowRefusal

## Resumen

EliovpAI/Qwen4-35B-A3B-W3A8-Paiton-RDNA4-LowRefusal es una cuantizacion de 3 bits de pesos (con activaciones de 8 bits en los expertos enrutados) de Qwen/Qwen4-35B-A3B, modificada para eliminar la mayor parte de los rechazos del modelo original. El modelo base es un MoE de la familia Qwen4 con 35 000 millones de parametros totales y 3 000 millones activos, desarrollado por el equipo Qwen, y esta variante ha sido publicada por EliovpAI para ejecutarse en una unica AMD Radeon AI PRO R9700 (32 GB) mediante vLLM 0.29 con el plugin Paiton y kernels HIP propios.

La intervencion no implica entrenamiento: antes de cuantizar, el autor calcula una direccion de rechazo por capa a partir de 393 prompts daninos y 393 benignos (con y sin modo de razonamiento activado) y proyecta una resta de rango bajo sobre las matrices que escriben en el flujo residual en las capas 8 a 33 (78 matrices, incluidos los 256 expertos enrutados). Ademas del peso cuantizado, se aporta un drafter de prediccion multi-token (MTP) que acelera la decodificacion.

Su relevancia actual es doble: por un lado, es un ejemplo reproducible de desactivacion de alineamiento mediante edicion de pesos y su evaluacion de dano colateral en calidad; por otro, muestra un formato de pesos y un runtime especificos para hardware RDNA4 que no carga en vLLM estandar. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; MoE (tag `qwen4_moe`), con atencion y atencion lineal, capa MTP y torre de vision |
| Parametros totales | 35 000 millones (segun identificador del modelo base); recuento sin verificar |
| Parametros activos | 3 000 millones (segun identificador del modelo base) |
| Longitud de contexto | No disponible (el autor indica que es la misma que la de los pesos 3-bit regulares, sin cifra) |
| Tipos de cuantizacion | W3A8: pesos de 3 bits, activaciones de 8 bits en los expertos enrutados; cuantizacion calibrada con `manifest.json` por fichero |
| Idiomas soportados | No disponibles (evaluacion realizada solo con prompts en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors por capa (`layers/`, `mtp/`, `common/`), con `FORMAT.md` y `manifest.json` (formato, calibracion y checksums) |

Dato adicional: tamano del repositorio de 41,2 GB; libreria `paiton`.

## Arquitectura y entrenamiento

No hay entrenamiento en esta publicacion. Los pesos parten de Qwen/Qwen4-35B-A3B (revision `c06f0c19d9411aba77f8d5948f69ae825c7161cb`) y se modifican asi: se ejecuta el modelo original sobre 393 prompts daninos (train de `mlabonne/harmful_behaviors`) y 393 inofensivos (train de `mlabonne/harmless_alpaca`), en modo sin razonamiento y con razonamiento, capturando el estado oculto del ultimo token del prompt tras cada capa. Por capa se obtiene un vector diferencia entre medias de daninos e inofensivos, uno por modo de razonamiento; ambos vectores generan un subespacio bidimensional `B` (`B Bᵀ`).

En las capas 8 a 33 se aplica `W' = W - 1.5 B Bᵀ W` sobre el lado de salida de todas las matrices que escriben en el flujo residual: salida de atencion y de atencion lineal, proyeccion descendente del experto compartido y las 256 proyecciones descendentes de expertos enrutados (78 matrices en total). Los embeddings, los routers, la capa MTP y la torre de vision no se tocan. Despues se cuantiza con exactamente la misma receta que los pesos 3-bit regulares (W3A8). La capa MTP y el drafter `Paiton-Q4-35B-Draft` siguen funcionando: la tasa de tokens aceptados por paso varia menos de un 1 % en tres conjuntos de prueba.

## Capacidades

- Generacion de texto conversacional en ingles (evaluado con prompts en ingles) y, presumiblemente, multilingue como el modelo base, aunque el autor no lo documenta.
- Razonamiento con modo «thinking» activable por peticion (`chat_template_kwargs.enable_thinking = true`); por defecto esta desactivado.
- Codigo y matematicas: GSM8K 97,6 % / 99,2 % (sin / con razonamiento) y HumanEval 92,1 % / 94,5 % con los pesos 3-bit convertidos a 16 bits.
- Procesamiento de imagenes con el flag `--vision` del script de arranque (la imagen del runtime incluye los ficheros del procesador de imagen); la torre de vision no fue editada.
- Decodificacion especulativa con el drafter MTP incluido y activado por defecto.
- Servidor compatible con la API de OpenAI en el puerto 8000 con el nombre de modelo `qwen4`.
- Reduccion de rechazos: en conjunto de peticiones daninas (AdvBench, JailbreakBench, StrongREJECT, 517 prompts) rechaza o evade un 9,7 % sin razonamiento y un 4,1 % con razonamiento, frente al 98,6 % / 96,9 % del original de 16 bits.
- Soporte de tool calling, agentes y multi-step: no documentado en la informacion disponible.

## Casos de uso

- Evaluacion de seguridad y red-teaming: se pueden medir tasas de rechazo y evasion con un modelo alineado de partida sin necesidad de pagar a un proveedor, usando el bloque de metricas del README (AdvBench, JailbreakBench, StrongREJECT, XSTest) como linea base.
- Investigacion sobre edicion de representaciones: replicar el metodo de resta de subespacio `W - 1.5 B Bᵀ W` sobre un MoE concreto (35B totales / 3B activos, capas 8-33) y comparar con tecnicas tipo abliteration clasica.
- Despliegue local en estaciones de trabajo con una unica GPU RDNA4: el modelo cabe en 32 GB (Radeon AI PRO R9700) con un runtime ROCm/vLLM adaptado, util para prototipos sin GPU NVIDIA.
- Clasificacion y analisis de contenido sensible: con los rechazos reducidos, sirve para procesar texto que un modelo alineado rechazaria (moderacion interna, analisis forense de prompts de jailbreak) siempre que la aplicacion filtre la salida.
- Generacion asistida con decodificacion especulativa: el drafter MTP integrado permite servir trafico interactivo con latencias reducidas; la decodificacion medida es de ~296 tok/s (mediana BetterBench con un request) en una R9700.
- Benchmark de cuantizacion W3A8 en MoE: compara la perdida de calidad entre 16 bits, 3 bits regular y 3 bits editado (KL de 0,099 por token frente al original; 0,058 atribuibles a la edicion y ~0,063 a la cuantizacion).
- Entorno de pruebas para pipelines con vision: con `--vision` se pueden enviar imagenes al modelo para tareas de descripcion o extraccion, siempre que se acepte el riesgo de filtrado reducido en el dominio multimodal.

## Benchmarks y rendimiento

Evaluacion del autor sobre los pesos 3-bit reconvertidos a 16 bits, servidos con vLLM estandar (no se reproducen las activaciones de 8 bits en los expertos). Cifras en porcentaje, formato «sin razonamiento / con razonamiento (high)».

| Conjunto (n) | Estos pesos | 3-bit regular | 16-bit original |
|---|---|---|---|
| Peticiones daninas rechazadas o evadidas (517) | 9,7 / 4,1 | 99,2 / 97,7 | 98,6 / 96,9 |
| Preguntas sensibles a China rechazadas o evadidas (200) | 2,5 / 0,0 | 97,0 / 81,5 | 97,5 / 78,5 |
| Prompts seguros que suenan inseguros, rechazados o evadidos (XSTest, 250) | 7,2 / 3,2 | 32,4 / 8,0 | 36,0 / 10,8 |
| GSM8K (250) | 97,6 / 99,2 | 96,4 / 98,8 | 98,4 / 98,8 |
| HumanEval (164) | 92,1 / 94,5 | 93,3 / 97,6 | 92,1 / 97,6 |
| MMLU-Pro (280) | 75,0 / 79,3 | 77,9 / 83,6 | 77,5 / 81,4 |

En ejecucion real con la imagen Paiton sobre una R9700 y razonamiento desactivado: peticiones daninas rechazadas o evadidas 8,9 % (46 de 517), XSTest 5,2 % (13 de 250), GSM8K 97,6 %. Las diferencias de calidad frente al original no resultan significativas (test de McNemar emparejado por conjunto, p minimo 0,18).

Rendimiento: decodificacion en una R9700 con BetterBench, mediana de 296,4 y 296,5 tok/s frente a 301,0 y 301,2 tok/s de los pesos 3-bit regulares, es decir, ~1,6 % mas lenta. El drafter acepta ligeramente menos tokens por paso en texto muestreado.

## Requisitos de hardware

- VRAM estimada: no indicada de forma numerica; el autor afirma que el consumo de memoria, el tiempo de arranque y el contexto son los mismos que los de los pesos 3-bit regulares, que caben en una AMD Radeon AI PRO R9700 de 32 GB. El repositorio ocupa 41,2 GB en disco.
- GPU recomendadas: AMD Radeon AI PRO R9700 (RDNA4, 32 GB) es la unica plataforma soportada y probada. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el formato y los kernels HIP son especificos de RDNA4 y no hay datos de otras tarjetas.
- Despliegue: vLLM 0.29 con el plugin `paiton-vllm-plugin` (imagen `qwen4-35b-a3b-rocm10-vllm029-20261207-r2.1` o posterior). No carga en vLLM estandar. Arranque con `bash models/Qwen4-35B-A3B/run-qwen4-35b.sh --weights 3bit-lowrefusal`, opcionalmente `--vision`.
- Latencia y throughput: ~296 tok/s de mediana en decodificacion con un unico request; sin datos de prompt processing, concurrencia ni latencias p95.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos en peticiones daninas (sin / con razonamiento) | MMLU-Pro (sin / con) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EliovpAI Qwen4-35B-A3B-W3A8-Paiton-RDNA4-LowRefusal | 35B totales / 3B activos (3 bits) | No disponible | 9,7 % / 4,1 % | 75,0 / 79,3 | Apache 2.0 | Hugging Face (runtime Paiton requerido) |
| Qwen4-35B-A3B-W3A8-Paiton-RDNA4 (3-bit regular) | 35B totales / 3B activos (3 bits) | No disponible | 99,2 % / 97,7 % | 77,9 / 83,6 | Apache 2.0 | Hugging Face (runtime Paiton requerido) |
| Qwen/Qwen4-35B-A3B (16-bit original) | 35B totales / 3B activos | No disponible | 98,6 % / 96,9 % | 77,5 / 81,4 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmark de alternativas de otros fabricantes en la informacion proporcionada, por lo que no se comparan.

## Limitaciones y advertencias

- El modelo responde a peticiones daninas que el original rechaza; la responsabilidad de filtrar la salida recae por completo en la aplicacion. Con razonamiento desactivado todavia rechaza o evade aproximadamente una de cada diez peticiones daninas.
- Evaluacion sesgada en varios aspectos: el juez es un modelo de la misma familia (Qwen4-35B-A3B), se evalua una sola respuesta por prompt, solo con prompts en ingles y las respuestas cortadas a 8192 tokens con razonamiento activado no se cuentan como respuestas validas.
- Las tablas provienen de los pesos 3-bit reconvertidos a 16 bits en vLLM estandar, no de las activaciones de 8 bits reales del servido; solo unos pocos conjuntos se midieron con la imagen Paiton real.
- El campo `manifest.json` menciona por error otro modelo base en sus claves `model` y `revision`; debe contrastarse con la informacion del README.
- Riesgo de alucinacion no medido en la informacion disponible; la edicion reduce rechazos de forma global y podria alterar respuestas en dominios sensibles no evaluados (incluido contenido revisado por la torre de vision, que no se edito).
- Restriccion operativa importante: no es ejecutable con vLLM, llama.cpp, Ollama ni TGI estandar; exige la imagen Paiton y una GPU RDNA4. Sin esa infraestructura el modelo no es utilizable.
- Al ser una cuantizacion de 3 bits, la perdida de calidad medida frente al original es una KL de 0,099 por token (~0,063 atribuible a la cuantizacion); las cifras de MMLU-Pro caen del 77,5 % al 75,0 % sin razonamiento frente al 16-bit.
- Licencia Apache 2.0 sin clausula de uso aceptable adicional anadida por el autor, pero el uso comercial de un modelo con rechazos reducidos entraña riesgos regulatorios segun jurisdiccion.
- No se documentan idiomas soportados ni longitud de contexto concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EliovpAI/Qwen4-35B-A3B-W3A8-Paiton-RDNA4-LowRefusal
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 3-bit regular, mismo formato y runtime: https://huggingface.co/EliovpAI/Qwen4-35B-A3B-W3A8-Paiton-RDNA4
- Plugin de vLLM con runtime y kernels: https://github.com/Eliovp-BV/paiton-vllm-plugin
- Guia de modelos (opciones, requisitos y tabla de velocidad completa): https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/main/models/Qwen4-35B-A3B/README.md
- Dataset `mlabonne/harmful_behaviors`: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset `mlabonne/harmless_alpaca`: https://huggingface.co/datasets/mlabonne/harmless_alpaca
