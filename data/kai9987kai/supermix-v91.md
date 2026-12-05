# Kai9987kai/supermix-v91

## Resumen

Supermix v91 es un checkpoint de investigación publicado por Kai9987kai dentro del proyecto Supermix, un experimento de neurociencia computacional que injerta estructuras derivadas de conectomas biológicos en un modelo de lenguaje de tipo mixture-of-experts. En concreto, esta versión incorpora un módulo `ConnectomeCore` recurrente de 512 módulos con restricciones de signo de Dale, construido a partir del conectoma del sistema nervioso central de la mosca *Drosophila melanogaster* macho (Janelia FlyEM, versión 1.0), con 164.506 neuronas tipadas, 11.751 tipos celulares y 122,3 millones de sinapsis tipadas.

El modelo se presenta como un estudio pre-registrado de tres brazos (conectoma real, conectoma re-cableado como nulo de Maslov-Sneppen y control sin injerto), todos entrenados sobre el modelo base `supermix-v89`. El checkpoint activo (Arm A) contiene aproximadamente 30,8 millones de parámetros totales, de los cuales unos 6,29 millones están activos, lo que lo sitúa en la categoría de modelos pequeños orientados a experimentación, no a producción general.

Su relevancia es fundamentalmente metodológica: el autor publica resultados nulos o no concluyentes de forma honesta, mostrando que la ventaja del conectoma real sobre el control no es estadísticamente significativa (p=0,18 entre los brazos A y B). Esto lo convierte en un artefacto útil para quienes investigan arquitecturas inspiradas en el cerebro, no para quienes buscan un modelo de lenguaje de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts con módulo `ConnectomeCore` recurrente de 512 módulos, restricciones de signo de Dale, injertado sobre `supermix-v89` |
| Parámetros totales | 30.805.757 (Arm A) |
| Parámetros activos | 6.287.981 (Arm A) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El núcleo del modelo es un `ConnectomeCore` recurrente compuesto por 512 módulos, con restricciones de signo de Dale que separan conexiones excitatorias e inhibitorias según la biología del conectoma de *Drosophila*. Este núcleo se injerta sobre el modelo base `supermix-v89`, que actúa como columna vertebral de generación de texto. El conectoma utilizado es el Janelia FlyEM male CNS v1.0, con 164.506 neuronas tipadas, 11.751 tipos celulares y 122,3 millones de sinapsis tipadas.

El entrenamiento se realizó en tres brazos paralelos: Arm A con el cableado real del conectoma, Arm B con un nulo de Maslov-Sneppen que preserva grado, signo y rol, y Arm C como control de entrenamiento continuado sin injerto. Los tres brazos ejecutaron 2.500 pasos coincidentes en CPU y pasaron las comprobaciones de generalización `v58` con `truncated_replies = 0`. La evaluación primaria se hizo sobre 630 problemas novel con huella de generador `3b99a446cd533be9bc5f8ae57d1310b4`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto como tarea principal declarada en el pipeline (`text-generation`).
- Razonamiento sobre problemas sintéticos de evaluación (630 tareas novel del estudio).
- Arquitectura experimental con módulo de conectoma biológico, orientada a investigación, no a uso general.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en neurociencia computacional: replicar el estudio de tres brazos para analizar si el cableado real de un conectoma aporta ventaja frente a un nulo re-cableado con las mismas propiedades estadísticas.
- Estudio de arquitecturas con restricciones de signo de Dale: usar el `ConnectomeCore` como banco de pruebas para analizar cómo la separación excitatoria/inhibitoria afecta a la dinámica recurrente.
- Ablaciones controladas de injertos biológicos: comparar los checkpoints A, B y C incluidos en el repositorio para medir el efecto del injerto sobre la pérdida de validación y la precisión en tareas novel.
- Docencia y divulgación sobre conectomas: el modelo y sus pesos permiten ilustrar cómo se traduce un conectoma de *Drosophila* en una arquitectura de red neuronal entrenable.
- Reproducibilidad metodológica: el autor publica resultados nulos con p=0,18, lo que sirve como ejemplo de buenas prácticas de pre-registro y reporte honesto en publicaciones de modelos.
- Experimentación con modelos pequeños en CPU: con 6,29 millones de parámetros activos y entrenamiento en CPU, es viable ejecutarlo en entornos sin GPU para pruebas de concepto.

## Benchmarks y rendimiento

Resultados del estudio pre-registrado sobre 630 problemas novel:

| Brazo | Modelo | Dev loss | Precisión novel (630) | Hallazgo de ablación |
|---|---|---:|---:|---|
| Base | `supermix-v89` | 0,024770 | 577/630 (0,919) | Línea base |
| C | `v91_control.selected.pt` | 0,024394 | 580/630 (0,924) | Sin injerto |
| A | `v91_cns_connectome.selected.pt` | 0,024657 | 587/630 (0,935) | Compuerta abierta (`max=0,18`), ablación `+6e-6 nats` (D3: abierta pero ignorada aguas abajo) |
| B | `v91_cns_rewired.selected.pt` | 0,024492 | 592/630 (0,943) | Nulo con grado y signo coincidentes (`A vs B p=0,18`; D1/D2 no cumplidos) |

El brazo B (nulo re-cableado) supera ligeramente al brazo A (conectoma real), y la diferencia no es significativa. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 30,8 millones de parámetros totales en precisión de 32 bits, la huella teórica ronda los 120 MB, pero el repositorio ocupa 0,4 GB.
- GPU recomendadas: no disponible; el entrenamiento se realizó en CPU según la model card.
- Cabe en GPU de consumo: sí, por tamaño, aunque no se especifican requisitos oficiales.
- Opciones de despliegue: PyTorch directo; el quick start usa `torch`, `numpy`, `flask` y `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables directamente en la información proporcionada. El modelo base `supermix-v89` actúa como referencia interna del propio proyecto, y las versiones posteriores `supermix-v93` y `supermix-v96` se mencionan como rediseños motivados por los resultados de este estudio, pero no se aportan sus especificaciones.

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Supermix v91 (Arm A) | 30,8 M | no disponible | MIT | Hugging Face |
| Supermix v89 (base) | no disponible | no disponible | no disponible | Hugging Face |
| Supermix v93 / v96 | no disponible | no disponible | no disponible | no disponible en esta ficha |

## Limitaciones y advertencias

- Resultados nulos: el injerto del conectoma real no supera de forma significativa al nulo re-cableado (p=0,18), por lo que la hipótesis principal del estudio no se confirma.
- La compuerta del conectoma se abre (`max=0,18`) pero la ablación sugiere que se ignora aguas abajo (D3), lo que limita la interpretabilidad del mecanismo.
- Modelo de investigación: no está orientado a producción ni a uso general; las capacidades de generación de texto no están evaluadas con benchmarks estándar.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe.
- Longitud de contexto no documentada: riesgo alto para aplicaciones conversacionales o de documentos largos.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- Licencia MIT: permite uso comercial, pero al ser un artefacto de investigación con resultados no concluyentes, no se recomienda su despliegue en entornos productivos sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kai9987kai/supermix-v91
- Repositorio del proyecto Supermix: https://github.com/kai9987kai/Supermix
- Commit de integración del release: https://github.com/kai9987kai/Supermix/commit/7feb8e0e90bcdb8d7d009fd7da12928df6a661de
- Documentación del estudio: `docs/V91_MALECNS_CONNECTOME.md` (referenciada en la model card)
- Modelo base: https://huggingface.co/Kai9987kai/supermix-v89
