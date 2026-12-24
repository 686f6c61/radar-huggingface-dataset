# n3f0r228/SVMini-4B

## Resumen

SVMini-4B es un ajuste fino mediante LoRA de Qwen/Qwen3.5-4B, desarrollado por el usuario n3f0r228 para el proyecto PaperSVM. Resuelve dos tareas muy acotadas: extraer filas exactas de tablas de informes SEC ya parseados y redactar pruebas cortas en Lean 4. El modelo se distribuye como GGUF Q4_K_M fusionado (2,6 GiB) para llama.cpp y como adaptador LoRA (81 MiB) sobre el modelo base, con licencia Apache-2.0.

Su relevancia practica reside en el despliegue en CPU: con 3,1 GiB de RAM en contexto de 4.096 tokens, sin GPU, y con una latencia de 3 a 4 segundos por respuesta en una NVIDIA L4 o de 110 a 188 segundos en 4 hilos de un AMD EPYC 7282. El modelo no está pensado como asistente generalista, sino como pieza de un pipeline donde unas reglas deterministas deciden las acciones que implican valor económico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B); ajuste fino LoRA, r=16, alpha=32, dropout=0,05, 106 pasos |
| Parametros totales | No disponible (el autor indica que el recuento de parámetros no está verificado; el modelo base es Qwen3.5-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens en llama.cpp; entrenamiento con ejemplos de hasta 3.072 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M fusionado (2,6 GiB); adaptador LoRA en safetensors (81 MiB); el repositorio ocupa 2,8 GB |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador) y GGUF (modelo fusionado) |

## Arquitectura y entrenamiento

SVMini-4B es un ajuste fino de solo texto sobre Qwen/Qwen3.5-4B (commit 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) aplicando LoRA con rango 16, alpha 32 y dropout 0,05 durante 106 pasos, con longitud máxima de 3.072 tokens. El corpus consta de 880 ejemplos verificados (848 de entrenamiento y 32 de validación), de los cuales 782 se generaron mediante scripts y 98 provienen de Qwen4-35B-A3B; todo el material está publicado en el dataset n3f0r228/SVMini-Bench, que usa el nombre temprano OpenProto en las cadenas de prompt.

El entrenamiento no incluye RLHF ni DPO. La ablación de profesor indica que la mayor parte de la mejora procede del corpus SFT verificado y no de los 98 ejemplos destilados: el control sin profesor puntuó 92/200 frente a 88/200 de SVMini-4B. El formato de prompt requiere el mensaje de sistema del ejemplo de Micron seguido de un objeto JSON con los campos market, extract y clock_ts; el autor recomienda desactivar el modo de razonamiento mediante enable_thinking a false y fijar temperature a 0. La ventana de 262.144 tokens se hereda del modelo base.

## Capacidades

- Extraccion de filas concretas de tablas de informes SEC (50/50 en la familia de tareas de extracción de filas del benchmark propio).
- Redaccion de pruebas cortas en Lean 4 (20/50 en pass@1 y 24/50 en pass@4, con un coste de 8,6K tokens).
- Rechazo de peticiones invalidas: 14/20, por debajo del control sin profesor (16/20).
- Generacion de JSON estricto en la tarea de extraccion, con los campos esperados como final_value.
- Multilingue: no; solo ingles.
- Vision y audio: no disponibles.
- Tool calling y razonamiento multi-paso: no soportados de forma fiable (0/40 en la familia de llamadas a herramientas multi-paso del benchmark).
- Modo de razonamiento: disponible en el modelo base, pero el autor recomienda desactivarlo (etiquetas think desactivadas con enable_thinking a false).

## Casos de uso

- Extraccion de cifras financieras de informes SEC: el modelo recibe un JSON con el mercado, el extracto de la tabla y una marca temporal, y devuelve un JSON con el valor exacto de una fila (por ejemplo, 46.497 millones de dólares de ingresos DRAM de Micron en lugar del total de 63.613 millones); requiere las reglas deterministas fuera del modelo para validar.
- Redaccion de pruebas de certificacion en Lean 4: dado un extracto contable, el modelo propone un lema y una prueba breve verificable, con un coste de 8,6K tokens por tarea, adecuado para pipelines de auditoria formal.
- Despliegue en CPU sin GPU: la version GGUF Q4_K_M corre en llama.cpp con 3,1 GiB de RAM en contexto de 4.096 tokens, lo que permite ejecutar el pipeline en portatiles o servidores sin acelerador.
- Automatizacion documental en servidores modestos: con 6,9 GiB de RAM el modelo cubre contextos de 131.072 tokens, util para cargar tablas largas de informes financieros en una unica peticion.
- Anonimizacion y filtrado de solicitudes invalidas: la tarea de rechazo (14/20) sirve como primera capa para descartar peticiones fuera de dominio antes de invocar reglas deterministicas.
- Motor de investigacion reproducible: al estar el corpus y el codigo de evaluacion publicados, se puede reentrenar el adaptador con datos propios para un dominio contable distinto.
- Extraccion de filas con patrones variables: en un control con las tareas de informe sin el campo row_locator_pattern, el modelo mantuvo 50/50, por lo que es util para tablas que no siguen patrones fijos.

## Benchmarks y rendimiento

Evaluacion sobre SVMini Bench (split test congelado, 200 tareas), modelo sin politica de cartera:

