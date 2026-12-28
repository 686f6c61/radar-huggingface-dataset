# Gydeai/oiics-3.0-qwen3-8b-GGUF

## Resumen

oiics-3.0-qwen3-8b-GGUF es la version cuantizada en formato GGUF del modelo Workplace Injury Coder (OSHA / OIICS 3.0), un modelo especializado en clasificar narrativas de accidentes laborales segun el estandar OIICS 3.0 (Occupational Injury and Illness Classification System) de la OSHA estadounidense. Lo desarrolla Gyde (DAI LABS) y se distribuye bajo licencia Apache 2.0 a traves de Hugging Face. La tarea concreta que resuelve es recibir un relato breve de una lesion en el puesto de trabajo y devolver codigos JSON con cuatro campos: naturaleza de la lesion, parte del cuerpo afectada, evento y fuente.

El modelo parte de Qwen3-8B, con un adaptador LoRA fusionado en los pesos y una plantilla de chat con el modo de razonamiento desactivado integrada. Los pesos completos suman 8.190.735.360 parametros y el repositorio GGUF ocupa 52,6 GB repartidos en varias cuantizaciones (Q8_0, Q6_K, Q5_K_M, Q4_K_M). Su relevancia practica es alta para equipos de seguridad laboral y analistas de siniestralidad: permite codificar informes OSHA de forma local, reproducible y con puntuaciones de confianza por campo, un flujo habitual en procesos de autoaceptacion con revision humana.

La model card indica que el adaptador original supero a otros 11 modelos evaluados, incluido Claude Opus 5.5, en los cuatro campos sobre 1.000 informes OSHA de 2025. Las versiones GGUF Q8_0, Q6_K y Q5_K_M se mantienen dentro de 0,2 puntos de precision media respecto al adaptador en una comprobacion de 500 informes. Este repositorio corresponde a la revision v1.1 (27 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3-8B con LoRA fusionado; detalle exacto no disponible) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M (recomendada), Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Tamanos de archivo declarados en la model card:

| Archivo | Tamano | Precision media (500 informes) | Diferencia |
|---|---:|---:|---:|
| `oiics-3.0-qwen3-8b-Q8_0.gguf` | 8,7 GB | 78,6 % | +0,1 |
| `oiics-3.0-qwen3-8b-Q6_K.gguf` | 6,7 GB | 78,3 % | -0,2 |
| `oiics-3.0-qwen3-8b-Q5_K_M.gguf` (recomendada) | 5,9 GB | 78,3 % | -0,2 |
| `oiics-3.0-qwen3-8b-Q4_K_M.gguf` | 5,0 GB | 77,4 % | -1,1 |

## Arquitectura y entrenamiento

El modelo es una version cuantizada de Workplace Injury Coder, cuyo punto de partida es Qwen3-8B. Sobre ese modelo base se ha aplicado un adaptador LoRA que despues se fusiono en los pesos, y las plantillas de chat incluida tienen el modo de razonamiento desactivado (plantilla "thinking-off"). No se especifica en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO en el proceso de ajuste.

El autor detalla que el adaptador original se evaluo sobre 1.000 informes OSHA de 2025 y obtuvo mejor precision que otros 11 modelos en los cuatro campos, mientras que las cuantizaciones GGUF se compararon contra el adaptador con 500 informes. El flujo de inferencia recomendado pide al modelo salida JSON estricta (temperatura 0) y el servidor debe exponer logprobs para calcular puntuaciones de confianza por campo mediante el script `code_injury.py`.

## Capacidades

- Generacion de texto orientada a la codificacion de narrativas de accidentes laborales segun OIICS 3.0.
- Salida estructurada en JSON estricto con cuatro claves: `nature`, `part_of_body`, `event` y `source`.
- Uso conversacional con plantilla de chat integrada (modo de razonamiento desactivado).
- Soporte de logprobs para obtener confianza por campo y automatizar la aceptacion de codigos.
- Capacidad multilingue limitada: solo ingles.
- Integracion con llama.cpp, Ollama, LM Studio y servidores compatibles con la API de llama-server.
- Funcion exclusiva de asistencia a la codificacion de informes; no toma decisiones sobre reclamaciones, prestaciones ni responsabilidades.

## Casos de uso

