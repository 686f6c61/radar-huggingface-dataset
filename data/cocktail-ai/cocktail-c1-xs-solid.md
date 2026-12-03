# Cocktail-AI/Cocktail-C1-XS-Solid

## Resumen

Cocktail C1 XS Solid es un modelo de lenguaje de 9.656 millones de parametros desarrollado por Cocktail-AI, derivado del modelo base SenseNova-Loop-9B de SenseNova mediante un post-entrenamiento basado exclusivamente en aprendizaje por refuerzo (RL) sobre tareas agénticas y de programación. El modelo no se presenta como un competidor en benchmarks academicos, sino como un modelo ajustado en comportamiento: el autor declara explicitamente que no publica puntuaciones de benchmark porque estos miden la capacidad de resolver examenes, mientras que este modelo fue entrenado para actuar de forma concreta en tareas reales de desarrollo.

La propuesta diferencial reside en rasgos de comportamiento inducidos mediante recompensas programáticas y verificados en tareas reservadas: razonamiento breve antes de actuar, corrección de causas raíz en lugar de parchear sintomas, declaración explicita de incertidumbre y persistencia ante tareas dificiles. Esta orientación lo posiciona para flujos de trabajo agénticos donde la latencia de deliberacion y la fiabilidad del comportamiento importan tanto como la calidad del texto generado.

