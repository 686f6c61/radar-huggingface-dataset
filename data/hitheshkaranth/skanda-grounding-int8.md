# hitheshkaranth/skanda-grounding-int8

## Resumen

Skanda-0 int8 es una compilación cuantizada a int8 del modelo multimodal Skanda-0, desarrollado por hitheshkaranth. El modelo combina un VLM Qwen3-VL-30B-A3B (arquitectura MoE) con un decodificador SAM 2.1 para realizar *grounding* radiológico: lee radiografías de tórax, CT y MRI, redacta un informe estructurado y delinea mediante máscaras o cajas las lesiones que reporta. Cada hallazgo se emite con un token `[SEG]` que el decodificador SAM traduce a una región de la imagen.

La relevancia de esta build radica en la reducción de peso: pasa de 62,6 GB en bf16 a 32,8 GB en int8, manteniendo prácticamente el mismo rendimiento. Solo se cuantizan los pesos del modelo de lenguaje (expertos MoE y atención, per-row weight-only); el decodificador SAM 2.1, el proyector `[SEG]` y la cabeza de puntuación permanecen en bf16. La pérdida por token sobre las propias respuestas bf16 es de 0,0824 frente a 0,0823, y la mayoría de métricas de benchmark se mantienen a menos de un punto del modelo original.

