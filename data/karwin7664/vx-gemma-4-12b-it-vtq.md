# karwin7664/VX-Gemma-4-12B-it-VTQ

## Resumen

VX-Gemma-4-12B-it-VTQ es una distribucion de pesos cuantizados en formato GGUF del modelo google/gemma-4-12B-it, publicado por el usuario karwin7664 bajo el runtime propietario VoltaXceed-Dense (libreria `voltaxceed-dense`, CLI `vxd`). El modelo base cuenta con 11.907.350.320 parametros (aproximadamente 12B) y la conversion se ha realizado directamente desde los pesos oficiales de Gemma 4 12B IT. El repositorio incluye tambien un drafter de decodificacion especulativa (z-lab/gemma4-12B-it-DFlash, 5 capas, bloque 16) que permite acelerar la generacion sin perdida de calidad.

La propuesta de valor es el despliegue en GPUs de gama media y profesional (por ejemplo, una V100 de 16 GB o tarjetas de 12 GB o mas) con cuantizacion VTQ a ~4,13 y ~5,13 bits por peso, manteniendo el contexto de 32K tokens en VRAM completa. El autor reporta benchmarks en hardware fisico con throughput que pasa de 72,51 tok/s en autoregresivo puro a 434,05 tok/s con decodificacion especulativa en prompts estructurados.

Su relevancia actual es doble: por un lado, ofrece una via de ejecucion de un modelo de 12B en GPUs sin soporte nativo de bf16 optimizado como la V100; por otro, demuestra un flujo de cuantizacion con verificacion de integridad (SHA256SUMS) y metricas de SQNR. La contrapartida es que depende de un runtime no estandar y que el modelo base pertenece a una generacion de Gemma cuya documentacion publica no se detalla en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dense (transformer) segun tag `voltaxceed-dense`; detalles internos no disponibles |
| Parametros totales | 11.907.350.320 (~12B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada `--ctx 32768`) |
| Tipos de cuantizacion | VTQ_T4 (~4,13 bpw, SQNR 22,31 dB), VTQ_T5 (~5,13 bpw, SQNR 28,37 dB), drafter DFlash en VTQ_T4 |
| Idiomas soportados | Ingles y coreano verificados en pruebas E2E; lista oficial de idiomas no disponible |
| Licencia | Gemma (terminos de licencia de Google) |
| Formato de pesos | GGUF (variantes VTQ_T4 y VTQ_T5), mas drafter GGUF |

Ficheros incluidos:

| Fichero | Formato / precision | Tamano | GPU recomendada |
|---|---|---|---|
| `gemma4_12b_it_vtq_t4.gguf` | VTQ_T4 (~4,13 bpw, SQNR 22,31 dB) | 5,73 GiB | 1x V100 16GB / GPU de 12GB+ (VRAM completa + DFlash + KV de 32K) |
| `gemma4_12b_it_vtq_t5.gguf` | VTQ_T5 (~5,13 bpw, SQNR 28,37 dB) | 7,12 GiB | 1x V100 16GB / GPU de 12GB+ (casi sin perdida, VRAM completa + DFlash) |
| `gemma4_12b_it_dflash_vtq_t4.gguf` | DFlash 5L B=16, VTQ_T4 (SQNR 22,32 dB) | 358 MiB | Drafter especulativo incluido (~597 MiB de VRAM total) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-12B-it, un transformer denso de aproximadamente 12B parametros en su variante instruction-tuned. Esta distribucion no reentrena el modelo: aplica cuantizacion VTQ (VoltaXceed Transformer Quantization) sobre los pesos oficiales y los empaqueta en GGUF para el runtime `vxd`. El tag `voltaxceed-dense` indica que el runtime esta orientado a modelos densos; no se dispone de informacion sobre atencion lineal, capas hibridas ni otras innovaciones arquitectonicas del base.