El modelo hereda la arquitectura SenseNova Loop del modelo base, lo que implica que su despliegue requiere una bifurcacion especifica de llama.cpp con soporte para dicha arquitectura hasta que se integre en la rama principal. Se distribuye bajo licencia Apache-2.0 en formatos safetensors y GGUF (q4_K_M y q8_0), con un tamano de repositorio de 35 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SenseNova Loop (transformer con arquitectura loop); detalles internos no disponibles |
| Parametros totales | 9.656.254.576 (9,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF q4_K_M y q8_0; safetensors en precision original |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre SenseNova-Loop-9B, un transformer de 9,66 mil millones de parametros con la arquitectura denominada SenseNova Loop. La model card no detalla la composicion interna de dicha arquitectura (numero de capas, dimension oculta, mecanismo de atencion ni funcion del componente loop), por lo que estos datos deben considerarse no disponibles. El unico requisito tecnico documentado es que la carga de los pesos safetensors necesita `transformers==5.18.0` con `trust_remote_code=True`, y que la inferencia con llama.cpp requiere una bifurcacion con soporte para la arquitectura loop (pull request 32588 del repositorio ggml-org/llama.cpp) hasta que se fusione en la rama principal.

El post-entrenamiento se realizo exclusivamente mediante aprendizaje por refuerzo, sin que la model card mencione fases de supervised fine-tuning, DPO o RLHF con retroalimentacion humana. Las recompensas fueron programáticas y se validaron sobre tareas reservadas (held-out). Los comportamientos reforzados incluyen: penalizacion de deliberaciones largas para favorecer el razonamiento breve seguido de accion, produccion de interfaces frontend sin fondos degradados, emojis usados como iconos ni pilas de fuentes por defecto, declaracion de incertidumbre en lugar de adivinar, correccion de causas raiz y persistencia ante tareas dificiles sin abandonar ni repetirse. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de codigo, con enfasis en desarrollo frontend y produccion de paginas y componentes.
- Razonamiento breve orientado a la accion: el modelo tiende a actuar tras una deliberacion corta, comportamiento reforzado explicitamente durante el entrenamiento.
- Ejecucion de tareas agénticas de varios pasos, incluyendo persistencia ante tareas complejas.
- Correccion de causas raiz en lugar de parcheo superficial de errores.
- Calibracion de incertidumbre: declara cuando no sabe en lugar de inventar una respuesta.
- Soporte de tool calling / function calling: no confirmado explicitamente en la model card; el tag `agentic` sugiere uso en entornos con herramientas, pero no se documenta el formato.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.
- Modo thinking con etiquetas think: no documentado en la model card.

## Casos de uso

- Generacion de interfaces frontend en produccion: el modelo fue reforzado para evitar patrones visuales genericos (fondos degradados, emojis como iconos, pilas de fuentes por defecto), lo que lo hace adecuado para generar componentes y paginas con estilos coherentes en pipelines de desarrollo web. La demo incluida en el repositorio (`demo/ember.html`) muestra una landing page de suscripcion de cafe generada en un unico archivo.
- Agentes de correccion de errores en CI/CD: su tendencia a corregir causas raiz en lugar de parchear sintomas encaja con flujos donde un agente recibe un fallo de tests y debe modificar el codigo subyacente, no el test.
- Asistente de programacion en IDE con latencia baja: el razonamiento breve penalizado en deliberaciones largas reduce el tiempo hasta la primera accion util, adecuado para autocompletado agéntico o sugerencias en editor.
- Tareas agénticas de larga duracion: la persistencia reforzada ante tareas dificiles lo hace apropiado para agentes que deben iterar sobre un objetivo durante multiples pasos sin abandonar ni repetir acciones.
- Revision de codigo con declaracion de incertidumbre: en revisiones automatizadas donde un falso positivo es costoso, el comportamiento de declarar incertidumbre en lugar de adivinar reduce el ruido de comentarios incorrectos.
- Despliegue en hardware de consumo mediante GGUF: las builds q4_K_M y q8_0 permiten ejecutar el modelo en equipos locales con llama.cpp, util para prototipado y para entornos con requisitos de privacidad que impiden usar APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no publica puntuaciones porque considera que los benchmarks miden la capacidad de resolver examenes y no el comportamiento en tareas reales, y propone evaluar el modelo sobre el trabajo propio del usuario.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9,66 mil millones de parametros, la cuantizacion q4_K_M requiere aproximadamente 6-7 GB de VRAM (mas overhead de contexto); q8_0 requiere aproximadamente 10-11 GB; los pesos safetensors en precision original (bf16/fp16) requieren en torno a 19-20 GB.
- GPU recomendadas: para safetensors en precision completa, A100 40 GB, H100 o RTX 4090 (24 GB) son suficientes; para q8_0 basta una RTX 4080/4090 o una RTX 3090; para q4_K_M cabe en GPUs de 8 GB como RTX 3060 Ti o RTX 4060.
- Cabe en GPU de consumo: si, en todas las configuraciones cuantizadas; en precision completa cabe en RTX 4090 y superiores.
- Opciones de despliegue: llama.cpp con la bifurcacion que incluye el pull request 32588 (obligatorio por la arquitectura loop) para GGUF; `transformers==5.18.0` con `trust_remote_code=True` para safetensors. No se documenta soporte de vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de comparaciones publicadas por el autor, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, se indica la relacion con su modelo base:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Cocktail C1 XS Solid | 9,66 B | no disponible | Apache-2.0 | Post-entrenamiento RL sobre tareas agénticas y de codigo |
| SenseNova-Loop-9B | 9 B (aproximado) | no disponible | Apache-2.0 | Modelo base; misma arquitectura loop |
| Alternativas de 7-9 B para codigo | no disponible | no disponible | no disponible | No se han identificado alternativas comparables en la informacion disponible |

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de rendimiento en MMLU, HumanEval, GSM8K ni otras pruebas, lo que impide comparar objetivamente con alternativas.
- La model card no documenta sesgos conocidos, pero al ser un modelo entrenado solo con RL y sin datos de alineacion humana descritos, los sesgos heredados del modelo base y del corpus de entrenamiento no estan caracterizados.
- Riesgo de alucinacion: el autor afirma que el modelo declara incertidumbre en lugar de adivinar, pero no se aportan metricas de calibracion ni tasas de alucinacion medidas.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado fuera del ingles sin evaluacion previa.
- Longitud de contexto no disponible: limita la planificacion de casos de uso con documentos largos o conversaciones multi-turno extensas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion, pero el modelo base SenseNova-Loop-9B debe verificarse por separado para confirmar la compatibilidad de la cadena de licencias.
- Dependencia de una bifurcacion no fusionada de llama.cpp: el despliegue en produccion con GGUF requiere compilar el pull request 32588, lo que anade riesgo de mantenimiento hasta que se integre en la rama principal.
- El modelo esta especializado en codigo y tareas agénticas; su rendimiento en tareas generales de conocimiento o conversacion no esta documentado.
- Modelo con muy baja adopcion (404 descargas, 0 likes en el momento de la consulta): no hay comunidad ni informes independientes que validen los comportamientos declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cocktail-AI/Cocktail-C1-XS-Solid
- Modelo base SenseNova-Loop-9B: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Repositorio llama.cpp (bifurcacion con soporte loop, pull request 32588): https://github.com/ggml-org/llama.cpp
- Demo incluida en el repositorio: `demo/ember.html` y `demo/ember.png` (referenciados en la model card, no como URL publica)
