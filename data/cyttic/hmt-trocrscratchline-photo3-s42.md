# cyttic/hmt-trocrscratchline-photo3-s42

## Resumen

`cyttic/hmt-trocrscratchline-photo3-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face. Forma parte de un estudio de aumento de datos denominado `htr-metrics-transfer`, en el que se entrena la variante `trocrscratchline` con la política de aumento `photo3` y la semilla 42, y se mide su transferencia sobre un conjunto de prueba concreto (HHD Option-B).

El modelo resuelve la transcripción de líneas de texto manuscrito en hebreo (`he`) mediante un esquema de reconocimiento con CTC (Connectionist Temporal Classification). Los pesos suman 22.421.004 parámetros y el repositorio ocupa aproximadamente 0,1 GB en formato `safetensors`, lo que lo sitúa en la franja de modelos ligeros aptos para inferencia en GPU de consumo.

Su relevancia es acotada pero clara: se trata de un artefacto de investigación reproducible (semilla y configuración de aumento explícitas) orientado a medir cómo distintas políticas de aumento afectan a la tasa de error en caracteres (CER) y en palabras (WER) en un dominio de escritura manuscrita. La licencia `cc-by-nc-sa-4.0` restringe el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para OCR/HTR (variante `trocrscratchline`, según la nomenclatura del autor); no disponible el detalle de capas y dimensiones |
| Parámetros totales | 22.421.004 |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en `safetensors`; no se documentan versiones GGUF ni cuantizaciones) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo como la variante `trocrscratchline` dentro del estudio `htr-metrics-transfer`, con la política de aumento `photo3` y la semilla 42. El entrenamiento se realizó sobre el split de entrenamiento de `cyttic/hhd-optionb-split` excluyendo los escritores que componen el conjunto de desarrollo (*dev writers*), una separación por escritor que evita fuga de identidad entre entrenamiento y evaluación. La decodificación empleada en la evaluación es greedy, sin modelo de lenguaje externo.

El esquema de reconocimiento es CTC, según las etiquetas del repositorio (`htr`, `ctc`). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste fino con RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá de la política de aumento `photo3`, cuyo contenido concreto (tipo de transformaciones fotográficas aplicadas) no está descrito en la model card.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea, en hebreo.
- Decodificación CTC con estrategia greedy, sin modelo de lenguaje de rescoring.
- Entrenamiento reproducible: semilla 42 y configuración de aumento `photo3` fijadas.
- Evaluación documentada sobre el conjunto HHD Option-B con métricas CER y WER.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.
- No se documenta capacidad multilingüe: el único idioma declarado es el hebreo.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo transcribe líneas de manuscrito a texto plano, adecuado para proyectos de preservación documental donde el material esté en hebreo y se acepte una tasa de error alta (CER 0,3881 en el conjunto de prueba evaluado).
- Línea base de investigación en HTR: al fijar semilla y aumento, sirve como punto de referencia reproducible para comparar políticas de aumento de datos dentro del estudio `htr-metrics-transfer`.
- Evaluación de transferencia entre escritores: el entrenamiento excluye a los escritores de desarrollo, por lo que el modelo es útil para medir generalización a escritores no vistos.
- Prototipado de pipelines CTC: su tamaño (22,4 M de parámetros, repo de 0,1 GB) permite iterar rápido en la integración de un decodificador CTC y en el preprocesado de líneas manuscritas.
- Análisis de sensibilidad al preprocesado fotográfico: al estar asociado a la política `photo3`, permite estudiar el efecto de transformaciones de tipo fotográfico sobre la precisión de transcripción.
- Extracción de texto en entornos con recursos limitados: los pesos en `safetensors` de 0,1 GB caben en GPU de consumo, lo que facilita pruebas locales de transcripción de líneas hebreas.
- Comparación de métricas CER/WER frente a otras variantes del mismo estudio: el `results.json` referenciado en la model card facilita la comparación sistemática entre configuraciones.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los de la model card, sobre el conjunto de prueba HHD Option-B, con decodificación greedy y sin modelo de lenguaje:

| Conjunto | Decodificación | CER | WER |
|---|---|---|---|
| HHD Option-B (test) | Greedy, sin LM | 0,3881 | 0,9548 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 22.421.004 parámetros en `safetensors`, los pesos en precisión completa (fp32) ocupan aproximadamente 90 MB y en fp16/bf16 aproximadamente 45 MB, a lo que hay que sumar activaciones y memoria del decodificador CTC.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (por ejemplo, series RTX 30/40) e incluso en CPU para lotes pequeños, aunque el autor no documenta requisitos.
- Opciones de despliegue: no disponible; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. Al ser un modelo HTR con CTC y pesos `safetensors`, el despliegue requeriría cargar los pesos con una librería compatible con la arquitectura `trocrscratchline`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con modelos similares. Como referencia estructural, el modelo pertenece a la familia de variantes del estudio `htr-metrics-transfer` sobre el conjunto `cyttic/hhd-optionb-split`, pero no se dispone de datos de esas otras variantes en la información proporcionada.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchline-photo3-s42 | 22.421.004 | no disponible | CER 0,3881 / WER 0,9548 (HHD Option-B) | cc-by-nc-sa-4.0 | Hugging Face |
| Otras variantes del estudio `htr-metrics-transfer` | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia `cc-by-nc-sa-4.0`: prohíbe el uso comercial y exige compartir las obras derivadas bajo la misma licencia (ShareAlike). Cualquier despliegue en producto comercial queda excluido.
- Tasa de error muy elevada en el conjunto evaluado: WER de 0,9548 y CER de 0,3881 indican que la transcripción no es fiable para producción sin corrección posterior o rescoring con modelo de lenguaje.
- Evaluación limitada: los resultados proceden de un único conjunto de prueba (HHD Option-B), decodificación greedy y sin LM; no hay datos de otros dominios ni de validación cruzada.
- Sesgos conocidos: no disponibles. Al estar entrenado sobre un conjunto concreto de escritores y un único idioma (hebreo), es previsible un sesgo hacia las características de escritura de ese corpus, pero no se documenta.
- Riesgo de alucinación: en modelos CTC sin modelo de lenguaje el riesgo principal es de omisión, sustitución o inserción de caracteres, no de generación libre; no obstante, no se documenta un análisis específico.
- Limitaciones de idioma: solo hebreo; no se declara soporte para otros idiomas.
- Limitaciones de contexto: no disponible; al operar por líneas, la longitud de entrada está acotada por el preprocesado de imagen, no por una ventana de tokens documentada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: se trata de un artefacto de investigación sin validación comunitaria.
- La model card remite a un `results.json` para más detalles, pero ese fichero no se incluye en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchline-photo3-s42
- Dataset referenciado en la model card: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la información disponible)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