La innovacion tecnica destacable es la decodificacion especulativa con un drafter DFlash de 5 capas y bloque 16, entrenado o derivado por z-lab a partir del propio Gemma 4 12B IT. El autor reporta verificacion sin perdida (lossless) de la decodificacion especulativa en hardware fisico, con factores de aceptacion E[tau] entre 2,01 y 10,20 segun el tipo de prompt, y checksums SHA256 de todos los artefactos. No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni si el base uso RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y coreano (verificados en pruebas E2E del autor); otros idiomas no documentados.
- Generacion de codigo, con pruebas especificas en prompts de `binary_search` y estructurados tipo JSON.
- Generacion de prosa y respuestas libres (prompts de tipo `hash-map` en los benchmarks).
- Cumplimiento de instrucciones (variante IT del base).
- Decodificacion especulativa integrada mediante el drafter DFlash incluido, con verificacion sin perdida.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Servicio de chat o asistencia en ingles y coreano sobre una unica V100 16GB: el modelo cabe completo en VRAM en VTQ_T4 (5,73 GiB) con KV de 32K y el drafter, lo que permite atender conversaciones multi-turno con contexto largo sin offloading a CPU.
- Generacion de codigo en pipelines internos: los benchmarks del autor muestran 358,98 tok/s en prompts de codigo con DFlash a temperatura 0, adecuado para autocompletado o generacion de funciones en herramientas de desarrollo.
- Generacion estructurada (JSON) en backend de APIs: la configuracion VTQ_T4 + DFlash alcanza 220,85 tok/s en prompts de JSON libre, util para extraccion de campos o respuestas con esquema fijo.
- Prototipado de agentes con contexto de 32K: la ventana de 32.768 tokens permite incluir historial largo o documentos extensos en prompts de razonamiento multi-paso, aunque el soporte de tool calling no esta documentado.
- Despliegue en infraestructura legacy con V100: es uno de los pocos caminos documentados para ejecutar un modelo de 12B cuantizado con decodificacion especulativa en GPUs Volta, que no tienen soporte nativo de bf16.
- Evaluacion de tecnicas de cuantizacion: los ficheros VTQ_T4 y VTQ_T5 con SQNR reportado (22,31 dB y 28,37 dB) sirven para comparar degradacion de calidad frente a precision completa en tareas de codigo y prosa.
- Servicio de generacion de texto en produccion con latencia controlada: la combinacion de cuantizacion agresiva y drafter permite throughput de tres cifras en tok/s sobre una sola GPU, reduciendo coste por token frente a despliegues en A100/H100.

## Benchmarks y rendimiento

Resultados reportados por el autor en V100 16GB, suite `sparkDash` (EN y KO), mejor de 3 ejecuciones, temperatura indicada:

