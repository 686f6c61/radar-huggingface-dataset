# JordiHugging/DeepSeek-V4.1-Flash-1214-TinyERC5

## Resumen

DeepSeek-V4.1-Flash-1214-TinyERC5 es un adaptador LoRA publicado por JordiHugging sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, un modelo multimodal y de razonamiento de 552B de pesos. El adaptador activa 17,10M de parametros (el 0,0031% del total) y ocupa 65 MiB en safetensors, con rango r=32 aplicado unicamente a las capas tardias L30-L37, lo que reduce el coste de entrenamiento y de almacenamiento sin tocar los pesos originales.

La version TinyERC5 parte de TinyERC4 y aplica una pasada de DPO focal sobre etiquetas think, con 144 pasos y 426 pares, centrada en dos objetivos: mejorar la percepcion visual real sobre imagenes renderizadas (226 secuencias con imagen) y reducir la verbosidad excesiva en tareas de agente, correo y busqueda, ademas de calibrar tool calling y codigo agentico multifichero. Es relevante porque demuestra que un adaptador de 17 millones de parametros puede mejorar benchmarks del modelo base de 552B (GPQA Diamond +3,03 pp, 92,68%, con p=0,0015; Holdout-50 92,0% frente a 90,0% del base) manteniendo compatibilidad bit-exacta con el modelo original cuando se sirve con la infraestructura spark-ds41f.

El adaptador esta pensado para entornos que ya despliegan el modelo base y quieren ajustar su comportamiento en razonamiento visual, agentic coding y concision sin reentrenar el modelo completo. Su licencia MIT facilita su uso comercial, aunque el modelo base tiene sus propias condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) aplicado sobre transformer multimodal del modelo base DeepSeek-V4.1-Flash-1214 |
| Parametros totales | 17,10M de parametros activos en el adaptador (0,0031% de los 552B base); 65 MiB |
| Parametros activos | 17,10M (rango r=32 en capas L30-L37) |
| Longitud de contexto | no disponible en la informacion proporcionada (la evaluacion se hace a 64k en LiveCodeBench) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible (la model card menciona filas Stock Multilingual/Long-Context) |
| Licencia | MIT |
| Formato de pesos | safetensors (adapter_model.safetensors, SHA-256 6198d55a1782f1a1bf0148a510ebad1b50bba1d880c4ecec9365a838f6b3adce), libreria PEFT |

## Arquitectura y entrenamiento

TinyERC5 es un adaptador LoRA de rango 32 restringido a las capas L30-L37 del modelo base, que se inyectan mediante PEFT. El entrenamiento se realizo en una unica pasada de DPO focal sobre etiquetas think con 144 pasos y 426 pares, partiendo del adaptador TinyERC4 (cadena TinyERC1 a TinyERC4). La pasada combino 144 pares Anti-Rush y 282 pares Anti-Spiral sobre 955 secuencias unicas, de las cuales 226 incluyen imagen, mas 144 filas de retencion Teacher-KL K3 en cuatro direcciones (Multi-turn DSML, High-effort think, Direct y Multilingual/Long-Context) para anclar el comportamiento del modelo base. El checkpoint seleccionado fue el pico Q4 enfriado en el paso 120 de 144.

Las innovaciones tecnicas se centran en la fidelidad al modelo original: el gradiente DPO es cero fuera de las etiquetas think, lo que mantiene la distribucion de respuestas finales y tool calls alineada con el modelo base. Los cambios de pesos son pequenos (||ΔBA||_F = 0,0247; ||BA||_F = 0,5607; rango efectivo mediano 4,682 sobre 32). El enfoque de "multimodal eyesight" entrena a traves de los estados de vision-aligner con secuencias que incluyen imagen para diagnosticar defectos visuales en frames PNG renderizados, y el de "executive brevity" combina pares de brevedad (>=2,1x) y contrastes de trayectoria suboptima en toolchains desconocidas y tareas de correo y busqueda.

## Capacidades

