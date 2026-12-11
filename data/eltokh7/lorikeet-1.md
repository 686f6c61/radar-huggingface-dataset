# eltokh7/lorikeet-1

## Resumen

Lorikeet 1 es un adaptador PEFT (LoRA más un experto compartido en bucle y cabezas de decisión) publicado por eltokh7 sobre el modelo base `eltokh7/inkling-2-mini-decision`. Su función no es generar texto libre, sino responder encuestas devolviendo una distribución de probabilidad sobre las opciones: dada una persona simulada (con rasgos como edad o estilo) y una pregunta (elección múltiple, sí/no, escala de valoración, numérica, ranking, presupuesto o casilla), el modelo estima qué proporción de respondientes elegiría cada respuesta. Es, por tanto, un modelo de simulación de decisiones y clasificación estructurada, no un generador conversacional.

El modelo base declara 26.400 millones de parámetros totales, con entre 3.400 y 5.400 millones activos por token, lo que sugiere una arquitectura de mezcla de expertos (MoE). El adaptador ocupa unos 680 MB y el conjunto requiere descargar el modelo base en la primera carga (aproximadamente 49 GB de memoria en bfloat16). Está orientado a inglés y se distribuye con la librería `peft` en formato safetensors.

Su relevancia radica en el nicho: simulación de encuestas y comportamiento económico con dos modos operativos, uno racional (invariante al encuadre y respetuoso con la dominancia) y otro humano (calibrado con sesgos reales). El autor reporta mejoras sobre alternativas como Lory-27B v2 en varios conjuntos de evaluación propios y públicos, aunque parte de esas métricas son internas y no auditables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base tipo transformer con mezcla de expertos (parámetros totales y activos declarados); adaptador LoRA con experto compartido en bucle y cabezas de decisión |
| Parametros totales | 26,4 mil millones |
| Parametros activos | 3,4 a 5,4 mil millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor indica carga en bfloat16) |
| Idiomas soportados | inglés |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT; requiere el modelo base) |

## Arquitectura y entrenamiento

El adaptador se compone de un LoRA, un experto compartido que se aplica en bucle y cabezas de decisión específicas que producen distribuciones de probabilidad sobre las opciones de una pregunta estructurada. Se apoya en el modelo base `inkling-2-mini-decision`, de 26,4 mil millones de parámetros totales y 3,4 a 5,4 mil millones activos por token, lo que apunta a un diseño MoE. El autor indica explícitamente que no está construido sobre Kev y que, por tanto, no es una versión de la familia Lory.

El entrenamiento utilizó aproximadamente 272.000 registros de encuestas y decisiones (paneles y encuestas de opinión, ESS, NY Fed SCE, Choices13k, Psych-201 y pares sintéticos racionales/humanos) más 10.210 pares contrafactuales para contrastes de encuadre, magnitud de las apuestas y comparación racional frente a humano. El checkpoint publicado es una mezcla ponderada de tres ejecuciones (0,45 razonamiento, 0,35 encuestas, 0,20 comportamiento), seguida de calibración de temperatura por profundidad de bucle. Los detalles completos están en la carpeta `code/` y en `manifest.json` del repositorio.

## Capacidades

- Respuesta a preguntas estructuradas devolviendo una probabilidad por opción, no una cadena muestreada.
- Soporte de múltiples formatos de pregunta: elección múltiple, sí/no, escala de valoración, numérica, ranking, presupuesto y casilla.
- Modo racional (por defecto): respuestas invariantes al encuadre y respetuosas con la dominancia, propias de un respondiente económicamente consistente.
- Modo humano: calibrado con datos reales de encuestas y laboratorio, incorporando sesgos típicos; se activa cuando el campo `style` de los rasgos del respondiente no está vacío o con `mode="human"`.
- Condicionamiento por rasgos del respondiente (por ejemplo, edad y estilo declarado).
- Envoltorio para EDSL (`lory_v3.edsl`) y servidor HTTP ligero (`lory_v3.serve`) incluidos en la carpeta `code/`.
- No genera texto libre; su salida es una distribución sobre opciones predefinidas.

## Casos de uso

- Simulación de encuestas de opinión: dado un perfil de respondiente y una batería de preguntas, el modelo estima la distribución agregada de respuestas, útil para prever resultados antes de fieldworks costosos.
- Investigación en economía del comportamiento: los pares contrafactuales de encuadre y apuestas permiten estudiar cómo cambia la elección entre el modo racional y el humano en experimentos tipo Choices13k.
- Pruebas de cuestionarios: evaluar si un ítem o una escala de valoración produce respuestas plausibles y detectar formulaciones problemáticas antes de lanzar el estudio.
- Modelado de preferencias para políticas públicas: estimar la proporción de población que elegiría cada opción en escenarios de presupuesto o ranking, condicionando por rasgos demográficos.
- Investigación de mercados: simular la elección entre alternativas de producto o precio (por ejemplo, 50 dólares seguros frente a un 50 % de probabilidad de 120) y obtener la cuota estimada por opción.
- Evaluación de agentes y modelos de decisión: usar el motor como referencia de comportamiento racional o humano para comparar otros sistemas en tareas de elección estructurada.
- Integración en pipelines de análisis: el servidor HTTP y el envoltorio EDSL permiten incorporar el motor a flujos de experimentación con encuestas programáticas.

