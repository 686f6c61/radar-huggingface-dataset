# hitheshkaranth/skanda-grounding-int4

## Resumen

Skanda-0 int4 es una compilación cuantizada a 4 bits del modelo multimodal Skanda-0, desarrollado por el usuario hitheshkaranth. Se trata de un sistema de visión-lenguaje especializado en radiología que combina un modelo Qwen3-VL-30B-A3B (arquitectura MoE con 30 mil millones de parámetros totales y 3 mil millones activos) con el decodificador de segmentación SAM 2.1. El modelo lee radiografías de tórax, tomografías computarizadas (CT) y resonancias magnéticas (MRI), redacta un informe estructurado y delinea las hallazgos que reporta mediante un token `[SEG]` por cada hallazgo.

Este repositorio concreto contiene la build int4 group-128 con cuantización solo de pesos, aplicada exclusivamente a los pesos del modelo de lenguaje (expertos MoE y atención). El decodificador SAM 2.1, el proyector `[SEG]` y la cabeza de puntuación permanecen en bf16. El resultado es un checkpoint de 18,2 GB frente a los 62,6 GB de la versión bf16, lo que reduce drásticamente los requisitos de memoria a costa de una pérdida medible de precisión diagnóstica.

La relevancia de esta build radica en que permite ejecutar un sistema de radiología asistida en hardware con recursos limitados, aunque el propio autor advierte que la cuantización a 4 bits degrada métricas clave (la recall de cajas en MRI cae del 65 % al 49 %, la precisión de cajas en radiografía de tórax del 24,5 % al 17,5 % y la tasa de CT sin lesiones correctamente identificados del 91 % al 78 %). El modelo está licenciado bajo CC BY-NC 4.0 y restringido a uso de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-VL-30B-A3B (transformer multimodal MoE) + SAM 2.1 (decodificador de segmentación) |
| Parámetros totales | 30 mil millones (modelo de lenguaje); SAM 2.1 no disponible |
| Parámetros activos | 3 mil millones (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int4 group-128 weight-only (expertos MoE + atención); SAM 2.1, proyector `[SEG]` y cabeza de puntuación en bf16 |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY-NC 4.0 (uso no comercial) |
| Formato de pesos | safetensors (vlm/), PyTorch (skanda_heads.pt), JSON de configuración |
| Tamaño del checkpoint | 18,2 GB (int4); 32,8 GB (int8); 62,6 GB (bf16) |
| Modelo base | hitheshkaranth/Skanda-0 |
| Pipeline | image-text-to-text |
| Librería | sam2 |

## Arquitectura y entrenamiento

Skanda-0 se construye sobre Qwen3-VL-30B-A3B, un transformer multimodal con arquitectura Mixture-of-Experts que activa 3 mil millones de parámetros por token sobre un total de 30 mil millones. Sobre esta base se ha aplicado un ajuste fino con LoRA (run 3) que se fusiona en los pesos antes de la cuantización. El sistema incorpora un token especial `[SEG]` por cada hallazgo reportado, cuyo embedding se proyecta y se decodifica mediante SAM 2.1 para producir la máscara de segmentación correspondiente. Además, incluye una cabeza de puntuación (score head) que genera umbrales de confianza para las sugerencias (hints) y una compuerta de abnormalidad (abnormal gate) re-calibrada específicamente sobre esta build int4 usando datos de validación, nunca de test.

La cuantización aplicada es int4 group-128 weight-only, es decir, solo se cuantizan los pesos (no las activaciones) en grupos de 128 elementos, y únicamente en las capas del modelo de lenguaje (expertos MoE y atención). El decodificador SAM 2.1, el proyector `[SEG]` y la cabeza de puntuación se mantienen en bf16 para preservar la calidad de la segmentación. El autor no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en la model card disponible.

## Capacidades

- Generación de informes radiológicos estructurados a partir de imágenes médicas (radiografía de tórax, CT, MRI).
- Segmentación y delineación de hallazgos mediante el token `[SEG]` decodificado por SAM 2.1, produciendo cajas y máscaras por cada hallazgo reportado.
- Detección de abnormalidad: clasifica estudios como normales o anormales mediante una compuerta calibrada.
- Identificación del tipo de hallazgo (finding type) en las modalidades soportadas.
- Procesamiento multimodal imagen-texto: entrada de imagen médica y salida de texto estructurado con anotaciones de segmentación.
- Capacidad de grounding: asocia cada hallazgo textual con una región espacial concreta de la imagen.
- Soporte multilingüe limitado al inglés.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- **Triaje radiológico asistido**: el modelo puede procesar radiografías de tórax y clasificar estudios como normales o anormales (85,5 % de abnormal flagged en la build int4), permitiendo priorizar casos sospechosos en flujos de trabajo con volumen elevado. Adecuado por su capacidad de generar un informe preliminar que el radiólogo revisa.

- **Generación de informes preliminares con anotación espacial**: para cada hallazgo detectado, el modelo emite un token `[SEG]` que SAM 2.1 decodifica en una máscara, permitiendo al radiólogo ver la región exacta que respalda cada afirmación del informe. Útil en entornos de investigación sobre interpretabilidad de modelos médicos.

- **Investigación en segmentación de lesiones en CT**: con una precisión de cajas del 19 % y recall del 15 % en la build int4, el modelo puede emplearse en estudios comparativos de segmentación automática, siempre como punto de partida para revisión humana, no como salida final.

- **Análisis de MRI con identificación de tipo de hallazgo**: la build int4 mantiene un 74 % de acierto en tipo de hallazgo en CT y un 80 % en MRI, lo que permite usarla en pipelines de investigación donde la clasificación textual del hallazgo es más relevante que la localización espacial precisa.

- **Prototipado en hardware con memoria limitada**: con 18,2 GB de checkpoint frente a 62,6 GB en bf16, esta build permite desplegar el sistema en GPUs de 24 GB (como la RTX 4090) para experimentación académica, algo inviable con la versión completa.

- **Evaluación comparativa de cuantización en modelos médicos multimodales**: el repositorio incluye métricas detalladas de degradación por cuantización (loss por token, precisión/recall de cajas, tasas de acierto), lo que lo convierte en un recurso útil para investigadores que estudien el impacto de la cuantización en tareas médicas de grounding.

## Benchmarks y rendimiento

Resultados en casos de test reservados (ningún paciente de test visto en entrenamiento). Porcentajes sobre 111 radiografías de tórax (ChestX-Det) y conjuntos fijos de CT/MRI.

**Radiografía de tórax (111 films):**

| Métrica | Skanda bf16 | Skanda 8-bit | Skanda 4-bit |
|---|---:|---:|---:|
| Abnormal flagged | 84,5 | 86 | 85,5 |
| Normals called normal | 69 | 69 | 72 |
| Right finding type | 39 | 40,5 | 36 |
| Box precision | 24,5 | 24 | 17,5 |
| Box recall | 9,5 | 8,5 | 8,5 |

**CT:**

| Métrica | Skanda bf16 | Skanda 8-bit | Skanda 4-bit |
|---|---:|---:|---:|
| Abnormal flagged | 82 | 82 | 82 |
| Normals called normal | 91 | 85 | 78 |
| Right finding type | 72 | 72 | 74 |
| Box precision | 22 | 21 | 19 |
| Box recall | 16 | 16 | 15 |

**MRI:**

| Métrica | Skanda bf16 | Skanda 8-bit | Skanda 4-bit |
|---|---:|---:|---:|
| Abnormal flagged | 89 | 89 | 88 |
| Normals called normal | 94 | 92 | 93 |
| Right finding type | 89 | 87 | 80 |
| Box precision | 70 | 70 | 75 |
| Box recall | 65 | 67 | 49 |

**Loss (NLL por token de las propias respuestas bf16):**

| Modelo | bf16 | 8-bit | 4-bit |
|---|---:|---:|---:|
| MedGemma 27B | 0,1169 | 0,1224 | 0,1629 |
| MAIRA-2 | 0,2971 | 0,3026 | 0,3456 |
| Skanda | 0,0823 | 0,0824 | 0,1181 |
| Skanda validation NLL (objetivos de radiólogo) | 0,1600 | 0,1607 | 0,1865 |

## Requisitos de hardware

- **VRAM estimada para inferencia**: el checkpoint int4 ocupa 18,2 GB en disco; se requiere al menos ~20 GB de VRAM para cargar los pesos en memoria, más overhead de activaciones y del decodificador SAM 2.1 en bf16.
- **GPU recomendadas**: A100 (40/80 GB), H100 (80 GB) para despliegue en producción o investigación a escala. La RTX 4090 (24 GB) es el mínimo viable en consumer para la build int4.
- **Consumer GPU**: sí, cabe en RTX 4090 (24 GB) y potencialmente en GPUs de 24 GB como la RTX 3090. No cabe en GPUs de 16 GB o menos.
- **Opciones de despliegue**: la librería indicada es `sam2`; el autor menciona `skanda/quant.py` como implementación de cuantización. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Modalidades | Uso clínico |
|---|---|---|---|---|---|
| Skanda-0 int4 | 30B totales / 3B activos (MoE) + SAM 2.1 | no disponible | CC BY-NC 4.0 | Rayos X, CT, MRI | Solo investigación |
| MedGemma 27B | 27B | no disponible | no disponible en la información | Rayos X, CT, MRI | Solo investigación |
| MAIRA-2 | no disponible | no disponible | Solo investigación | Rayos X únicamente | Solo investigación |
| MedGemma + MAIRA-2 (fusión) | 27B + MAIRA-2 | no disponible | Combinada | Rayos X | Solo investigación |

En las métricas de la model card, Skanda bf16 supera a MedGemma 27B y MAIRA-2 en precisión de cajas en CT (22 % frente a 1 % y no aplica) y MRI (70 % frente a 6 %), así como en recall de cajas en MRI (65 % frente a 8 %). Sin embargo, MedGemma 27B obtiene mejores tasas de abnormal flagged en CT (97 % frente a 82 %) y MRI (99 % frente a 89 %), y una tasa muy superior de normales correctamente identificados en CT (91 % de Skanda frente a 6 % de MedGemma, donde Skanda es claramente mejor). La build int4 de Skanda degrada estas métricas respecto a bf16, especialmente en recall de cajas MRI (49 % frente a 65 %) y precisión de cajas en rayos X (17,5 % frente a 24,5 %).

## Limitaciones y advertencias

- **Uso exclusivamente de investigación**: el modelo no es un dispositivo médico y no ha sido aprobado por ningún regulador para uso clínico. El autor lo indica explícitamente.
- **Degradación por cuantización int4**: la precisión de cajas en radiografía de tórax cae del 24,5 % al 17,5 %, el recall de cajas en MRI del 65 % al 49 %, el tipo de hallazgo en MRI del 89 % al 80 % y la tasa de CT sin lesiones correctamente identificados del 91 % al 78 %. El loss por token sube de 0,0823 a 0,1181.
- **Sesgos conocidos**: no documentados en la información disponible.
- **Riesgo de alucinación**: el modelo puede omitir hallazgos (missed findings) y tiene dificultades con hallazgos raros en radiografía de tórax, según la model card del modelo base.
- **Limitaciones de segmentación en CT**: el modelo produce contornos en vasos sanguíneos (CT outlines on vessels), lo que puede generar falsos positivos en la delineación.
- **Conjuntos de test internos pequeños**: el autor advierte que los conjuntos de evaluación internos son reducidos, y cada métrica de rayos X varía aproximadamente ±10 puntos por azar sobre 111 films.
- **Idioma**: solo inglés.
- **Licencia no comercial**: CC BY-NC 4.0 impide el uso comercial del modelo o de sus derivados.
- **Formato de cuantización propietario**: la cuantización usa `skanda/quant.py` y un archivo `skanda_quant.json` que describe el formato, lo que puede limitar la portabilidad a frameworks estándar.
- **Compuerta de abnormalidad re-calibrada**: los umbrales de la compuerta y de las sugerencias se recalibraron sobre datos de validación para esta build concreta, por lo que no son transferibles a otras cuantizaciones.

## Enlaces

- [Modelo en Hugging Face: hitheshkaranth/skanda-grounding-int4](https://huggingface.co/hitheshkaranth/skanda-grounding-int4)
- [Modelo base: hitheshkaranth/Skanda-0](https://huggingface.co/hitheshkaranth/Skanda-0)
- [Build int8: hitheshkaranth/Skanda-0-int8](https://huggingface.co/hitheshkaranth/Skanda-0-int8)
- [Sección de limitaciones del modelo base](https://huggingface.co/hitheshkaranth/Skanda-0#%EF%B8%8F-limitations)
