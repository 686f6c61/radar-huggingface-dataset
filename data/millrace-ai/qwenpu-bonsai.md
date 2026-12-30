# millrace-ai/qwenpu-bonsai

## Resumen

Bonsai–QwenPU 27B (v0.1.0) es un checkpoint GGUF de 3,825 GB publicado por millrace-ai que injerta el circuito RISC-V y vectorial del proyecto QwenPU dentro de un modelo de lenguaje Bonsai-27B cuantizado en Q1_0. El modelo base procede de prism-ml/Bonsai-27B-gguf, de arquitectura Qwen3.5 con 64 bloques y una anchura oculta de 5.120. La propuesta es inusual: el archivo GGUF no solo contiene pesos, sino tambien coeficientes de un circuito disperso y snapshots de un procesador virtual que se ejecuta dentro del propio forward pass de CUDA mediante un runtime Prism modificado.

El objetivo practico es demostrar que un modelo de ~27.000 millones de parametros en cuantizacion de 1 bit puede alojar y ejecutar un emulador RISC-V completo sin salir de un GPU de 8 GB, algo que la version original de QwenPU no lograba (40 GB para modelo y procesador juntos). El despliegue validado se hizo en una GTX 1080 con 5.403 MiB de VRAM pico, ejecutando un invitado de tres fichas (stories260K) que genero "Once upon a" a partir de un prefijo fijo.

