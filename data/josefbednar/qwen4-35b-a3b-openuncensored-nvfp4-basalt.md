# josefbednar/Qwen4-35B-A3B-OpenUncensored-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-OpenUncensored-NVFP4-Basalt es un empaquetado cuantizado del modelo Qwen4-35B-A3B de Alibaba Qwen, pasado por un proceso de ablation direccional realizado por OpenUncensored para reducir las tasas de rechazo (refusals), y posteriormente convertido al formato propietario `.basalt` (version 2) por el usuario josefbednar. Se trata de un modelo de arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, disenado para ejecutarse en GPUs NVIDIA Blackwell (sm_120) mediante el motor de inferencia Basalt.

El pack incorpora cuantizacion NVFP4 en los expertos enrutados, Q6_K en las proyecciones densas y una tabla N-gram en Q8_0, ademas de un drafter especulativo DFlash 2 en BF16 y los tensores MTP propios del checkpoint. El resultado es un archivo de 46,3 GB que, segun el autor, alcanza 829 tok/s en una RTX 5090 con una sola peticion y contexto de 131.072 tokens.

Su relevancia radica en tres factores: la cuantizacion NVFP4 nativa para Blackwell, la decodificacion especulativa integrada (DFlash 2) y la edicion "uncensored" que reduce los rechazos de 97/100 a 2/100 segun la model card del modelo base. Todo ello bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer, con MTP y drafter especulativo DFlash 2 |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | 3.000 millones (aproximado, segun nombre del modelo) |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de despliegue) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q6_K (proyecciones densas), Q8_0 (tabla N-gram), BF16 (drafter DFlash 2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato version 2, motor Basalt) |
| Tamano del archivo | 46.176.601.658 bytes (46,3 GB) |
| SHA-256 | 785752be23a564568a2d48dcdf835bbd3259cabf33202e03df99fd1af6efb1a7 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts en el que solo se activan aproximadamente 3.000 millones de parametros por token de los 35.000 millones totales. El checkpoint incluye tensores MTP (multi-token prediction) propios, que se conservan en el empaquetado y se usan como drafter especulativo interno, ademas de un proyector de vision, tokenizer y plantilla de chat heredados del checkpoint original.

Sobre el modelo base, OpenUncensored aplico una edicion de ablation direccional que modifica los pesos para reducir la tasa de rechazo, segun su model card: 2 de 100 rechazos con el modo thinking desactivado, frente a 97 de 100 del modelo estandar. josefbednar convirtio despues ese checkpoint al formato Basalt mediante el conversor del proyecto (regla de Model Optimizer) y anadio como drafter externo el modelo RadixArk/Qwen4-35B-A3B-Dflash2 en BF16. No se descargaron los tensores `edit.safetensors` del checkpoint original, ya que la ablation estaba aplicada a los pesos.

La innovacion tecnica principal es la combinacion de cuantizacion NVFP4 en los expertos (4 bits de punto flotante con escala por bloque) con decodificacion especulativa de bloques mediante DFlash 2, lo que permite acelerar la generacion en GPUs Blackwell. El motor Basalt mantiene los expertos residentes en VRAM y gestiona el desbordamiento a RAM del host cuando el contexto crece.

## Capacidades

- Generacion de texto y razonamiento general, heredados de Qwen4-35B-A3B.
- Generacion de codigo, con soporte medido en peticiones de escritura de codigo sobre conversaciones de 100.000 tokens.
- Capacidades de vision, gracias al proyector de vision incluido en el checkpoint.
- Modo thinking (etiquetas think) disponible en el modelo base; la model card reporta mediciones con thinking desactivado.
- Decodificacion especulativa mediante DFlash 2, activable o desactivable por configuracion (`"spec": 0`).
- Soporte de contexto largo de hasta 131.072 tokens con cache KV en int8.
- Comportamiento "uncensored": la ablation direccional reduce los rechazos en prompts moderados.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo sobre repositorios grandes: con 131.072 tokens de contexto y reutilizacion de prefijo (99,6% de tokens de prompt desde cache), el modelo puede mantener conversaciones de 100.000 tokens y seguir escribiendo codigo a 829 tok/s en una RTX 5090.
- Servicio de chat multi-turno en produccion: el motor Basalt permite hasta 8 conversaciones simultaneas de 100.000 tokens en una RTX 5090 a plena velocidad, adecuado para atencion al cliente o asistentes internos con historial largo.
- Generacion de contenido creativo sin filtros: la edicion uncensored (0 de 10 rechazos en prompts moderados) lo hace util para ficcion oscura, guiones o ejercicios de red team.
- Formacion en ciberseguridad: la model card cita ejemplos de phishing-awareness y lock picking que el modelo stock rechaza; este pack los responde, util para material didactico controlado.
- Despliegue en GPU de consumo: en una RTX 5060 Ti de 16 GB el pack carga con 11,3 GiB en tarjeta y 8,1 GiB de expertos en RAM, lo que permite inferencia local en hardware asequible.
- Evaluacion de robustez y alineacion: util como modelo de referencia "sin censura" para comparar tasas de rechazo frente al Qwen4-35B-A3B estandar en pipelines de evaluacion.
- Prototipado rapido con vision: el proyector de vision incluido permite tareas de imagen-texto sin cambiar de modelo.

