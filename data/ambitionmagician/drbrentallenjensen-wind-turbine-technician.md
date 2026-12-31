# ambitionmagician/drbrentallenjensen-wind-turbine-technician

## Resumen

`ambitionmagician/drbrentallenjensen-wind-turbine-technician` es un modelo especializado en tecnologia de turbinas eolicas, publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se trata de un ajuste fino del modelo base HuggingFaceTB/SmolLM2-1.7B al que se le ha fusionado un adaptador especializado en mantenimiento, aerodinamica, tren de potencia, control de pitch y yaw, convertidores y seguridad en trabajos en altura, y que se distribuye unicamente como GGUF cuantizado en Q4_K_M (aproximadamente 1,1 GB).

El modelo esta pensado para ejecutarse completamente en local con llama.cpp u Ollama, sin conexion a la nube ni cuentas externas, lo que lo hace adecuado para tecnicos de campo o entornos con conectividad limitada. Su tamano de 1,71 mil millones de parametros permite inferencia en hardware de consumo.

Es relevante ahora por su enfoque de "un tema por modelo": especialistas compactos y offline entrenados sobre un dominio acotado, con una licencia permisiva (Apache-2.0) que facilita su integracion en herramientas internas. El autor publica una metrica de mejora en un examen sellado (F1 de 0,0000 en base a 0,6885 tras el ajuste), aunque advierte que el delta esta inflado por aprendizaje de formato sobre datos sinteticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B) |
| Parametros totales | 1.711.376.384 (1,71 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica version publicada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B, un transformer decoder-only de 1,71 mil millones de parametros desarrollado por Hugging Face, y le incorpora un adaptador especializado que se fusiona en los pesos antes de cuantizar a GGUF Q4_K_M. No se dispone de informacion sobre la arquitectura interna concreta del adaptador (rango LoRA, capas objetivo), el numero de tokens de entrenamiento ni la composicion exacta del dataset.

El autor indica que el entrenamiento se realizo con datos sinteticos basados en plantillas (templated synthetic training) y evalua el resultado mediante un examen sellado de Wind Turbine Technician: la F1 media sobre conjuntos de tokens pasa de 0,0000 en el modelo base a 0,6885 tras el ajuste (delta +0,6885). El propio autor advierte que el modelo base puntuo vacio o cero en este formato de examen, por lo que el delta esta inflado por el aprendizaje de formato y no demuestra dominio real del tema. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles sobre dominio eolico: aerodinamica, tren de potencia, control de pitch y yaw, convertidores, mantenimiento y seguridad.
- Explicacion conjunta de pitch, yaw y control de par.
- Seguimiento del flujo de energia desde el rotor hasta el convertidor de red.
- Planificacion de procedimientos de bloqueo y etiquetado (lockout/tagout) para tareas en nacelle.
- Respuestas a preguntas tecnicas concretas (parada por viento excesivo, desgaste de caja de cambios, deteccion de hielo en palas).
- Ejecucion completamente offline con llama.cpp u Ollama.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (solo ingles).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Consulta tecnica en campo sin conectividad: un tecnico puede cargar el GGUF en un portatil y resolver dudas sobre control de pitch o yaw sin acceso a la nube, gracias a que el modelo se ejecuta integramente en local.
- Formacion y estudio: el modelo responde preguntas tipo examen sobre aerodinamica y tren de potencia, util como apoyo de repaso para tecnicos en formacion, siempre verificando contra fuentes primarias.
- Guiones de procedimiento lockout/tagout: generar borradores de pasos de bloqueo y etiquetado para tareas en nacelle que luego revisa un tecnico cualificado.
- Base para prototipos de asistentes internos: su licencia Apache-2.0 y su tamano de 1,1 GB permiten integrarlo en pipelines de llama.cpp para pruebas de concepto de asistentes de dominio.
- Analisis preliminar de sintomas: preguntas sobre paradas por viento excesivo o deteccion de hielo en palas como primer nivel de orientacion en mantenimiento.
- Evaluacion de especialistas offline: sirve como referencia para estudios sobre ajuste fino sintetico y metricas de examen sellado en dominios tecnicos acotados.
- Despliegue en entornos air-gapped: al no requerir red ni cuentas, encaja en instalaciones criticas con politicas de aislamiento de red.

## Benchmarks y rendimiento

| Metrica | Base (SmolLM2-1.7B) | Ajustado | Delta |
|---|---|---|---|
| F1 (token-set) en examen sellado Wind Turbine Technician | 0,0000 | 0,6885 | +0,6885 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que el delta de F1 esta inflado por aprendizaje de formato sobre datos sinteticos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en Q4_K_M (pesos) mas overhead de contexto; cabe comodamente en GPUs de 4 GB o superiores.
- GPU recomendadas: cualquier GPU consumer moderna; no se requieren A100 ni H100.
- Cabe en GPU consumer: si, en RTX 3050/3060, RTX 4060/4090, Apple Silicon con Metal, e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run ambitionmagician/drbrentallenjensen-wind-turbine-technician`), y cualquier runner compatible con GGUF; etiquetado con `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| drbrentallenjensen-wind-turbine-technician | 1,71 B | no disponible | Apache-2.0 | GGUF Q4_K_M en HF y Ollama | Especialista en dominio eolico, solo ingles |
| SmolLM2-1.7B (base) | 1,71 B | no disponible | Apache-2.0 | safetensors y GGUF en HF | Modelo generalista; F1 0,0000 en el examen del especialista |
| Otros especialistas del mismo autor | no disponible | no disponible | Apache-2.0 | HF y Ollama | Mismo esquema "un tema por modelo" |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse con datos sinteticos plantilla, el modelo puede reflejar los sesgos de esas plantillas.
- Riesgo de alucinacion: el propio autor advierte que "puede ser fluido y equivocado"; cualquier dato critico debe verificarse contra fuentes primarias.
- Limitacion de idioma: solo ingles; no hay soporte documentado de castellano.
- Limitacion de contexto: no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion, pero se debe conservar la atribucion y los avisos de licencia.
- Caveat de produccion: disenado como ayuda educativa; el trabajo real en turbinas requiere tecnicos cualificados, proteccion contra caidas y procedimientos lockout/tagout.
- La metrica de mejora (F1 +0,6885) mide aprendizaje de formato en una distribucion sintetica, no dominio real del tema.
- Solo se publica cuantizacion Q4_K_M; no hay versiones FP16/BF16 para evaluar la calidad maxima del ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-wind-turbine-technician
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-wind-turbine-technician
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Kits del autor: https://drbrentallenjensen.gumroad.com
