# karwin7664/VX-Qwen3-32B-Uncensored-VTQ

## Resumen

VX-Qwen3-32B-Uncensored-VTQ es una cuantización nativa en formato GGUF de un modelo Qwen3-32B denso obtenido a partir de `roslein/Qwen3-32B-abliterated`, una variante "abliterated" (sin los mecanismos habituales de rechazo). El autor de la conversión es karwin7664, y los pesos están adaptados al motor propietario VoltaXceed-Dense (`vxd`), un runtime CUDA orientado a GPUs NVIDIA de arquitectura Volta y posteriores.

El paquete incluye cuatro artefactos: dos cuantizaciones del modelo principal (VTQ_T3, de unos 12,46 GiB, y VTQ_T4, de unos 15,74 GiB), un drafter de decodificación especulativa DFlash de 5 capas y un modelo "companion" Qwen3-0.6B. La combinación de decodificación especulativa con estas cuantizaciones permite, según el autor, multiplicar el throughput en GPUs de 16 GB sin pérdida de coherencia verificada.

Su relevancia práctica radica en que ofrece una vía para ejecutar un modelo de 32B en una única GPU V100 de 16 GB con aceleración especulativa, algo poco habitual en el ecosistema GGUF estándar. La licencia declarada es Apache-2.0, lo que facilita su uso comercial, aunque el runtime y las herramientas asociadas tienen su propio repositorio.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-32B), cuantización vectorial VTQ para GGUF |
| Parametros totales | 32B (según el nombre del modelo base; cifra no verificada en el repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | VTQ_T3 (FFN T3, atención T3P5, cabeza T4; ~12,46 GiB) y VTQ_T4 (~4,13 bpw, SQNR 22,3 dB; ~15,74 GiB); drafter DFlash en VTQ_T4; companion Qwen3-0.6B en VTQ_T4 |
| Idiomas soportados | No disponible (el autor menciona generación coherente en inglés y coreano; datos de idiomas en HF no disponibles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (VTQ 1.0 GGUF v3; librería `voltaxceed-dense`) |

## Arquitectura y entrenamiento

El modelo base es un Qwen3-32B denso (tercera generación de la familia Qwen3) que ha sido sometido a un proceso de *abliteration* para eliminar las direcciones de activación asociadas al rechazo, produciendo una variante "uncensored". Sobre esa base, el autor aplica cuantización vectorial VTQ 1.0 (sin calibración, en formato GGUF v3) usando su herramienta VTQ, y el resultado se ejecuta en el runtime VoltaXceed-Dense.

El paquete incorpora además un esquema de decodificación especulativa con dos drafters: un modelo DFlash de 5 capas y bloque 16 (~1,23 GiB) y un Qwen3-0.6B "companion" (~299 MiB) como drafters alternativos. La verificación especulativa se describe como lossless (sin pérdida), es decir, que el modelo grande valida los tokens propuestos y el resultado coincide con la decodificación autorregresiva. No hay información pública sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO en la información disponible; el proceso de abliteración es post-entrenamiento.

## Capacidades

- Generación de texto en inglés y coreano verificada en pruebas; capacidades multilingües amplias heredadas de Qwen3 (no documentadas en la card).
- Razonamiento y generación de código (el autor incluye benchmarks de código como búsqueda binaria y mapas hash).
- Decodificación especulativa con los drafters incluidos (DFlash y Qwen3-0.6B) para acelerar la generación.
- Comportamiento "uncensored" o abliterated: la variante elimina mecanismos de rechazo, lo que cambia el comportamiento ante peticiones sensibles.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y ejecución nativa en GPUs NVIDIA `sm_61..sm_121a` mediante los distintos forks del ecosistema Xceed.
- Funcionalidades heredadas de Qwen3 como etiquetas think para el modo de razonamiento (no documentadas explícitamente en esta card).

## Casos de uso

- Inferencia de un modelo de 32B en una única V100 de 16 GB: la cuantización T3 ocupa 12,46 GiB, cabe en la VRAM y permite ejecutar el modelo completo con el drafter DFlash añadido.
- Servicios de generación de código en batch: con la decodificación especulativa, el autor reporta hasta 184 tok/s en tests de código (búsqueda binaria) en V100 16GB; útil para pipelines de completado o generación de tests offline.
- Prototipado de aplicaciones con requisitos de seguridad laxos: al ser una variante abliterated, es adecuada para investigación sobre comportamiento de modelos sin filtros o generación de contenido que otros modelos rechazan.
- Investigación sobre cuantización: los dos niveles (T3 y T4) permiten estudiar el compromiso entre tamaño de pesos, calidad (SQNR 22,3 dB en T4) y velocidad en hardware Volta y posterior.
- Optimización de infraestructura de inferencia: el esquema DFlash + companion sirve como caso de estudio para implementar decodificación especulativa en producción con verificación lossless.
- Migración de modelos GGUF a motores CUDA nativos: los repositorios CUDAXceed y los forks (TuringXceed, AmpereXceed, AdaXceed, BlackwellXceed) documentan cómo ejecutar el formato en distintas generaciones de GPU, incluidas consumer.

## Benchmarks y rendimiento

El autor publica métricas propias bajo el estándar `sparkDash` (mejor de 3 pruebas) en V100 16GB:

| Configuracion | Suite | Temp | Throughput (tok/s) | Notas |
|---|---|---:|---:|---|
| VTQ_T3, AR puro | sparkDash EN Code | 0,0 | 33,88 | línea base, E[tau]=1,00 |
| VTQ_T3 + DFlash | sparkDash EN Structured (1→200) | 0,0 | 172,92 | E[tau]=8,79, lossless |
| VTQ_T3 + DFlash | sparkDash EN Code (binary_search) | 0,0 | 184,41 | E[tau]=9,44, lossless |
| VTQ_T3 + DFlash | sparkDash EN Prose (hash-map) | 0,0 | 65,89 | E[tau]=3,36, lossless |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible; las métricas anteriores son de rendimiento de inferencia en hardware concreto.

## Requisitos de hardware

- VRAM: ~12,46 GiB para VTQ_T3, ~15,74 GiB para VTQ_T4; añadir ~1,23 GiB (DFlash) o ~299 MiB (companion) si se usa decodificación especulativa, más overhead de contexto y KV cache (no cuantificado en la card).
- GPU recomendadas: V100 16GB (objetivo principal, `sm_70`), V100 32GB, RTX 3090 24GB; compatibles vía los forks con Turing (T4, 2080 Ti, Quadro RTX 6000/8000, `sm_75`), Ampere (A100, RTX 30, `sm_80/86`), Ada (RTX 40, L40S, `sm_89`) y Blackwell (`sm_120a/121a`).
- GPU consumer: sí, en RTX 3090/RTX 4090 y similares con 24 GB usando T3 o T4; en V100 16 GB el T3 es la opción que cabe ajustada.
- Despliegue: runtime propio VoltaXceed-Dense o el hub CUDAXceed y sus forks; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI. El tag `endpoints_compatible` sugiere soporte de endpoints, pero no se detalla.
- Latencia/throughput: en V100 16GB con T3, de 33,9 tok/s en decodificación autorregresiva a 65,9–184,4 tok/s con DFlash según la tarea (datos del autor); para T4 u otras GPUs no se reportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen3-32B-Uncensored-VTQ | 32B (denso) | No disponible | GGUF VTQ (T3/T4) + drafters | Apache-2.0 | HF, con runtime CUDAXceed/VoltaXceed |
| roslein/Qwen3-32B-abliterated (base) | 32B | No disponible | safetensors (presumible) | No disponible | HF |
| Qwen/Qwen3-32B (original) | 32B | No disponible en esta búsqueda | safetensors, GGUF | Apache-2.0 | HF |
| Qwen/Qwen3-0.6B (incluido como companion) | 0,6B | No disponible | GGUF VTQ | Apache-2.0 | HF |

Los datos de rendimiento comparativo con el Qwen3-32B original o con otras cuantizaciones (Q4_K_M de llama.cpp, etc.) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La variante abliterated elimina mecanismos de rechazo: puede generar contenido dañino, ilegal o sesgado y no es adecuada como asistente general sin filtros adicionales.
- Riesgo de alucinación no medido: no hay benchmarks de fidelidad ni evaluación de sesgos en la información disponible.
- La cuantización VTQ_T3 (~12,46 GiB) implica una pérdida de precisión no cuantificada; en T4 el autor reporta SQNR 22,3 dB, pero sin evaluación de calidad de tareas no se puede asegurar que sea equivalente al base.
- Compatibilidad limitada: depende de un ecosistema propio (VoltaXceed-Dense, VTQ, CUDAXceed) y no de motores estándar como llama.cpp o vLLM; el formato VTQ GGUF v3 puede no ser interoperable con herramientas GGUF convencionales.
- Contexto máximo, idiomas exactos, y detalles de entrenamiento no disponibles: no se puede planificar producción con contexto largo sin verificación propia.
- El author no es el desarrollador original del modelo (Qwen), y el repositorio tiene solo 1.839 descargas y 0 likes en el momento de la consulta, lo que reduce la madurez del soporte.
- La licencia Apache-2.0 del repositorio no necesariamente cubre el proceso de abliteración ni las obligaciones derivadas del modelo base; conviene revisar la licencia del Qwen3-32B original y del abliterated antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/VX-Qwen3-32B-Uncensored-VTQ
- Modelo base: https://huggingface.co/roslein/Qwen3-32B-abliterated
- Drafter DFlash: https://huggingface.co/AICP-Labs/qwen3-32b-dflash-en-zh
- Companion: https://huggingface.co/Qwen/Qwen3-0.6B
- Runtime CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Forks: https://github.com/wjsghk7664/TuringXceed-Dense · https://github.com/wjsghk7664/AmpereXceed-Dense · https://github.com/wjsghk7664/AdaXceed-Dense · https://github.com/wjsghk7664/BlackwellXceed-Dense
- Simulador y setup GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Sponsors: https://github.com/sponsors/wjsghk7664