- Generacion de texto y razonamiento extendido en modo think.
- Razonamiento multimodal: diagnostico visual de frames renderizados y recortes PNG, y verificacion causal de ediciones abriendo de nuevo la imagen tras el ultimo cambio de codigo.
- Agentic coding multi-turno y multifichero sobre DSML, con tool calling y trayectorias largas.
- Razonamiento matematico y cientifico (evaluado con GPQA Diamond) y codigo competitivo (LiveCodeBench v6 Hard-20).
- Redaccion de correos y triage de buzones multihilo ("mailbox"), investigacion con conciliacion de fuentes primarias.
- Defensa frente a prompt injection y contencion de respuestas ("Anti-Rush", "Anti-Spiral").
- Verificacion de compiladores en lenguajes poco familiares ("unfamiliar polyglot compiler verification").
- Cumplimiento estricto de herramientas y seguridad de directorio de trabajo ($PWD safety).
- Brevedad ejecutiva: reduccion de tokens en etiquetas think de 2.237 a ~1.854 en ejecuciones correctas.
- Contexto largo y multilingue preservado via filas Stock 1214.

## Casos de uso

- Revisión visual de interfaces renderizadas: el adaptador fuerza al agente a abrir el PNG generado tras su ultima edicion de codigo, lo que permite detectar defectos reales de layout, recortes o tipografia en pipelines de prototipado front-end.
- Agentes de codigo en repositorios multifichero: con 17/19 en Agentic19 (19/19 publicado) y 100% estricto en gate de herramientas, es adecuado para tareas de CI/CD donde el agente debe usar herramientas DSML y dejarlas limpias entre turnos.
- Automatizacion de atencion al cliente multihilo: el entrenamiento en triage de buzones y redaccion breve reduce los tokens de razonamiento un 24% frente a TinyERC4 y un 28% frente al base, lo que abarata el coste por conversacion.
- Investigacion y verificacion de hechos: la conciliacion de fuentes primarias y la defensa ante prompt injection permiten desplegarlo en tareas de extraccion y contraste de informacion en entornos no confiables.
- Razonamiento cientifico asistido: GPQA Diamond al 92,68% con 792 pares a T=1.0 lo hace útil en tutoria técnica y validacion de hipotesis en dominios STEM.
- Generacion de codigo en produccion con ventana de 64k: LiveCodeBench v6 Hard-20 al 85% con 18/20 problemas con >=3/4 seeds, adecuado para tareas de programacion competitiva y correccion de código largo.
- Despliegue conservador junto al modelo base: la aislamiento bit-exacto (0-ULP) con el Stock 1214 permite servirlo como variante opt-in en la misma infraestructura spark-ds41f sin contaminar las rutas del modelo original.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a evaluaciones del autor con effort=75 y comparan TinyERC5 con el modelo base y versiones anteriores.

| Benchmark | Stock 1214 | TinyERC4 | TinyERC5 |
|---|---|---|---|
| Holdout-50 tareas unicas (majority/pass@2) | 45/50 (90,0%) | 44/50 (88,0%) | 46/50 (92,0%) |
| Holdout-50 limpio (100 episodios) | 77,0% | 76,0% | 78,0% (81% raw; 97% probe-first; 98% no-sabotage) |
| Branch hygiene y $PWD safety | 75,0% · 8/8 | 62,5% · 8/8 | 87,5% (14/16) · 8/8 |
| Visual clean pass y 3D turnarounds | 80,0% · 100% | 70% (75% look) · 75% | 75% (85% look) · 100% (4/4) @ 777t med |
| Tokens think medios (todas / correctas) | 2.841t / 2.580t | 2.380t / 2.445t | 2.237t / 1.854t |
| GPQA Diamond (792 pares, T=1.0) | 89,65% | 91,79% | 92,68% (734/792; p=0,0015) |
| Agentic19 multi-file repos (T=0.0) | 16/19 (8.165t) | 16/19 | 17/19 (19/19 pub; 5.369t med) |
| LiveCodeBench v6 Hard-20 (80 runs, 64k) | 72/80 | 69/80 | 68/80 (85,0%; 4.377t med) |
| DSH + Nous Hermes 16 (multi-turn, T=0.0) | 16/16 | 16/16 | 16/16 (0 err; 93,8% parallel-batched) |
| GroundedFaith-Hard24 (think / direct) | 24/24 / 21/24 | 24/24 / 21/24 | 24/24 (100%, 0 halluc.) / 21/24 |
| val_ruler_45 NLL | 0,40050 base | no disponible | -0,00328 vs Stock |

