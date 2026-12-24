# cyttic/hmt-trocrsmall-stroke4-s42

## Resumen

`cyttic/hmt-trocrsmall-stroke4-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) entrenado con arquitectura CTC y publicado por el autor `cyttic` dentro de un estudio de aumentación de datos denominado htr-metrics-transfer. El experimento combina el modelo base `trocrsmall` con la estrategia de aumento `stroke4` y la semilla 42, y se ha evaluado sobre el conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje.

El modelo está especializado exclusivamente en hebreo (`he`) y cuenta con 22.421.004 parámetros almacenados en formato safetensors, con un repositorio de apenas 0,1 GB. Su relevancia es acotada: no es un modelo generalista, sino un artefacto de investigación reproducible orientado a medir la transferencia de métricas de HTR bajo distintas políticas de aumentación, útil para quienes trabajan en reconocimiento de manuscritos históricos o en evaluación de técnicas de data augmentation.

La licencia CC BY-NC-SA 4.0 restringe el uso comercial, por lo que debe considerarse una pieza experimental para investigación más que un componente de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (entrenamiento CTC según tags del Hub; no se detalla la topología interna) |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE según los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica únicamente que se trata de un modelo HTR con decodificación CTC, identificado como `trocrsmall`, entrenado con la aumentación `stroke4` y semilla 42. No se especifican el número de capas, la dimensión oculta, el mecanismo de atención ni el vocabulario de salida. El uso de CTC implica una cabeza de clasificación por fotograma con colapso de repeticiones, típica de pipelines de reconocimiento de líneas de texto manuscrito.

El entrenamiento se realizó sobre el split de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo los escritores del conjunto de desarrollo. La evaluación se hizo sobre el test HHD Option-B con decodificación greedy y sin modelo de lenguaje, lo que permite medir el rendimiento crudo del modelo acústico-visual sin corrección léxica posterior. Los detalles completos del protocolo se remiten a un archivo `results.json` dentro del repositorio.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imágenes de líneas de texto.
- Decodificación CTC con salida a nivel de caracteres o subunidades (no detallado).
- Evaluación reproducible bajo un protocolo fijo (greedy, sin LM).
- No se documentan capacidades de generación de texto libre, razonamiento, código o matemáticas.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta capacidad multimodal más allá de la entrada de imagen propia de la tarea HTR.

## Casos de uso

- Digitalización de manuscritos hebreos históricos: el modelo puede transcribir líneas de texto escaneadas aplicando decodificación CTC greedy, adecuado para proyectos de archivo y humanidades digitales que no requieren uso comercial.
- Investigación en aumento de datos para HTR: sirve como punto de comparación frente a otras variantes del estudio (`stroke4` con semilla 42) para medir el impacto de la aumentación en CER y WER.
- Reproducción de experimentos académicos: al publicarse los pesos y el protocolo de evaluación (test HHD Option-B, sin LM), permite verificar resultados de forma independiente.
- Línea base para modelos con modelo de lenguaje: su WER de 0,6548 sin LM establece un punto de partida para medir cuánto mejora al añadir un LM o un corrector léxico.
- Análisis de transferencia de métricas: útil para estudiar cómo se trasladan las métricas entre dominios de escritura o entre escritores, dado el diseño del estudio htr-metrics-transfer.
- Prototipado de pipelines OCR/HTR en hebreo: integrable como componente de reconocimiento en un sistema mayor de indexación documental, siempre que el uso sea no comercial.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1813 | Test HHD Option-B, greedy, sin LM |
| WER | 0,6548 | Test HHD Option-B, greedy, sin LM |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no ser aplicables a un modelo especializado en HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 22,4 M de parámetros en safetensors (0,1 GB de repositorio), el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se requiere A100 ni H100.
- Cabe en GPU consumer: sí, previsiblemente en cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: no se documentan; al estar en safetensors, sería necesario cargarlo con la librería de entrenamiento original (no especificada). No hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/hmt-trocrsmall-stroke4-s42` | 22,4 M | no disponible | CER 0,1813 / WER 0,6548 (HHD Option-B, sin LM) | CC BY-NC-SA 4.0 | Hugging Face |
| Otras variantes del estudio `htr-metrics-transfer` | no disponible | no disponible | no disponible | no disponible | presumiblemente en el mismo perfil de autor |
| Modelos HTR generalistas en hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir igual, lo que limita su integración en productos.
- Modelo experimental de investigación: no hay garantías de robustez fuera del dominio HHD Option-B.
- WER elevado (0,6548) sin modelo de lenguaje: la salida cruda requerirá corrección léxica o postprocesado en aplicaciones reales.
- Especializado únicamente en hebreo: no soporta otros idiomas.
- Sesgos conocidos: no documentados, pero al entrenarse excluyendo los escritores de desarrollo puede presentar degradación frente a estilos de escritura no vistos.
- Riesgo de alucinación: en HTR se manifiesta como sustituciones o inserciones de caracteres; no hay mecanismo de confianza documentado.
- No se documentan requisitos de preprocesado de imagen, lo que puede afectar a la reproducibilidad de las métricas.
- Longitud de contexto y arquitectura interna no disponibles, lo que dificulta el ajuste fino o la integración en pipelines existentes.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrsmall-stroke4-s42
- Dataset de entrenamiento referenciado: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
