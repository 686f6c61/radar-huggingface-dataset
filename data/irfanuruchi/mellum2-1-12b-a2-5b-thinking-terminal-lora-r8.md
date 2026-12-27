# Irfanuruchi/Mellum2.1-12B-A2.5B-Thinking-Terminal-LoRA-r8

## Resumen

Mellum2.1-12B-A2.5B-Thinking-Terminal-LoRA-r8 es un adaptador LoRA publicado por el usuario Irfanuruchi sobre el modelo base JetBrains/Mellum2.1-12B-A2.5B-Thinking, un modelo de arquitectura Mixture of Experts con 12.000 millones de parametros totales y 2.500 millones activos. El objetivo del ajuste es especializar al modelo en tareas de agente de terminal: interpretar la salida de una consola y responder con una estructura JSON concreta con los campos `{analysis, plan, commands, task_complete}`, manteniendo los comandos en formato `keystrokes`.

El adaptador se entreno con LoRA de rango 8 sobre una copia cuantizada a 4 bits en MLX del modelo base, alcanzando 142 millones de parametros entrenables (1,17 % del total) en las 28 capas del decodificador. Es relevante porque demuestra que es viable afinar un MoE de este tamano en hardware de consumo (un MacBook Pro M3 Pro con 18 GB de RAM, en unos 106 minutos) y porque publica un conjunto acotado de ventanas de 2.048 tokens derivadas de 11.255 trayectorias de agente terminal del dataset LiteCoder-Terminal-SFT.

El repositorio contiene unicamente los pesos del adaptador (0,6 GB), no el modelo fusionado. El autor anuncia builds fusionados en MLX a 4 y 6 bits y en GGUF, pero no estaban publicados en la informacion disponible. La licencia es Apache-2.0, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre transformer decoder, 28 capas; base Mellum2.1-12B-A2.5B-Thinking |
| Parametros totales | 12.000 millones (modelo base); el adaptador LoRA anade 142 millones entrenables (1,17 %) |
| Parametros activos | 2.500 millones (modelo base) |
| Longitud de contexto | 2.048 tokens (longitud de secuencia usada en el entrenamiento del adaptador); el contexto nativo del modelo base no esta disponible en la informacion proporcionada |
| Tipos de cuantizacion | Adaptador LoRA en precision de entrenamiento; el modelo base se cuantizo a 4 bits (MLX, group size 64) durante el QLoRA. Builds fusionados previstos en MLX 4-bit, MLX 6-bit y GGUF (Q4_K_M, Q5_K_M, Q6_K), aun no publicados |
| Idiomas soportados | No disponible (la model card no declara idiomas) |
| Licencia | Apache-2.0 (adaptador y modelo base); datos de entrenamiento bajo MIT |
| Formato de pesos | Adaptador LoRA para la libreria MLX (`library_name: mlx`); tamano del repo 0,6 GB |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts con 64 expertos, 12.000 millones de parametros totales y 2.500 millones activos, distribuidos en 28 capas de decodificador. El adaptador LoRA se aplico con rango 8 y escala 20, sin dropout, sobre las 28 capas (atencion, router y expertos MoE; los embeddings no se adaptaron). Se entreno con AdamW, learning rate 2e-5, batch efectivo de 4 (1 × acumulacion de gradiente 4), longitud de secuencia 2.048 y 750 pasos de optimizacion, equivalentes a una epoca sobre el conjunto de entrenamiento. La perdida de validacion paso de 1,359 a 0,432 a lo largo de la epoca, aunque el autor advierte de que las batches de validacion se remuestrean en cada evaluacion y la curva es ruidosa.

