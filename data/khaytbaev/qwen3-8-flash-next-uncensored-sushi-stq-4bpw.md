# khaytbaev/Qwen3.8-Flash-Next-Uncensored-Sushi-STQ-4bpw

## Resumen

Qwen3.8-Flash-Next-Uncensored-Sushi-STQ-4bpw es una cuantizacion de 4 bits por peso (4bpw) del modelo Qwen3.8-Flash-Next-Uncensored, un derivado "abliterated" (sin las capas de rechazo) del modelo base Qwen/Qwen3.8-Flash-Next de Qwen. La ficha corresponde al repositorio publicado por el usuario khaytbaev en Hugging Face, con pipeline `image-text-to-text`, lo que indica que el modelo base es multimodal (entrada de imagen y texto, salida de texto) y de arquitectura MoE segun las etiquetas del repositorio.

El repositorio aplica el formato de cuantizacion "Sushi STQ" (Sushi Tensor Quantization), orientado a ejecucion en Apple Silicon, con un peso medio de 4 bits. El modelo esta marcado como "uncensored" y "abliterated", es decir, se ha modificado para eliminar los comportamientos de rechazo tipicos del modelo alineado original, lo que lo hace relevante para investigadores que estudian seguridad, alineacion y comportamiento de modelos sin filtros, pero tambien incrementa los riesgos de uso indebido.

La informacion disponible en la ficha de Hugging Face es muy limitada: no se publican parametros, longitud de contexto, idiomas ni resultados de benchmarks. El acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face. La licencia declarada es qwen-community-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun etiquetas del repositorio; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4bpw (Sushi STQ), orientado a Apple Silicon |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiqueta `license:other`) |
| Formato de pesos | no disponible (cuantizacion STQ para Apple Silicon) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-Flash-Next es un modelo de la familia Qwen con arquitectura MoE, segun las etiquetas del repositorio (`moe`, `qwen4_exp`). El pipeline declarado es `image-text-to-text`, lo que implica capacidad multimodal de entrada (imagen y texto) con salida de texto. No se dispone de informacion sobre el numero de parametros totales o activos, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Sobre el proceso de cuantizacion: el repositorio aplica "Sushi STQ" a 4 bits por peso, una tecnica orientada a la ejecucion eficiente en chips Apple Silicon (etiqueta `apple-silicon`). El modelo deriva de orcarouter/Qwen3.8-Flash-Next-Uncensored, que a su vez es una version "abliterated" del modelo base; la abliteracion consiste en identificar y neutralizar las direcciones de activacion asociadas al rechazo, lo que elimina los filtros de seguridad del modelo alineado. No se dispone de detalles sobre el metodo exacto de abliteracion ni sobre la calibracion de la cuantizacion.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base Qwen3.8-Flash-Next.
- Procesamiento multimodal de entrada: imagenes y texto (pipeline `image-text-to-text`).
- Comportamiento "uncensored": el modelo ha sido modificado para no rechazar solicitudes que el modelo alineado rechazaria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un modelo sin capas de rechazo frente a uno alineado, comparando respuestas en conjuntos de prompts de evaluacion de seguridad. Es adecuado para este fin por su condicion de "abliterated" documentada en el repositorio.
- Evaluacion de tecnicas de cuantizacion en Apple Silicon: al estar cuantizado a 4bpw con Sushi STQ, sirve para medir la degradacion de calidad frente al modelo en precision completa en equipos con chips Apple (M-series), un escenario poco cubierto por otras cuantizaciones.
- Procesamiento de imagenes y texto en local: el pipeline `image-text-to-text` permite tareas de descripcion de imagenes o respuesta a preguntas visuales en un Mac, sin depender de servicios en la nube, gracias a la cuantizacion de 4 bits.
- Analisis de contenido sensible en entornos controlados: investigadores que necesitan respuestas sin filtros para estudiar sesgos, toxicidad o comportamiento en dominios restringidos pueden usar el modelo como objeto de estudio, no como producto final.
- Prototipado de aplicaciones multimodales en local: desarrolladores que quieran probar flujos de vision-lenguaje en un Mac antes de desplegar en infraestructura mayor pueden usar esta cuantizacion como banco de pruebas.
- Estudio de la transferencia de la abliteracion tras cuantizacion: permite comprobar si la eliminacion de rechazos se mantiene despues de cuantizar a 4 bits, un caso de interes para quien investiga la robustez de las modificaciones de alineacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser una cuantizacion de 4bpw, el requisito depende del numero de parametros del modelo base, que no se ha publicado. En Apple Silicon la memoria unificada actua como limite practico.
- GPU recomendadas: no disponible. El repositorio esta orientado a Apple Silicon (etiqueta `apple-silicon`), por lo que se espera ejecucion en chips M-series de Apple; no hay datos sobre compatibilidad con GPU NVIDIA.
- Cabe en GPU de consumo: no disponible; no se especifica el tamano del modelo ni el formato de pesos.
- Opciones de despliegue: no disponible. El formato STQ no es compatible con los runners habituales (llama.cpp, vLLM, Ollama, TGI) salvo que exista un runtime especifico de Sushi, que no se documenta en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-Uncensored-Sushi-STQ-4bpw | no disponible | no disponible | qwen-community-1.0 | Gated en Hugging Face |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | qwen-community-1.0 | Hugging Face |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de parametros para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo es "uncensored" y "abliterated": no aplica los filtros de rechazo del modelo alineado, por lo que puede generar contenido danino, ilegal o inseguro. No es apto para aplicaciones de cara al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion a 4bpw puede degradar la fidelidad respecto al modelo en precision completa.
- Limitaciones de contexto e idioma: no disponibles; no se ha publicado la longitud de contexto ni la lista de idiomas soportados.
- Restricciones de licencia: la licencia qwen-community-1.0 impone condiciones de uso comunitario; es necesario revisar el texto completo antes de cualquier uso comercial. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveat de produccion: el formato de cuantizacion STQ y la orientacion a Apple Silicon implican que el modelo puede no ser desplegable en infraestructura estandar de servidores GPU sin herramientas adicionales no documentadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/khaytbaev/Qwen3.8-Flash-Next-Uncensored-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next (referenciado en la ficha)
- Modelo intermedio: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored (referenciado en la ficha)
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la busqueda web proporcionada.
