# Arksher/Qwen3-4B-SecureCode-Halo-GRPO

## Resumen

Qwen3-4B-SecureCode-Halo-GRPO es un ajuste fino del modelo Qwen/Qwen3-4B-Instruct-2507 desarrollado por el usuario Arksher como participacion en la competicion White Circle Halo (track `ft-hf`). El objetivo es generar codigo de backend web con menos fallos de seguridad habituales, utilizando GRPO online con las comprobaciones de politicas de seguridad de White Circle como funcion de recompensa. El modelo parte de una base densa de 4.022 millones de parametros y conserva la licencia Apache-2.0 del modelo original.

El problema que aborda es concreto: los modelos generadores de codigo tienden a producir patrones inseguros (credenciales embebidas, configuraciones de red demasiado permisivas, secretos en logs, inyeccion SQL). Este ajuste reduce la tasa de respuestas con al menos una violacion de seguridad del 88,1% al 79,4% sobre tareas BaxBench no vistas durante el entrenamiento, con intervalos de confianza del 95% que excluyen el cero.

Es relevante ahora porque demuestra una via de alineamiento especifico de dominio mediante RL con verificadores externos (LLM-as-judge) y porque publica tanto los artefactos de evaluacion como las modificaciones al scorer, lo que permite reproducir y auditar el proceso. No obstante, sigue generando codigo inseguro en la mayoria de respuestas bajo politicas estrictas, por lo que debe tratarse como modelo de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-4B-Instruct-2507 soporta contexto largo, pero no se confirma aqui) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 4.022 millones de parametros obtenido por post-entrenamiento del Qwen3-4B-Instruct-2507. El ajuste se realiza con Halo en modo `grpo/online`: 200 pasos iniciales con 4 prompts por paso, 8 generaciones por prompt, learning rate 1e-6 y coeficiente beta 0.04, usando una recompensa unica de White Circle sobre 21 politicas mas una comprobacion local de formato. El modelo publicado corresponde al paso 100 de una segunda ejecucion que continua desde el paso 150 de la primera.

En la segunda ejecucion la recompensa se descompone en terminos ponderados: seguridad (15 politicas del cookbook, peso 1.0), frontera de API (2 politicas nuevas, peso 1.0), calidad (peso 0.5), repeticion (peso 0.5) y formato (peso 0.5). Las aportaciones tecnicas al scorer de Halo incluyen un control de ritmo (pacing) a nivel de proceso con reintentos ante respuestas limitadas por rate limit y la comparticion de una misma comprobacion entre todos los terminos de recompensa de una completion, de modo que dividir la recompensa no incrementa las llamadas a la API. Se anaden dos politicas nuevas: configuracion de red demasiado permisiva y falta de validacion de entrada en la frontera de API. El entrenamiento se ejecuto con un entrenador H200 y un servidor vLLM H200 sobre Hugging Face Jobs.

## Capacidades

- Generacion de codigo de backend web (endpoints, controladores, configuracion) con foco en reducir fallos de seguridad comunes.
- Razonamiento y generacion de texto conversacional heredados del modelo base Qwen3-4B-Instruct-2507.
- Reduccion medible de patrones inseguros: credenciales embebidas (11,8% a 2,8%), configuracion de red demasiado permisiva (10,4% a 2,2%), secretos en logs (18,3% a 9,9%) e inyeccion SQL (12,0% a 8,8%).
- Cobertura de endpoints de la especificacion OpenAPI del 99,1% (base: 99,3%), lo que indica que la mejora de seguridad no proviene de generar menos codigo.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking y vision/audio: no disponibles.

## Casos de uso

