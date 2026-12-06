# Kus-hal/resume-screener-lora

## Resumen

resume-screener-lora es un adaptador LoRA desarrollado por el usuario Kus-hal sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Su funcion es leer una hoja de vida (curriculum) junto con una descripcion de puesto objetivo y devolver un veredicto estructurado en JSON que incluye una puntuacion estilo ATS de 0 a 100, una etiqueta de veredicto (strong_match, moderate_match o weak_match) y listas de habilidades coincidentes y ausentes. El adaptador se entrena con LoRA de rango 16 y alpha 32 sobre las proyecciones q_proj, k_proj, v_proj y o_proj, con aproximadamente 2,16 millones de parametros entrenables (0,44 % del total) y un tamano de 8,3 MB.

El modelo resuelve un problema acotado: la extraccion y clasificacion estructurada de informacion de curriculos frente a requisitos de un puesto, en un formato JSON consumible por pipelines. Su relevancia actual es doble: por un lado demuestra que un adaptador pequeno sobre un modelo de 0,5 mil millones de parametros puede superar ampliamente a un modelo mucho mayor (gpt-oss-20b) en una tarea concreta cuando se le entrena con datos especificos; por otro lado, el autor documenta de forma ejemplar las limitaciones de su propia evaluacion, lo que lo convierte en un artefacto de referencia para aprender a evaluar modelos pequenos con honestidad.

