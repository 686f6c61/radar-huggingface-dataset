# lamonster87/codebot-8b-gguf

## Resumen

CodeBot 3.0 (8B) es un modelo especializado en programacion cientifica en Python, desarrollado por el autor de Hugging Face `lamonster87` dentro del cluster de investigacion autonoma SideQuestAI Lawrence. Deriva de `Qwen/Qwen3-8B` (con la version anterior, CodeBot 2.0, construida sobre `Qwen/Qwen2.5-Coder-7B-Instruct`) y se distribuye unicamente en formato GGUF cuantizado en `Q4_K_M` (5,03 GB para la version 3.0; 4,68 GB para la 2.0 archivada).

El problema que aborda es la generacion y reparacion de scripts Python cientificos que ejecuten correctamente contra catalogos astrophysicos y fisicos reales, ficheros `.hdf5` de LIGO GWOSC a 4096 Hz y tablas de fusiones GWTC, evitando datos falsos, errores de NaN y derivas de formato. Se entrena con un pipeline de tres etapas (SFT, DPO contrastivo de reparacion y RLVR/GRPO con recompensas de ejecucion real en sandbox) sobre una GPU de consumo AMD Radeon RX 9060 XT de 16 GB en 3 horas y 18 minutos.

Es relevante porque ejemplifica el ajuste fino de un modelo de 8B para un dominio cientifico concreto mediante aprendizaje por refuerzo verificado por ejecucion (RLVR), con la particularidad de que el artefacto publicado es un GGUF listo para ejecutarse en Ollama y cabe en una GPU de consumo de 16 GB. El repo declarado pesa 9,7 GB e incluye las dos versiones del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-8B; version 2.0 derivada de Qwen2.5-Coder-7B-Instruct); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 8.190.735.360 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | 3072 tokens por defecto en el Modelfile (`num_ctx=3072`); maximo nativo no disponible |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`codebot-3.0-8b.Q4_K_M.gguf`, 5,03 GB; `codebot-8b.Q4_K_M.gguf`, 4,68 GB, archivo de v2.0) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `Qwen/Qwen3-8B` segun la model card, aunque los metadatos del Hub listan tambien `Qwen/Qwen2.5-Coder-7B-Instruct` como modelo base, correspondiente a la version 2.0 archivada. La model card no detalla hiperparametros de arquitectura (numero de capas, dimensiones, cabezas de atencion ni esquema de atencion), por lo que esos datos no estan disponibles en la informacion proporcionada. Si se conserva la capacidad de tool calling y el modo de razonamiento con etiquetas think y la etiqueta de llamada a herramientas de Qwen3.

El entrenamiento se realizo en local sobre una AMD Radeon RX 9060 XT de 16 GB con ROCm en Windows, en tres etapas: Stage 0, SFT con 2.832 filas generadas a partir de 119 scripts dorados ejecutados en vivo (119/119, 100 %) sobre 18 catalogos abiertos de astrofisica y fisica, 9 eventos reales de strain LIGO GWOSC en `.hdf5` a 4096 Hz, tablas de fusiones GWTC, solvers GPU de agujeros negros de Kerr, reparaciones reales de tracebacks de ScienceBot y auditorias de critico adversarial; Stage 1, DPO de reparacion contrastiva con 1.200 pares curados y 5.042 pares en vivo que contrastan implementaciones cientificas limpias frente a rechazos por datos falsos, slicing por stride, fallos de NaN y derivas de formato; y Stage 2, RLVR con GRPO sobre 300 prompts con recompensas de ejecucion en sandbox que verifican seguridad de AST, ausencia de datos de relleno, carga real de catalogos y salida numerica exacta.

## Capacidades