Su relevancia es experimental y de investigacion: introduce un mecanismo nuevo de computacion hÃ­brida entre pesos y circuitos emulados, pero exige compilar una variante parcheada de llama.cpp para Windows con soporte CUDA Pascal (sm_61). No es compatible con herramientas estandar como Ollama, LM Studio o llama.cpp sin modificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer leído como `qwen35` en la cabecera GGUF), 64 bloques de lenguaje con circuito CUDA integrado en runtime |
| Parametros totales | 26.917.758.976 elementos tensoriales combinados (26.895.998.464 en el GGUF base Bonsai Q1_0 + 21.760.512 bytes de circuito serializado y snapshots del invitado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens declarados en la cabecera GGUF |
| Tipos de cuantizacion | Q1_0 (1 bit) en el backbone; snapshot del invitado en int4 |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (854 tensores; archivo principal de 3.825.213.248 bytes + manifiesto JSON) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso tipo Qwen3.5 con anchura oculta de 5.120 y 17.408 filas de FFN por bloque, distribuido en 64 bloques. Lo singular es que el checkpoint ha sido reempaquetado por el exportador de QwenPU para anadir coeficientes de circuito disperso y snapshots con el estado inicial de programa y maquina del invitado, incluidos los pesos int4 de stories260K. El decodificador parcheado ejecuta 23 subcapas activas del circuito como nodos GGML con respaldo CUDA personalizados, agrupadas en 13 bloques por el emisor upstream de capa estandar.

Un detalle tecnicamente relevante: las coordenadas retenidas del circuito contribuyen a la normalizacion residual del modelo de lenguaje, de modo que dos GGUF con bytes tensoriales idénticos pueden producir logits distintos. El exportador verifico la igualdad byte a byte de los 851 payloads tensoriales originales y de todas las entradas de metadatos del GGUF.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del corpus ni uso de RLHF/DPO: el checkpoint no reentrena el modelo base, solo modifica el runtime y empaqueta el circuito. La validacion en GTX 1080 muestra coincidencia completa de trazas de ejecucion (3.252 tokens hasta la primera multiplicacion matriz-vector; 51.187 tokens para el primer token del invitado; 150.405 tokens para tres tokens) y diferencias maximas de logit de ~0,106 en reposo y ~0,107 tras el handoff frente al Bonsai original.

## Capacidades

- Generacion de texto autoregresiva mediante el backbone Bonsai-27B en Q1_0.
- Ejecucion embebida de codigo RISC-V: el circuito QwenPU corre un emulador dentro del forward pass de CUDA.
- Ejecucion de un invitado int4 (stories260K) con estado de maquina persistente y trazas de ejecucion verificables.
- Soporte de conversacion multi-turno declarado por el pipeline (`conversational`, `text-generation`).
- Compatibilidad con `endpoints_compatible` segun las etiquetas del Hub.
- Multi-step reasoning y tool calling: no disponibles de forma nativa en este checkpoint; el prefijo de validacion usa etiquetas de tool call, pero no se documenta soporte formal de function calling.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre computacion hibrida modelo-emulador: el checkpoint permite reproducir las trazas de ejecucion del invitado y compararlas con un interprete de referencia independiente para validar el puente CUDA-GGML.
- Laboratorio de verificacion de integridad en cuantizacion extrema: con 851 tensores preservados byte a byte, sirve como banco de pruebas para medir deriva de logits (~0,106-0,107) en modelos Q1_0.
- Prototipos de inferencia en GPU antigua: el build validado ataca Pascal `sm_61` y usa 5.403 MiB de VRAM pico, por lo que permite experimentar con un modelo de 27B en equipos con 8 GB de VRAM (GTX 1080, RTX 2060), fuera del circuito habitual.
- Demostraciones de coprocesamiento RISC-V dentro de un LLM: util para articular ponencias o articulos que muestren ejecucion de un procesador virtual dentro de un archivo de modelo, con un invitado pequeno y reproducible (stories260K).
- Auditoria de artefactos GGUF: el manifiesto adjunto identifica los ELF incluidos con rutas de build redactadas y reproduce las trazas de referencia, lo que sirve a equipos de seguridad que auditan cadenas de suministro de modelos.
- Evaluacion de runtimes no estandar: util para comparar el comportamiento del fork de llama.cpp con Prism frente al Prism oficial (checkpoint stock) y documentar diferencias de logits y uso de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta pruebas de validacion y metricas de ejecucion del circuito, no evaluaciones de calidad del modelo de lenguaje.

| Prueba | Resultado en GTX 1080 |
|---|---|
| Hasta la primera multiplicacion matriz-vector | 3.252 tokens de traza de ejecucion coincidentes |
| 1 token de stories260K | `Once` con 51.187 tokens de traza coincidentes |
| 3 tokens de stories260K | `Once upon a` con 150.405 tokens de traza coincidentes, 618 tokens de traza/s en bucle nativo y 246,9 s de tiempo de reloj del sondeo |
| Memoria en la ejecucion de 3 tokens | 5.403 MiB de VRAM pico muestreada a nivel de dispositivo (1.192 MiB de linea base) y 4,80 GiB de RSS pico del arbol de procesos |
| Estado del host | La cache y la posicion de texto de Bonsai permanecieron sin cambios mientras corria el circuito en las tres pruebas |
| Mutacion de coeficiente | La salida `8` paso a `0` y restaurar el coeficiente recupero la traza exacta |
| Comparacion con el Bonsai original | IDs greedy coincidentes, diferencia maxima absoluta de logit ~0,106 en reposo y ~0,107 tras el handoff |

## Requisitos de hardware

- VRAM estimada para inferencia: 5.403 MiB pico medidos en una ejecucion de tres tokens sobre GTX 1080 con linea base de 1.192 MiB; el checkpoint pesa 3.825 GB en disco.
- La version original completa de QwenPU (modelo y procesador juntos) requeria 40 GB de GPU; la demo solo con el procesador cabia en 24 GB. Este parche reduce el requisito a 8 GB para el modelo con circuito integrado.
- GPU recomendadas: GTX 1080 (Pascal, `sm_61`) es la unica configuracion validada publicamente en este release. No hay datos de rendimiento en A100, H100, RTX 4090 u otras.
- Cabe en GPU de consumo: si, en tarjetas Pascal con 8 GB o mas; el objetivo declarado del build es `sm_61`.
- Opciones de despliegue: exclusivamente el fork parcheado de Prism llama.cpp para Windows con CUDA. Stock llama.cpp, LM Studio y Ollama son incompatibles con este formato.
- Latencia y throughput: 618 tokens de traza de ejecucion por segundo en bucle nativo y 246,9 s de tiempo total de reloj para la ejecucion de tres tokens del invitado. No hay medicion de tokens/s de generacion de texto del backbone.
- RAM: 4,80 GiB de RSS pico del arbol de procesos durante la ejecucion de tres tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bonsai–QwenPU 27B (este) | 26.917.758.976 elementos tensoriales (backbone Q1_0 + circuito) | 262.144 tokens | Checkpoint experimental con circuito RISC-V embebido; requiere Prism parcheado | Apache 2.0 | Hugging Face (millrace-ai/qwenpu-bonsai) |
| Bonsai-27B-gguf (`prism-ml/Bonsai-27B-gguf`) | 26.895.998.464 elementos tensoriales | 262.144 tokens (segun cabecera del base) | Modelo base sin circuito; runtime Prism | no disponible en la informacion | Hugging Face (prism-ml/Bonsai-27B-gguf) |
| Bonsai–QwenPU 27B stock Prism (`millrace-ai/qwenpu-bonsai-27b-stock-prism`) | no disponible | no disponible | Release para binarios oficiales de Prism sin modificar | Apache 2.0 | Hugging Face (millrace-ai/qwenpu-bonsai-27b-stock-prism) |
| QwenPU original (divagr18/QwenPU) | no disponible | no disponible | Proyecto de processor-only demo; 40 GB para modelo y procesador juntos, 24 GB solo procesador | no disponible | GitHub (divagr18/QwenPU) |

## Limitaciones y advertencias

- El formato no es estandar: requiere compilar el fork parcheado de Prism llama.cpp para Windows con CUDA `sm_61`. Ollama, LM Studio y llama.cpp sin modificar fallan con este GGUF.
- El unico invitado validado es stories260K, un modelo diminuto de cuentos con 3 tokens verificados; no hay evidencia de ejecucion de invitados RISC-V mayores ni de cargas de trabajo reales.
- La presencia del circuito altera la normalizacion residual del modelo de lenguaje: los logits no coinciden exactamente con el Bonsai original (diferencias de ~0,106-0,107), por lo que no debe asumirse equivalencia de comportamiento con el modelo base.
- La cuantizacion Q1_0 (1 bit) degrada la calidad de generacion; no hay benchmarks de esta version para cuantificar el impacto.
- No se declaran idiomas soportados ni hay evaluaciones multilingues; asumir solo ingles es lo prudente.
- Los ELF incluidos en el manifiesto llevan rutas de build redactadas en los datos de depuracion; el manifiesto debe acompanar al GGUF para que el validador funcione.
- La licencia Apache 2.0 permite uso comercial del checkpoint, pero el uso en produccion queda condicionado por la disponibilidad y mantenimiento del fork de runtime, no por la licencia.
- Riesgo de alucinacion: es un modelo de 27B en 1 bit y sin informacion de alineamiento documentada, por lo que los riesgos habituales de generacion no fiable se aplican sin datos que los acoten.
- Solo 331 descargas y 0 likes en el Hub; el proyecto es de un autor individual ("An independent research project by Tim Osterhus") y no hay garantia de soporte.
- El modelo base no documenta datos de entrenamiento ni sesgos conocidos en la informacion disponible; imposible evaluar riesgos de sesgo con rigor.
- No hay velocidad de generacion de texto publicada, solo throughput del circuito emulado en tokens de traza.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/millrace-ai/qwenpu-bonsai
- Modelo base GGUF: https://huggingface.co/prism-ml/Bonsai-27B-gguf
- GGUF base fijado (commit): https://huggingface.co/prism-ml/Bonsai-27B-gguf/blob/f10afb355f104535e3e3e98cf7ab7795c72bd292/Bonsai-27B-Q1_0.gguf
- Release stock Prism: https://huggingface.co/millrace-ai/qwenpu-bonsai-27b-stock-prism
- Repositorio GitHub: https://github.com/tim-osterhus/qwenpu-bonsai
- Release v0.1.0: https://github.com/tim-osterhus/qwenpu-bonsai/releases/tag/v0.1.0
- Guia de compilacion y lanzamiento en Windows: https://github.com/tim-osterhus/qwenpu-bonsai/blob/v0.1.0/docs/REPRODUCE.md
- Identidad del runtime: https://github.com/tim-osterhus/qwenpu-bonsai/blob/v0.1.0/results/forward/release-v0.1/runtime-identity.json
- Informe de validacion de stories: https://github.com/tim-osterhus/qwenpu-bonsai/blob/v0.1.0/results/forward/release-v0.1/validation.json
- Evidencia de verificacion en cuatro hosts: https://github.com/tim-osterhus/qwenpu-bonsai/blob/d1bdc3f10e405494ee59f0f05262d2f476ac1204/results/forward/standard-layer/evidence-snapshot.json
- Procedencia de invitados: https://github.com/tim-osterhus/qwenpu-bonsai/blob/v0.1.0/guests/README.md
- Proyecto QwenPU original: https://github.com/divagr18/QwenPU
- Requisitos de hardware de QwenPU: https://github.com/divagr18/QwenPU/blob/6e2767aaa59b69ea03300c0a5199d7b36debbe50/README.md
- Sitio del autor: https://timosterhus.com/