El metodo elegido fue LoRA sobre una copia congelada en 4 bits del modelo base mediante la ruta estilo QLoRA de MLX-LM, porque bitsandbytes no funciona en macOS. Los datos provienen de Lite-Coder/LiteCoder-Terminal-SFT (licencia MIT), con 11.255 trayectorias de agente terminal que suman unos 276 millones de tokens (unas 20.000 por trayectoria). En lugar de entrenar con trayectorias completas, cada una se troceo en ventanas cortas terminadas en un turno del asistente (el intercambio inicial mas hasta dos ventanas intermedias), con un maximo de 2.040 tokens renderizados y un mensaje de sistema breve que reafirma el formato JSON en las ventanas intermedias. Tras el filtrado quedaron 3.000 ventanas de entrenamiento, 200 de validacion y 100 de test, con particiones hechas por trayectoria para evitar fugas.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (`enable_thinking=False` en la plantilla de chat para desactivarlo).
- Respuesta con esquema JSON fijo de cuatro campos (`analysis`, `plan`, `commands`, `task_complete`) ante salidas de terminal.
- Emision de comandos en formato `keystrokes`, pensado para ser reinyectado en una consola real.
- Soporte nativo de tool calling (`<tool_call>`) cuando se aporta un esquema de herramientas; el autor verifica que sigue funcionando tras el ajuste.
- Razonamiento multi-paso de agente: lectura de salida de consola, diagnostico y encadenamiento de comandos.
- Generacion de codigo en lenguajes como Python y Swift, aunque con calidad desigual (ver limitaciones).
- Aritmetica basica (comprobada con 84×3÷2 = 126).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Agente de terminal autonomo: el modelo lee la salida de un shell, responde en JSON con `analysis`, `plan` y `commands`, y permite que un arnes externo ejecute los comandos y reinyecte el resultado. Es el escenario objetivo del entrenamiento.
- Resolucion de errores de compilacion o build: ante mensajes como el de Makefile "missing separator", el modelo emite comandos de correccion (por ejemplo, una sustitucion con `sed` o un ajuste de tabuladores). Se comprobo que responde con JSON valido en menos de 500 tokens, algo que el base no lograba.
- Integracion en pipelines de CI/CD con tool calling: al conservar el formato `<tool_call>` nativo, puede invocarse como paso de diagnostico automatico que decide que herramientas lanzar tras un fallo.
- Automatizacion de tareas de administracion en macOS o entornos Unix: el adaptador se genero con MLX, por lo que se ejecuta de forma nativa en Apple Silicon, coherente con entornos de desarrollo locales en Mac.
- Prototipado rapido de agentes en un portatil: con 142 millones de parametros entrenables y un flujo de fusion en MLX, un desarrollador puede reproducir el ajuste y adaptar el esquema de salida JSON a su propio arnes en una tarde.
- Evaluacion de tecnicas QLoRA sobre MoE: el repositorio documenta configuracion, datos y pasos de reproduccion (`mlx_lm.convert`, `mlx_lm.fuse`), lo que lo hace util como referencia tecnica para afinar modelos MoE en memoria unificada de Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor ofrece unicamente comprobaciones puntuales con decodificacion greedy y el modelo fusionado a 4 bits, salvo que se indique lo contrario, advirtiendo de que la muestra es pequena y no constituye una suite de benchmarks.

| Prueba | Base (MLX 4-bit) | Ajustado |
|---|---|---|
| Perdida de validacion, 10 batches (menor es mejor) | 1,359 | 0,432 |
| Terminal, mitad de trayectoria (Makefile "missing separator", 500 tokens) | Sin JSON, atrapado en etiquetas think | JSON valido, 3 comandos |
| Terminal, apertura (crear check.sh, pensamiento desactivado) | JSON invalido o truncado a 500 tokens | JSON valido (faltan `\n` finales en `keystrokes`) |
| Terminal, apertura (pensamiento activo, 500 tokens) | Sin JSON en el presupuesto | Sin JSON en el presupuesto |
| Tool call nativo con esquema de herramienta | `<tool_call>` correcto | `<tool_call>` correcto |
| Invertir una cadena en Python | Codigo correcto dentro de etiquetas think, truncado a 140 tokens | Codigo final emitido |
| Funcion debounce en Swift (2.000 tokens) | No probado | No sale de las etiquetas think, sin codigo final |
| Depuracion de estado en SwiftUI (2.000 tokens) | No probado | Responde, pero el diagnostico es cuestionable |
| Aritmetica 84×3÷2 | 126 | 126 |
| Velocidad media en un problema de tren | Calculo correcto dentro de etiquetas think, sin respuesta final en el presupuesto | 100 km/h |

El autor tambien indica que el build de 6 bits produjo JSON valido en los dos prompts de terminal probados, con una correccion de Makefile consistente en una sustitucion de tabulador con `sed`.

## Requisitos de hardware

