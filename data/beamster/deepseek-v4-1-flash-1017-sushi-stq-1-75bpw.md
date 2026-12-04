# beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw

## Resumen

DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw es un empaquetado cuantizado del modelo deepseek-ai/DeepSeek-V4.1-Flash-1017, publicado por el usuario beamster. No es un modelo entrenado desde cero, sino una derivacion optimizada para el motor de inferencia sushi, un fork de mlx-serve disenado especificamente para Apple Silicon. El pack reduce el peso del modelo original mediante cuantizacion Trellis (STQ) hasta una media de 1,75 bits por peso en los expertos enrutados, manteniendo el trunk a 4 bits y el lm_head a 6 bits.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 261.320.630.994 parametros totales, capacidad de entrada imagen-texto y una ventana de contexto de hasta 1.048.576 tokens. La relevancia de este pack radica en que hace viable ejecutar un modelo de esta escala en hardware Apple Silicon con memoria unificada, algo impensable con los pesos originales en FP8. La revision 2.0 mejora la fidelidad respecto a la 1.0 (KLD de 0,1576 frente a 0,1843) y reorganiza los expertos enrutados en orden de tiles pair-major para que sushi los transmita directamente desde el SSD a su cache de expertos.

El pack incluye ademas la torre de vision en bf16, las tablas Engram en FP8 E4M3 (que se leen del SSD y nunca se cargan en memoria de GPU), las tres etapas de decodificacion especulativa DSpark y un adaptador de razonamiento en bucle opcional. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision tower, decodificacion especulativa DSpark y adaptador de razonamiento en bucle opcional |
| Parametros totales | 261.320.630.994 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens |
| Tipos de cuantizacion | STQ (Sushi Trellis Quant): expertos enrutados a 1,75 bits medios (codewords PAIR1), trunk a 4 bits (codebook SPEC1), lm_head a 6 bits; embedding 4-bit affine; Engram en FP8 E4M3 con escalas E8M0; vision tower en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (pack propietario para el motor sushi) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas y 384 expertos enrutados por capa, segun se deduce de la descripcion del empaquetado. Incorpora una torre de vision que permite entrada imagen-texto, un mecanismo de decodificacion especulativa denominado DSpark con tres etapas, y tablas Engram almacenadas en FP8 E4M3 con escalas E8M0 que se leen desde el SSD bajo demanda y nunca se cargan en memoria de GPU. El pack tambien incluye un adaptador de razonamiento en bucle (R5-A@300) que aplica tres pasadas recurrentes sobre las capas core 24-35 con capas coda 36-39; este adaptador esta desactivado por defecto y requiere sushi 1.9.0-dev3 o superior para activarse mediante `--loop`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. El proceso de cuantizacion del pack se evaluo mediante divergencia KL (KLD) contra el checkpoint original, con el trunk FP8 y los expertos FP4 expandidos, KV a ancho completo y DSpark desactivado, sobre ocho categorias y 2 prompts de 512 tokens cada uno puntuados hasta el primer EOS. La revision 2.0 del pack mejora la KLD en todas las categorias respecto a la 1.0.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) activado por defecto en la configuracion de referencia.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision incluida en bf16.
- Tool calling y function calling: medido con tool-eval-bench 3.0.0 en modo hard con 92/100 y 178 de 194 puntos sobre 97 escenarios (datos de la revision 1.0).
- Razonamiento en bucle opcional (looped reasoning) con profundidad configurable de 2 o 3 pasadas y parametro `--loopcd-omega`.
- Decodificacion especulativa DSpark con tres etapas para acelerar la generacion.
- Capacidades multilingues: el pack reporta una categoria de evaluacion multilingue con KLD de 0,2349, aunque no se detallan los idiomas concretos.
- Contexto largo de hasta 1.048.576 tokens.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar contratos, informes o papers de cientos de paginas junto con sus figuras gracias a la ventana de 1.048.576 tokens y a la torre de vision, manteniendo coherencia en el razonamiento sobre el conjunto completo.
- Asistente de codigo en local para desarrolladores con Mac: al ejecutarse sobre Apple Silicon con sushi, permite autocompletado, revision de PRs y generacion de tests sin enviar codigo a servicios externos, con la categoria de codigo mostrando la KLD mas baja del pack (0,0284).
- Agente autonomo con tool calling: los 92/100 en tool-eval-bench hard indican que el modelo puede encadenar llamadas a funciones en escenarios de 97 casos, adecuado para orquestacion de tareas con APIs, busqueda y ejecucion de comandos.
- Razonamiento matematico y cientifico asistido: las KLD de 0,0480 en matematicas y 0,0786 en ciencia sugieren que la cuantizacion preserva bien las capacidades de calculo y conocimiento cientifico, util para tutoria o resolucion de problemas paso a paso.
- Procesamiento por lotes en estaciones de trabajo Apple: con el modelo residente en SSD y cache de expertos, se pueden ejecutar pipelines de generacion masiva (resumenes, clasificacion, extraccion) en un Mac Studio con memoria unificada suficiente.
- Investigacion sobre cuantizacion extrema: el pack sirve como referencia reproducible para estudiar el impacto de 1,75 bits por peso en un MoE de 261B, con metricas KLD por categoria y comparacion contra oQ2.5e.
- Despliegue de razonamiento recurrente experimental: el adaptador de bucle permite comparar inferencia de una pasada frente a multiples pasadas sobre las mismas capas, util para experimentos de test-time compute en local.

