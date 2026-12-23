# loom-draft/bartowski-google_gemma-4-E2B-it-loom

## Resumen

`loom-draft/bartowski-google_gemma-4-E2B-it-loom` es un paquete de despliegue para el runtime Loom (ecosistema HRX/ROCm) que empaqueta el checkpoint GGUF `google_gemma-4-E2B-it-Q4_K_M.gguf` de bartowski, derivado del modelo Gemma 4 E2B instruct de Google. No es un modelo nuevo ni un fine-tuning: es una conversion de formato que traduce los pesos GGUF originales a programas `.loom` y una tarjeta `model.json`, generada con la herramienta `loom-port` (sin intervencion de un LLM en el proceso).

Su relevancia es de infraestructura mas que de modelado: permite servir Gemma 4 E2B en GPUs AMD Strix Halo (APUs con memoria unificada) mediante `loom-serve` y Lemonade, con un rendimiento en decodificacion entre un 13 % y un 21 % superior a llama.cpp ROCm en las mediciones publicadas por el autor, a costa de un prefill entre un 33 % y un 44 % mas lento. El paquete esta marcado explicitamente como "draft runtime": las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo sin compilar `loom-serve` desde un commit concreto de `loom-port`.

El modelo subyacente es un Gemma 4 E2B instruct (variante eficiente de ~2B parametros, segun la nomenclatura E2B) con ventana de contexto de 40.960 tokens por peticion en la configuracion del preset. La licencia declarada en el repo es MIT, aunque el modelo base de Google tiene sus propios terminos que conviene verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B, segun modelo base; detalles de capas y atencion no disponibles) |
| Parametros totales | No disponible (la nomenclatura E2B sugiere ~2B, sin cifra confirmada) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | No disponible |
| Licencia | MIT (declarada en el repo del paquete) |
| Formato de pesos | GGUF de origen, convertido a programas `.loom` + `model.json` |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Modelo base | `bartowski/google_gemma-4-E2B-it-GGUF` |
| Runtime | Loom (`loom-serve`, hrx-loom 0.3.0 o build desde `loom-port` 85a695125d) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo subyacente: no se documentan tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineacion. Lo unico conocido es que el checkpoint de partida es `google_gemma-4-E2B-it-Q4_K_M.gguf` de bartowski, una cuantizacion Q4_K_M del modelo instruct Gemma 4 E2B de Google, y que el paquete Loom lo reproduce sin modificar los pesos ("unmodified GGUF checkpoint").

La innovacion tecnica del paquete es el propio runtime: `loom-port` genera kernels y programas `.loom` a partir del GGUF, y `loom-serve` los ejecuta sobre AMDGPU con opciones como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (memoria del pool reservada por adelantado en lugar de crecimiento elastico). No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto. La tabla de correctitud del autor (tests de kernels, comparacion golden contra llama.cpp, divergencia token a token, KL frente a la matematica exacta en f32) figura como "sin evidencia" en la version disponible del README.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos.
- Tool calling: estado "no determinado" en la documentacion del paquete.
- Razonamiento / modo thinking: estado "no determinado".
- Razonamiento multi-paso y agentes: no documentado para este paquete.
- Vision: no soportada por Loom, aunque el modelo upstream si la tiene.
- Audio de entrada y salida: no soportado por Loom, aunque el modelo upstream si lo tiene.
- Capacidades multilingues: no disponibles en la informacion del paquete.
- Muestreo: estado "no determinado".
- Concurrencia limitada a una peticion simultanea en el preset publicado.

## Casos de uso