- Entrenamiento: MacBook Pro M3 Pro con 18 GB de memoria unificada, aproximadamente 106 minutos para 750 pasos sobre 3.000 ventanas de 2.048 tokens con el modelo congelado en 4 bits.
- Inferencia con el adaptador: requiere una copia MLX del modelo base; el adaptador en si ocupa 0,6 GB y se suma a una copia cuantizada del base (el autor referencia un build fusionado de 6,4 GB en 4 bits y 9,2 GB en 6 bits).
- VRAM o memoria unificada estimada: alrededor de 6,4 GB para la variante MLX 4-bit y 9,2 GB para la 6-bit, segun los datos del autor. Las variantes GGUF Q4_K_M, Q5_K_M y Q6_K estan anunciadas pero no publicadas, por lo que no hay cifras verificadas.
- GPU recomendadas: Apple Silicon con memoria unificada; el autor apunta el build de 4 bits a la mayoria de Macs y el de 6 bits a Macs con 16 GB o mas. No hay datos de rendimiento en GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en Mac con Apple Silicon. En tarjetas consumer NVIDIA no hay mediciones publicadas; el volumen de peso de la variante 4-bit (6,4 GB) es compatible en teoria con tarjetas de 8 GB o mas, pero no esta verificado.
- Opciones de despliegue: MLX y MLX-LM (`mlx_lm.convert`, `mlx_lm.fuse`) para cargar o fusionar el adaptador. Llama.cpp/Ollama esta previsto a traves de los builds GGUF anunciados, no disponibles todavia. vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles. Solo se documenta que el modelo ajustado emite JSON valido dentro de un presupuesto de 500 tokens en los dos prompts de terminal probados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Thinking-Terminal-LoRA-r8 | 12B totales / 2,5B activos (MoE, 64 expertos) + LoRA r8 de 142M | 2.048 tokens en entrenamiento; contexto nativo del base no disponible | JSON valido en 2 de 3 pruebas de terminal; tool calling nativo conservado | Apache-2.0 | Adaptador MLX disponible; builds fusionados anunciados |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking (base) | 12B totales / 2,5B activos | No disponible | Sin JSON valido en las pruebas de terminal a 500 tokens; tool calling correcto | Apache-2.0 | Disponible en Hugging Face |
| Otros modelos de agente de terminal del mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de comparacion con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los prompts de apertura pueden seguir provocando razonamiento largo antes de responder; el autor recomienda desactivar el pensamiento (`enable_thinking=False`) en arneses de terminal.
- Los valores de `keystrokes` a veces omiten el `\n` final; el arnes debe anadir saltos de linea antes de enviar los comandos a una terminal real.
- El campo `plan` aparece como cadena en unas salidas y como lista en otras; el parseo debe ser permisivo.
- En una prueba de generacion de Swift con 2.000 tokens el modelo ajustado no llego a salir de las etiquetas think y no emitio codigo final; en depuracion de SwiftUI el diagnostico resulto cuestionable.
- El adaptador no esta fusionado en el repositorio: no puede usarse sin una copia MLX del modelo base ni sin ejecutar el proceso de fusion o carga de MLX-LM.
- El entrenamiento se hizo con ventanas de 2.048 tokens, por lo que el comportamiento con contextos mas largos no esta validado.
- Los datos de evaluacion son comprobaciones puntuales del autor con muestras pequenas, no benchmarks estandar; pueden no reflejar el rendimiento en produccion.
- No hay informacion sobre sesgos, idiomas soportados ni calidad multilingue.
- Riesgo de alucinacion en tareas fuera del dominio de terminal no evaluado; el autor solo verifica que capacidades generales de codigo y aritmetica siguen intactas en comprobaciones basicas.
- Licencia Apache-2.0 permitida para uso comercial, pero el repositorio no incluye garantias ni evaluacion formal de seguridad; el mantenimiento depende de un unico autor con 0 descargas y 0 likes en la fecha de consulta.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Irfanuruchi/Mellum2.1-12B-A2.5B-Thinking-Terminal-LoRA-r8
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- Dataset de entrenamiento: https://huggingface.co/datasets/Lite-Coder/LiteCoder-Terminal-SFT
- Build fusionado MLX 4-bit (anunciado, no publicado en la informacion disponible): Irfanuruchi/Mellum2.1-12B-A2.5B-Thinking-Terminal-MLX-4bit
- Build fusionado MLX 6-bit (anunciado, no publicado en la informacion disponible): Irfanuruchi/Mellum2.1-12B-A2.5B-Thinking-Terminal-MLX-6bit
- Build GGUF Q4_K_M / Q5_K_M / Q6_K (anunciado, no publicado en la informacion disponible): Irfanuruchi/Mellum2.1-12B-A2.5B-Thinking-Terminal-GGUF
