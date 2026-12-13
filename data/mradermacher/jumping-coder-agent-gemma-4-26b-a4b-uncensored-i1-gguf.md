# mradermacher/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-i1-GGUF

## Resumen

Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored (en su variante i1-GGUF publicada por mradermacher) es una cuantizacion del modelo base de mismo nombre desarrollado por el usuario master-is-six. Se trata de un modelo derivado de la familia Gemma 4, con arquitectura Mixture of Experts (MoE) de 26B parametros totales y 4B activos por token, orientado a tareas de programacion, uso como agente y tool calling. El modelo base ha sido sometido a un proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) para producir una variante "uncensored" con comportamiento de rechazo cero, ademas de un modo dual de respuesta.

La relevancia de esta publicacion concreta reside en que mradermacher ofrece un conjunto amplio de cuantizaciones GGUF con calibracion imatrix (etiquetadas i1), lo que permite ejecutar un modelo MoE de 25.233 millones de parametros en hardware de consumo mediante quantizaciones de 8 a 16 GB. El modelo declara capacidades multimodales (vision) y soporte de tool calling, lo que lo situa en la categoria de modelos agente para entornos locales.

La licencia declarada es Apache 2.0 y los idiomas soportados son ingles y chino. El repositorio ocupa 301 GB e incluye todas las variantes de cuantizacion generadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Gemma 4, transformer |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | 4B (segun nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S (y superiores en el listado completo) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); repo estatico adicional en GGUF sin imatrix |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture of Experts derivada de Gemma 4, con 25,2 mil millones de parametros totales y aproximadamente 4 mil millones activos por token (de ahi la denominacion A4B). Esta configuracion permite un coste computacional por token similar al de un modelo denso de 4B, manteniendo la capacidad de representacion de un modelo mucho mayor. El modelo declara capacidades multimodales, con ficheros mmproj disponibles en el repositorio estatico para el procesamiento de vision.

El proceso de entrenamiento incluye una fase de post-entrenamiento orientada a programacion, uso agente y tool calling, seguida de una tecnica de abliteration que elimina las direcciones de activacion asociadas al rechazo de peticiones, dando lugar a un comportamiento "zero-refusal" y a un "modo dual uncensored". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La cuantizacion i1 de mradermacher utiliza calibracion imatrix, que mejora la fidelidad de las quantizaciones de baja precision respecto a las estaticas.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Generacion y razonamiento sobre codigo (etiqueta "coding").
- Tool calling y function calling (etiqueta "tool-calling").
- Uso como agente con razonamiento multi-paso (etiqueta "agent").
- Capacidades multimodales (vision) mediante ficheros mmproj.
- Comportamiento uncensored con rechazo cero y modo dual de respuesta.
- Soporte de ingles y chino.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").

## Casos de uso

- Asistente de programacion local: el modelo puede generar y revisar codigo en un entorno sin conexion, aprovechando su naturaleza MoE de 4B activos para mantener latencia baja en GPUs de consumo con cuantizaciones Q4.
- Agente autonomo con tool calling: su soporte declarado de function calling permite integrarlo en bucles de agente que invocan APIs, ejecutan comandos o consultan bases de datos en pipelines de automatizacion.
- Automatizacion de tareas de refactorizacion: con contexto conversacional multi-turno puede mantener el estado de una refactorizacion a lo largo de varias interacciones, aunque la longitud de contexto no esta documentada y debe validarse.
- Procesamiento de documentacion tecnica con imagenes: gracias a los ficheros mmproj, puede extraer informacion de diagramas y capturas integradas en documentacion de proyecto.
- Entornos de investigacion sobre alineacion y abliteration: al ser una variante uncensored, sirve para estudiar el efecto de la eliminacion de direcciones de rechazo en modelos MoE.
- Despliegue en estaciones de trabajo sin GPU de datacenter: las cuantizaciones IQ2 e IQ3 (9-12 GB) permiten ejecutar el modelo en GPUs consumer de 12-16 GB mediante llama.cpp u Ollama.
- Generacion de codigo en pipelines de CI/CD: la compatibilidad con endpoints y el formato GGUF facilitan su integracion en servidores de inferencia ligeros para tareas de revision automatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: i1-IQ1_S ~8,4 GB; i1-IQ2_M ~10,5 GB; i1-IQ3_S ~12,3 GB; i1-IQ4_XS ~14,0 GB; i1-Q4_K_S ~15,6 GB. Las cuantizaciones superiores (Q5, Q6) no aparecen completas en la informacion disponible.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4 y superiores con margen; RTX 4080/4070 Ti (16 GB) para IQ3 e IQ4; GPUs de 12 GB para IQ2. Para A100/H100 no hay datos de throughput publicados.
- Cabe en GPU consumer: si, en tarjetas de 12 GB o mas segun cuantizacion; las variantes IQ1 e IQ2 estan pensadas para entornos con VRAM limitada.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base usa transformers y el repo declara compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles. Al ser MoE con 4B activos, el coste por token es inferior al de un denso de 25B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored (i1-GGUF) | 25,2B / 4B | no disponible | Apache 2.0 | GGUF | Uncensored, vision, tool calling |
| Qwen3-30B-A3B-abliterated (mradermacher GGUF) | 30B / 3B | no disponible | no disponible | GGUF | Variante abliterated de Qwen3 MoE |
| Qwen4-35B-A3B-heretic-uncensored (mradermacher GGUF) | 35B / 3B | no disponible | no disponible | GGUF | Variante uncensored de Qwen4 MoE |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo uncensored con rechazo cero: no aplica filtros de seguridad, por lo que puede generar contenido danino, ilegal o sesgado; no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- La abliteration puede degradar capacidades generales y de razonamiento respecto al modelo original; no hay benchmarks que cuantifiquen esa perdida.
- Riesgo elevado de alucinacion en tareas factuales, agravado por la ausencia de datos de evaluacion.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible: debe verificarse antes de usarlo en tareas de contexto largo.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; el propio autor las describe como "for the desperate" o "mostly desperate".
- Licencia Apache 2.0 declarada, pero el modelo base es un derivado de Gemma 4, cuyos terminos originales pueden imponer restricciones adicionales que deben revisarse antes de uso comercial.
- El repositorio ocupa 301 GB; la descarga de variantes individuales debe hacerse de forma selectiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-i1-GGUF
- Perfil de mradermacher en Hugging Face: https://huggingface.co/mradermacher
- GitHub de mradermacher: https://github.com/mradermacher
- Ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