- Asistente conversacional local en equipos con APU AMD Strix Halo: el paquete permite servir un modelo instruct de ~2B en memoria unificada con `loom-serve` o Lemonade, sin GPU discreta, usando la API compatible con OpenAI para integrarlo en clientes existentes.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion, el modelo puede resumir o responder preguntas sobre contratos, informes o documentacion tecnica de decenas de paginas en una sola pasada, siempre que se acepte el coste de prefill (entre 2.950 y 4.919 tokens/s segun el tamano del documento en las mediciones del autor).
- Prototipado de aplicaciones de chat en entornos ROCm: al exponer `/v1/chat/completions`, se puede sustituir un endpoint en la nube por uno local durante el desarrollo sin cambiar el codigo cliente, util para pruebas de integracion sin coste de API.
- Evaluacion comparativa de runtimes en hardware AMD: el paquete incluye mediciones frente a llama.cpp ROCm con metodologia detallada (mediana de 3 sesiones, mismo runner DevLab, mismos prompts), lo que lo convierte en un banco de pruebas reproducible para decidir entre motores de inferencia.
- Generacion de texto en entornos con restricciones de red o privacidad: al ejecutarse integramente en local sobre el APU, los datos no salen del equipo, adecuado para borradores internos o clasificacion de texto sensible.
- Experimentacion con el ecosistema Loom: desarrolladores que quieran portar otros GGUF pueden usar este paquete como referencia de estructura (programas `.loom`, `model.json`, flags de `loom-serve`) y de los comandos de despliegue con `loom-fetch` y Lemonade.

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) sobre el mismo GGUF y el mismo runner AMD DevLab Dispatch Strix Halo a 85 W, con espera activa en Loom y argumentos `-ngl 99 -cram 0 -c 65536 -np 1` en llama.cpp. Valores en tokens por segundo; margen calculado como (Loom / mejor llama.cpp - 1) x 100.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 110,9 | +14 % |
| Decode, contexto 2k | 106,9 | +13 % |
| Decode, contexto 32k | 86,9 | +21 % |
| Prefill, documento 1k | 4.759,7 | -43 % |
| Prefill, documento 2k | 4.919,2 | -44 % |
| Prefill, documento 8k | 4.770,5 | -40 % |
| Prefill, documento 16k | 3.919,2 | -40 % |
| Prefill, documento 32k | 2.949,9 | -33 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificacion especulativa | No aplica | No aplica |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores miden exclusivamente rendimiento del motor de inferencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser un modelo de ~2B en Q4_K_M, la huella esperada es de pocos GB, pero el paquete no publica cifra exacta y el runtime reserva un pool de memoria fijo con `--pool_backing=fixed`.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), probado en runners AMD DevLab Dispatch (X2-LA05-S01-D01) bajo Linux a 85 W de limite de potencia.
- GPU consumer: no hay datos de compatibilidad con GPUs NVIDIA ni con GPUs AMD discretas; el paquete esta orientado a `amdgpu://` en Strix Halo.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde `loom-port` 85a695125d con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull loom-draft/bartowski-google_gemma-4-E2B-it-loom`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Throughput: 110,9 tok/s en decode con prompt corto y 86,9 tok/s con 32k de contexto; prefill entre 2.949,9 y 4.919,2 tok/s segun el documento.
- Latencia: no publicada de forma independiente; se puede inferir del throughput de prefill y decode.
- Concurrencia: una sola peticion simultanea en el preset.

## Comparativa con modelos similares

| Aspecto | Este paquete (Gemma 4 E2B-it en Loom) | GGUF original de bartowski | llama.cpp ROCm sobre el mismo GGUF |
|---|---|---|---|
| Formato | `.loom` + `model.json` | GGUF Q4_K_M | GGUF Q4_K_M |
| Runtime | `loom-serve` / Lemonade | llama.cpp, Ollama, etc. | llama.cpp ROCm b1412 |
| Contexto | 40.960 tokens por peticion | Segun configuracion del usuario | 65.536 en la comparativa (`-c 65536`) |
| Decode (prompt corto) | 110,9 tok/s | No medido en la informacion | ~14 % por debajo de Loom |
| Prefill (1k) | 4.759,7 tok/s | No medido en la informacion | ~43 % por encima de Loom |
| Concurrencia | 1 peticion | Configurable (`-np`) | 1 en la comparativa |
| Licencia | MIT (paquete) | MIT (paquete) | MIT (paquete) |
| Estado | Draft runtime, requiere build concreta | Estable | Estable |

No se dispone de datos para comparar con otros modelos de ~2B (por ejemplo, variantes de Qwen o Llama) porque la informacion proporcionada no incluye benchmarks de calidad ni mediciones de esos modelos.

## Limitaciones y advertencias

- Runtime en estado draft: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con los backports de runtime.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia" en el README, por lo que no hay garantia publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Sin datos de calidad: no hay benchmarks de MMLU, HumanEval, GSM8K ni similares; no se puede evaluar la calidad del modelo a partir de este paquete.
- Capacidades recortadas respecto al upstream: vision y audio no estan soportados por Loom aunque el modelo Gemma 4 E2B original si los tiene.
- Tool calling, modo thinking y muestreo sin determinar: no se documenta si funcionan en este runtime.
- Concurrencia de una sola peticion: limita el uso en produccion con multiples usuarios simultaneos.
- Prefill mas lento que llama.cpp (entre un 33 % y un 44 %): penaliza cargas con prompts largos o documentos extensos.
- Licencia: el paquete declara MIT, pero el modelo base de Google puede tener terminos adicionales de uso; conviene revisar la licencia de Gemma 4 antes de uso comercial.
- Sesgos y alucinaciones: no hay informacion especifica en el paquete; son riesgos genericos de los modelos de lenguaje de ~2B, con mayor propension a errores factuales que modelos mayores.
- Idiomas: no se documenta que idiomas soporta el modelo en este paquete.
- Tamano del repo reportado como 0,0 GB: los metadatos de Hugging Face no reflejan el peso real de los ficheros; verificar antes de descargar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-google_gemma-4-E2B-it-loom
- Modelo base GGUF: https://huggingface.co/bartowski/google_gemma-4-E2B-it-GGUF
- Runtime HRX/ROCm (Loom): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit concreto de loom-port: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50530772835

Nota: los resultados de busqueda web devueltos corresponden a Loom (la plataforma de grabacion de video) y a la marca de ropa Loom, sin relacion con este paquete; no se han incluido como enlaces relevantes.
