# ambitionmagician/drbrentallenjensen-ethics-expert

## Resumen

Ethics Expert es un modelo de lenguaje especializado en etica laboral del empleado federal estadounidense, derivado de SmolLM2-1.7B (HuggingFaceTB) mediante un ajuste fino con LoRA de rango 8 fusionado en el modelo base. Lo publica Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician/drbrentallenjensen-ethics-expert` y responde a preguntas sobre regalos, conflictos de interes, empleo externo, restricciones post-gubernamentales, divulgacion financiera y la Hatch Act, ademas de evaluar escenarios practicos frente a esas normas.

El modelo se distribuye en formato GGUF (cuantizacion Q4_K_M) y esta pensado para ejecucion local y sin conexion mediante Ollama, donde se publica con el nombre alternativo Federal Conduct Expert. Su interes practico radica en que ofrece una via de consulta rapida y gratuita sobre un corpus regulatorio muy especifico (5 CFR Part 2635 y guias de la Office of Government Ethics), con un tamano de 1.711 millones de parametros que cabe en cualquier equipo de consumo.

La model card documenta una mejora medible sobre el modelo base en un examen retenido de 74 preguntas (F1 medio de 0,3226 frente a 0,2411), aunque el rendimiento absoluto sigue siendo bajo y la propia tarjeta advierte de que se trata de orientacion y no de asesoramiento legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B) |
| Parametros totales | 1.711.376.384 (1,71 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica build publicada en el repo) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B, un transformer decoder-only denso de 1.711 millones de parametros. Sobre esa base se aplico un ajuste fino con LoRA de rango 8, posteriormente fusionado en los pesos del modelo base, lo que da como resultado un unico conjunto de pesos densos sin adaptadores separados.

El dataset de entrenamiento consta de 560 filas de pares pregunta/respuesta extraidas de fuentes publicas del gobierno de Estados Unidos: guias de la Office of Government Ethics, 5 CFR Part 2635 y material explicativo sobre la Hatch Act elaborado por OGE y OSC. Los temas reservados para el examen de evaluacion quedaron excluidos por construccion del dataset. El formato de prompt es `Instruction: <pregunta>` seguido de `Response: <respuesta>`. No se documenta el uso de RLHF, DPO ni datos sinteticos adicionales.

## Capacidades

- Generacion de texto en ingles con formato de instruccion y respuesta.
- Respuesta a preguntas sobre etica laboral federal estadounidense: regalos, conflictos de interes, empleo externo, restricciones post-gubernamentales, divulgacion financiera y Hatch Act.
- Evaluacion de escenarios practicos frente a esas normas regulatorias.
- Ajuste a un formato de prompt especifico (`Instruction:` / `Response:`), que condiciona la calidad de las respuestas.
- Ejecucion local y sin conexion mediante Ollama o cualquier runtime compatible con GGUF.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensar.

## Casos de uso

- Consulta rapida de dudas sobre regalos y atenciones: un empleado federal puede preguntar si puede aceptar un objeto de un contratista y obtener una respuesta orientativa basada en 5 CFR Part 2635.
- Formacion interna en agencias: el modelo puede servir como apoyo en sesiones de onboarding sobre conducta etica, generando explicaciones de casos tipo.
- Revision preliminar de escenarios de conflicto de interes: permite contrastar situacionalmente si una actividad externa podria requerir autorizacion previa.
- Soporte a la preparacion de divulgaciones financieras: ayuda a recordar que informacion debe declararse y en que plazos, siempre como orientacion previa a la revision de la agencia.
- Simulacion de examen y autoevaluacion: por estar entrenado con material publico y con temas de examen excluidos del entrenamiento, puede emplearse para generar preguntas de practica sobre las normas.
- Ejecucion en entornos aislados: al distribuirse como GGUF y funcionar sin conexion, es adecuado para redes internas o equipos sin acceso a servicios en la nube.
- Comparacion de escenarios bajo la Hatch Act: permite plantear situaciones sobre actividad politica de empleados federales y obtener explicaciones basicas de la normativa.

## Benchmarks y rendimiento

La model card publica un examen retenido de 74 preguntas y escenarios, evaluado con F1 sobre conjuntos de tokens y decodificacion greedy:

| Modelo | F1 medio |
|---|---|
| Base (SmolLM2-1.7B) | 0,2411 |
| Ethics Expert (checkpoint-150) | 0,3226 |

La ganancia es de +0,0816 frente a un umbral preestablecido de +0,05, que el autor marca como PASS. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB con la cuantizacion Q4_K_M (el repo pesa 1,1 GB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona tambien en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, portatiles con GPU integrada de gama reciente).
- Opciones de despliegue: Ollama (distribucion oficial con el nombre Federal Conduct Expert), llama.cpp y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el examen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ethics Expert (este modelo) | 1,71 B | no disponible | F1 medio 0,3226 | Apache-2.0 | GGUF en Hugging Face y Ollama |
| SmolLM2-1.7B (base) | 1,71 B | no disponible | F1 medio 0,2411 | Apache-2.0 | Hugging Face, Ollama |
| Modelos generalistas de dominio legal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre modelos comparables especializados en etica federal estadounidense mas alla del modelo base.

## Limitaciones y advertencias

- El rendimiento absoluto es bajo (F1 medio de 0,3226), por lo que las respuestas pueden ser imprecisas o incompletas.
- Riesgo de alucinacion sobre citas normativas: la propia model card recomienda verificar cualquier cita contra la eCFR vigente antes de actuar.
- No conoce las regulaciones suplementarias de cada agencia, solo el marco general de la OGE y la Hatch Act.
- Es orientacion, no asesoramiento legal; las decisiones con consecuencias reales deben consultarse con el responsable de etica de la agencia o con la Office of Government Ethics.
- Solo soporta ingles; el rendimiento en castellano no esta documentado.
- El modelo esta ajustado a un formato de prompt concreto (`Instruction:` / `Response:`); fuera de ese formato la calidad puede degradarse.
- No se documenta la longitud de contexto efectiva, lo que dificulta planificar conversaciones largas.
- Licencia Apache-2.0: permite uso comercial y modificaciones, pero no incluye garantias ni asuncion de responsabilidad por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-ethics-expert
- Ollama: `ambitionmagician/drbrentallenjensen-federal-conduct-expert`
- Kit complementario (libreria fuente y ejecutor offline): https://drbrentallenjensen.gumroad.com/l/kopkyd