- Generacion de codigo Python cientifico orientado a dominios de fisica y astrofisica: carga de catalogos abiertos, analisis de senales LIGO, solvers numericos y computacion cientifica.
- Reparacion de codigo y depuracion a partir de tracebacks reales, con enfoque en fallos de NaN, errores de formato y errores de slicing por stride.
- Seguridad de AST: el modelo esta entrenado para producir codigo que pasa por un firewall de seguridad basado en analisis de arbol sintactico abstracto.
- Tool calling y function calling, heredados de Qwen3. El Modelfile declara soporte de etiquetas think y de la etiqueta de llamada a herramientas de Qwen3.
- Modo de razonamiento con etiquetas think (heredado de Qwen3).
- Auditoria adversarial como critico (denominado Moltbook Critic en la model card): revision de scripts y deteccion de resultados fabricados o no reproducibles.
- Generacion de herramientas en sandbox aislado con paquetes `numpy`, `scipy`, `sympy` y `h5py`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion y reparacion de scripts Python para analisis de datos de LIGO: el modelo se ha entrenado especificamente con 9 eventos reales de strain GWOSC en `.hdf5` a 4096 Hz y tablas GWTC, por lo que puede producir codigo que lea directamente esos ficheros y calcule magnitudes fisicas sin emplear datos de relleno.
- Analisis de catalogos abiertos de astrofisica y fisica: permite automatizar la carga y el procesamiento de 18 catalogos con `numpy`, `scipy` y `h5py`, algo comun en pipelines de investigacion donde el formateo de columnas y las unidades son fuente habitual de errores.
- Agente de depuracion dentro de un pipeline de CI/CD cientifico: dada una traza de error real de un script de analisis, el modelo propone la correccion; el Stage 1 de DPO contrastivo esta centrado precisamente en este tipo de reparaciones.
- Auditoria adversarial de resultados en entornos de investigacion: su rol declarado como critico permite revisar informes o notebooks para detectar datos fabricados, relleno o calculos no reproducibles antes de que pasen a revision.
- Orquestacion con otro modelo cientifico en una misma GPU: al ocupar 5,03 GB en `Q4_K_M`, puede convivir con `sciencebot-mk8-8b` y `mathwhiz-distill:1.5b` en una GPU de 16 GB, ejerciendo de programador y depurador del pipeline mientras otros modelos aportan el razonamiento fisico o matematico.
- Sandboxing de ejecucion en produccion: puede generar el codigo y la herramienta de ejecucion que luego se validan con un firewall de AST y se lanzan en un sandbox aislado con las dependenciascientificas requeridas.
- Asistente de programacion para fisica computacional con razonamiento explicito: al heredar el modo de razonamiento de Qwen3 (etiquetas think), resulta util para derivar el planteamiento numerico antes de escribir el codigo.

## Benchmarks y rendimiento

Los unicos datos publicados son la pasarela de 30 pruebas en su propio sandbox de ejecucion real (`benchmark_codebot3_gate.py`, 4 workers en paralelo, catalogos locales y ficheros de strain LIGO `.hdf5`), que compara CodeBot 3.0 con CodeBot 2.0:

| Bloque de capacidad | CodeBot 2.0 | CodeBot 3.0 | Delta |
|---|---|---|---|
| Catalogos abiertos reales y ficheros `.hdf5` de LIGO | 3/12 (25,0 %) | 9/12 (75,0 %) | +50,0 puntos (x3,0) |
| Reparacion de NaN, formato y traceback | 4/6 (66,7 %) | 5/6 (83,3 %) | +16,6 puntos |
| Auditoria adversarial como critico | 4/6 (66,7 %) | 5/6 (83,3 %) | +16,6 puntos |
| Python cientifico general | 4/6 (66,7 %) | 4/6 (66,7 %) | 0,0 puntos |
| Pasarela global de 30 pruebas | 15/30 (50,0 %) | 23/30 (76,7 %) | +26,7 puntos (+53 % relativo) |
| Tasa de AST Python valida | 28/30 (93,3 %) | 27/30 (90,0 %) | -3,3 puntos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K o similares) en la informacion disponible. Las cifras anteriores proceden exclusivamente de la evaluacion propia del autor frente a su version anterior y no son comparables con evaluaciones externas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,03 GB de pesos en `Q4_K_M` para CodeBot 3.0 (4,68 GB para la version 2.0), mas la memoria de la cache KV correspondiente a `num_ctx=3072` y `num_predict=2048`.
- GPU recomendadas: el autor ha entrenado en una AMD Radeon RX 9060 XT de 16 GB con ROCm en Windows, y declara que el modelo cabe en esa GPU junto con otros dos modelos del cluster. No se publican requisitos para GPU de centro de datos.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con margen para KV cache; en 16 GB se puede ejecutar en coexistencia con modelos adicionales segun la model card.
- Opciones de despliegue: Ollama (con el `Modelfile.codebot-3.0-8b` proporcionado) y cualquier runtime compatible con GGUF (llama.cpp y derivados). El repo esta marcado como `endpoints_compatible` en el Hub. Para despliegue de alto rendimiento (vLLM, TGI) no se indica formato alternativo, solo GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeBot 3.0 (este modelo) | 8,19 B | 3072 tokens por defecto en el Modelfile | Python cientifico, reparacion y auditoria | Apache 2.0 | GGUF `Q4_K_M` en Hugging Face |
| CodeBot 2.0 | 8,19 B (weights reportados) | no disponible | Python cientifico | Apache 2.0 | GGUF `Q4_K_M` (4,68 GB) en el mismo repo |
| Qwen3-8B (modelo base de 3.0) | ~8 B | no disponible en la informacion proporcionada | Proposito general, razonamiento y tool calling | Apache 2.0 | Pesos y cuantizaciones en Hugging Face |
| Qwen2.5-Coder-7B-Instruct (base de 2.0) | ~7 B | no disponible en la informacion proporcionada | Codigo y agentes | Apache 2.0 | Pesos y cuantizaciones en Hugging Face |

