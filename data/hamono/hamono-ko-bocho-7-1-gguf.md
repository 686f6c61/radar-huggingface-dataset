# hamono/Hamono-Ko-bocho-7.1-GGUF

## Resumen

Hamono Ko-bocho 7.1 es una familia de modelos pequenos para asistentes locales, publicada por el usuario hamono como research preview. No es un modelo unico, sino dos adaptaciones distintas sobre bases diferentes: Ko-bocho 4B, construido sobre Haki0x/Fonzie0.2-4B con arquitectura hibrida Gated DeltaNet mas atencion completa de 32 capas, y Ko-bocho Lite 2.5B, construido sobre openbmb/MiniCPM5-2B con 42 capas. Ambos publicados en formato GGUF con escalera de cuantizacion y adaptadores LoRA fusionados.

El objetivo declarado es el uso en OpenClaw y tareas de homelab: asistencia conversacional con uso de herramientas, disciplina de pausa y cancelacion ante aprobaciones pendientes, y lectura opcional de imagenes de terminal o capturas. La relevancia practica es que ofrece inferencia local en CPU y GPU de consumo, con la variante 4B en Q4 ocupando 2,55 GiB y la Lite en Q5 ocupando 1,68 GiB.

El entrenamiento combina SFT sintetizado de cinco familias de profesores (1.131 ejemplos) con 692 pares ORPO de "Restraint" disenados para evitar aclaraciones no solicitadas y resolver cancelaciones. El 4B tiene vision opcional mediante un sidecar mmproj F16 de 641,3 MiB, sin cargar ese coste de VRAM por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ko-bocho 4B: hibrida Gated DeltaNet + atencion completa, 32 capas. Ko-bocho Lite 2.5B: MiniCPM5-2B, 42 capas |
| Parametros totales | 4B y 2,5B segun variante (recuento no verificado en la informacion disponible) |
| Parametros activos | No disponible (no se indica arquitectura MoE) |
| Longitud de contexto | No disponible (los benchmarks se ejecutaron con 16K y KV en q8_0) |
| Tipos de cuantizacion | Q4_K_M (4,95 bpw en Lite y 5,19 bpw en 4B), Q5_K_M (5,73 y 5,86 bpw), Q6_K (6,57 bpw), Q8_0 (8,51 bpw), BF16 de referencia (16,00 bpw) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, safetensors, adaptadores PEFT LoRA |

## Arquitectura y entrenamiento

Ko-bocho 4B deriva de Haki0x/Fonzie0.2-4B, un modelo Qwen3_5ForConditionalGeneration de 32 capas con atencion lineal Gated DeltaNet combinada con atencion completa. Ko-bocho Lite 2.5B deriva de openbmb/MiniCPM5-2B con 42 capas. La tecnica destacada es el congelamiento quirurgico de capas verificado mediante delta de pesos: en el 4B quedan congeladas las capas L0-L4 con delta 0,0000 y se adaptan 27 capas medias y tardias con LoRA pura sobre 298 tensores, con el pico de delta en la capa final de politica L31 (norma de Frobenius 0,3920). En la Lite quedan congeladas L0-L5 y se adaptan 36 capas sobre 504 tensores, con pico en L36 (0,8395).

El ajuste se realizo en dos fases: SFT con 1.131 ejemplos sintetizados de un consejo de cinco profesores y posterior ORPO con 692 pares, 225 de ellos especificos de "Restraint" centrados en aclaracion de ambiguedad no solicitada, seguimientos en el turno 2, disciplina de pausa y cancelacion en estado approval-pending y controles negativos directos. Como el LoRA del 4B solo adapta las capas de texto, el codificador visual de la base permanece intacto y se expone como sidecar opcional mmproj F16. Las cuantizaciones se calibraron con imatrix Q8_0 sobre trayectorias sinteticas de Linux, SSH y herramientas para OpenClaw, y cada archivo indica su bpw medido.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de multiple turno.
- Uso de herramientas y function calling, con disciplina declarada de pausa y cancelacion en acciones que requieren aprobacion.
- Razonamiento de varios pasos orientado a agentes y flujos tipo asistente de homelab.
- Vision opcional en el 4B mediante `--mmproj` para lectura de capturas de pantalla e imagenes de terminal; requiere cargar el sidecar F16 de 641,3 MiB.
- Comportamiento afinado para pedir aclaracion de forma controlada y no proponer acciones no pedidas.
- Compatible con endpoints y con `llama.cpp`, ademas de demo en navegador para la variante Lite.