| Configuracion | Suite | Temp | Throughput (tok/s) | E[tau] / notas |
|---|---|---|---|---|
| V100 16GB, VTQ_T4 (AR puro) | sparkDash EN Code | 0,0 | 72,51 | 1,00 (baseline) |
| V100 16GB, VTQ_T4 + DFlash | sparkDash EN Structured (1->200) | 0,0 | 434,05 | E[tau]=10,20, lossless |
| V100 16GB, VTQ_T4 + DFlash | sparkDash EN Code (binary_search) | 0,0 | 358,98 | E[tau]=8,50, lossless |
| V100 16GB, VTQ_T4 + DFlash | sparkDash EN Prose (hash-map) | 0,0 | 133,25 | E[tau]=3,11, lossless |
| V100 16GB, VTQ_T4 + DFlash | sparkDash EN Free JSON | 0,0 | 220,85 | E[tau]=5,20, lossless |
| V100 16GB, VTQ_T4 + DFlash | sparkDash-KO Structured | 0,0 | 430,72 | E[tau]=10,20, lossless |
| V100 16GB, VTQ_T4 + DFlash | sparkDash-KO Code | 0,0 | 314,10 | E[tau]=7,50, lossless |
| V100 16GB, VTQ_T4 + DFlash | sparkDash-KO Prose (hash-map) | 0,0 | 84,82 | E[tau]=2,01, lossless |
| V100 16GB, VTQ_T4 + DFlash | sparkDash EN Code | 0,7 | 140,92 | E[tau]=8,23, lossless |
| V100 16GB, VTQ_T4 + DFlash | sparkDash EN Prose | 0,7 | 55,21 | E[tau]=2,80, lossless |
| V100 16GB, VTQ_T5 + DFlash | sparkDash EN Code | 0,0 | 267,38 | E[tau]=8,79, lossless |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores miden throughput de inferencia, no calidad de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,73 GiB para VTQ_T4 y 7,12 GiB para VTQ_T5 en pesos, mas KV cache para 32K tokens y ~597 MiB adicionales si se usa el drafter DFlash.
- GPU recomendadas segun el autor: 1x V100 16GB o cualquier GPU con 12 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas (por ejemplo RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090) en VTQ_T4; en VTQ_T5 conviene 16 GB o mas para dejar margen al KV cache y al drafter.
- Opciones de despliegue: runtime VoltaXceed-Dense (`vxd serve --model ... --drafter ... --ctx 32768 --port 8080`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato VTQ es especifico del runtime.
- Latencia y throughput estimados: segun los benchmarks del autor en V100 16GB, 72,51 tok/s en autoregresivo puro y entre 55,21 y 434,05 tok/s con DFlash segun tipo de prompt y temperatura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| VX-Gemma-4-12B-it-VTQ | ~12B | 32.768 | GGUF VTQ_T4/T5, runtime `vxd` | Gemma | Incluye drafter DFlash; verificacion en V100 |
| google/gemma-4-12B-it (base oficial) | ~12B | no disponible en la informacion | Pesos originales (formato no disponible) | Gemma | Modelo de referencia; sin cuantizacion VTQ |
| z-lab/gemma4-12B-it-DFlash | no disponible | no disponible | Drafter especulativo | no disponible | Usado como drafter en esta distribucion |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes (por ejemplo, Llama o Qwen de tamano similar) en parametros, contexto, rendimiento y licencia, por lo que esa comparativa se marca como no disponible.

## Limitaciones y advertencias

- Dependencia de runtime propietario: los pesos VTQ solo se ejecutan con VoltaXceed-Dense (`vxd`); no hay evidencia de compatibilidad con llama.cpp, vLLM u otros motores GGUF estandar.
- Modelo base de generacion no documentada en la informacion disponible: no hay datos sobre tokens de entrenamiento, dataset ni alineacion, lo que dificulta evaluar sesgos y riesgos.
- Idiomas: solo ingles y coreano verificados; el rendimiento en castellano no esta documentado.
- Cuantizacion agresiva en VTQ_T4 (~4,13 bpw, SQNR 22,31 dB): puede degradar tareas sensibles a precision; VTQ_T5 (~5,13 bpw, SQNR 28,37 dB) es la opcion recomendada si la VRAM lo permite.
- Riesgo de alucinacion: inherente a modelos de 12B; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google; es necesario revisar las restricciones de uso aceptable antes de desplegar en produccion.
- Repositorio con 0 descargas y 0 likes: no hay validacion independiente de la comunidad ni de terceros sobre la calidad de la cuantizacion.
- Los benchmarks reportados son del autor y miden throughput, no calidad de tarea; no sustituyen a evaluaciones academicas.
- Contexto de 32K anunciado en la configuracion recomendada: no se documenta si el base soporta ventanas mayores ni como se comporta la atencion en el limite.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/VX-Gemma-4-12B-it-VTQ
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Drafter especulativo: https://huggingface.co/z-lab/gemma4-12B-it-DFlash
- Runtime VoltaXceed-Dense: https://github.com/karwin7664/VoltaXceed-Dense
