# Neeraj651498/qwen4-35b-a3b-moex-i4-gs64

## Resumen

Qwen4-35B-A3B moex int4-gs64 es un contenedor preconvertido del modelo Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del nombre) empaquetado para el motor de inferencia moex, un runtime alternativo desarrollado por el mismo autor del repositorio (Neeraj651498). El paquete incluye los pesos ya cuantizados en un formato propio del motor (expertos en int4 con group size 64, capas densas en int8, lm_head en int6) junto con el binario `moex.exe` para Windows x64, de modo que el usuario puede descargar la carpeta y ejecutar sin paso de conversion.

El modelo base se distribuye bajo licencia Apache-2.0 y el contenedor parte de un GGUF Q4_K_M publicado por ggml-org, al que se anade una cabeza MTP (multi-token prediction) para decodificacion especulativa. La propuesta es permitir ejecutar un MoE de 35.000 millones de parametros en hardware de consumo muy limitado: el autor reporta 51-58 tok/s en una RTX 4050 Laptop de 6 GB con 24 GB de RAM, gracias a que solo se activan 3.000 millones de parametros por token y a que los expertos se mantienen en RAM y se cargan bajo demanda.

Es relevante ahora porque demuestra una via practica de servir modelos MoE grandes en equipos modestos mediante cuantizacion agresiva y decodificacion especulativa, aunque con limitaciones importantes: el contexto queda capado a 2048 tokens en la ruta q4, el runtime es especifico y no compatible con `transformers`, y no se han publicado metricas de fidelidad (KL/top-1) frente al modelo original en BF16. Es, por tanto, un artefacto experimental mas que una opcion de produccion consolidada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con cabeza MTP para decodificacion especulativa; layouts fusionados propietarios de moex |
| Parametros totales | 35.000 millones (segun nomenclatura del modelo base) |
| Parametros activos | 3.000 millones (segun nomenclatura del modelo base) |
| Longitud de contexto | 2048 tokens en la ruta q4 del motor (el modelo base soporta mas, hasta 1M segun la model card) |
| Tipos de cuantizacion | Expertos int4 gs64 con escalas de grupo fp16; densas int8; `dn_out`, `sh_d` y `lm_head` int6; tabla PLE en IQ4_NL; KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos) + MIT (motor moex) |
| Formato de pesos | safetensors con layout propio de moex (no cargable con `AutoModelForCausalLM`), mas `ple-ngram.bin` y `mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) en el que cada token activa aproximadamente 3.000 millones de parametros de los 35.000 millones totales. La model card menciona componentes propios de las arquitecturas hibridas recientes: fusion de proyecciones q/k/v/gate, conexiones "hyper-connection" con down/inject fusionados y un bloque SSM con beta/alpha fusionados, lo que sugiere una arquitectura hibrida atencion-SSM. Incluye ademas una tabla PLE (per-layer embedding) de n-gramas de 11 GB con 16 filas de 10 millones de primos por 128 dimensiones, copiada del GGUF original.

El proceso de este repositorio no es un entrenamiento, sino una doble cuantizacion: parte del GGUF Q4_K_M de ggml-org (ya una cuantizacion con perdida de ~4,5 bits del modelo BF16) y reempaqueta los expertos en el formato int4 gs64 de moex, anadiendo una segunda pasada de error. Las capas densas Q8_0 se convierten a int8 sin perdida adicional, mientras que `dn_out` y `sh_d` bajan a int6 (2 bits menos que el Q8_0 de origen). La cabeza MTP se importa desde `mtp-Qwen4-35B-A3B-Q4_0.gguf` y se usa para decodificacion especulativa con verificacion contra el argmax del modelo objetivo. No se detalla la composicion del dataset de entrenamiento original ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto conversacional: el autor reporta continuaciones coherentes en modo greedy con prompts de chat en ingles.
- Razonamiento y respuesta multi-turno dentro de la ventana de 2048 tokens que impone el motor.
- Decodificacion especulativa mediante cabeza MTP, con tasas de aceptacion de borradores del 75-83% y ~2,4 tokens por ronda.
- Ejecucion en hardware de consumo: el contenedor esta pensado para GPU de 6 GB con expertos en RAM.
- Capacidades multilingues: no disponible (la model card no las detalla).
- Vision: no incluida (el contenedor es solo texto, sin torre de vision).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el contexto de 2048 tokens limita escenarios agenticos.
- Modo thinking: no disponible.

## Casos de uso

- Prototipado local de un MoE grande en un portatil: descargar la carpeta de 34 GB y ejecutar `run.ps1` permite probar un modelo de 35.000 millones de parametros en una RTX 4050 de 6 GB, algo imposible con el BF16 original (~70 GB).
- Evaluacion de decodificacion especulativa: el paquete incluye la cabeza MTP y permite comparar `--mtp` frente a `--no-mtp` para medir la ganancia de throughput (41 tok/s sin MTP frente a 51-58 tok/s con MTP en el hardware de referencia).
- Experimentacion con cuantizacion int4 gs64: util para investigadores que quieran analizar el impacto de una segunda pasada de cuantizacion sobre un GGUF Q4_K_M, comparando continuaciones y comportamiento.
- Chat de texto corto en ingles: con contexto de 2048 tokens encaja en asistentes de conversacion breves o tareas de generacion de parrafos donde no se requiere memoria larga.
- Pruebas de integracion de motores alternativos: sirve para validar el motor moex (MIT) frente a llama.cpp o transformers en terminos de velocidad y fidelidad.
- Desarrollo en Windows sin CUDA toolkit: el binario `moex.exe` solo requiere driver NVIDIA, lo que simplifica el despliegue en entornos Windows de escritorio.
- Benchmarking de latencia TTFT: el autor reporta ~1,1 s de tiempo hasta el primer token con un prompt de 256 tokens usando prefill troceado, util para comparar estrategias de prefill.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card indica explicitamente que la fidelidad KL/top-1 frente al BF16 original no se ha medido y que las cifras de velocidad no deben interpretarse como una afirmacion de precision.

Datos de velocidad reportados por el autor (RTX 4050 Laptop 6 GB, i7-13650HX, 24 GB RAM, greedy, `MOEX_FAST=0`):

| Configuracion | tok/s | Notas |
|---|---|---|
| Sin MTP | ~41 | Decodificacion estandar |
| MTP + grafo q4 por rondas | 51-58 | 75-83% de aceptacion de borradores, ~2,4 tokens/ronda |
| TTFT (prompt de 256 tokens) | ~1,1 s | Prefill troceado |

Como referencia de fidelidad, la model card cita que el motor moex con Qwen3.6-35B-A3B int4 por defecto midio 2,37e-3 de KL y 99,4% de top-1 frente a fp16, y espera que esta conversion quede en la misma clase, pero no lo reclama para este modelo hasta medirlo.

## Requisitos de hardware

- VRAM: el contenedor esta disenado para funcionar con 6 GB de VRAM, manteniendo los expertos en RAM del sistema y cargandolos bajo demanda.
- RAM: el autor probo con 24 GB; los pesos en disco ocupan ~34 GB, por lo que se recomienda al menos esa cantidad de RAM para evitar swapping.
- GPU recomendadas: RTX 4050 Laptop 6 GB es el minimo validado; GPU consumer con 8-12 GB (RTX 3060, 4060 Ti, 4070) deberian funcionar con mas holgura; GPU profesionales (A100, H100) no aportan ventaja clara porque el cuello de botella es la carga de expertos desde RAM.
- Cabe en GPU consumer: si, con 6 GB o mas de VRAM y suficiente RAM.
- Opciones de despliegue: exclusivamente el motor moex (`moex.exe` en Windows x64, o compilacion desde el repositorio del motor con `build.sh` en Linux). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~1,1 s de TTFT con prompt de 256 tokens; 41 tok/s sin MTP y 51-58 tok/s con MTP en el hardware de referencia; el calentamiento de cache de expertos con `--load` tarda ~20 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B moex int4-gs64 (este) | 35B totales / 3B activos | 2048 (motor) | Apache-2.0 + MIT | safetensors layout moex, motor moex | Doble cuantizacion, MTP incluido, solo Windows x64 validado |
| Qwen4-35B-A3B BF16 original | 35B totales / 3B activos | hasta 1M | Apache-2.0 | safetensors transformers | ~70 GB, no cabe en GPU de 6 GB |
| Qwen4-35B-A3B GGUF Q4_K_M (ggml-org) | 35B totales / 3B activos | segun runtime | Apache-2.0 | GGUF, llama.cpp | Fuente de esta conversion; compatible con llama.cpp/Ollama |
| Qwen3.6-35B-A3B int4 (moex) | 35B totales / 3B activos | no disponible | Apache-2.0 + MIT | moex | Referencia de fidelidad citada por el autor (2,37e-3 KL, 99,4% top-1) |

## Limitaciones y advertencias

- Fidelidad no medida: no hay metricas KL ni top-1 frente al BF16 original para este modelo concreto; la doble cuantizacion (Q4_K y despues int4 gs64) acumula error.
- Contexto capado a 2048 tokens en la ruta q4 del motor, muy por debajo del millon de tokens que soporta el modelo base.
- Runtime propietario: los safetensors usan el layout de moex y no se pueden cargar con `transformers` ni con llama.cpp; el binario solo se distribuye para Windows x64 (Linux requiere compilar).
- Solo texto: no incluye torre de vision, aunque la version original pudiera ser multimodal.
- Idioma: no se documentan los idiomas soportados; las pruebas reportadas son en ingles.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de veracidad.
- Sesgos: no documentados en la model card.
- Decodificacion especulativa: el autor advierte que puede invertir un token en empates casi exactos (observo 1 articulo en 255 tokens) por orden de coma flotante, no por cambio de calidad.
- Binario sin firmar: Windows SmartScreen puede bloquear `moex.exe`; requiere confirmacion manual.
- Licencia: Apache-2.0 permite uso comercial de los pesos, pero el motor moex es MIT y su madurez y soporte no estan garantizados; el autor no ofrece SLA.
- Repositorio sin descargas ni likes en el momento de la consulta, con lo que la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Neeraj651498/qwen4-35b-a3b-moex-i4-gs64
- Motor moex (GitHub): https://github.com/neerajdad123-byte/moe
- Modelo base Qwen4-35B-A3B: no disponible (no se proporciona enlace directo en la informacion)
- GGUF de origen Qwen4-35B-A3B-Q4_K_M (ggml-org): no disponible (referenciado por nombre de fichero, sin URL)
- Cabeza MTP `mtp-Qwen4-35B-A3B-Q4_0.gguf`: no disponible (referenciada por nombre de fichero, sin URL)