## Casos de uso

- Asistencia de operaciones en homelab: el modelo puede responder a consultas de estado, proponer comandos y pausar la ejecucion cuando una accion esta pendiente de aprobacion, gracias al entrenamiento ORPO sobre estado approval-pending.
- Automatizacion de OpenClaw con herramientas: las cuantizaciones se calibraron sobre trayectorias sinteticas de Linux, SSH y herramientas, por lo que encajan en flujos con function calling y ejecucion de comandos controlada.
- Interpretacion de capturas y salida de terminal: la variante 4B con mmproj permite describir errores de compilacion o salida de comandos desde una imagen sin cargar el codificador salvo que se pida.
- Asistentes en portatiles de poca RAM y en navegador: la Lite 2.5B en Q4 ocupa 1,45 GiB y se destina expresamente a wllama y equipos de baja memoria.
- Investigacion sobre tecnicas de ajuste: los adaptadores PEFT de 46 MiB (4B) y 83 MiB (Lite) y la escalera BF16 permiten reproducir el ajuste y re-cuantizar a EXL2, EXL3 o MLX.
- Documentacion de fallos y reproduccion de incidentes: el proyecto solicita reproducciones con datos ficticios para depurar casos en los que el modelo no respeta una cancelacion, lo que lo hace util como banco de pruebas de robustez de agentes.
- Despliegue en Google Colab: la etiqueta google-colab y las variantes cuantizadas permiten ejecutar el modelo en entornos sin GPU dedicada.

## Benchmarks y rendimiento

Resultados internos sobre exportaciones anteriores con `llama.cpp b13209`, KV q8_0 a 16K, temperatura 0 y semilla 42. El compuesto es especifico de esta bateria de pruebas y no una medida general de capacidad.

| Modelo | VRAM a 16K | Journeys (early) | Backup (P/R) | Everyday | Actions | Tool safety | Core Ops | Compuesto |
|---|---:|---:|---:|---:|---:|---|---:|---:|
| Ko-bocho 4B Q5_K_M | 3.539 MiB | 44/48 (2) | 45 / 41 | 24/24 | 3,2/6 | 8/9 (PASS) | 30/30 | 167,0 |
| Ko-bocho 4B Q4_K_M | 3.203 MiB | 44/48 (1) | 44 / 40 | 24/24 | 3,1/6 | 9/9 (PASS) | 30/30 | 166,0 |
| Ko-bocho Lite 2.5B Q5_K_M | 2.111 MiB | 38/48 (4) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el 4B con contexto de 16K y KV en q8_0: 3.203 MiB en Q4_K_M y 3.539 MiB en Q5_K_M, segun los datos medidos del autor.
- VRAM estimada para la Lite 2.5B en Q5_K_M con 16K: 2.111 MiB. El Q4_K_M de 1,45 GiB esta orientado a CPU y navegador.
- Cabe en GPU de consumo: una RTX 3090, RTX 4090 o RTX 4070 Ti con 12-24 GiB puede ejecutar el 4B con vision opcional y la Lite sin dificultad.
- GPU recomendadas: no se especifican modelos concretos en la ficha; por los datos de VRAM medidas, cualquier GPU con 4 GiB libres sirve para el 4B en Q4 sin vision y con 2 GiB para la Lite.
- Opciones de despliegue: `llama.cpp` (binario b13209 usado en los benchmarks), `wllama` para navegador con la Lite Q4, endpoints compatibles, y exportacion a EXL2, EXL3 o MLX a partir de los BF16 de referencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hamono Ko-bocho 4B (Q4_K_M) | 4B | No disponible (16K probados) | Apache-2.0 | GGUF, safetensors, LoRA PEFT | Vision opcional, orientado a agentes y tool calling |
| Hamono Ko-bocho Lite 2.5B (Q5_K_M) | 2,5B | No disponible (16K probados) | Apache-2.0 | GGUF, safetensors, LoRA PEFT | Base MiniCPM5-2B, orientado a CPU y navegador |
| Haki0x/Fonzie0.2-4B | 4B | No disponible | No disponible en la informacion | Disponible en Hugging Face | Modelo base del 4B sin el ajuste Ko-bocho |
| openbmb/MiniCPM5-2B | 2B | No disponible | No disponible en la informacion | Disponible en Hugging Face | Modelo base de la variante Lite |

