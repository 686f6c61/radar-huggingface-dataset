# 1bit-MONSTER/minicpm4-8b-loom

## Resumen

`1bit-MONSTER/minicpm4-8b-loom` es un paquete de despliegue para el runtime Loom (ROCm/hrx-system) que empaqueta el checkpoint GGUF sin modificar `MiniCPM4-8B-Q4_K_M.gguf` de OpenBMB. No es un modelo nuevo ni un fine-tuning: es una distribucion en formato `.loom` (programas y una tarjeta `model.json`) generada con el flujo `loom-skills` sobre una maquina AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, Radeon 8060S).

El modelo subyacente, MiniCPM4-8B, es un transformer denso de 8.000 millones de parametros de la serie MiniCPM4 de OpenBMB, con una ventana de contexto nativa de 32.768 tokens. La aportacion de este repositorio es exclusivamente de inferencia: permite servir el GGUF en GPUs AMD mediante `loom-serve` con una API compatible con OpenAI (`/v1/chat/completions`) y con mejoras medidas frente a llama.cpp ROCm en la misma maquina.

Es relevante ahora porque documenta una alternativa de serving para hardware AMD integrado (Strix Halo) con cifras reproducibles de prefill y decode, y porque el paquete incluye una tabla de comprobaciones de correctitud que, en la version publicada, aparece sin evidencia en la mayoria de puertas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (MiniCPM4-8B, modelo base de OpenBMB) |
| Parametros totales | 8.000 millones (8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones del modelo base no disponibles en este paquete |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado como programa `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no modifica el checkpoint: sirve `MiniCPM4-8B-Q4_K_M.gguf` tal cual, cuantizado en Q4_K_M. La arquitectura corresponde al modelo base MiniCPM4-8B de OpenBMB, un transformer denso de 8B parametros; en la informacion disponible no se detallan la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO.

La innovacion tecnica de este repositorio es de runtime, no de modelo. Loom compila kernels para gfx1151 y expone un preset de serving con `--pool_backing=fixed` (memoria reservada por adelantado en lugar de crecimiento elastico) y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo). El paquete declara que no hay cabeza MTP en el GGUF ni drafter para este modelo exacto, por lo que la decodificacion especulativa no esta disponible. La concurrencia configurada es de 4 peticiones simultaneas y el limite de salida del preset es de 4.096 tokens.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 32.768 tokens por peticion, suficiente para documentos de hasta 16k tokens medidos en prefill.
- Concurrencia de 4 peticiones simultaneas con pool de memoria fijo.
- Limite de 4.096 tokens de salida por peticion segun el preset `max_tokens`.
- Tool calling: no disponible (marcado como "not applicable" en la tarjeta).
- Modo de razonamiento o thinking: no disponible (marcado como "not applicable").
- Entrada de imagen: no disponible.
- Entrada o salida de audio: no disponible.
- Decodificacion especulativa: no disponible.
- Muestreo: no determinado.
- Capacidades multilingues: no disponibles en la informacion del paquete.

## Casos de uso

- Serving local en hardware AMD Strix Halo: el paquete esta pensado para ejecutarse en un Ryzen AI Max+ 395 con Radeon 8060S mediante `loom-serve`, con un rendimiento medido de 43,8 tok/s en decode y 1.644,5 tok/s en prefill de 1k tokens, lo que lo hace adecuado para asistentes locales en equipos sin GPU dedicada NVIDIA.
- Procesamiento de documentos largos en local: el prefill de 16k tokens a 1.168,6 tok/s permite resumir o extraer informacion de documentos extensos dentro de la ventana nativa de 32.768 tokens.
- Atencion al cliente automatizada en despliegue propio: la API compatible con OpenAI permite sustituir un endpoint remoto por uno local sin cambiar el cliente, con 4 peticiones concurrentes y contexto de 32k para conversaciones multi-turno.
- Evaluacion comparativa de motores de inferencia: la tabla de rendimiento frente a llama.cpp ROCm (con metodologia, roofline y carga de la maquina documentadas) sirve como referencia reproducible para decidir entre motores en gfx1151.
- Integracion en pipelines de desarrollo con requisitos de soberania de datos: al ejecutarse en local y bajo licencia Apache 2.0, puede usarse para tareas de generacion de texto sobre codigo o documentacion interna sin enviar datos a terceros.
- Banco de pruebas para validacion de kernels: los programas `.loom` generados permiten ejecutar las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `consistency`) contra una referencia de llama.cpp sobre el mismo GGUF.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), 228 GB/s y 44 TFLOP/s sostenidos a 85 W, el 3 de diciembre de 2026, frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 41,5 | 43,8 | +6 % | 47,6 | 92 % |
| Decode tok/s, contexto 2k | 38,8 | no medido | no disponible | 46,9 | no disponible |
| Decode tok/s, contexto 32k | no aplicable | no aplicable | no disponible | no disponible | no disponible |
| Prefill tok/s, documento 1k | 894,4 | 1.644,5 | +84 % | 2.838,9 | 58 % |
| Prefill tok/s, documento 2k | 846,4 | 1.572,7 | +86 % | 2.791,4 | 56 % |
| Prefill tok/s, documento 8k | 686,2 | 1.264,7 | +84 % | 2.537,1 | 50 % |
| Prefill tok/s, documento 16k | 543,1 | 1.168,6 | +115 % | 2.262,3 | 52 % |
| Prefill tok/s, documento 32k | no aplicable | no aplicable | no disponible | no disponible | no disponible |
| 4 streams, decode agregado tok/s | 126,2 | 168,2 | +33 % | 189,0 | 89 % |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable | no disponible | no disponible | no disponible |

Notas de metodologia declaradas por el autor: valores mediana de 1 sesion (4 streams: mediana de 1); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; los argumentos del servidor llama.cpp ROCm no se registraron; carga media de la maquina de 1,92 al inicio y 3,2 al final sobre 32 nucleos; un margen dentro de +-3 % se considera empate. Las filas de 32k no son aplicables porque el documento supera el contexto nativo de 32.768 tokens.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo del paquete: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, "Strix Halo"); el paquete esta etiquetado con `strix-halo`.
- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 8B, y el preset usa `--pool_backing=fixed`, que reserva el pool de memoria por adelantado.
- GPU recomendadas: Radeon 8060S integrada en Ryzen AI Max+ 395 es la unica plataforma con mediciones publicadas en la tarjeta. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en el caso documentado de Strix Halo; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: `loom-serve` mediante `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch huggingface:1bit-MONSTER/minicpm4-8b-loom:chat --materialize=copy --output=MiniCPM4-8B`. El GGUF base tambien puede servirse con llama.cpp ROCm, que es la referencia comparada.
- Latencia y throughput: 43,8 tok/s en decode con prompt corto y 1.644,5 tok/s en prefill de 1k tokens en la maquina de referencia; 168,2 tok/s agregados con 4 streams.
- Consumo: la roofline se calcula a 85 W sostenidos en la plataforma de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM4-8B (Q4_K_M) en Loom (este paquete) | 8B denso | 32.768 tokens | 43,8 tok/s decode; 1.644,5 tok/s prefill 1k en Strix Halo | Apache 2.0 | Paquete `.loom` en Hugging Face, 83 descargas |
| MiniCPM4-8B (Q4_K_M) en llama.cpp ROCm | 8B denso | 32.768 tokens | 41,5 tok/s decode; 894,4 tok/s prefill 1k en Strix Halo | Apache 2.0 | GGUF en `OpenBMB/MiniCPM4-8B-GGUF` |
| Otros modelos de 8B de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos medidos en la informacion disponible es la del mismo checkpoint servido por Loom frente a llama.cpp ROCm. No hay datos de otros modelos de 8B en el material proporcionado.

## Limitaciones y advertencias

- El paquete no aporta evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `consistency` figuran como "no evidence" en la tarjeta, por lo que no esta demostrado que las salidas coincidan token a token con la referencia de llama.cpp.
- No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no existe drafter para este modelo exacto.
- Sin tool calling, sin modo de razonamiento y sin soporte de vision ni audio; no es adecuado para flujos de agentes con llamadas a herramientas.
- El contexto maximo es de 32.768 tokens; los documentos de 32k no se pudieron medir por superar la ventana nativa.
- El limite de salida del preset es de 4.096 tokens, lo que restringe respuestas largas salvo cambio de configuracion.
- El muestreo figura como "not determined"; no hay detalle de los parametros de generacion usados en las mediciones.
- Las mediciones son de una unica sesion y de una unica maquina (mediana de 1), sin barrido de ajuste y con los argumentos del servidor llama.cpp ROCm sin registrar, lo que limita la reproducibilidad exacta de la comparativa.
- El rendimiento solo esta caracterizado en gfx1151 (Strix Halo); no hay datos para otras GPUs AMD ni NVIDIA.
- La licencia Apache 2.0 permite uso comercial, pero se aplica al modelo base y al empaquetado; conviene verificar los terminos del runtime Loom (`hrx-loom`) por separado.
- El repositorio tiene 83 descargas y 0 likes, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasa de alucinacion del modelo base en este paquete.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/minicpm4-8b-loom
- Modelo base GGUF: https://huggingface.co/OpenBMB/MiniCPM4-8B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