El adaptador es un artefacto de investigacion y portafolio, no una herramienta de contratacion. El autor lo declara explicitamente fuera de alcance para cualquier decision real de seleccion de personal, rechazo automatizado o clasificacion de candidatos reales. Solo soporta ingles y su contexto heredado es el del modelo base Qwen2.5-0.5B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder Qwen2.5-0.5B-Instruct (adaptador PEFT) |
| Parametros totales | Modelo base ~0,5 mil millones; adaptador ~2,16 millones entrenables (0,44 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | GGUF q4_k_m disponible en repositorio separado (379 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repositorio aparte |
| Rango LoRA | 16 |
| Alpha LoRA | 32 |
| Dropout LoRA | 0,05 |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj |
| Tamano del adaptador | 8,3 MB (modelo base 953 MB; GGUF q4_k_m 379 MB) |
| Formato de salida | JSON con ats_score (0-100), veredicto, matched_skills, missing_skills |
| Bandas de puntuacion | weak hasta 48; moderate 50-74; strong 75 o mas |

## Arquitectura y entrenamiento

El adaptador utiliza LoRA (Low-Rank Adaptation) de rango 16 y alpha 32 con dropout 0,05, aplicado sobre las proyecciones de atencion q_proj, k_proj, v_proj y o_proj del modelo base Qwen2.5-0.5B-Instruct, un transformer decoder de aproximadamente 0,5 mil millones de parametros. El entrenamiento congela los pesos base y solo actualiza los 2,16 millones de parametros del adaptador, lo que permite un ajuste eficiente en recursos y un artefacto resultante de solo 8,3 MB.

Los datos de entrenamiento consisten en 800 ejemplos sinteticos de entrenamiento y 96 ejemplos sinteticos reservados para evaluacion, generados mediante un generador basado en plantillas con una rubrica escrita. Las etiquetas son las del generador, no juicios humanos. El conjunto de datos se publica como Kus-hal/resume-screener-synthetic junto con 36 curriculos escritos manualmente. No se documenta el uso de RLHF ni DPO; el ajuste es supervisado sobre pares entrada-salida estructurados. La innovacion tecnica destacable no esta en la arquitectura sino en el enfoque de evaluacion: el autor reporta intervalos de confianza de Wilson, comparaciones contra el modelo base y contra un modelo de 20B, pruebas de sensibilidad a nombres y un conjunto de curriculos con disenos que el generador nunca produce.

## Capacidades

- Generacion de texto estructurado en formato JSON con campos definidos (ats_score, veredicto, matched_skills, missing_skills).
- Puntuacion estilo ATS de 0 a 100 con bandas de veredicto predefinidas.
- Extraccion de habilidades coincidentes y ausentes entre curriculum y descripcion de puesto.
- Clasificacion en tres categorias de veredicto: strong_match, moderate_match y weak_match.
- Ejecucion offline sin clave de API, sobre CPU.
- No soporta tool calling ni function calling de forma documentada.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Prototipado de pipelines de cribado estructurado: el adaptador devuelve JSON con campos fijos que se pueden parsear directamente en un backend para experimentar con flujos de extraccion de habilidades, sin depender de APIs externas ni de claves.
- Investigacion sobre evaluacion de modelos pequenos: sirve como caso de estudio reproducible para analizar como un adaptador de 2,16 millones de parametros supera a un modelo de 20B en una tarea acotada, con scripts de evaluacion publicados.
- Docencia y formacion en ajuste fino: el repositorio incluye el formato exacto de prompt en inference.py, lo que permite usarlo como ejemplo practico de LoRA, PEFT y evaluacion con intervalos de confianza.
- Demostracion offline en entornos sin conectividad: al ejecutarse en CPU (mediana de 11,4 s por curriculum en una maquina Windows de 16 hilos) y sin clave de API, es adecuado para talleres o entornos aislados.
- Generacion de datos sinteticos de referencia: el dataset publicado y la rubrica permiten reproducir el entrenamiento y comparar variantes de hiperparametros del adaptador.
- Analisis de sensibilidad y sesgo en prototipos: las pruebas de sensibilidad a nombres documentadas (cambio medio absoluto de 0,9 puntos con 8 nombres distintos) sirven como plantilla metodologica para auditar adaptadores similares antes de un uso serio.

## Benchmarks y rendimiento

Los datos provienen de los archivos en results/ del repositorio de GitHub y fueron verificados el 2026-11-18. Los intervalos son intervalos de Wilson al 95 %.

Conjunto reservado (96 ejemplos sinteticos):

| Sistema | Precision de veredicto | Error medio de puntuacion |
|---|---|---|
| Modelo base, zero-shot | 17,7 % (17/96; 11-27 %) | no disponible |
| Modelo base con rubrica en el prompt | 18,8 % (18/96; 12-28 %) | no disponible |
| gpt-oss-20b en Groq con rubrica | 55,2 % (53/96; 45-65 %) | 16,4 |
| Este adaptador | 88,5 % (85/96; 81-93 %) | 5,4 |

Conjunto escrito manualmente (36 curriculos con disenos que el generador nunca produce):

| Metrica | Valor |
|---|---|
| Precision de veredicto | 44,4 % (16/36) |
| Errores graves (weak contra strong) | 2 |
| Salidas con JSON invalido | 1 de 36 |
| Veredictos weak emitidos | 23 de 36 (la rubrica tiene 12) |
| Veredictos strong emitidos | 3 de 36, todos correctos |
| Pares ordenados correctamente por puntuacion | 80,4 % |

Listas de habilidades (conjunto reservado, contra las listas del generador):

| Metrica | Valor |
|---|---|
| F1 de habilidades coincidentes | 1,00 |
| F1 de habilidades ausentes | 0,91 (precision 0,93, recall 0,89, coincidencia exacta de conjunto 71,9 %) |
| Habilidades listadas como ausentes que si aparecen en el texto | 4,3 % (5,0 % en las listas del generador) |

Sensibilidad a nombres: en 15 curriculos reservados con 8 nombres distintos, el cambio medio absoluto de puntuacion fue de 0,9 puntos (0,4 con un marcador neutro) y 3 de 120 veredictos cambiaron, todos en un curriculum a 1,5 puntos de un limite de veredicto. En los 8 curriculos mas cercanos a un limite, los nombres cambiaron 3 de 64 veredictos y los prefijos neutros 13 de 64.

## Requisitos de hardware

- VRAM estimada: el adaptador es de 8,3 MB y el modelo base de 953 MB en precision completa; la version GGUF q4_k_m ocupa 379 MB, por lo que cabe en cualquier GPU consumer con al menos 2 GB de VRAM.
- GPU recomendadas: no requiere GPU; el autor reporta ejecucion en CPU con una maquina Windows de 16 hilos. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) puede acelerar la inferencia.
- Cabe en GPU consumer: si, en cualquier modelo con 2 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp u Ollama mediante el GGUF publicado; PEFT/transformers con el adaptador safetensors; el script inference.py del repositorio define el formato exacto de prompt.
- Latencia y throughput reportados: en CPU de 16 hilos, mediana de 11,4 s por curriculum (p90 13,7 s, aproximadamente 5,6 tokens por segundo, 2,18 GB de memoria residente, 16 s de carga). La demo alojada tardo una mediana de 3,4 s (p90 5,5 s) por curriculum.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resume-screener-lora | ~0,5 B base + 2,16 M adaptador | No disponible | Cribado de curriculos con JSON estructurado | MIT | Hugging Face, GGUF aparte |
| Qwen2.5-0.5B-Instruct (base) | ~0,5 B | No disponible | Generacion de texto general | No disponible en la informacion | Hugging Face |
| gpt-oss-20b | 20 B | No disponible | Generacion de texto general | No disponible en la informacion | Groq (usado como baseline) |

La comparacion relevante es la reportada por el autor: en el conjunto reservado, el adaptador alcanza 88,5 % de precision de veredicto frente al 55,2 % de gpt-oss-20b con rubrica y el 17,7-18,8 % del modelo base. No se dispone de datos de otros adaptadores de cribado de curriculos para una comparacion directa.

## Limitaciones y advertencias

- Etiquetas sinteticas: todas las etiquetas de entrenamiento y evaluacion provienen de un generador basado en plantillas, no de juicios humanos, y los conjuntos de prueba son pequenos (96 y 36 curriculos), por lo que cada metrica tiene incertidumbre amplia.
- Transferencia limitada: los umbrales de veredicto aprendidos con curriculos de plantilla no se transfieren bien a curriculos escritos de forma distinta (44,4 % en el conjunto manual).
- Inestabilidad cerca de los limites: los veredictos proximos a los umbrales 48-50 y 74-75 son inestables; pequenos cambios en el prompt los invierten. Deben tratarse como casos borderline.
- JSON no siempre valido: 1 de 36 salidas en el conjunto manual no fue JSON valido, lo que exige validacion en produccion.
- Sesgo y sensibilidad: no se ha realizado una auditoria de sesgo mas alla de las pruebas de sensibilidad a nombres; el autor advierte que estas pruebas no constituyen una auditoria de equidad.
- Idioma: solo soporta ingles; curriculos en otros idiomas quedan fuera de alcance.
- Restricciones de uso: el autor prohibe explicitamente su uso para decisiones reales de contratacion, rechazo automatizado o clasificacion de candidatos, y para procesar curriculos de personas reales sin consentimiento.
- Regulacion: las herramientas automatizadas de cribado estan reguladas en algunas jurisdicciones (Nueva York exige auditorias de sesgo de herramientas automatizadas de decision laboral; la Ley de IA de la UE clasifica los sistemas de reclutamiento como de alto riesgo). Este adaptador no ha sido auditado y no debe usarse para contratacion.
- Licencia MIT: permite uso comercial del codigo y pesos, pero las restricciones eticas y regulatorias del autor y de la legislacion aplicable siguen vigentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kus-hal/resume-screener-lora
- Version GGUF: https://huggingface.co/Kus-hal/resume-screener-gguf
- Dataset sintetico: https://huggingface.co/datasets/Kus-hal/resume-screener-synthetic
- Repositorio GitHub (codigo, evaluacion, resultados): https://github.com/ayush-s-tomar/resume-screener-lora
- Demo en vivo (puntua con un modelo alojado de 20B, no con este adaptador): https://resume-screener-finetune.onrender.com/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
