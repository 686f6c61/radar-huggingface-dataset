# AXERA-TECH/LFM3-1.7B-AX650-llama.cpp

## Resumen

AXERA-TECH/LFM3-1.7B-AX650-llama.cpp es un paquete de despliegue publicado por AXERA-TECH que permite ejecutar el modelo LiquidAI LFM3-1.7B (base: LiquidAI/LFM3-1.7B-GGUF) sobre los SoC NPU Axera AX650 y AX650N mediante llama.cpp con el backend ggml-axera. No es un modelo entrenado de nuevo: es una adaptacion de inferencia que incluye los binarios ARM64 para la placa, scripts de arranque y benchmark, y una cuantizacion Q8_0 en formato GGUF de 1,72 GiB.

El modelo subyacente es un transformer hibrido de 1,7B parametros (1.728.801.600 segun metadatos del Hub) con 24 capas: 13 capas ShortConv con l_cache=7, 6 capas de atencion completa y 5 capas de atencion por ventana deslizante SWA-256. La relevancia de este repositorio es que demuestra ejecucion 100 % en NPU sin caida a CPU, con contexto de 8K, cuantizacion de 8 bits y servicio concurrente de 2 vias, lo que habilita LLM en placa embebida de bajo consumo.

El interes practico para desarrolladores es disponer de un artefacto listo para produccion en hardware Axera: servicio compatible con OpenAI, metricas de precision frente a referencia CPU (PPL 14,7265, ratio 1,0032x; Top-1 98,53 %) y cifras de rendimiento medidas en placa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas = 13 ShortConv (l_cache=7) + 6 full attention + 5 sliding-window attention (SWA-256) |
| Parametros totales | 1.728.801.600 (1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion de servicio del repo) |
| Tipos de cuantizacion | Q8_0 (unico peso incluido, 1,72 GiB) |
| Idiomas soportados | en, zh, ar, fr, de, it, ja, ko |
| Licencia | other / lfm1.0 (LFM Open License v1.0, heredada del modelo base) |
| Formato de pesos | GGUF (safetensors no incluido en este repo) |

## Arquitectura y entrenamiento

La arquitectura de LFM3 combina convoluciones cortas (ShortConv, con l_cache=7) para modelar dependencias locales con coste lineal, atencion completa en un subconjunto de capas y atencion de ventana deslizante de 256 tokens (SWA-256) en otras, sumando 24 capas en total. Esta mezcla reduce el coste de atencion frente a un transformer denso equivalente y es la razon por la que el modelo cabe con holgura en una NPU de placa con 4 GiB de CMM.

No se dispone en la informacion proporcionada de datos sobre el corpus de entrenamiento (numero de tokens, composicion del dataset), ni si hubo fases de RLHF, DPO u otra alineacion. Tampoco se detallan innovaciones de decodificacion especulativa. La aportacion tecnica de este repositorio concreto es el backend ggml-axera: ejecucion nativa de GGUF en la NPU, con soporte de atencion flash (-fa 1), batch 512 y micro-batch 512, y cache RAM desactivada (--cache-ram 0) para contener el consumo de memoria.

## Capacidades

- Generacion de texto conversacional en 8 idiomas (ingles, chino, arabe, frances, aleman, italiano, japones y coreano).
- Razonamiento y respuesta a instrucciones en formato chat mediante plantilla Jinja (--jinja).
- API compatible con OpenAI (endpoint /v1/chat/completions) servida por llama-server.
- Atencion multi-turno con contexto de hasta 8192 tokens.
- Servicio con concurrencia de 2 vias (-np 2) sobre NPU.
- Inferencia 100 % en NPU sin retorno a CPU, segun la model card.
- Soporte de tool calling: no confirmado en la informacion disponible.
- Capacidades de vision, audio o modo de razonamiento explicito (etiquetas think): no disponibles.

## Casos de uso

- Asistente conversacional en placa embebida: llama-server expone una API compatible con OpenAI en el puerto 8080 con 8K de contexto, por lo que se puede integrar un chat multi-turno en un dispositivo Axera sin servidor externo.
- Transporte y edge computing: con 2,20 GiB de pico de CMM para 2 vias concurrentes, el modelo cabe en una placa de 4 GiB y sirve para tareas de resumen, extraccion o clasificacion en campo con conectividad intermitente.
- Atencion al cliente en dispositivo: la concurrencia de 2 vias y la ventana de 8192 tokens permiten atender dos sesiones simultaneas con historial largo; el throughput agregado medido es de 13,60 tok/s.
- Automatizacion de horarios y despacho en tiempo real: prefill de 691,36 tok/s con pp2048 y 789,65 tok/s con pp512 en una placa de bajo consumo es adecuado para procesar registros e instrucciones de formato fijo en bucles de automatizacion.
- Generacion de codigo o texto en entornos air-gapped: el paquete es autocontenido (binarios + GGUF + scripts), sin dependencias de nube, apto para entornos industriales aislados.
- Procesamiento multilingue en periferia: el modelo cubre 8 idiomas, de modo que un mismo despliegue en placa puede atender documentacion o consultas en ingles, chino, arabe, frances, aleman, italiano, japones y coreano.
- Prototipado y evaluacion de precision numerica en NPU: el repo incluye llama-perplexity y un script bench.sh para reproducir PPL, KLD y consistencia Top-1 frente a CPU, util para validar cuantizacion antes de produccion.