Los modelos base tienen capacidad generalista superior como modelos de proposito general, mientras que CodeBot 3.0 esta especializado en el nicho de programacion cientifica y evaluacion con criterios de ejecucion. No hay datos de benchmark comparativos con los modelos base ni con otros modelos de codigo en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion en valores numericos o nombres de columnas si el modelo no ha visto el catalogo concreto; precisamente la model card advierte contra datos de relleno, pero la mitigacion depende del uso de ejecucion real y validacion de AST.
- La longitud de contexto por defecto en el Modelfile es de solo 3072 tokens, insuficiente para ficheros Python extensos o sesiones largas de depuracion; habria que ajustar `num_ctx` a costa de VRAM.
- Tasa de AST valida del 90,0 % en la pasarela propia: una de cada diez generaciones puede no ser Python sintacticamente valido, por lo que se recomienda validacion automatica antes de ejecutar.
- Resultados de benchmark propios contra una version anterior del mismo autor, sin evaluaciones independientes; no se han publicado resultados en benchmarks estandar.
- Idiomas soportados no documentados; el entrenamiento y los datos estan dominados por contenido tecnico en ingles, densidad de codigo y terminologia cientifica.
- Modelo afinado en una unica GPU con un dataset relativamente pequeno (2.832 filas de SFT y 300 prompts de RLVR), por lo que el dominio cubierto es estrecho y puede degradar el rendimiento generalista del modelo base en tareas fuera de la programacion cientifica.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de atribucion y conservacion de avisos.
- El entorno de ejecucion real requiere un sandbox aislado con `numpy`, `scipy`, `sympy` y `h5py`; el modelo en si no ejecuta codigo y no detecta por si solo acciones peligrosas, por lo que el firewall de AST debe implementarse externamente.
- Los metadatos del Hub listan dos modelos base distintos (Qwen3-8B y Qwen2.5-Coder-7B-Instruct), lo que puede generar confusion al identificar la ascendencia real de cada fichero GGUF.
- No se documenta el procedimiento de cuantizacion ni las perdidas asociadas al paso a `Q4_K_M`.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/lamonster87/codebot-8b-gguf
- Pesos v3.0 (`codebot-3.0-8b.Q4_K_M.gguf`): https://huggingface.co/lamonster87/codebot-8b-gguf/resolve/main/codebot-3.0-8b.Q4_K_M.gguf
- Modelfile de Ollama v3.0: https://huggingface.co/lamonster87/codebot-8b-gguf/resolve/main/Modelfile.codebot-3.0-8b
- Pesos v2.0 archivados: https://huggingface.co/lamonster87/codebot-8b-gguf/resolve/main/codebot-8b.Q4_K_M.gguf
- Codigo del cluster SideQuestAI: https://github.com/lamontgreen87-maker/SideQuestAI
- Telemetria y estadisticas: https://sidequestai.org y https://sidequestai.org/stats.json
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base Qwen2.5-Coder-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Modelos relacionados del cluster: https://huggingface.co/lamonster87/lawrence-metabrain , https://huggingface.co/lamonster87/sciencebot-8b-gguf , https://huggingface.co/lamonster87/mathwhiz-prover , https://huggingface.co/lamonster87/sciencebot-4b-gguf