- Codificacion masiva de informes OSHA: introducir cada narrativa como mensaje de usuario y obtener JSON con los cuatro codigos OIICS 3.0, usando temperatura 0 para resultados reproducibles.
- Triaje con revision humana: solicitar logprobs, autoaceptar los codigos de alta confianza y derivar el resto a un codificador humano con el script `code_injury.py`.
- Analitica de siniestralidad: procesar lotes historicos de informes de 2025 o anteriores para construir series agregadas de naturaleza, parte del cuerpo, evento y fuente.
- Despliegue local en entornos con datos sensibles: usar Q5_K_M (5,9 GB) con llama-server o Ollama para que las narrativas de lesion no salgan de la infraestructura de la empresa.
- Validacion de calidad de datos: comparar codificaciones historicas con la salida del modelo para detectar discrepancias sistematicas en categorias concretas.
- Integracion en flujos de seguridad laboral: combinar el endpoint compatible con OpenAI en `http://127.0.0.1:8080/v1` con herramientas internas de gestion de incidentes para prellenar campos OIICS.
- Apoyo a peritajes e inspecciones: obtener una primera codificacion estandarizada de una narrativa antes de que un especialista revise el expediente.

## Benchmarks y rendimiento

Datos publicados en la model card (comprobacion de 500 informes, precision media sobre los cuatro campos respecto al adaptador original):

| Modelo / cuantizacion | Precision media | Diferencia vs adaptador |
|---|---:|---:|
| Q8_0 | 78,6 % | +0,1 |
| Q6_K | 78,3 % | -0,2 |
| Q5_K_M | 78,3 % | -0,2 |
| Q4_K_M | 77,4 % | -1,1 |

La model card indica que, en 1.000 informes OSHA de 2025, el adaptador original supero a otros 11 modelos evaluados (incluido Claude Opus 5.5) en los cuatro campos. No se han publicado en la informacion disponible los resultados detallados por campo ni las cifras de esos 11 modelos comparados. Las cuantizaciones GGUF no se compararon directamente contra Claude.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,0 GB (Q4_K_M), 5,9 GB (Q5_K_M), 6,7 GB (Q6_K) y 8,7 GB (Q8_0), mas el margen de la ventana de contexto y del servidor.
- GPU recomendadas: no especificadas por el autor. Por tamano, el modelo cabe con holgura en GPUs de consumo de 8 GB o mas en cuantizaciones Q5_K_M y Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con las cuantizaciones recomendadas; Q8_0 requiere al menos 10-12 GB practicos para dejar margen al contexto.
- Opciones de despliegue: llama-server (ejemplo oficial con `llama-server -hf Gydeai/workplace-injury-coder-us-osha-GGUF:Q5_K_M --port 8080`), llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea OIICS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oiics-3.0-qwen3-8b-GGUF (Q5_K_M) | 8,19 B (GGUF, 5,9 GB) | No disponible | 78,3 % de precision media en 4 campos (500 informes) | Apache 2.0 | Hugging Face, llama.cpp, Ollama |
| Workplace Injury Coder (adaptador original) | 8,19 B | No disponible | Referencia de precision sobre la que se miden las cuantizaciones; superior a 11 modelos en 1.000 informes | Apache 2.0 | Hugging Face |
| Claude Opus 5.5 | No disponible | No disponible | Segun la model card, por debajo del adaptador original en los cuatro campos | Propietaria | API comercial |

No se dispone de datos publicados en la informacion proporcionada sobre el rendimiento individual de los otros 11 modelos evaluados ni de sus parametros o contextos.

## Limitaciones y advertencias

- El modelo solo soporta ingles y esta disenado exclusivamente para el estandar OIICS 3.0 de la OSHA estadounidense.
- La model card advierte de que el modelo asiste en la codificacion de informes y no decide reclamaciones, prestaciones ni responsabilidades.
- Riesgo de alucinacion: como todo modelo generativo, puede devolver codigos validos en formato pero incorrectos en contenido; se recomienda verificar la salida JSON y usar logprobs.
- Los umbrales de confianza para autoaceptacion se fijaron sobre el adaptador original; las confianzas de los archivos GGUF difieren entre 0,004 y 0,058 de media segun archivo y campo (Q4_K_M es el que mas difiere). No se ha comprobado la precision en esos umbrales para cada archivo, por lo que hay que validarlos con datos propios antes de autocodificar.
- Q4_K_M pierde 2,6 puntos en el campo `source`; solo debe usarse si la memoria es limitada.
- El servidor debe devolver logprobs para obtener puntuaciones de confianza.
- La cuantizacion Q5_K_M se marca como recomendada por el autor.
- La licencia Apache 2.0 permite uso comercial, pero no se han publicado condiciones adicionales ni avisos legales especificos para el ambito de seguridad laboral.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gydeai/oiics-3.0-qwen3-8b-GGUF
- Modelo base: https://huggingface.co/Gydeai/workplace-injury-coder-us-osha
- Script de codificacion con logprobs: https://huggingface.co/Gydeai/workplace-injury-coder-us-osha/blob/main/code_injury.py
- Paper, blog, demo o repositorio adicional: no disponible en la informacion proporcionada.