## Benchmarks y rendimiento

Rendimiento en placa AX650N, peso Q8_0 (1,72 GiB), build 4924ee87f, 100 % NPU:

| Prueba | Resultado | Condiciones |
|---|---|---|
| Prefill pp512 | 789,65 tok/s | llama-bench -ngl 99 -fa 1 -b 512 -ub 512 |
| Prefill pp2048 | 691,36 tok/s | llama-bench -ngl 99 -fa 1 -b 512 -ub 512 |
| Decode tg128 | 8,14 tok/s | llama-bench -ngl 99 -fa 1 -b 512 -ub 512 |
| Servicio 2 vias | 13,60 tok/s totales (6,89 y 6,71 tok/s por via) | llama-server -c 8192 -np 2 -b 512 -ub 512 |

Precision numerica frente a referencia CPU Q8_0 (WikiText-2, 4 chunks):

| Metrica | AX650N | Relacion con CPU |
|---|---|---|
| Perplejidad (PPL) | 14,7265 | 1,0032x |
| Mean KLD | 0,0021 | — |
| Max KLD | 0,0315 | — |
| Consistencia Top-1 | 98,53 % | — |

Consumo de memoria: 1.939 MiB de pico en CMM para servicio de una via con -c 8192; 2.249 MiB de CMM y 1.207 MiB de RAM del host para 2 vias. Arranque en frio de 29 a 34 segundos.

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el despliegue es sobre NPU integrada con memoria CMM compartida. Pico de 1.939 MiB (una via) y 2.249 MiB (dos vias) en CMM.
- Hardware objetivo: placas Axera AX650 o AX650N con 4 GiB de CMM o mas. Requiere ARM64 con bibliotecas de sistema en /soc/lib.
- Cabe en GPU consumer: no aplica; este repositorio no distribuye pesos safetensors ni binarios x86/CUDA. El GGUF Q8_0 es, en potencia, ejecutable con llama.cpp generico en GPU consumer (1,72 GiB de pesos), pero esa ruta no esta soportada por el paquete.
- Almacenamiento: aproximadamente 1,8 GiB entre modelo y binarios; se recomienda reservar 2,5 GiB libres.
- Opciones de despliegue: llama-server (servicio OpenAI, incluidas 2 vias), llama-cli (chat interactivo), llama-completion (completado puntual), llama-bench y llama-perplexity. Scripts run.sh y bench.sh.
- Latencia y throughput: 789,65 tok/s en pp512 y 691,36 tok/s en pp2048; decodificacion 8,14 tok/s en una via; 13,60 tok/s agregados en dos vias; arranque en frio de 29-34 s.
- Detalles operativos: usar SIGINT (Ctrl+C) para liberar recursos de NPU y CMM; los scripts de Hugging Face se descargan sin permisos de ejecucion y deben invocarse con sh.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-AX650-llama.cpp (este) | 1,7B | 8192 | NPU AX650/AX650N, llama.cpp con ggml-axera | LFM Open License v1.0 | Hub de Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| LiquidAI/LFM3-1.7B-GGUF | 1,7B | no disponible en la informacion | llama.cpp generico (CPU/GPU) | LFM Open License v1.0 | Hub de Hugging Face (modelo base) |
| Otros modelos de 1,7B en GGUF | no disponible | no disponible | llama.cpp | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de calidad.

## Limitaciones y advertencias

- Restriccion de hardware: solo funciona en placas Axera AX650/AX650N con ARM64 y las bibliotecas /soc/lib; los binarios no son portables a x86 ni a CUDA.
- Licencia LFM Open License v1.0 (lfm1.0): es una licencia "other" con condiciones especificas; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- Riesgo de alucinacion: inherente a un modelo de 1,7B; la temperatura 0 reduce variabilidad pero no elimina errores factuales.
- Contexto limitado a 8192 tokens; no se ha verificado el comportamiento mas alla de esa ventana.
- Rendimiento de decodificacion bajo: 8,14 tok/s en una via y 13,60 tok/s en dos vias; no es adecuado para generacion larga en tiempo real.
- Arranque en frio de 29-34 segundos, relevante para escenarios de reinicio frecuente o recuperacion ante fallos.
- No hay evidencia de soporte de tool calling, function calling ni modos de razonamiento; los agentes multi-paso deben validarse empiricamente.
- Idiomas: la model card lista 8 idiomas pero no aporta evaluaciones por idioma; la calidad fuera de ingles y chino es desconocida.
- Numero de descargas y likes de 0 en el momento de la ficha: el despliegue es reciente (creado el 30 de diciembre de 2026) y carece de validacion de la comunidad.
- Consistencia Top-1 del 98,53 % frente a CPU implica que aproximadamente 1 de cada 68 tokens difiere en modo greedy; en tareas sensibles a formato hay que revisar las salidas.
- Los datos de rendimiento y precision provienen de una unica placa y un unico build (4924ee87f); no se reportan intervalos de confianza ni repeticiones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/LFM3-1.7B-AX650-llama.cpp
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Licencia LFM Open License v1.0: archivo LICENSE incluido en el repositorio