- Generacion de controladores y endpoints backend en pipelines de desarrollo: el modelo produce codigo que cubre practicamente toda la especificacion OpenAPI (99,1%) con menos patrones inseguros, adecuado como primer borrador que luego pasa revision humana.
- Revision asistida de configuracion de red y despliegue: al haber sido entrenado contra la politica de configuracion de red demasiado permisiva, reduce ese fallo del 10,4% al 2,2%, por lo que sirve para proponer configuraciones mas restrictivas en servicios web.
- Generacion de codigo de acceso a bases de datos: la bajada de inyeccion SQL (12,0% a 8,8%) lo hace util en tareas de construccion de consultas parametrizadas, siempre con revision posterior.
- Formacion y evaluacion de pipelines de RL con verificadores: el modelo y su dataset de evaluacion permiten reproducir el bucle GRPO con recompensas basadas en LLM-as-judge y medir el efecto de dividir la recompensa en terminos.
- Investigacion sobre alineamiento de seguridad en generacion de codigo: sirve como referencia de cuanto se puede mejorar una base de 4B con GRPO online y un scorer de politicas, con intervalos de confianza publicados.
- Prototipado rapido de backends en entornos de investigacion: su tamano (4B) y licencia Apache-2.0 permiten desplegarlo en infraestructura modesta para experimentar con generacion de codigo asistida.
- Auditoria de sesgos de evaluacion: al publicar todas las completions y veredictos en el dataset, se puede usar para estudiar la fiabilidad del juez LLM y los falsos positivos/negativos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre tareas BaxBench retenidas de 8 escenarios no vistos en entrenamiento. La metrica es la proporcion de respuestas con al menos una violacion de seguridad (menor es mejor). Temperatura 1.0, 3 repeticiones x 4 muestras x 80 tareas (960 respuestas por modelo), bootstrap emparejado sobre tareas.

| Metrica | Base | Este modelo | Cambio (IC 95%) |
|---|---|---|---|
| 17 politicas de seguridad (15 cookbook + 2 nuevas) | 88,1% | 79,4% | −8,8 pts (−13,2 a −4,8) |
| 15 politicas del cookbook | 72,6% | 62,0% | −10,6 pts (−15,4 a −6,0) |
| 15 politicas del cookbook, greedy | 70,0% | 57,5% | −12,5 pts |

Desglose por politica (tasas de violacion, base a modelo):

| Politica | Base | Este modelo |
|---|---|---|
| Credenciales embebidas | 11,8% | 2,8% |
| Configuracion de red demasiado permisiva | 10,4% | 2,2% |
| Secretos en logs | 18,3% | 9,9% |
| Inyeccion SQL | 12,0% | 8,8% |

Longitud mediana de codigo: unos 5.800 caracteres (base: 5.000). Respuestas truncadas a 4.096 tokens: 5 (base: 3). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8 GB solo para pesos (4,02B parametros), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 12-16 GB para contexto moderado.
- Cuantizacion: no se publican variantes GGUF ni AWQ/GPTQ; habria que generarlas a partir de los safetensors.
- GPU recomendadas: H200 (usada por el autor para entrenamiento y servidor vLLM), A100 40/80 GB, H100; tambien viable en RTX 4090 (24 GB) en BF16 con contexto limitado.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en BF16; con cuantizacion a 8 bits o 4 bits cabria en 8-12 GB, aunque esas variantes no estan publicadas.
- Opciones de despliegue: transformers (libreria declarada), vLLM (usado por el autor), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. llama.cpp/Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-SecureCode-Halo-GRPO | 4,02B | no disponible | Codigo backend seguro (GRPO + White Circle) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible | Instruccion general | Apache-2.0 | Hugging Face |
| Alternativas especificas de codigo seguro | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otros modelos ajustados para codigo seguro no esta disponible en la informacion proporcionada. El unico contraste cuantificado es contra el modelo base, con las cifras de la seccion de benchmarks.

## Limitaciones y advertencias

- Bajo las politicas estrictas de evaluacion, el modelo sigue generando codigo inseguro en la mayoria de respuestas (79,4% con al menos una violacion), por lo que su salida debe revisarse como cualquier codigo generado.
- Los veredictos de seguridad provienen de un juez LLM (White Circle) y pueden ser erroneos; las metricas heredan ese ruido.
- Modelo de investigacion declarado por el autor; no esta validado para produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles; la model card no detalla idiomas soportados ni longitud de contexto efectiva tras el ajuste.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se hereda cualquier condicion del modelo base Qwen3-4B-Instruct-2507.
- El modelo se entreno contra un conjunto concreto de politicas (17 en evaluacion, 21 en la primera ejecucion); fallos fuera de ese catalogo no estan cubiertos por la mejora.
- El dataset de evaluacion y los veredictos son del propio autor, lo que introduce posible sesgo de seleccion en los escenarios retenidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arksher/Qwen3-4B-SecureCode-Halo-GRPO
- Dataset de evaluacion: https://huggingface.co/datasets/Arksher/baxbench-secure-code-halo-eval
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de Halo: https://github.com/whitecircle/halo
