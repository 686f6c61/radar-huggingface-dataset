# Morse-AI/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Morse-AI/Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B, publicada por el usuario Morse-AI. Se trata de una variante "abliterated" (tambien etiquetada como "uncensored") del modelo base de Qwen, en la que se han eliminado o atenuado los mecanismos de rechazo aprendidos durante el alineamiento, con el objetivo de facilitar tareas de red-teaming, investigacion sobre seguridad y generacion de contenido sin las restricciones habituales de los modelos alineados.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros nominales (la etiqueta A3B indica aproximadamente 3.000 millones de parametros activos por token). Sin embargo, el dato de parametros reportado en safetensors para este repositorio es de 55.518.065.792, una cifra que no coincide con la nomenclatura del nombre y que conviene tratar con cautela. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales de entrada (imagen y texto), aunque la informacion disponible no detalla la arquitectura de vision.

La relevancia de esta ficha radica en que ofrece una via de despliegue local en llama.cpp de un modelo MoE de gran tamano con capacidades declaradas de razonamiento, tool calling y uso agentico, pero con las advertencias propias de una variante sin alinear y de una publicacion de terceros no oficial. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; pipeline image-text-to-text |
| Parametros totales | 55.518.065.792 (dato safetensors del repo); nombre comercial 35B-A3B |
| Parametros activos | Aproximadamente 3.000 millones (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors como base del modelo original) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts, en la que solo una fraccion de los parametros totales se activa por token (aproximadamente 3.000 millones segun la nomenclatura A3B). Esta publicacion concreta es una cuantizacion GGUF del modelo base, realizada por un tercero (Morse-AI), orientada a inferencia local con llama.cpp. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo original.

La variante se presenta como "abliterated" y "uncensored", lo que implica una modificacion de los pesos orientada a suprimir las respuestas de rechazo. No se dispone de documentacion tecnica sobre el metodo exacto de abliteration aplicado, el grado de intervencion ni las posibles perdidas de capacidad asociadas. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y modos de pensamiento (la model card menciona etiquetas think, sin detallar su funcionamiento).
- Generacion y asistencia en codigo.
- Tool calling y function calling.
- Uso agentico y razonamiento multi-paso.
- Entrada multimodal image-text-to-text (segun el pipeline declarado).
- Comportamiento sin censura orientado a red-teaming y generacion sin restricciones de rechazo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite generar respuestas que un modelo alineado rechazaria, lo que resulta util para construir conjuntos de pruebas adversarios y auditar filtros de moderacion en pipelines propios.
- Investigacion sobre alineamiento y abliteration: comparar las respuestas de esta variante con las del Qwen4-35B-A3B original permite estudiar que capacidades se degradan al eliminar los mecanismos de rechazo.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF, puede ejecutarse con llama.cpp en equipos sin GPU de datacenter, lo que facilita prototipado offline y entornos con requisitos de privacidad.
- Generacion de codigo en entornos controlados: el soporte declarado de tool calling y function calling permite integrarlo en asistentes de desarrollo y pipelines internos de CI/CD, siempre con revision humana.
- Agentes multi-paso: las capacidades agenticas declaradas permiten construir flujos que encadenan llamadas a herramientas y razonamiento intermedio para tareas de automatizacion.
- Experimentacion multimodal: el pipeline image-text-to-text sugiere uso en tareas que combinan imagen y texto, como descripcion o analisis de capturas en entornos de investigacion.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido editorial donde los filtros de rechazo del modelo alineado resultan un obstaculo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repo ocupa 59,4 GB, por lo que las cuantizaciones de mayor calidad requeriran del orden de decenas de GB de memoria o RAM.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cabria esperar A100/H100 para las variantes de mayor precision.
- GPU de consumo: no confirmado; las cuantizaciones mas agresivas podrian caber en GPUs de 24 GB (RTX 4090), pero no hay datos que lo verifiquen.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); compatibilidad con Ollama u otros runners no confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Morse-AI/Qwen4-35B-A3B-Uncensored-GGUF | 55.518.065.792 (repo); 35B-A3B nominal | no disponible | Apache 2.0 | GGUF, gated |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B nominal | no disponible | Apache 2.0 | safetensors, Hugging Face |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | variable | variable |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin alinear: la abliteration puede degradar capacidades de razonamiento, coherencia y seguimiento de instrucciones respecto al modelo base.
- Riesgo elevado de contenido danino: al eliminar los rechazos, puede generar contenido ilegal, ofensivo o peligroso; no debe exponerse a usuarios finales sin moderacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas y contexto: sin datos publicados; no se puede garantizar comportamiento multilingue ni ventanas largas.
- Publicacion de terceros: no es una release oficial de Qwen; la cuantizacion y la modificacion no estan auditadas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso automatizado.
- Licencia Apache 2.0: permite uso comercial segun los terminos de la licencia, pero el usuario asume la responsabilidad del contenido generado y de las implicaciones legales de un modelo sin censura.
- Discrepancia de parametros: el dato safetensors (55.518.065.792) no coincide con la nomenclatura 35B-A3B; conviene verificar el modelo antes de planificar recursos.

## Enlaces

- Hugging Face: https://huggingface.co/Morse-AI/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggerganov/llama.cpp
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales especificos de esta publicacion.
