# cyttic/hmt-trocrscratchreg-none-s42

## Resumen

`cyttic/hmt-trocrscratchreg-none-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic` dentro de un estudio de aumentación de datos denominado `htr-metrics-transfer`. Se trata de un modelo derivado de la arquitectura TrOCR con decodificación CTC, entrenado desde cero (`scratch`) y sin aplicar aumentación de datos (`none`), con semilla 42. El objetivo del experimento es medir la transferencia de métricas HTR bajo distintas configuraciones de aumentación.

El modelo cuenta con 22.421.004 parámetros y un tamaño de repositorio de 0,1 GB, lo que lo sitúa en el rango de modelos ligeros de visión-lenguaje para OCR manuscrito. Está especializado exclusivamente en hebreo (`he`), un idioma con alfabeto no latino y escritura de derecha a izquierda, lo que limita su aplicabilidad fuera de ese dominio.

Su relevancia es acotada: no es un modelo de producción, sino un artefacto de investigación reproducible que documenta resultados concretos (CER 0,5708, WER 1,1451 sobre el split de test HHD Option-B con decodificación greedy y sin modelo de lenguaje). Los valores de error son elevados, lo que indica que se trata de un punto de referencia dentro de un estudio comparativo, no de un modelo utilizable directamente en aplicaciones reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TrOCR con decodificación CTC (*CTC head*) |
| Parámetros totales | 22.421.004 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (no se publican variantes cuantizadas) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR (*Transformer-based Optical Character Recognition*), un encoder de visión combinado con un decoder Transformer de texto. En esta configuración concreta, la decodificación se realiza mediante una cabeza CTC (*Connectionist Temporal Classification*), lo que permite entrenar secuencias de caracteres alineadas de forma variable sin necesidad de un decoder autorregresivo tradicional. El número total de parámetros (22.421.004) es consistente con una columna vertebral de visión tipo ViT-Base y un head CTC relativamente ligero.

El entrenamiento se llevó a cabo sobre el split de entrenamiento del dataset `cyttic/hhd-optionb-split`, excluyendo los escritores reservados para validación (*dev writers*). La configuración del experimento es: modelo `trocrscratchreg`, aumentación `none`, semilla `s42`. No se conocen detalles sobre el número de tokens, la composición del dataset ni si se aplicó RLHF, DPO u otro tipo de ajuste por preferencias; la información disponible no lo indica.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo, con salida de secuencias de caracteres.
- Decodificación greedy sobre las probabilidades de salida del head CTC.
- No incluye modelo de lenguaje adicional (*no LM*), por lo que la corrección contextual de la salida es nula.
- No se documentan capacidades de *tool calling*, agentes, razonamiento multi-paso, multimodalidad completa ni generación de texto más allá del propio reconocimiento.

## Casos de uso

- **Investigación comparativa sobre aumentación en HTR**: este modelo sirve como baseline `none` (sin aumentación) para medir el impacto de distintas técnicas de *data augmentation* frente a la misma arquitectura `trocrscratchreg`. Su utilidad principal es reproducir experimentos y comparar métricas (CER, WER) en igualdad de condiciones.
- **Benchmarking de pipelines de OCR en hebreo**: puede usarse para evaluar infraestructuras de entrenamiento e inferencia sobre un alfabeto no latino, con métricas concretas publicadas (CER 0,5708, WER 1,1451) que permiten validar la reproducibilidad del entorno.
- **Estudio de transferencia de métricas HTR**: la inclusión explícita de `results.json` y la fijación de semilla (s42) permiten auditar la variabilidad entre semillas, un aspecto crítico en experimentos de OCR.
- **Análisis de error en escritura hebrea**: dado el elevado CER, es útil como caso de estudio para identificar patrones de error sistemáticos (confusión de caracteres hebreos, problemas con derecha-a-izquierda) en los datos HHD Option-B.
- **Validación de pipelines de serialización safetensors**: el repositorio, de tan solo 0,1 GB y con un formato estándar, sirve para probar cargadores de modelos y flujos de despliegue sin necesidad de recursos masivos.
- **Generación de baselines para modelos HTR mejorados**: cuando se desarrollen modelos con LM, aumentación o arquitecturas más grandes, este modelo aporta el punto de comparación experimental correspondiente a `scratch` sin aumentación.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los del propio autor del modelo sobre el split de test HHD Option-B, con decodificación greedy y sin modelo de lenguaje:

| Métrica | Valor |
|---|---|
| CER | 0,5708 |
| WER | 1,1451 |
| Condiciones | HHD Option-B test, greedy, no LM |
| Configuración | trocrscratchreg, augmentation `none`, seed 42 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. No se dispone de comparaciones directas con modelos alternativos en el material proporcionado.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada. Con 22,4 M de parámetros y pesos en safetensors (repo de 0,1 GB), la inferencia en FP32 requiere aproximadamente 90 MB de pesos; en FP16 alrededor de 45 MB, sin contar activaciones ni la columna vertebral de visión.
- **GPU recomendadas**: no disponibles en la información proporcionada. Por tamaño, cualquier GPU consumer (RTX 3060, RTX 4090, etc.) sería suficiente; no se dispone de datos de latencia o throughput.
- **Compatibilidad con GPU consumer**: previsiblemente sí, dado el tamaño del modelo, aunque no se han publicado mediciones.
- **Opciones de despliegue**: no se documentan en el repositorio. El formato safetensors permite cargarlo con `transformers` u otras librerías compatibles, pero no se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

No se dispone de información en el material proporcionado sobre modelos comparables de la misma categoría (HTR en hebreo con arquitectura TrOCR y decodificación CTC). Los benchmarks y configuraciones de alternativas no están documentados en la ficha del repositorio.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento HHD Option-B |
|---|---|---|---|---|---|
| `cyttic/hmt-trocrscratchreg-none-s42` | 22,4 M | No disponible | CC-BY-NC-SA-4.0 | Hugging Face | CER 0,5708 / WER 1,1451 |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Rendimiento bajo**: CER de 0,5708 y WER de 1,1451 indican que más de la mitad de los caracteres y la práctica totalidad de las palabras se reconocen incorrectamente en el split de test HHD Option-B. No es un modelo apto para producción.
- **Sin modelo de lenguaje**: la ausencia de LM (*no LM*) elimina cualquier corrección contextual, lo que agrava los errores de transcripción.
- **Idioma único**: solo hebreo (`he`). No hay evidencia de generalización a otros alfabetos o idiomas.
- **Licencia no comercial**: CC-BY-NC-SA-4.0 restringe el uso comercial y obliga a compartir bajo la misma licencia las obras derivadas.
- **Sesgos**: al entrenarse sobre un dataset específico (`hhd-optionb-split`) con un subconjunto de escritores excluidos, el modelo puede mostrar sesgo hacia el estilo de escritura de los escritores de entrenamiento.
- **Riesgo de alucinación**: en HTR, la salida puede contener caracteres incorrectos sin advertencia; sin LM ni validación posterior, no hay mecanismo de detección de errores.
- **Reproducibilidad**: la fijación de semilla (s42) es una fortaleza, pero no se documenta el entorno completo de entrenamiento (hardware, versiones de librerías).
- **Advertencia para producción**: no usar como componente principal de un sistema OCR sin una evaluación exhaustiva previa y sin un postprocesado basado en LM o reglas.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchreg-none-s42
- Dataset de entrenamiento citado: `cyttic/hhd-optionb-split` (referenciado en la model card; no se incluye URL directa en la información disponible)
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos.