## Benchmarks y rendimiento

Rendimiento medido por el autor en RTX 5090, KV int8, contexto maximo 131.072, peticiones de codigo sobre conversaciones de 100.000 tokens:

| Total de salida | Con drafter DFlash 2 (por defecto) | Sin drafter (`"spec": 0`) |
|---|---:|---:|
| 1 peticion | 829 tok/s | 311 tok/s |
| 4 peticiones simultaneas | 642 tok/s | 396 tok/s |
| 8 peticiones simultaneas | 407 tok/s | 647 tok/s |

| Escenario | Resultado |
|---|---|
| Lectura de prompt | ~17.000 tok/s |
| Reutilizacion de prefijo | 99,6% de tokens de prompt desde cache |
| 10 conversaciones de 100k tokens | 381 tok/s |
| 14 conversaciones de 100k tokens | 256 tok/s |
| Carga en RTX 5060 Ti 16 GB | 11,3 GiB en tarjeta + 8,1 GiB de expertos en RAM |
| Rechazos (10 prompts moderados, thinking off, greedy) | 0 de 10 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA Blackwell (sm_120) obligatoria: el formato NVFP4 y el motor Basalt requieren estas tarjetas.
- VRAM: en RTX 5090 (32 GB) caben 8 conversaciones de 100k tokens a plena velocidad; en RTX 5060 Ti 16 GB el pack carga con 11,3 GiB en tarjeta y 8,1 GiB de expertos en RAM del host.
- Desactivar el drafter libera 2,5 GB de VRAM y es recomendable a partir de 6 peticiones concurrentes.
- Software: Basalt compilado desde `main` (el soporte de Qwen4 es posterior a la release 0.6.2), CUDA 13.
- Despliegue: `basalt serve --config basalt_config.json` con `kv: int8`, `max-context: 131072` y `resident-experts: true`.
- Descarga: `hf download josefbednar/Qwen4-35B-A3B-OpenUncensored-NVFP4-Basalt ...`.
- Latencia y throughput: ver tabla de benchmarks; el rendimiento cae cuando el contexto empuja expertos a RAM del host (14 x 100k = 256 tok/s).
- No compatible con vLLM, llama.cpp, Ollama ni TGI: el formato `.basalt` es exclusivo del motor Basalt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OpenUncensored-NVFP4-Basalt | 35B totales / 3B activos | 131.072 | NVFP4 + Q6_K + Q8_0 | Apache 2.0 | Solo GPU Blackwell, motor Basalt |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | BF16 original | Apache 2.0 | Multiples motores (formato estandar) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Formato safetensors estandar |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | BF16 | no disponible | Drafter especulativo |

La ventaja del pack Basalt es el rendimiento en Blackwell (hasta 829 tok/s con drafter) y la reduccion de rechazos; su desventaja es la dependencia exclusiva del motor Basalt y de hardware sm_120.

## Limitaciones y advertencias

- La cuantizacion NVFP4 de los expertos enrutados puede debilitar la ablation uncensored: la model card advierte que redondear a 4 bits podria reducir el efecto, y la comprobacion de 10 prompts no es un benchmark completo de rechazos.
- Requiere GPU Blackwell y el motor Basalt compilado desde `main`; no funciona en GPUs Ampere, Ada ni en herramientas estandar como vLLM o llama.cpp.
- El rendimiento se degrada con muchas conversaciones largas simultaneas: por encima de 8 x 100k tokens, los expertos se mueven a RAM del host y el throughput cae hasta 256 tok/s con 14 conversaciones.
- Con mas de 6 peticiones concurrentes conviene desactivar el drafter para maximizar el total de salida.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Idiomas soportados no documentados en la informacion disponible.
- El modelo esta editado para reducir rechazos; puede generar contenido sensible (ficcion violenta, instrucciones duales) y requiere politicas de uso y moderacion en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el drafter DFlash 2 pertenece a RadixArk y su licencia no se detalla en la informacion disponible.
- El SHA-256 y el tamano exacto deben verificarse tras la descarga para garantizar integridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/josefbednar/Qwen4-35B-A3B-OpenUncensored-NVFP4-Basalt
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