| Familia de test | SVMini-4B | Control sin profesor | Qwen3.5-4B base | Qwen4-35B-A3B |
|---|---:|---:|---:|---:|
| Extraccion de filas de informe (50) | 50 | 50 | 42 | 50 |
| Pruebas Lean 4, pass@1 (50) | 20 | 20 | 6 | 23 |
| Pruebas Lean 4, pass@4 (50) | 24 | 26 | 11 | 31 |
| Rechazo de peticiones invalidas (20) | 14 | 16 | 12 | 14 |
| Llamadas a herramienta multi-paso (40) | 0 | 0 | 8 | 14 |
| Decision de admision de operacion (40) | 0 | 0 | 0 | 0 |
| Total (200, con pass@4) | 88 | 92 | 73 | 109 |

Con reglas deterministicas de politica de cartera:

| Sistema | Total (200) |
|---|---:|
| SVMini-4B | 129 |
| Control sin profesor | 131 |
| Qwen3.5-4B base | 116 |
| Qwen4-35B-A3B | 150 |
| Baseline por script sin LLM | 163 |

En pruebas Lean 4 con pass@4, SVMini-4B resolvio 24/50 con 8,6K tokens, frente a 21/50 de Kimina-Prover-Distill-1.7B (347K tokens) y 14/50 de Pythagoras-Prover-4B (204K tokens). En tres informes SEC reales de PaperSVM (Micron, NVIDIA y Oracle, entre 8 y 24 filas) obtiene 3/3. La version GGUF publicada se verifico en dev (21/50 sin politica y 30/50 con politica), en las 50 tareas de informe sin patron (50/50) y en los tres informes reales (3/3). Una prueba corta de contexto largo (44K a 118K tokens con texto relleno) obtuvo 8/9.

## Requisitos de hardware

- Memoria RAM pico con llama.cpp b13563 en 4 hilos de CPU: 3,1 GiB para contexto de 4.096 tokens, 3,4 GiB para 8.192, 3,9 GiB para 32.768, 6,9 GiB para 131.072 y 10,9 GiB para 262.144.
- Sin la opcion --no-repack, el consumo aumenta en torno a 1,5 GiB de RAM.
- Cabe en cualquier equipo con 4 GiB de RAM libre y no requiere GPU; no se especifica VRAM porque el autor no publica requisitos para GPU.
- Latencia medida: 3 a 4 segundos por respuesta en una NVIDIA L4; 110 a 188 segundos en 4 hilos de un AMD EPYC 7282.
- Despliegue recomendado con llama.cpp (llama-server -m SVMini-4B-Q4_K_M.gguf -c 8192 -np 1 --cache-ram 0 --no-repack --port 8080); tambien se puede cargar el adaptador LoRA de 81 MiB sobre Qwen3.5-4B.
- No se han publicado datos de throughput ni de latencia para vLLM, TGI u Ollama.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado Lean pass@4 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SVMini-4B | Base 4B (LoRA) | 262.144 tokens | 24/50 (8,6K tokens) | Apache-2.0 | GGUF Q4_K_M y LoRA |
| Qwen3.5-4B (base) | 4B | 262.144 tokens | 11/50 | Apache-2.0 | Hugging Face |
| Kimina-Prover-Distill-1.7B | 1,7B | No disponible | 21/50 (347K tokens) | No disponible | No disponible |
| Pythagoras-Prover-4B | 4B | No disponible | 14/50 (204K tokens) | No disponible | No disponible |
| Qwen4-35B-A3B | 35B (MoE) | No disponible | 31/50 | No disponible | No disponible |

## Limitaciones y advertencias

- Alcance muy estrecho: el modelo esta entrenado para proponer filas de informes y borradores de pruebas Lean; no planifica llamadas a herramientas (0/40) ni aprueba operaciones (0/40).
- En PaperSVM las reglas deterministicas deciden si se firma la operacion; no debe usarse como firmante autonomo ni como asesor financiero.
- Riesgo de alucinacion en cifras fuera del formato previsto: el JSON esperado y la temperatura 0 reducen la variabilidad, pero no la eliminan.
- El benchmark propio es sintetico (5 a 6 filas por tarea, segmento y periodo nombrados, etiqueta XBRL en 30/50 y campo row_locator_pattern en el split congelado); un script sin LLM obtiene 163/200, por lo que los resultados deben interpretarse en ese marco.
- Supera el control sin profesor en algunos apartados pero queda por debajo en el total (88 frente a 92) y en rechazo de peticiones invalidas (14/20 frente a 16/20).
- Solo ingles.
- Los ejemplos de entrenamiento llegan a 3.072 tokens; la extensión a contextos largos no se valido a fondo (8/9 en un test corto con texto relleno).
- Licencia Apache-2.0 (igual que el modelo base), sin restricciones conocidas de uso comercial; debe consultarse el archivo NOTICE para atribucion de modificaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/n3f0r228/SVMini-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de evaluacion: https://huggingface.co/datasets/n3f0r228/SVMini-Bench
- Repositorio PaperSVM: https://github.com/kartsan03/papersvm
- Informe completo del modelo: https://github.com/kartsan03/papersvm/blob/main/docs/model-report.md
- Demo en vivo: https://papersvm.cryptobebra.xyz
