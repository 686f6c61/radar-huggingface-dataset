# loom-draft/unsloth-gemma-4-12B-it-loom

## Resumen

Loom-draft/unsloth-gemma-4-12B-it-loom es un paquete de inferencia en formato `.loom` que empaqueta el checkpoint GGUF `gemma-4-12b-it-UD-Q4_K_XL.gguf` de unsloth para su ejecucion sobre GPUs AMD mediante el runtime Loom, desarrollado dentro del proyecto ROCm/hrx-system y generado con la herramienta loom-port (sin intervencion de un LLM en el bucle). No es un modelo nuevo en sentido estricto, sino una redistribucion con cuantizacion UD-Q4_K_XL y kernels compilados para el stack Loom de AMD.

El modelo subyacente es una variante instruct de Gemma 4 de 12 mil millones de parametros con contexto de 40.960 tokens por peticion, orientada a generacion de texto, razonamiento y codigo. Su interes inmediato reside en que ofrece una alternativa de servicio compatible con la API OpenAI (`/v1/chat/completions`) sobre hardware AMD Strix Halo, con metricas publicadas frente a llama.cpp ROCm en condiciones de 85 W.

La publicacion lleva la etiqueta de "draft runtime": los programas generados dependen de una revision concreta de loom-port (`85a695125d`) y de hrx-system (`cffb8e5e85`), y la version publicada de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlos sin recompilar `loom-serve`. El repo ocupa 0,1 GB, acumula 160 descargas y 0 likes, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles internos no disponibles); paquete `.loom` con kernels generados para runtime Loom |
| Parametros totales | 12B (segun el identificador del modelo base) |
| Parametros activos | no aplicable (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); no se documentan otras variantes en el repo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`gemma-4-12b-it-UD-Q4_K_XL.gguf`) empaquetado como `.loom` + `model.json` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base (capas, atencion, normalizacion, funcion de activacion) ni los datos de entrenamiento: no se indica numero de tokens, composicion del dataset ni si hubo etapas de RLHF o DPO. Lo que si se detalla es la arquitectura de despliegue: el paquete contiene programas `.loom` generados con loom-port a partir del checkpoint GGUF sin modificar, es decir, sin reentrenamiento ni cambio de pesos, solo recompilacion de kernels para el runtime Loom sobre ROCm.

El runtime Loom expone un servidor con API estilo OpenAI, con concurrency limitada a 1 peticion simultanea, `max_tokens` de 4.096 en el preset y soporte de muestreo no determinado. La model card menciona la decodificacion especulativa como no aplicable en este paquete (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo). Las mediciones se hicieron con espera activa de completaciones GPU (`completion_spin_ns=4294967295`) y `--pool_backing=fixed`.

## Capacidades

- Generacion de texto conversacional en formato chat via `/v1/chat/completions`.
- Razonamiento y generacion de codigo atribuibles al modelo base Gemma 4 instruct; no se detallan evaluaciones especificas en la model card.
- Tool calling: estado no determinado.
- Modo de razonamiento / thinking: estado no determinado.
- Razonamiento multi-paso y agentes: no documentado; dependera del soporte del runtime.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no soportada por Loom, aunque el modelo original si la incorpora.
- Audio (entrada/salida): no soportado por Loom, aunque el modelo original si lo incorpora.
- Capacidades especiales reportadas: muestreo no determinado; `reasoning effort` no aplicable; decodificacion especulativa no aplicable.

## Casos de uso

- Servicio local de chat en estaciones de trabajo AMD Strix Halo: el paquete expone la misma API OpenAI y permite sustituir un endpoint en desarrollo sin cambiar el cliente, gracias a la compatibilidad `/v1/chat/completions`.
- Procesado de documentos largos: con 40.960 tokens de contexto por peticion, es adecuado para resumir informes, actas o contratos de decenas de miles de tokens en una sola pasada.
- Asistencia de codigo en entornos sin GPU NVIDIA: la cuantizacion Q4_K_XL reduce la huella de memoria y el runtime Loom esta diseñado para GPUs AMD con iGPU de gran ancho de banda.
- Evaluacion comparativa de motores de inferencia: los datos publicados frente a llama.cpp ROCm (mejoras del 37-44 % en prefill hasta 2k y 8 % en decode a 2k) permiten reproducir el benchmark y decidir entre ambos backends.
- Integracion en pipelines internos de analisis de texto: la concurrency de 1 peticion y `max_tokens` de 4.096 encajan en tareas por lotes secuenciales, como clasificacion, extraccion ligera o generacion de titulos.
- Prototipos de agentes con tool calling: pendiente de verificar el soporte real de tool calling (el estado figura como no determinado), por lo que no se recomienda como base de produccion hasta validarlo.
- Base para portar otros GGUF a Loom: el paquete sirve como referencia reproducible del flujo loom-port sobre un checkpoint UD-Q4_K_XL concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Si se publican metricas de rendimiento de inferencia en AMD Strix Halo a 85 W:

| Metrica (AMD Strix Halo, 85 W) | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 27,7 | +3 % |
| Decode tok/s, contexto 2k | 26,2 | +8 % |
| Decode tok/s, contexto 32k | 18,0 | -19 % |
| Prefill tok/s, documento 1k | 953,9 | +44 % |
| Prefill tok/s, documento 2k | 976,7 | +37 % |
| Prefill tok/s, documento 8k | 871,3 | +24 % |
| Prefill tok/s, documento 16k | 729,8 | +13 % |
| Prefill tok/s, documento 32k | 549,3 | +2 % |
| 4 streams, decode agregado | no medido | no aplicable |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: comparativa contra llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF, mismo runner DevLab y mismo prompt, con `-ngl 99 -cram 0 -c 65536 -np 1` en llama.cpp y preset por defecto en Loom; medianas de 3 sesiones (mediana de muestras por sesion). Un margen dentro de +/-3 % se considera empate. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Medido el 2026-12-20 en un runner DevLab Dispatch Strix Halo (X2-LA03-S01-D04). La roofline no se calculo. No hay datos de latencia absoluta.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con cuantizacion Q4_K_XL sobre 12B de parametros se situa habitualmente en la horquilla de 8-10 GB, pero la model card no lo indica y la medida de referencia es para Strix Halo con memoria unificada.
- GPU objetivo documentada: AMD Strix Halo APU (DevLab Dispatch runners, limite de 85 W).
- GPUs NVIDIA (A100, H100, RTX 4090) no se mencionan; el runtime se apoya en ROCm y no es aplicable de forma directa.
- Cabe en GPU de consumo: no hay datos que lo confirmen; dado el tamano del repo (0,1 GB) y la cuantizacion Q4, encajaria en tarjetas de 12 GB o superiores, pero no se ha publicado una validacion.
- Opciones de despliegue: `loom-serve` de hrx-loom 0.3.0 (requiere recompilar desde loom-port `85a695125d` por ser runtime draft) y Lemonade (aun no puede servir estos programas); llama.cpp ROCm como referencia de rendimiento con el mismo GGUF.
- Throughput y latencia: 27,7 tok/s en decode corto, 26,2 tok/s a 2k y 18,0 tok/s a 32k en Strix Halo a 85 W; prefill de 953,9 tok/s (1k) hasta 549,3 tok/s (32k). Latencia por peticion no disponible.
- Concurrencia: 1 peticion simultanea; las metricas de 4 streams no se registraron.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Rendimiento publicado | Licencia |
|---|---|---|---|---|---|
| loom-draft/unsloth-gemma-4-12B-it-loom | 12B | 40.960 tok | GGUF empaquetado en `.loom` (Loom/ROCm) | Tabla de la seccion anterior frente a llama.cpp | MIT |
| unsloth/gemma-4-12b-it-GGUF | 12B | no disponible en la informacion | GGUF | No disponible | MIT (modelo base del paquete) |
| llama.cpp ROCm (servidor con el mismo GGUF) | 12B | hasta 65.536 configurado (`-c 65536`) | GGUF, backend ROCm | Inferior en prefill 1k-16k y a 2k; superior en decode a 32k (+19 %) | Licencia de llama.cpp y del modelo |
| Gemma 4 12B instruct (modelo original) | 12B | no disponible en la informacion | Pesos originales no disponibles | No disponible | MIT segun la model card del paquete |

La comparativa con modelos de la misma categoria (otros instruct de 12B como Qwen o Mistral) no esta respaldada por datos en la informacion proporcionada, por lo que se limita a las alternativas derivadas del mismo checkpoint.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de una revision concreta de loom-port (`85a695125d`) y hrx-system (`cffb8e5e85`); hrx-loom 0.3.0 y Lemonade no pueden servirlos sin compilar `loom-serve` desde esa revision, por lo que no es apto para produccion sin ese paso.
- Correctness sin evidencia: los cuatro gates reportados (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence", lo que impide certificar la equivalencia numerica frente a llama.cpp y frente a la ejecucion f32 de referencia.
- Capacidades funcionales sin verificar: tool calling, modo de razonamiento y muestreo estan marcados como no determinados; cualquier flujo de agentes o RAG debe validarse antes de usarse.
- Modalidades perdidas respecto al modelo original: vision y audio no estan soportadas por Loom, aunque el modelo upstream si las tiene.
- Concurrency de 1 peticion y `max_tokens` de 4.096: limita escenarios de alto trafico y salidas muy extensas; el contexto por peticion esta acotado a 40.960 tokens.
- Repositorio con senales debiles de adopcion (160 descargas, 0 likes, creado el 2026-12-15): conviene contrastar la calidad del paquete con pruebas propias.
- La licencia MIT no exime de las condiciones de uso del modelo original; no se documentan restricciones adicionales, pero deben consultarse en la ficha de los modelos base.
- Sesgos y riesgo de alucinacion: no se documentan sesgos conocidos ni medidas de mitigacion; al ser un instruct general, el riesgo de alucinacion es relevante en tareas factuales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-4-12B-it-loom
- Modelo base GGUF: https://huggingface.co/unsloth/gemma-4-12b-it-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50661470796
- Archivo de metricas del repo: `info.json` (referenciado en la model card)
