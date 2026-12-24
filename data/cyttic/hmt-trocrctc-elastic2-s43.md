# cyttic/hmt-trocrctc-elastic2-s43

## Resumen

`cyttic/hmt-trocrctc-elastic2-s43` es un modelo de reconocimiento de texto manuscrito (HTR) basado en una arquitectura TrOCR con cabecera CTC, entrenado por el autor `cyttic` dentro de un estudio sistematico de aumento de datos denominado `htr-metrics-transfer`. El modelo corresponde a la variante de arquitectura `trocrctc` con la estrategia de aumento `elastic2` y la semilla 43, y esta especializado en escritura manuscrita en hebreo (`he`).

El modelo se entrena sobre `cyttic/hhd-optionb-split` (conjunto de entrenamiento excluyendo los escritores de desarrollo) y se evalua sobre el split de test HHD Option-B con decodificacion voraz y sin modelo de lenguaje, obteniendo un CER de 0,0985 y un WER de 0,4122. Con 87.279.756 parametros y un tamanio de repositorio de 0,3 GB en formato safetensors, es un modelo ligero orientado a investigacion experimental mas que a despliegue general.

Su relevancia es acotada: se trata de un artefacto de investigacion reproducible para comparar el efecto de tecnicas de aumento de datos en HTR, no de un modelo de proposito general. La licencia CC-BY-NC-SA-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con cabecera CTC (HTR) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia TrOCR (Transformer OCR), un encoder visual seguido de un decoder de texto, combinada aqui con una cabecera de clasificacion temporal conexionista (CTC) en lugar de decodificacion autoregresiva pura. Esto permite decodificar la secuencia de salida de forma voraz sin modelo de lenguaje adicional, tal como indica la model card (`greedy decoding, no LM`).

El entrenamiento parte del conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores de desarrollo, y aplica la estrategia de aumento `elastic2` (deformaciones elasticas de la imagen de entrada) con la semilla 43 como parte del estudio `htr-metrics-transfer`. No se documentan en la informacion disponible el numero de tokens/imagenes de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; al tratarse de un modelo OCR/HTR discriminativo, esos esquemas de alineacion no son de aplicacion directa.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo sobre imagenes de texto.
- Transcripcion con cabecera CTC y decodificacion voraz sin modelo de lenguaje externo.
- Evaluacion reproducible de metricas CER y WER sobre el split HHD Option-B.
- No es un modelo generativo general: no hay soporte documentado de razonamiento, codigo, matematicas ni vision general.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.
- Capacidad multilingue: no; solo se declara hebreo (`he`).
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigacion comparativa de aumento de datos en HTR: emplear este checkpoint como referencia de la variante `elastic2` con semilla 43 para contrastar CER/WER frente a otras estrategias de aumento del mismo estudio.
- Reproduccion de experimentos: cargar el modelo y evaluar sobre el split HHD Option-B con decodificacion voraz para replicar el CER 0,0985 y WER 0,4122 declarados.
- Digitalizacion de documentos manuscritos historicos en hebreo en un entorno de investigacion no comercial, usando la transcripcion directa con CTC.
- Linea base para transferencia de metricas: servir como punto de partida para medir como las metricas HTR transfieren entre variantes de aumento y semillas.
- Analisis de sensibilidad al aumento elastico: comparar la salida de este modelo con otras semillas de `elastic2` para estimar la varianza experimental.
- Prototipado de pipelines de OCR manuscrito en hebreo dentro de proyectos academicos, con licencia no comercial y sin garantias de rendimiento en produccion.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre el split HHD Option-B test, con decodificacion voraz y sin modelo de lenguaje:

| Metrica | Valor |
|---|---|
| CER | 0,0985 |
| WER | 0,4122 |

No se han publicado resultados adicionales de benchmarks (por ejemplo, MMLU, HumanEval o GSM8K) en la informacion disponible, ya que no corresponden a la tarea del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: con 87,3 millones de parametros en precisión completa (FP32) el peso ocupa aproximadamente 0,35 GB; en FP16/BF16 alrededor de 0,18 GB; en INT8 cerca de 0,09 GB. La VRAM total depende del tamanio de imagen de entrada y del batch, no disponible en la informacion.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre para uso en FP32 con lotes pequenos; para procesamiento por lotes, GPU de gama media como una RTX 3060 o superior.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna e incluso en CPU para inferencia puntual, dado el reducido numero de parametros.
- Opciones de despliegue: no se documentan configuraciones especificas; los pesos estan en safetensors y no se ofrecen variantes GGUF. El despliegue requeriria cargar el checkpoint con una libreria compatible con TrOCR/CTC (no disponible en la informacion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables en la misma categoria (HTR en hebreo con arquitectura TrOCR/CTC) para construir una comparativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrctc-elastic2-s43 | 87.279.756 | no disponible | CER 0,0985 / WER 0,4122 (HHD Option-B) | CC-BY-NC-SA-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia las obras derivadas; no apta para productos comerciales.
- Modelo de investigacion experimental: es un artefacto de un estudio de aumento de datos, no un modelo validado para produccion.
- Idioma unico: solo hebreo (`he`); no generaliza a otros idiomas.
- Rendimiento moderado: el WER de 0,4122 indica una tasa de error por palabra elevada, adecuada para investigacion pero no para transcripcion de alta precision.
- Sin modelo de lenguaje en decodificacion: la decodificacion voraz puede producir errores que un LM mitigaria; no se documenta correccion linguistica.
- Sesgos conocidos: no disponible; el dataset `hhd-optionb-split` no se describe en cuanto a composicion demografica o de escritores.
- Riesgo de alucinacion en OCR: no aplica en el sentido generativo, pero si hay riesgo de transcripciones erroneas en caracteres/hebreo sin vocalizar segun la calidad de la imagen.
- Restricciones de despliegue: no se documentan variantes cuantizadas ni soporte en frameworks estandar; requiere verificar compatibilidad de arquitectura antes de integrar.
- Datos incompletos: contexto, cuantizacion y detalles de entrenamiento no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-elastic2-s43
- Dataset de entrenamiento (referenciado en la model card): `cyttic/hhd-optionb-split` (no se facilita URL directa en la informacion disponible)
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion buscada.