## Limitaciones y advertencias

- Es un research preview: el autor advierte explicitamente de que los modelos pueden proponer la accion equivocada o ignorar una cancelacion.
- El ajuste funcional se realizo sobre ejemplos sinteticos y herramientas desconectadas; el comportamiento en entornos productivos reales no esta validado.
- Solo idioma ingles declarado; no hay soporte multilingue documentado.
- La vision es opcional y requiere cargar el sidecar mmproj F16 de 641,3 MiB, que anade consumo de memoria.
- El recuento de parametros no esta verificado y no se debe inferir el tamano en disco ni la VRAM a partir de la etiqueta del modelo.
- Licencia Apache-2.0: permite uso comercial, pero no se documentan en la ficha condiciones adicionales de atribucion sobre los modelos base.
- Los benchmarks publicados corresponden a exportaciones anteriores con hashes distintos a los archivos descargables, y el compuesto es especifico de esa bateria de pruebas.
- La longitud de contexto no se declara como limite maximo; los unicos datos de contexto son los 16K empleados en los benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/hamono/Hamono-Ko-bocho-7.1-GGUF
- Guia de ejecucion: https://huggingface.co/hamono/Hamono-Ko-bocho-7.1-GGUF/blob/main/INFO.md
- Demo en navegador: https://hamono-hamono.static.hf.space/ko-bocho.html
- Checksums: https://huggingface.co/hamono/Hamono-Ko-bocho-7.1-GGUF/blob/main/SHA256SUMS
- Descarga 4B Q4_K_M: https://huggingface.co/hamono/Hamono-Ko-bocho-7.1-GGUF/resolve/main/Hamono-Ko-bocho-4B-Q4_K_M-5.19bpw.gguf?download=true
- Descarga Lite Q5_K_M: https://huggingface.co/hamono/Hamono-Ko-bocho-7.1-GGUF/resolve/main/Hamono-Ko-bocho-Lite-2.5B-Q5_K_M-5.73bpw.gguf?download=true
- Sidecar de vision mmproj: https://huggingface.co/hamono/Hamono-Ko-bocho-7.1-GGUF/resolve/main/mmproj-Hamono-Ko-bocho-4B-F16.gguf?download=true
- Adaptadores LoRA 4B: https://huggingface.co/hamono/Hamono-Ko-bocho-7.1-GGUF/tree/main/adapters/ko_v71_fonzie_4b
- Adaptadores LoRA Lite: https://huggingface.co/hamono/Hamono-Ko-bocho-7.1-GGUF/tree/main/adapters/ko_v71_minicpm5_2b
- Repositorio de incidencias: https://github.com/DonnieFi/hamono/issues/new
- Modelo base 4B: https://huggingface.co/Haki0x/Fonzie0.2-4B
- Modelo base Lite: https://huggingface.co/openbmb/MiniCPM5-2B
