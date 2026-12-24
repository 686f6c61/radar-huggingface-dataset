# karwin7664/VX-Gemma-4-12B-it-VTQ

## Resumen

VX-Gemma-4-12B-it-VTQ es una conversión cuantizada en formato GGUF nativo del modelo instructivo google/gemma-4-12B-it, publicada por el usuario karwin7664 bajo la librería VoltaXceed-Dense (vxd). Se distribuye como un paquete listo para inferencia en GPU con CUDA, acompañado de un drafter de decodificación especulativa (z-lab/gemma4-12B-it-DFlash, 5 capas, bloque 16) que acelera la generación de forma verificada sin pérdida.

El paquete contiene dos variantes del modelo principal (VTQ_T4, ~4,13 bpw con SQNR 22,31 dB y 5,73 GiB; VTQ_T5, ~5,13 bpw con SQNR 28,37 dB y 7,12 GiB) más el drafter especulativo de 358 MiB. El modelo base tiene 11.907.350.320 parámetros y una arquitectura densa tipo transformer, con un tamaño de repositorio total de 14,2 GB.

Su relevancia radica en ofrecer ejecución en GPUs de consumo o de gama数据中心 con VRAM limitada (12-16 GB), alcanzando velocidades de 130-434 tok/s con decodificación especulativa en una V100 16GB, frente a 72,51 tok/s en modo autorregresivo puro. Es relevante para desarrolladores que quieren desplegar un modelo de ~12B de alta calidad en hardware modesto sin renunciar a verificabilidad y sin reentrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa tipo transformer (modelo base google/gemma-4-12B-it); libreria voltaxceed-dense (vxd) |
| Parametros totales | 11.907.350.320 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configuracion verificada en el quick start con `--ctx 32768`) |
| Tipos de cuantizacion | VTQ_T4 (~4,13 bpw, SQNR 22,31 dB) y VTQ_T5 (~5,13 bpw, SQNR 28,37 dB); formato GGUF nativo |
| Idiomas soportados | Ingles y coreano verificados end-to-end en GPU (segun el autor); lista oficial no disponible |
| Licencia | gemma |
| Formato de pesos | GGUF (voltaxceed-dense); tambien incluye drafter GGUF DFlash |
| Drafter especulativo | z-lab/gemma4-12B-it-DFlash, 5 capas, bloque 16, VTQ_T4 (358 MiB) |
| Integridad | Checksums en SHA256SUMS.txt |

## Arquitectura y entrenamiento

El modelo es una version cuantizada del modelo base google/gemma-4-12B-it, que es un transformer denso de 11.907.350.320 parametros y caracter instructivo (it). La cuantizacion VTQ (VoltaXceed) se aplica directamente sobre los pesos y produce ficheros GGUF con precisiones de aproximadamente 4,13 y 5,13 bits por peso. La model card no proporciona informacion sobre dataset de entrenamiento, numero de tokens, composicion o procesos de alineamiento (RLHF, DPO) del modelo base.

La innovacion tecnica destacable es la integracion de un drafter de decodificacion especulativa DFlash de 5 capas y bloque 16, empaquetado junto al modelo principal. El autor reporta verificacion "lossless" (sin perdida) de la decodificacion especulativa sobre silicio real, con factores de aceleracion E[tau] de hasta 10,20 en tareas estructuradas. La libreria vxd expone un servidor (`vxd serve`) compatible con endpoints, con parametros de modelo, drafter, contexto y puerto.

## Capacidades

- Generacion de texto en ingles y coreano (verificadas end-to-end en GPU segun el autor).
- Generacion de codigo, con casos reportados sobre suites de codigo (binary_search, etc.).
- Generacion estructurada (JSON libre, salidas estructuradas) con alto E[tau].
- Texto en prosa (hash-map y similares).
- Decodificacion especulativa sin perdida mediante drafter bundlado.
- Inferencia en CUDA sobre GPU fisica, con contexto configurable hasta 32.768 tokens.
- Ejecucion en modo autorregresivo puro o con drafter especulativo, segun configuracion.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo de ~12B en GPU de 12-16 GB: la variante VTQ_T4 (5,73 GiB) cabe completa en VRAM junto al drafter (358 MiB) y una KV cache de 32K, permitiendo ejecutar sin offload a CPU.
- Aceleracion de inferencia en entornos de produccion con latencia estricta: con DFlash se obtienen hasta 434 tok/s en tareas estructuradas en una V100 16GB, frente a 72,51 tok/s sin drafter, lo que reduce coste por token.
- Generacion de codigo asistida: el modelo ha sido validado en suites de codigo (binary_search, etc.) con E[tau] de 8,50 y 358,98 tok/s a temperatura 0, adecuado para asistentes de programacion o autocompletado.
- Generacion estructurada de JSON en APIs: el rendimiento de 220,85 tok/s (E[tau]=5,20) en JSON libre a temperatura 0 lo hace apto para backends que devuelven respuestas estructuradas.
- Atencion en ingles y coreano: la verificacion E2E en ambos idiomas permite usarlo en aplicaciones bilingues de generacion de texto en esas dos lenguas (no hay lista oficial de idiomas adicionales).
- Evaluacion e investigacion en cuantizacion: los ficheros VTQ_T4 y VTQ_T5 con sus valores SQNR documentados (22,31 dB y 28,37 dB) sirven para comparar calidad frente a tamano en pipelines de research.
- Inferencia local asistida en estaciones con una unica GPU (p. ej. V100 16GB): el comando `vxd serve` con `--ctx 32768` ofrece un servidor listo para integrar en clientes HTTP compatibles con endpoints.

