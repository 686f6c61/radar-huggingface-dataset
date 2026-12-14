# ant-intl/Shield-Jev-1.0-9B

## Resumen

Shield-Jev-1.0-9B es un modelo de decisión para gestión de riesgos empresariales (GRC: governance, risk management and compliance) desarrollado por Ant International. Se presenta como un modelo de 9.000 millones de parámetros entrenado mediante la metodología CMDA (Calibrated Multi-Task Decision Adaptation) sobre un corpus propio de 3,04 millones de decisiones GRC repartidas en 12 dominios regulatorios. Su propuesta técnica es unificar en un único checkpoint la calibración nativa de probabilidades a temperatura T=1.0, la puntuación multi-select en una sola pasada y la abstención contrafactual.

El modelo es relevante porque ataca un problema específico del cumplimiento normativo: los clasificadores habituales tienden a sobreconfiar (ECE alto) y a forzar respuestas cuando falta una opción o falta evidencia. Shield-Jev reporta una precisión macro del 82,15% con un ECE de 0,0652 en el GRC-Decision-Index, superando a líneas base abiertas de 9B y de 27B. Además, declara capacidad de contexto largo (135.000 tokens) con servicio en una sola GPU de 48 GB.

Advertencia importante: el repositorio de Hugging Face no contiene pesos, tokenizador ni configuración de inferencia. Solo incluye el informe técnico, la model card y figuras. No es un checkpoint ejecutable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (la model card menciona un framework propio llamado CMDA, sin detallar la arquitectura base) |
| Parámetros totales | 9B (según el nombre del modelo y la model card; existe también una variante de 27B) |
| Parámetros activos | No disponible |
| Longitud de contexto | 135.000 tokens (capacidad declarada para expedientes sin truncamiento) |
| Tipos de cuantización | No disponible (menciona un pico de 20,7 GiB en GPU L20 de 48 GB, sin especificar formato) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio no incluye pesos) |

## Arquitectura y entrenamiento

La model card describe el entrenamiento bajo el paradigma CMDA (Calibrated Multi-Task Decision Adaptation), aplicado sobre el corpus Shield-Jev-Data con 3,04 millones de decisiones GRC en 12 dominios agrupados en tres pilares: Governance (AI GOV, ESG, GOV, ASSU), Risk Management (TP, OPER, CYBER, FINR) y Compliance (PRIV, CONT, FCR, REG). No se especifica la arquitectura base del transformer ni el número de tokens de entrenamiento totales.

Las innovaciones técnicas declaradas incluyen calibración nativa de probabilidades a T=1.0 sin escalado post-hoc, una lectura monotónica de 5 escalares para puntuación multi-select en una sola pasada que evita el colapso de logits positivos, y abstención contrafactual ante opciones ausentes o evidencia insuficiente. Se reporta una retención de capacidad general dentro de 0,15 puntos respecto al modelo base en 48.376 ítems internos y en el índice público de 37 benchmarks Public Jev Decision Index v0.3. No se detalla si hubo RLHF, DPO ni la composición exacta del dataset.

## Capacidades

- Clasificación y decisión de cumplimiento normativo en 12 dominios GRC (gobernanza de IA, ESG, privacidad, ciberseguridad, riesgo financiero, regulatorio, etc.).
- Puntuación multi-select en una sola pasada para checklists con múltiples obligaciones (78.190 opciones candidatas evaluadas en 13.379 checklists).
- Abstención calibrada cuando falta una opción o falta evidencia, en lugar de forzar una respuesta.
- Procesamiento de expedientes de hasta 135.000 tokens sin truncamiento.
- Calibración de probabilidades nativa a T=1.0, sin escalado de temperatura posterior.
- Capacidad general de decisión retenida (evaluada en 37 benchmarks del Public Jev Decision Index v0.3).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Revisión de contratos con múltiples obligaciones: los checklists de 20 comprobaciones se resuelven en una sola pasada con latencias en caliente de 78-82 ms (aceleración de 18,4× frente a un enfoque por opción), lo que permite integrar la revisión en flujos de aprobación documental.
- Triaje de expedientes regulatorios largos: con 135.000 tokens de contexto y 2.866 tok/s en una L20 de 48 GB, el modelo puede analizar presentaciones completas sin truncar y emitir una decisión calibrada.
- Clasificación de riesgo operativo y cibernético: los dominios OPER y CYBER del pilar de Risk Management (86,09% de precisión agregada en la variante 27B) permiten enrutar incidentes a equipos responsables con una probabilidad calibrada.
- Detección de evidencia insuficiente en solicitudes de cumplimiento: la abstención contrafactual (75,00% de éxito emparejado en el conjunto de evidencia insuficiente para la variante 9B) evita aprobaciones forzadas cuando falta documentación.
- Auditoría de gobernanza de IA y ESG: los dominios AI GOV, ESG y GOV permiten evaluar políticas internas y reportes de sostenibilidad con una única pasada y sin cadena de pensamiento, con 277 ms de latencia P50.
- Filtrado previo en pipelines de compliance: al reducir el coste de inferencia (5,84× menos pasadas hacia delante en multi-select), el modelo puede actuar como primera capa de cribado antes de una revisión humana.

## Benchmarks y rendimiento

Resultados reportados en el informe técnico sobre el GRC-Decision-Index (692.656 decisiones, 78 benchmarks, 12 dominios), evaluados a T=1.0 sin escalado post-hoc ni truncamiento:

| Escala | Modelo | Precisión global | ECE global | Governance (Acc / ECE) | Risk Mgmt (Acc / ECE) | Compliance (Acc / ECE) |
|---|---|---|---|---|---|---|
| 9B | Qwen3.5-9B | 67,91 | 0,1274 | 70,49 / 0,1222 | 70,69 / 0,1244 | 60,69 / 0,1387 |
| 9B | Open-Jev-9B | 68,89 | 0,1574 | 69,69 / 0,1588 | 73,08 / 0,1516 | 62,84 / 0,1621 |
| 9B | Kev-9B | 67,97 | 0,1620 | 70,18 / 0,1854 | 68,43 / 0,1214 | 63,97 / 0,1716 |
| 9B | Clef-Flash | 70,15 | 0,1460 | 69,99 / 0,1547 | 76,02 / 0,1231 | 63,68 / 0,1587 |
| 9B | OneJev1.6-9B | 73,07 | 0,1045 | 72,75 / 0,1124 | 76,36 / 0,0803 | 69,81 / 0,1200 |
| 9B | KnowLine-9B | 74,51 | 0,1148 | 74,84 / 0,1124 | 77,96 / 0,1041 | 70,04 / 0,1309 |
| 9B | d3-flash | 75,79 | 0,1036 | 77,35 / 0,1040 | 78,02 / 0,0960 | 70,77 / 0,1118 |
| 9B | StartLux-9B | 76,31 | 0,0971 | 76,15 / 0,0937 | 80,23 / 0,0871 | 72,07 / 0,1141 |
| 9B | elephant-1 | 76,84 | 0,1025 | 76,65 / 0,1095 | 78,05 / 0,0941 | 75,78 / 0,1012 |
| 9B | Shield-Jev-1.0-9B | 82,15 | 0,0652 | — | — | — |

Otros resultados declarados:

| Métrica | Shield-Jev-1.0-9B | Shield-Jev-1.0-27B |
|---|---|---|
| Exact-Set Acc (una pasada) | 45,50% | 54,73% |
| Micro-F1 (una pasada) | 83,21% | 86,25% |
| Exact-Set Acc (puntuación por opción) | 47,68% | 57,91% |
| Éxito emparejado en opción ausente | 61,58% (+20,41 pp) | 87,67% (+17,84 pp) |
| Éxito emparejado en evidencia insuficiente | 75,00% (+37,42 pp) | 72,42% |

La variante 27B reporta 84,26% de precisión macro global y ECE de 0,0598, con 83,44% en Governance, 86,09% en Risk Management y 83,46% en Compliance. El resto de las celdas de la tabla comparativa 9B no se muestran completas en la información disponible.

## Requisitos de hardware

- VRAM estimada: 20,7 GiB de pico en una sola GPU L20 de 48 GB para 135.000 tokens de contexto.
- GPU recomendadas: L20 (48 GB) validada por el autor; no se detallan otras.
- Cabe en GPU de consumo: no disponible (no se especifica cuantización ni formato de pesos).
- Opciones de despliegue: no disponible (no se publican pesos ni configuración de inferencia; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI).
- Rendimiento declarado: 2.866 tok/s en la L20; 277 ms de latencia P50 (29,2× más rápido que un juez con cadena de pensamiento); 78-82 ms en caliente para checklists de 20 comprobaciones; 0,0% de fallos de parseo.

## Comparativa con modelos similares

| Modelo | Escala | Precisión GRC | ECE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shield-Jev-1.0-9B | 9B | 82,15% | 0,0652 | No disponible | Solo informe técnico, sin pesos |
| elephant-1 | 9B | 76,84% | 0,1025 | No disponible | No disponible |
| StartLux-9B | 9B | 76,31% | 0,0971 | No disponible | No disponible |
| StartLux-27B | 27B | 79,27% | No disponible | No disponible | No disponible |
| mammoth-1 | 27B | 78,76% | No disponible | No disponible | No disponible |

La ventaja declarada frente a elephant-1 es de +5,31 pp en precisión y -36,4% en error de calibración. Frente a la línea base de 27B StartLux, Shield-Jev-1.0-9B supera su precisión con un tercio de los parámetros. No hay información de licencia ni de disponibilidad de pesos para los modelos comparados.

## Limitaciones y advertencias

- El repositorio no contiene pesos, tokenizador ni configuración de inferencia: no es un checkpoint ejecutable en la actualidad.
- El repositorio de código puede requerir permisos mientras sea privado, según la propia model card.
- Licencia no declarada: no se puede confirmar el uso comercial.
- Solo inglés: no hay soporte multilingüe declarado.
- Evaluación centrada en dominios GRC y en el GRC-Decision-Index propio; la generalización fuera de esos 12 dominios no está verificada de forma independiente.
- Los benchmarks comparan contra líneas base cuyos datos de licencia y disponibilidad no se detallan, lo que dificulta reproducir la comparativa.
- La calibración reportada (ECE 0,0652) corresponde a T=1.0 en el conjunto de evaluación del autor; puede degradarse con datos fuera de distribución.
- El tamaño del repositorio es de 0,0 GB, coherente con la ausencia de artefactos de modelo.

## Enlaces

- Hugging Face: https://huggingface.co/ant-intl/Shield-Jev-1.0-9B
- Informe técnico: ./Shield_Jev_1_0_Technical_Report.pdf (referenciado en el repositorio)
- Código: https://github.com/ant-intl/Shield-Jev-1.0