## Benchmarks y rendimiento

Puntuaciones de 0 a 100 salvo que se indique lo contrario. Mejor por fila en negrita según el autor.

| Test | Lorikeet 1 | Lory-27B v2 | Mejor del resto |
|---|---|---|---|
| EconSurveyBench | **91,6** | 87,3 | 88,6 (Drex-Max) |
| EconSurveyBench, bucles completos | **96,2** | 87,3 | 88,6 (Drex-Max) |
| Preguntas de encuesta reservadas, precisión % (10.661) | **71,7** | 63,7 | 63,4 (Drex-Max) |
| Escalas de valoración reservadas, precisión % | **53,2** | 42,9 | 45,0 (GPT-6 Luna) |
| Escalas de valoración reservadas, distancia (menor es mejor) | **0,186** | 0,208 | 0,214 (Jev 1.14) |
| Choices13k, correlación con cuotas humanas | **0,78** | 0,71 | 0,70 (Lory-4B v2) |
| Choices13k, persona típica, correlación | **0,87** | 0,83 | 0,77 (Lory-4B v2) |
| Choices13k, persona típica, error medio (menor es mejor) | **8,9** | 9,6 | 11,0 (Lory-4B v2) |
| Psych-101, persona típica, correlación | 0,73 | 0,69 | **0,76** (Decider v1.2) |
| Psych-101, persona típica, error medio (menor es mejor) | **13,2** | 14,4 | 13,7 (Lory-4B v2) |
| Blind test v1 (513 tests) | **94,9** | **94,9** | 93,3 (Decider v1.2) |
| Blind test v3 (569 tests) | 78,7 | **79,1** | 73,6 (Decider v1.2) |
| Decision Logic Score v0.2 | 88,7 | **89,8** | 82,3 (Lory-4B v2) |

Advertencia del propio autor: Choices13k y Psych-101 son datos humanos públicos; EconSurveyBench, las preguntas reservadas, los blind tests y el Decision Logic Score fueron creados por el autor y no son públicos. EconSurveyBench se usó durante el desarrollo y el blind test v3 se puntuó sobre varios checkpoints, por lo que esas dos filas deben leerse como in-sample.

## Requisitos de hardware

- El adaptador ocupa unos 680 MB, pero requiere el modelo base: aproximadamente 49 GB de memoria en bfloat16 según el autor.
- VRAM estimada para inferencia en bfloat16: en torno a 49 GB, lo que exige GPU de centro de datos (A100 80 GB, H100 80 GB) o varias GPU.
- No cabe en GPU de consumo convencionales en bfloat16; no se dispone de datos sobre cuantizaciones que permitan reducir el requisito.
- Opciones de despliegue: el autor proporciona un servidor HTTP propio (`lory_v3.serve`) y un envoltorio EDSL (`lory_v3.edsl`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lorikeet 1 | 26,4 mil millones totales, 3,4-5,4 mil millones activos | no disponible | EconSurveyBench 91,6; Choices13k correlación 0,78 | no disponible | Hugging Face (adaptador PEFT) |
| Lory-27B v2 | 27 mil millones (según nombre) | no disponible | EconSurveyBench 87,3; Decision Logic Score 89,8 | no disponible | no disponible |
| Drex-Max | no disponible | no disponible | EconSurveyBench 88,6; preguntas reservadas 63,4 % | no disponible | no disponible |
| Decider v1.2 | no disponible | no disponible | Psych-101 correlación 0,76; Blind test v1 93,3 | no disponible | no disponible |

Los datos de los modelos comparables provienen únicamente de la tabla publicada por el autor; no se dispone de sus fichas técnicas ni de sus licencias.

## Limitaciones y advertencias

- Solo admite preguntas estructuradas: no escribe texto libre, por lo que no sirve como modelo generativo general.
- El modo humano está calibrado con datos mayoritariamente de Estados Unidos y Europa, lo que limita su validez en otras poblaciones.
- El autor advierte explícitamente de que no debe usarse para decisiones clínicas, legales u otras de alto riesgo sin revisión humana.
- Riesgo de alucinación en el sentido de distribuciones poco realistas cuando el perfil del respondiente o la pregunta quedan fuera de la distribución de entrenamiento; la calibración de temperatura por profundidad de bucle mitiga pero no elimina este riesgo.
- Varias métricas clave (EconSurveyBench, preguntas reservadas, blind tests, Decision Logic Score) proceden de conjuntos internos no públicos y algunas son in-sample, lo que impide verificación independiente.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial.
- Solo inglés: no hay soporte multilingüe declarado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopción externa.
- El modelo base debe descargarse por separado (unos 49 GB de memoria en bfloat16), lo que condiciona el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eltokh7/lorikeet-1
- Modelo base: https://huggingface.co/eltokh7/inkling-2-mini-decision