## Benchmarks y rendimiento

| Pack | KLD | Acuerdo top-1 | Disco |
|---|---|---|---|
| Sushi-STQ-1.75bpw revision 2.0 | 0,1576 | 89,13% | 332,1 GB |
| Sushi-STQ-1.75bpw revision 1.0 | 0,1843 | 88,53% | 332,1 GB |
| oQ2.5e (oMLX, 2,96 bits por peso) | 0,1717 | 89,17% | 342,7 GB |

| Pack | code | math | reasoning | design | wikitext | multilingual | story | science |
|---|---|---|---|---|---|---|---|---|
| Sushi-STQ-1.75bpw 2.0 | 0,0284 | 0,0480 | 0,0897 | 0,1468 | 0,2545 | 0,2349 | 0,4052 | 0,0786 |
| Sushi-STQ-1.75bpw 1.0 | 0,0357 | 0,0598 | 0,1176 | 0,1593 | 0,2714 | 0,2733 | 0,4878 | 0,0985 |
| oQ2.5e | 0,0298 | 0,0677 | 0,0831 | 0,1474 | 0,3014 | 0,2868 | 0,4152 | 0,0805 |

Tool calling (revision 1.0, tool-eval-bench 3.0.0 hard, seed 42, sin herramientas en vivo, sushi 1.4.0 con thinking high y DSpark on, `--ssd-budget-gb 108`): 92/100 y 178 de 194 puntos sobre 97 escenarios.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: Apple Silicon con macOS 26.2 o superior. El pack no funciona en GPU NVIDIA ni en CPU x86.
- Version de motor: sushi v1.5.0 o superior para la inferencia base; sushi 1.9.0-dev3 o superior para el adaptador de razonamiento en bucle.
- Almacenamiento: aproximadamente 309 GiB en disco (120 GiB de pesos + 189 GiB de tablas Engram). El repo de Hugging Face ocupa 461,3 GB.
- Memoria: las tablas Engram se leen del SSD y nunca se cargan en memoria de GPU; el presupuesto de SSD se configura con `--ssd-budget-gb` (108 GB en la medicion de referencia).
- VRAM estimada para inferencia: no disponible de forma explicita; depende del presupuesto de SSD y de la cache de expertos configurada.
- GPU recomendadas: no aplica; el motor es exclusivo de Apple Silicon. Se requiere un Mac con memoria unificada suficiente para el trunk, la torre de vision y la cache de expertos.
- Opciones de despliegue: motor sushi (fork de mlx-serve), con interfaz de linea de comandos y Web UI. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sushi-STQ-1.75bpw 2.0 (este pack) | 261,3B totales | 1.048.576 | 0,1576 | MIT | Hugging Face, solo Apple Silicon |
| oQ2.5e (oMLX) | no disponible | no disponible | 0,1717 | no disponible | oMLX |
| Sushi-STQ-1.75bpw 1.0 | 261,3B totales | 1.048.576 | 0,1843 | MIT | Hugging Face, solo Apple Silicon |

La comparacion se limita a packs del mismo modelo base porque no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Exclusivo de Apple Silicon: no se puede ejecutar en GPU NVIDIA, AMD ni CPU x86; requiere macOS 26.2 o superior y sushi v1.5.0 o superior.
- La cuantizacion a 1,75 bits medios en los expertos introduce perdida de fidelidad respecto al checkpoint original (KLD 0,1576, acuerdo top-1 del 89,13%); las categorias de story (0,4052) y wikitext (0,2545) son las mas afectadas.
- El adaptador de razonamiento en bucle esta desactivado por defecto y requiere una version de desarrollo del motor (1.9.0-dev3), lo que implica menor estabilidad.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Idiomas soportados no documentados; la evaluacion multilingue existe como categoria pero no se detallan los idiomas cubiertos.
- El modelo base es de octubre de 2026 y el pack se actualizo por ultima vez en diciembre de 2026; puede quedar desactualizado frente a versiones posteriores del modelo original.
- La licencia MIT permite uso comercial, pero el pack depende de un motor (sushi) y de un adaptador de terceros (sliderforthewin) que conviene revisar por separado.
- El tamano en disco (309 GiB) y la dependencia de lectura desde SSD implican que el rendimiento dependera de la velocidad del almacenamiento.

## Enlaces

- Hugging Face del pack: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Motor sushi: https://github.com/beamivalice/sushi
- Documentacion de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- Adaptador de razonamiento en bucle: https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
- PR de soporte de decoder en bucle en sushi: https://github.com/beamivalice/sushi/pull/280
- mlx-serve (proyecto del que deriva sushi): https://github.com/ddalcu/mlx-serve