## Benchmarks y rendimiento

| Configuracion | Suite | Temp | Tokens/s | E[tau] / notas |
|---|---|---:|---:|---|
| V100 16GB, VTQ_T4 (AR puro) | sparkDash EN Code | 0.0 | 72,51 | 1,00 (baseline) |
| V100 16GB, VTQ_T4 + DFlash | sparkDash EN Structured (1->200) | 0.0 | 434,05 | 10,20, lossless |
| V100 16GB, VTQ_T4 + DFlash | sparkDash EN Code (binary_search) | 0.0 | 358,98 | 8,50, lossless |
| V100 16GB, VTQ_T4 + DFlash | sparkDash EN Prose (hash-map) | 0.0 | 133,25 | 3,11, lossless |
| V100 16GB, VTQ_T4 + DFlash | sparkDash EN Free JSON | 0.0 | 220,85 | 5,20, lossless |
| V100 16GB, VTQ_T4 + DFlash | sparkDash-KO Structured | 0.0 | 430,72 | 10,20, lossless |
| V100 16GB, VTQ_T4 + DFlash | sparkDash-KO Code | 0.0 | 314,10 | 7,50, lossless |
| V100 16GB, VTQ_T4 + DFlash | sparkDash-KO Prose (hash-map) | 0.0 | 84,82 | 2,01, lossless |
| V100 16GB, VTQ_T4 + DFlash | sparkDash EN Code | 0.7 | 140,92 | 8,23, lossless |
| V100 16GB, VTQ_T4 + DFlash | sparkDash EN Prose | 0.7 | 55,21 | 2,80, lossless |
| V100 16GB, VTQ_T5 + DFlash | sparkDash EN Code | 0.0 | 267,38 | 8,79, lossless |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: VTQ_T4 (5,73 GiB) y VTQ_T5 (7,12 GiB) para los pesos; el drafter DFlash ocupa 358 MiB (total ~597 MiB de VRAM con overhead, segun la model card).
- GPU verificadas: NVIDIA V100 16GB, ejecutando VTQ_T4 + DFlash + 32K KV cache al 100% en VRAM.
- GPU recomendadas: V100 16GB (verificada); gama consumer con 12 GB o mas de VRAM segun la model card (12GB+ GPU).
- Opciones de despliegue: servidor incluido en la libreria vxd (`vxd serve --model ... --drafter ... --ctx 32768 --port 8080`).
- Latencia/throughput: 72,51 tok/s AR puro y hasta 434,05 tok/s con DFlash en V100 16GB, temperatura 0, segun la model card.
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| VX-Gemma-4-12B-it-VTQ (este) | 11.907.350.320 | 32.768 (verificado) | gemma | Hugging Face (karwin7664) | Cuantizado VTQ, drafter DFlash incluido |
| google/gemma-4-12B-it (modelo base) | 12B (aprox.) | no disponible | gemma | Hugging Face astronomica | Modelo original sin cuantizar; sin drafter |
| z-lab/gemma4-12B-it-DFlash | 5 capas (drafter) | no disponible | no disponible | Hugging Face (z-lab) | Drafter especulativo, no modelo completo |

No se dispone de datos de benchmark comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia gemma: existen restricciones y condiciones de uso comercial segun los terminos de la licencia Gemma; es imprescindible revisarlos antes de produccion.
- Alucinacion: no hay evaluacion de fidelidad ni de tasas de alucinacion en la informacion disponible.
- Sesgos: no se reporta analisis de sesgos en la model card.
- Idiomas: solo ingles y coreano estan verificados por el autor; el soporte y calidad en otros idiomas no esta documentado.
- Contexto: la longitud de 32.768 tokens se ha configurado mediante `--ctx` en la demo; no se especifica el maximo oficial del modelo base.
- Rendimiento dependiente de la tasa de aceptacion del drafter: con temperatura 0,7 el throughput baja notablemente (140,92 tok/s en code EN frente a 358,98 a 0,0), asi que la aceleracion especulativa se reduce a temperaturas mayores.
- Requisitos de la libreria: los ficheros estan en formato GGUF con esquema voltaxceed-dense; no se confirma compatibilidad con runtimes GGUF estandar (llama.cpp, Ollama), lo que puede limitar la portabilidad.
- Verificacion de integridad: el autor recomienda comprobar SHA256SUMS.txt antes de usar; no hay auditoria externa.
- Procedencia: es un repositorio de tercero (karwin7664) sobre un modelo de Google, no la publicacion oficial; conviene validar calidad en el caso de uso concreto.
- Datos de entrenamiento del modelo base: no disponibles, lo que limita el analisis de sesgos y de composicion de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Gemma-4-12B-it-VTQ
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Drafter especulativo: https://huggingface.co/z-lab/gemma4-12B-it-DFlash
- Repositorio VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
