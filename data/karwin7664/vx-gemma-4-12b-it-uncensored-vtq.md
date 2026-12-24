# karwin7664/VX-Gemma-4-12B-it-Uncensored-VTQ

## Resumen

VX-Gemma-4-12B-it-Uncensored-VTQ es una distribucion de pesos cuantizados en formato GGUF del modelo huihui-ai/Huihui-gemma-4-12B-it-abliterated, una variante "uncensored" (abliterated) de Gemma 4 12B Instruct. Lo publica el usuario karwin7664 el 21 de diciembre de 2026 y esta empaquetado especificamente para el runtime VoltaXceed-Dense (`vxd`), con soporte nativo de decodificacion especulativa mediante un drafter DFlash de 5 capas y bloque 16 incluido en el repositorio.

El modelo cuenta con 11.907.350.320 parametros (unos 11,9 mil millones), arquitectura densa y un repositorio de 14,2 GB que contiene dos variantes de cuantizacion (VTQ_T4 a ~4,13 bits por peso y VTQ_T5 a ~5,13 bits por peso) mas el drafter. Su relevancia practica reside en que permite ejecutar un modelo de ~12B con contexto de 32K en GPU de 12-16 GB de VRAM, con velocidades verificadas de hasta 490 tok/s en una V100 16GB combinando el drafter especulativo con verificacion sin perdida.

