# AtomicChat/Qwen4-35B-A3B-Uncensored-Unlooped-2.0-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Unlooped-2.0-GGUF es una coleccion de pesos GGUF cuantizados y ajustados por AtomicChat a partir del modelo base Qwen/Qwen4-35B-A3B, un transformer de arquitectura mixture-of-experts (MoE) con 35 B de parametros totales y unos 3 B activos por token, segun la nomenclatura A3B del identificador. El ajuste "Unlooped 2.0" se centra en seguir instrucciones detalladas generando menos tokens, y la variante "Uncensored" elimina o reduce los mecanismos de rechazo del modelo base.

El repositorio pesa 35,4 GB y contiene dos ficheros GGUF en cuantizacion AD-IQ4_XS con calibracion imatrix, pensados para ejecutarse en llama.cpp y compatibles con endpoints compatibles con la API de chat. La publicacion es muy reciente (28 de diciembre de 2026), con una unica descarga y ningun "like" en el momento de redactar esta ficha, por lo que se trata de un preview con validacion externa limitada.

Su relevancia practica radica en que ofrece un MoE de gran tamano en un formato que cabe en una GPU de consumo de gama alta (con offloading) o en un servidor de gama media, con un ajuste orientado a instrucciones verificables y sin filtros de contenido, algo relevante para investigacion sobre seguridad, evaluacion de jailbreaks y despliegues con politicas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), segun los tags del repositorio; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (nombre comercial: 35B) |
| Parametros activos | No disponible (el identificador A3B sugiere ~3 B, sin confirmacion en la model card) |
| Longitud de contexto | No disponible en la model card; el ejemplo de arranque usa `-c 8192` |
| Tipos de cuantizacion | AD-IQ4_XS (con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos particiones: 22,63 GB y 12,80 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un modelo de lenguaje con arquitectura mixture-of-experts: solo una fraccion de los parametros se activa por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. La model card de este repositorio no detalla el numero de expertos, la dimension oculta ni el numero de capas, y tampoco documenta la composicion del dataset de preentrenamiento o si el modelo base empleo RLHF o DPO. Tampoco se especifica la longitud de contexto nativa del modelo base.

AtomicChat publica unicamente la parte de cuantizacion y ajuste: genera GGUF en AD-IQ4_XS con imatrix y aplica un ajuste propio denominado "Unlooped 2.0", que segun el autor se centra en seguir instrucciones detalladas con menos tokens generados. Incluye una plantilla de chat modificada (debe mantenerse activada con `--jinja`) con etiquetas think para el razonamiento interno. Los resultados reportados corresponden a una evaluacion interna de la candidata E11 y el propio autor advierte de que aun no ha emparejado los hashes de los ficheros probados con este preview, por lo que no pueden atribuirse cambios de comportamiento a los pesos de forma aislada.

## Capacidades

- Generacion de texto conversacional en un unico turno y multi-turno, con plantilla de chat integrada.
- Seguimiento de instrucciones con restricciones verificables (formato, numero de palabras, listas numeradas, verbos distintos por elemento), que es el eje del ajuste Unlooped 2.0.
- Modo de razonamiento intermedio mediante etiquetas think, que el autor contabiliza aparte de los tokens de salida.
- Reduccion del numero de tokens generados: el autor reporta un 41,3 % menos de tokens generados que Unlooped 1.0 en su muestra de 149 tareas.
- Comportamiento "uncensored": el ajuste busca reducir los rechazos, aunque el autor indica que no dispone de resultados separados de tasa de rechazo para esta build.
- Compatibilidad con llama.cpp y con endpoints compatibles con la API de chat.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de seguridad y estudios de jailbreak: al ser un ajuste sin filtros sobre un MoE de 35 B, sirve como sujeto de prueba para medir tasas de rechazo y deriva de comportamiento frente al modelo base Qwen/Qwen4-35B-A3B, comparando respuestas con y sin restricciones del sistema.
- Despliegue local en estacion de trabajo con GPU de consumo: con 35,43 GB en disco y cuantizacion de 4 bits, el modelo puede ejecutarse con offloading parcial en una RTX 4090 o 3090 y en Apple Silicon con memoria unificada de 48 GB o mas, usando llama-server.
- Automatizacion de tareas con instrucciones estrictas de formato: el ajuste prioriza cumplir restricciones verificables (listas numeradas, longitud exacta, verbos distintos) con menos tokens, lo que reduce coste y latencia en pipelines de generacion de informes o extraccion estructurada.
- Generacion de texto en entornos con politica de contenido propia: al no aplicar rechazos por defecto, equipos que ya disponen de su propia capa de moderacion pueden integrarlo sin conflictos entre filtros, por ejemplo en redaccion tecnica o analisis de contenido sensible para investigacion.
- Prototipado de asistentes conversacionales de bajo coste por token: al ser un MoE con pocos parametros activos, el throughput por peticion es mayor que el de un denso de 35 B, adecuado para pruebas de concepto y demos locales con presupuesto de hardware reducido.
- Servicio de inferencia autoalojado con API compatible: el ejemplo oficial arranca `llama-server` en el puerto 8080, lo que permite exponer el modelo a clientes que ya hablan el protocolo de chat y sustituir un endpoint en la nube por uno local.
- Analisis de instrucciones en lotes con control de tokens: el autor reporta un 35,9 % menos de tokens totales (entrada mas salida) que la version 1.0 en su muestra, lo que es util cuando el coste por lote o el limite de ventana son restrictivos.

## Benchmarks y rendimiento

Los datos provienen de la evaluacion interna del autor sobre una muestra de 149 tareas de IFBench e IFEval, comparando tres configuraciones completas (incluidos sus prompts). El autor advierte de que no ha emparejado los hashes de los ficheros probados con este preview y de que la muestra y los ajustes de puntuacion pueden diferir de evaluaciones anteriores.

| Metrica | Swift | Unlooped 1.0 | Unlooped 2.0 E11 |
|---|---:|---:|---:|
| Cuantizacion | Q4_K_M | AD-IQ4_XS | AD-IQ4_XS |
| IFBench | 55,00 % | 50,00 % | 56,67 % |
| IFEval | 75,28 % | 71,91 % | 80,90 % |
| Tareas superadas | 100/149 | 94/149 | 106/149 |
| Tasa global de exito | 67,11 % | 63,09 % | 71,14 % |
| Respuestas cortadas por limite de tokens | 8 | 10 | 6 |

| Tokens en 149 tareas | Swift | Unlooped 1.0 | Unlooped 2.0 E11 |
|---|---:|---:|---:|
| Entrada | 11.928 | 11.928 | 18.633 |
| Generados (incluye razonamiento) | 146.672 | 202.339 | 118.756 |
| Solo razonamiento | 87.921 | 125.674 | 76.200 |
| Entrada + generados | 158.600 | 214.267 | 137.389 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras baterias generales en la informacion disponible, y el propio autor senala que IFBench e IFEval miden seguimiento de instrucciones, no tasas de rechazo.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 35,43 GB en disco en AD-IQ4_XS; en memoria se necesita aproximadamente esa cifra mas la cache KV, que crece con la longitud de contexto. Con `-c 8192` el margen adicional es de varios GB, no cuantificado en la model card.
- GPU recomendadas: A100 80 GB, H100 80 GB o L40S 48 GB para carga completa en GPU; A6000 48 GB como alternativa de gama profesional.
- GPU de consumo: no cabe completo en 24 GB; en RTX 4090 o RTX 3090 (24 GB) funcionaria solo con offloading parcial a CPU, con la consiguiente caida de velocidad. Encaja mejor en Apple Silicon con 48 GB o 64 GB de memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-server` o `llama-cli`) con soporte Qwen4 y `--jinja` para la plantilla de chat; los dos ficheros GGUF deben estar en la misma carpeta con sus nombres originales y se abre la parte 1. El autor indica compatibilidad con endpoints compatibles con la API de chat; no se menciona vLLM, TGI ni Ollama en la informacion proporcionada.
- Latencia y throughput: no disponibles. Solo se publica el consumo de tokens en las 149 tareas (118.756 tokens generados en la configuracion E11), no medidas de velocidad en hardware concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | IFEval / IFBench | Tokens generados (149 tareas) |
|---|---|---|---|---:|---:|
| Qwen4-35B-A3B Unlooped 2.0 (AD-IQ4_XS) | 56,4 B totales (56.376.690.560) | No disponible | Apache 2.0 | 80,90 % / 56,67 % | 118.756 |
| Qwen4-35B-A3B Unlooped 1.0 (AD-IQ4_XS) | 56,4 B totales (modelo base compartido) | No disponible | Apache 2.0 | 71,91 % / 50,00 % | 202.339 |
| Qwen4-35B-A3B "Swift" (Q4_K_M) | 56,4 B totales (modelo base compartido) | No disponible | Apache 2.0 | 75,28 % / 55,00 % | 146.672 |
| Qwen/Qwen4-35B-A3B (modelo base) | 56,4 B totales | No disponible | Apache 2.0 | No disponible | No disponible |

Todas las alternativas comparten el modelo base Qwen/Qwen4-35B-A3B, por lo que las diferencias se atribuyen a la cuantizacion, la plantilla de chat y el ajuste, no de forma aislada a los pesos. No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad, MMLU ni tareas de conocimiento; un ajuste que reduce los rechazos puede aumentar la probabilidad de afirmar contenido dudoso en lugar de declinar la respuesta.
- Seguridad y contenido: el ajuste se declara "uncensored" y el autor no ofrece tasa de rechazo medida para esta build, por lo que no hay forma de cuantificar hasta que punto el modelo rechaza peticiones daninas. Para produccion requiere una capa de moderacion y politicas de uso propias.
- Sesgos: no disponibles; no se documenta la composicion de los datos de entrenamiento ni de ajuste.
- Idiomas: la model card no lista idiomas soportados. El modelo base se distribuye bajo el nombre Qwen, pero el comportamiento multilingue de este ajuste concreto no esta verificado.
- Contexto: la longitud real no se documenta; el autor solo muestra un arranque con 8192 tokens. No hay garantia de estabilidad mas alla de ese valor.
- Validacion incompleta: el autor indica que aun no ha emparejado los hashes de los ficheros probados con este preview; los benchmarks corresponden a la candidata E11 y no necesariamente a los ficheros publicados.
- Caveat de medicion: los resultados comparan configuraciones completas (prompts incluidos) y la entrada del 2.0 tiene 45 tokens mas por tarea que las 1.0 y Swift, lo que impide aislar el efecto del ajuste.
- Madurez del repositorio: una descarga y cero "like" desde el 28 de diciembre de 2026; apenas cuatro dias de existencia. No existe evidencia comunitaria de estabilidad, calidad ni incidentes.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar que las condiciones del modelo base Qwen/Qwen4-35B-A3B son compatibles con el uso previsto y con la redistribucion de la cuantizacion.
- Integridad de ficheros: para un despliegue en produccion hay que verificar las dos particiones contra SHA256SUMS; el autor advierte de que la parte 2 comparte checksum con la version 1.0, un error de gestion de ficheros (mezclar partes de versiones distintas) provocaria cargas corruptas.

## Enlaces

- Repositorio HF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Unlooped-2.0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version anterior (Unlooped 1.0): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Unlooped-GGUF
- Sumas de verificacion: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Unlooped-2.0-GGUF/blob/main/SHA256SUMS
- Parte 1 (22,63 GB): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Unlooped-2.0-GGUF/resolve/main/Qwen4-35B-A3B-Unlooped-2.0-AD-IQ4_XS-00001-of-00002.gguf
- Parte 2 (12,80 GB): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Unlooped-2.0-GGUF/resolve/main/Qwen4-35B-A3B-Unlooped-2.0-AD-IQ4_XS-00002-of-00002.gguf
- Proyecto Atomic Chat: https://atomic.chat/
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Repositorio Atomic-Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Discord del autor: https://discord.gg/8wGSsvmg4V
- Perfil del autor en X: https://x.com/atomic_chat_hq
- API gestionada indicada por el autor: https://aimlapi.com/uncensored-ai