El modelo está pensado exclusivamente para investigación: no es un dispositivo médico ni ha sido aprobado por ningún regulador. Su licencia CC BY-NC 4.0 prohíbe el uso comercial. Está disponible únicamente en inglés y su pipeline declarado es image-text-to-text.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM MoE (Qwen3-VL-30B-A3B) + decodificador SAM 2.1 con token `[SEG]` |
| Parámetros totales | no disponible (repo de 32,8 GB en int8; base Qwen3-VL-30B-A3B) |
| Parámetros activos | no disponible (arquitectura MoE, base A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 per-row weight-only (expertos MoE + atención); también existe build int4 group-128; decodificador SAM, proyector `[SEG]` y score head en bf16 |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY-NC 4.0 (uso no comercial) |
| Formato de pesos | safetensors (`vlm/`), `skanda_heads.pt`, `skanda_config.json`, `skanda_quant.json` |

## Arquitectura y entrenamiento

El modelo es un híbrido de dos componentes. Por un lado, un modelo de lenguaje-visión Qwen3-VL-30B-A3B con arquitectura Mixture-of-Experts, sobre el que se ha fusionado una LoRA (run 3) y posteriormente se ha cuantizado a int8 con un esquema per-row weight-only aplicado a los expertos MoE y a las capas de atención. Por otro, un decodificador SAM 2.1 (encoder de imagen y mask decoder entrenado) junto con un proyector `[SEG]` y una score head que permanecen en bf16. El mecanismo de grounding consiste en que el modelo emite un token `[SEG]` por cada hallazgo descrito en el informe; ese token se decodifica mediante SAM 2.1 para producir la máscara o caja correspondiente.

La cuantización int8 se describe como prácticamente sin pérdida: la NLL por token sobre las respuestas del propio modelo bf16 es 0,0824 frente a 0,0823, y la NLL de validación con objetivos de radiólogo es 0,1607 frente a 0,1600. La puerta de abnormalidad (*abnormal gate*) se recalibró sobre las lecturas de este build en el conjunto de calibración (datos de validación, nunca de test). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Lectura de radiografías de tórax, CT y MRI con generación de informe estructurado.
- *Grounding* radiológico: emisión de un token `[SEG]` por hallazgo, decodificado a máscara o caja mediante SAM 2.1.
- Clasificación de abnormalidad mediante una puerta calibrada (abnormal gate) con umbrales propios.
- Detección y tipificación de hallazgos (tipo de hallazgo correcto) en las tres modalidades.
- Generación de texto descriptivo en inglés a partir de imagen médica.
- Capacidades de VLM subyacentes propias de Qwen3-VL-30B-A3B (no detalladas en la información disponible).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: score head con umbrales de *hint* calibrados sobre validación y dev.

## Casos de uso

- **Investigación en grounding radiológico**: evaluar la capacidad de un VLM de localizar hallazgos en radiografías, CT y MRI comparando las cajas predichas con anotaciones de radiólogo (IoU ≥ 0,3 en CT/MRI; centro dentro de caja en rayos X).
- **Generación asistida de informes en entornos de investigación**: producir borradores de informe estructurado a partir de estudios de imagen para su revisión por un radiólogo, con las limitaciones de uso exclusivamente investigador.
- **Estudio de cuantización en modelos médicos multimodales**: comparar el impacto de int8 per-row frente a bf16 e int4 group-128 en métricas clínicas (tipo de hallazgo, precisión y recall de cajas, NLL), usando los datos publicados en la model card.
- **Benchmarking de VLMs médicos**: emplear el conjunto de 111 radiografías ChestX-Det y el conjunto fijo de CT/MRI para comparar Skanda con MedGemma 27B y MAIRA-2 en distintas precisiones.
- **Detección de abnormalidad en cribado experimental**: usar la abnormal gate calibrada para clasificar estudios como anómalos o normales en pipelines de investigación, con la advertencia de que la tasa de normales correctamente clasificados en CT es baja (85 % en int8).
- **Prototipado de sistemas de triaje asistido**: integrar el modelo en un flujo de investigación que priorice estudios con hallazgos, siempre con supervisión de un radiólogo y sin uso clínico.
- **Evaluación de la pérdida de fidelidad por cuantización**: medir la NLL por token sobre respuestas propias y sobre objetivos de radiólogo para decidir entre bf16, int8 e int4 en despliegues de investigación.

## Benchmarks y rendimiento

Resultados en porcentaje sobre casos de test retenidos (ningún paciente de test visto en entrenamiento). Rayos X: 111 películas ChestX-Det, media de dos pasadas. CT/MRI: conjunto fijo retenido con y sin lesiones.

| Rayos X (111) | MedGemma 27B bf16 | MAIRA-2 bf16 | MedGemma+MAIRA-2 bf16 | Skanda bf16 | Skanda 8-bit | Skanda 4-bit |
|---|---:|---:|---:|---:|---:|---:|
| Abnormal flagged | 86 | 89 | 87,5 | 84,5 | 86 | 85,5 |
| Normals called normal | 72 | 72 | 72 | 69 | 69 | 72 |
| Right finding type | 36 | 34 | 42 | 39 | 40,5 | 36 |
| Box precision | 8,5 | 30 | 10,5 | 24,5 | 24 | 17,5 |
| Box recall | 5,5 | 13 | 7 | 9,5 | 8,5 | 8,5 |

| CT | MedGemma 27B bf16 | Skanda bf16 | Skanda 8-bit | Skanda 4-bit |
|---|---:|---:|---:|---:|
| Abnormal flagged | 97 | 82 | 82 | 82 |
| Normals called normal | 6 | 91 | 85 | 78 |
| Right finding type | 49 | 72 | 72 | 74 |
| Box precision | 1 | 22 | 21 | 19 |
| Box recall | 3 | 16 | 16 | 15 |

| MRI | MedGemma 27B bf16 | Skanda bf16 | Skanda 8-bit | Skanda 4-bit |
|---|---:|---:|---:|---:|
| Abnormal flagged | 99 | 89 | 89 | 88 |
| Normals called normal | 2 | 94 | 92 | 93 |
| Right finding type | 42 | 89 | 87 | 80 |
| Box precision | 6 | 70 | 70 | 75 |
| Box recall | 8 | 65 | 67 | 49 |

| NLL por token sobre respuestas propias bf16 | bf16 | 8-bit | 4-bit |
|---|---:|---:|---:|
| MedGemma 27B | 0,1169 | 0,1224 | 0,1629 |
| MAIRA-2 | 0,2971 | 0,3026 | 0,3456 |
| Skanda | 0,0823 | 0,0824 | 0,1181 |
| Skanda validación (objetivos de radiólogo) | 0,1600 | 0,1607 | 0,1865 |

Tamaño del checkpoint de Skanda: bf16 62,6 GB, 8-bit 32,8 GB, 4-bit 18,2 GB. Cada cifra de rayos X varía aproximadamente ±10 puntos por azar en 111 películas. En CT, la métrica de normales correctamente clasificados baja de 91 % (bf16) a 85 % (int8), la única desviación superior a un punto.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint int8 ocupa 32,8 GB en disco, por lo que se requiere al menos esa cantidad de memoria más el decodificador SAM 2.1 en bf16 y el espacio para activaciones; en la práctica se necesita una GPU con 40-48 GB o más.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB. No cabe en GPU de consumo de 24 GB (RTX 4090) en int8 sin técnicas adicionales de offload.
- Cabe en GPU de consumo: no en int8; la build int4 (18,2 GB) podría caber en RTX 4090 24 GB, aunque la información no lo confirma.
- Opciones de despliegue: requiere el código de inferencia propio del autor (`skanda/serve.py`, `skanda/quant.py`, Apache-2.0) disponible en GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: no disponibles en la información.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Grounding |
|---|---|---|---|---|---|
| Skanda-0 int8 | Qwen3-VL-30B-A3B (MoE) + SAM 2.1 | no disponible | Rayos X, CT, MRI | CC BY-NC 4.0 | Sí (token `[SEG]`) |
| MedGemma 27B | 27B | no disponible | Rayos X (evaluado aquí) | propia (no detallada) | No en esta evaluación |
| MAIRA-2 | no disponible | no disponible | Rayos X | research use only | Sí (en su propio marco) |
| MedGemma + MAIRA-2 (fusión) | combinación | no disponible | Rayos X | combinada | Sí |

En CT y MRI, Skanda supera claramente a MedGemma 27B en tipo de hallazgo correcto (72 % vs 49 % en CT; 89 % vs 42 % en MRI) y en precisión de cajas (22 % vs 1 % en CT; 70 % vs 6 % en MRI). En rayos X, MAIRA-2 obtiene mejor precisión de cajas (30 % vs 24,5 % en bf16), mientras que Skanda lidera en tipo de hallazgo correcto frente a MAIRA-2 (39 % vs 34 %) y en NLL. La fusión MedGemma + MAIRA-2 mejora el tipo de hallazgo en rayos X (42 %) pero con peor precisión de cajas (10,5 %).

## Limitaciones y advertencias

- **Uso exclusivamente investigador**: no es un dispositivo médico ni ha sido aprobado por ningún regulador; no debe usarse en clínica.
- **Licencia CC BY-NC 4.0**: prohíbe el uso comercial.
- Solo inglés.
- Hallazgos raros en rayos X y hallazgos omitidos, según la model card del modelo base.
- Contornos de CT sobre vasos sanguíneos, lo que puede generar falsos positivos en el grounding.
- Conjuntos de test internos pequeños: cada cifra de rayos X varía ±10 puntos por azar en 111 películas.
- En CT, la tasa de normales correctamente clasificados cae de 91 % (bf16) a 85 % (int8).
- Riesgo de alucinación inherente a los VLM; la model card no cuantifica tasas específicas.
- Sesgos demográficos y de adquisición de imagen: no disponibles en la información.
- Requiere código de inferencia propio; no es directamente compatible con frameworks estándar como vLLM o llama.cpp según la información disponible.
- Longitud de contexto no especificada, lo que limita la planificación de despliegues con estudios de gran volumen.

## Enlaces

- Hugging Face: https://huggingface.co/hitheshkaranth/skanda-grounding-int8
- Modelo base: https://huggingface.co/hitheshkaranth/Skanda-0
- Repositorio GitHub: https://github.com/Hitheshkaranth/Skanda-0
- Limitaciones del modelo base: https://huggingface.co/hitheshkaranth/Skanda-0#%EF%B8%8F-limitations