La ficha se limita a los datos publicados en el repositorio y la model card; no hay informacion sobre composicion del dataset, benchmarks academicos estandar ni idiomas oficialmente declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4 12B IT, base abliterated); runtime VoltaXceed-Dense |
| Parametros totales | 11.907.350.320 (~11,9B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (configuracion verificada con `--ctx 32768`) |
| Tipos de cuantizacion | VTQ_T4 (~4,13 bpw, SQNR 22,31 dB) y VTQ_T5 (~5,13 bpw, SQNR 28,37 dB); drafter DFlash en VTQ_T4 (SQNR 22,32 dB) |
| Idiomas soportados | no disponibles oficialmente; la model card reporta generacion verificada en ingles (EN) y coreano (KO) |
| Licencia | gemma |
| Formato de pesos | GGUF (cuantizacion nativa, no derivada de un paso de conversion posterior) |

## Arquitectura y entrenamiento

El modelo base es una variante abliterated de Gemma 4 12B Instruct: se parte del modelo instruct de Google y se aplica una tecnica de "abliteration" (eliminacion de direcciones de rechazo en los pesos) que suaviza los mecanismos de negativa del modelo. Sobre esa base, el repositorio distribuye pesos convertidos directamente a cuantizacion nativa VTQ para el runtime VoltaXceed-Dense, con dos niveles de precision (T4 y T5) que equilibran tamano de archivo y fidelidad reconstruida (SQNR medida de 22,31 y 28,37 dB respectivamente).

La innovacion tecnica principal es el empaquetado con decodificacion especulativa: se incluye un drafter DFlash (`z-lab/gemma4-12B-it-DFlash`) de 5 capas con bloque 16, que ocupa 358 MiB y unos 597 MiB de VRAM en total. La verificacion especulativa se describe como "lossless" (sin perdida de calidad respecto a la generacion autorregresiva pura), con factores de aceleracion E[τ] de entre 2,02 y 11,59 segun el tipo de tarea. No se dispone de informacion sobre volumen de datos de entrenamiento, composicion del dataset ni procesos de RLHF/DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano (verificado en hardware real; otros idiomas no documentados).
- Decodificacion especulativa integrada mediante drafter DFlash de 5 capas con verificacion lossless.
- Respuestas "sin censura" (capa de rechazo atenuada por abliteration), pensada para casos de uso donde el modelo instruct original bloquea peticiones.
- Generacion de codigo y estructuras JSON: las pruebas del autor cubren suites de codigo (`binary_search`), JSON libre y tareas estructuradas.
- Razonamiento multi-paso operativo: los E[τ] mas altos (10,20 en structured EN, 11,59 en structured KO) indican alta predecibilidad del drafter en tareas estructuradas.
- Serving compatible con API HTTP local (`vxd serve --port 8080`).
- No se documenta soporte de vision, audio, tool calling ni function calling.

## Casos de uso

- Inferencia en hardware legacy: el archivo VTQ_T4 (5,73 GiB) permite ejecutar un modelo 12B en V100 16GB o GPU de 12 GB con contexto completo de 32K y drafter especulativo, escenario donde otros formatos de 12B no caben o requieren offloading.
- Generacion de codigo acelerada en servidores V100: con `sparkDash EN Code` el throughput pasa de 73,18 tok/s (autoregresivo) a 326,27 tok/s en temp 0,0 y 192,79 tok/s con VTQ_T5, lo que lo hace viable para completado de codigo o generacion de tests en entornos sin GPU modernas.
- Produccion de JSON estructurado y salidas deterministas: los 436,39 tok/s en structured EN y 278,45 tok/s en JSON libre a temperatura 0 lo hacen adecuado para pipelines ETL o generacion de respuestas con esquema fijo.
- Despliegue self-hosted con API compatible: el modo `vxd serve` expone HTTP en puerto 8080, integrable en aplicaciones locales sin dependencias de servicios en la nube.
- Casos de uso con menos restricciones de contenido: tareas de redaccion creativa, investigacion sobre alineacion o evaluaciones donde la censura del instruct base resulta un obstaculo, asumiendo la licencia gemma.
- Evaluacion de decodificacion especulativa: el repositorio publica curvas E[τ] por tipo de tarea y precision (T4/T5) en EN y KO, util para investigadores que comparan estrategias de speculative decoding en GPU antiguas.
- Generacion bilingue EN/KO: documentado como coherente en ambas lenguas en pruebas end-to-end; apto para aplicaciones localizadas que cubran ingles y coreano.

## Benchmarks y rendimiento

No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica mediciones propias de throughput en V100 16GB con sus suites `sparkDash` EN y `sparkDash-KO` (best-of-3):

| Configuracion | Suite | Temp | Tok/s | E[tau] / notas |
|---|---|---|---|---|
| V100 16GB · VTQ_T4 (AR puro) | sparkDash EN Code | 0,0 | 73,18 | 1,00 (baseline) |
| V100 16GB · VTQ_T4 + DFlash | sparkDash EN Structured | 0,0 | 436,39 | E[t]=10,20 lossless |
| V100 16GB · VTQ_T4 + DFlash | sparkDash EN Code | 0,0 | 326,27 | E[t]=7,73 lossless |
| V100 16GB · VTQ_T4 + DFlash | sparkDash EN Prose | 0,0 | 130,61 | E[t]=3,07 lossless |
| V100 16GB · VTQ_T4 + DFlash | sparkDash EN Free JSON | 0,0 | 278,45 | E[t]=6,54 lossless |
| V100 16GB · VTQ_T4 + DFlash | sparkDash-KO Structured | 0,0 | 490,60 | E[t]=11,59 lossless |
| V100 16GB · VTQ_T4 + DFlash | sparkDash-KO Code | 0,0 | 311,25 | E[t]=7,50 lossless |
| V100 16GB · VTQ_T4 + DFlash | sparkDash-KO Prose | 0,0 | 85,72 | E[t]=2,02 lossless |
| V100 16GB · VTQ_T4 + DFlash | sparkDash EN Code | 0,7 | 131,52 | E[t]=7,73 lossless |
| V100 16GB · VTQ_T4 + DFlash | sparkDash EN Prose | 0,7 | 56,29 | E[t]=2,83 lossless |
| V100 16GB · VTQ_T5 + DFlash | sparkDash EN Code | 0,0 | 192,79 | E[t]=6,38 lossless |

No se aporta informacion sobre calidad de tarea (exactitud en benchmark) ni sobre SQNR comparada con un modelo original en fp16 mas alla de las cifras indicadas.

## Requisitos de hardware

- VRAM para VTQ_T4 (5,73 GiB): 12 GB o mas recomendado por el autor; 100% en VRAM incluyendo drafter DFlash y KV de 32K.
- VRAM para VTQ_T5 (7,12 GiB): 12 GB o mas; variante near-lossless.
- Drafter DFlash adicional: 358 MiB de archivo, ~597 MiB de VRAM total.
- Tamano completo del repositorio: 14,2 GB (incluye todos los archivos).
- GPU recomendadas por el autor: V100 16GB (verificada en placas reales). No son validas para este runtime otras opciones como A100/H100 o consumer sin runtime `vxd`, ya que solo se documentan resultados en V100.
- Cabe en GPU consumer de 12GB+ (por tamano de checkpoint) segun el propio texto, aunque no se aportan mediciones concretas en consumer.
- Opciones de despliegue: exclusivamente el runtime VoltaXceed-Dense (`vxd`). No se documenta soporte en vLLM, llama.cpp, Ollama o TGI, aunque al ser GGUF la interoperabilidad no se garantiza por el autor.
- Throughput verificado en V100 16GB: entre 56,29 y 490,60 tok/s segun la tarea y configuracion; baseline autoregresiva de 73,18 tok/s en codigo EN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Gemma-4-12B-it-Uncensored-VTQ | ~11,9B | 32.768 | Hasta 490,60 tok/s en V100 16GB (speculative, EN/KO) | gemma | Hugging Face |
| huihui-ai/Huihui-gemma-4-12B-it-abliterated | ~12B | no disponible | no disponible | gemma (hereda) | Hugging Face |
| z-lab/gemma4-12B-it-DFlash (drafter) | 5 capas | no aplica | no aplica | no disponible | Hugging Face |
| Gemma 4 12B IT (original) | ~12B | no disponible en esta ficha | no disponible | gemma | Google |

Nota: no se dispone de resultados de calidad ni de benchmarks academicos para ninguno de los comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es una variante abliterated: el comportamiento de rechazo esta atenuado, lo que incrementa el riesgo de generar contenido que el instruct base bloquearia. No apto tal cual para productos expuestos a usuarios finales sin moderacion adicional.
- Riesgo de alucinacion propio de modelos de ~12B y agravado por la cuantizacion: TT4 tiene SQNR 22,31 dB, lo que implica degradacion perceptible en tareas sensibles a fidelidad; para produccion se recomienda TT5 (SQNR 28,37 dB).
- La licencia gemma impone condiciones adicionales de uso (aceptacion de terminos, restricciones detalladas en el texto oficial). Uso comercial sujeto a dicha licencia.
- Solo se verifican EN y KO en la model card. Cualquier otro idioma no debe asumirse.
- Contexto 32.768 solo en la configuracion demostrada con `vxd`; otros runtimes pueden no respetar ese limite.
- Dependencia del runtime VoltaXceed-Dense: el repositorio no documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI. Si `vxd` no esta disponible, los archivos pueden no cargar, pese a ser GGUF.
- Las mediciones son del propio autor, con sus suites `sparkDash`, best-of-3, en una sola GPU (V100 16GB). No hay validacion independiente.
- 0 likes en el repositorio y autor individual; proyecto con comunidad muy reducida, lo que incrementa el riesgo de mantencion o de errores no detectados.
- No se documenta soporte de tool calling ni function calling, util en aplicaciones agenticas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/VX-Gemma-4-12B-it-Uncensored-VTQ
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-abliterated
- Drafter speculative: https://huggingface.co/z-lab/gemma4-12B-it-DFlash
- Runtime VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