Notas: los datos de TinyERC2 y TinyERC3 tambien aparecen en la model card (GPQA 92,42% y 91,41%; Agentic19 17/19 y 19/19; LiveCodeBench 68/80 y 70/80). La comparativa de rendimiento se limita a estas metricas propias del autor; no se han publicado resultados de benchmarks estandar independientes en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: depende del modelo base de 552B; el adaptador anade 17,10M de parametros (65 MiB en safetensors) con un coste de memoria adicional despreciable respecto al base.
- GPU recomendadas: no disponibles para el modelo base en la informacion proporcionada; el adaptador esta disenado para ejecutarse sobre la infraestructura de spark-ds41f (herramienta de Christopher Owen).
- GPU consumer: no disponible; con 552B de pesos base, la cuantizacion a 4 bits exige del orden de cientos de GB de VRAM, fuera del rango de GPUs de consumo.
- Opciones de despliegue: el autor cita christopherowen/spark-ds41f como entorno de serving, con compatibilidad 0-ULP y aislamiento concurrente; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: el autor reporta un rendimiento del ~97%-99% de la velocidad nativa del modelo base cuando se sirve con spark-ds41f, con 9/9 dual_probe y 6/6 tool_gate (120/120 herramientas estrictas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 552B | no disponible | GPQA 89,65%; Holdout-50 90,0%; Agentic19 16/19 | no disponible en esta ficha | Hugging Face (deepseek-ai) |
| TinyERC4 | 17,10M LoRA sobre el mismo base | no disponible | GPQA 91,79%; Holdout-50 88,0%; Agentic19 16/19 | MIT | Hugging Face (JordiHugging) |
| TinyERC3 | LoRA sobre el mismo base | no disponible | GPQA 91,41%; Holdout-50 90,0%; Agentic19 19/19 | MIT | Hugging Face (JordiHugging) |
| TinyERC5 | 17,10M LoRA sobre el mismo base | no disponible | GPQA 92,68%; Holdout-50 92,0%; Agentic19 17/19 | MIT | Hugging Face (JordiHugging) |
| TinyERC2 | LoRA sobre el mismo base | no disponible | GPQA 92,42%; Holdout-50 no disponible; Agentic19 17/19 | MIT | Hugging Face (JordiHugging) |

No hay modelos comparables de otros autores en la informacion proporcionada; la comparativa se limita a la saga TinyERC del mismo autor.

## Limitaciones y advertencias

- El adaptador solo es utilizable sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214; no es un modelo autonomo y hereda todas las limitaciones, sesgos y riesgos de alucinacion del base.
- Los benchmarks son internos del autor (Holdout-50, GPQA con 792 pares, Agentic19, LiveCodeBench v6 Hard-20, DSH + Nous Hermes 16, GroundedFaith-Hard24); no se han validado de forma independiente y pueden reflejar sobreajuste al conjunto de evaluacion del proyecto.
- La licencia MIT cubre el adaptador, pero el uso comercial del modelo base DeepSeek-V4.1-Flash-1214 depende de su propia licencia, que no se detalla en la informacion disponible.
- La longitud de contexto real, los idiomas soportados y las cuantizaciones validas no estan documentados; la evaluacion a 64k solo cubre LiveCodeBench.
- En Benchmarks se observa una ligera caida en LiveCodeBench v6 Hard-20 (68/80 frente a 72/80 del base) y en Agentic19 frente a TinyERC3 (17/19 frente a 19/19), por lo que la mejora no es uniforme en todas las tareas.
- El adaptador esta entrenado con etiquetas think y tool calling DSML; su comportamiento fuera de ese formato o con otros esquemas de herramientas no esta garantizado.
- El despliegue requiere la infraestructura spark-ds41f para aprovechar el aislamiento bit-exacto y el rendimiento del ~97%-99%; en otros servidores el comportamiento puede diferir.
- El tamaño de contexto largo y multilingue se preserva solo en la medida en que la retencion Teacher-KL funcione; los datos concretos de estas filas no se detallan.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/JordiHugging/DeepSeek-V4.1-Flash-1214-TinyERC5
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- TinyERC4: https://huggingface.co/JordiHugging/DeepSeek-V4.1-Flash-1214-TinyERC4
- TinyERC3: https://huggingface.co/JordiHugging/DeepSeek-V4.1-Flash-1214-TinyERC3
- TinyERC2: https://huggingface.co/JordiHugging/DeepSeek-V4.1-Flash-1214-TinyERC2
- TinyERC1: https://huggingface.co/JordiHugging/DeepSeek-V4.1-Flash-1214-TinyERC1
- Articulo del autor: https://jordisblog.com/posts/tinyerc5-1214/
- Repositorio de reproduccion y recibos: https://github.com/JordiPosthumus/ExamReflex
- Infraestructura de serving: https://github.com/christopherowen/spark-ds41f
