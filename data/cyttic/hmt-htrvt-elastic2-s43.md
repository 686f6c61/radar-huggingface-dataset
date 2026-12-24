# cyttic/hmt-htrvt-elastic2-s43

## Resumen

cyttic/hmt-htrvt-elastic2-s43 es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) publicado por el usuario cyttic en Hugging Face dentro de un estudio de aumentación de datos denominado "htr-metrics-transfer". El modelo corresponde a la variante arquitectónica `htrvt` entrenada con la estrategia de aumentación `elastic2` y semilla 43.

El repositorio contiene pesos en formato safetensors con 13.821.574 parámetros totales y ocupa 0,1 GB, lo que lo sitúa en la categoría de modelos pequeños y desplegables en hardware modesto. Su tarea es la transcripción de manuscritos mediante un cabezal CTC (Connectionist Temporal Classification), entrenado específicamente sobre el conjunto de datos `cyttic/hhd-optionb-split` con exclusión de los escritores de validación.

Su relevancia es acotada pero útil para la investigación en HTR: se trata de un punto de control concreto de un experimento reproducible sobre transferencia de métricas de aumentación, con resultados publicados sobre el conjunto de test HHD Option-B (CER 0,0695; WER 0,3094). No es un modelo de propósito general ni multilingüe: está orientado exclusivamente al hebreo (`he`) y con licencia no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `htrvt` (no se detalla la arquitectura interna en la model card) |
| Parametros totales | 13.821.574 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `htrvt` y el cabezal de salida como CTC (`ctc`), lo que implica un entrenamiento de alineamiento secuencial sin necesidad de transcripciones alineadas a nivel de carácter. El modelo se entrenó sobre el conjunto `cyttic/hhd-optionb-split`, excluyendo a los escritores reservados para el conjunto de desarrollo, con el fin de evitar fuga de información entre particiones.

El entrenamiento forma parte de un estudio de aumentación de datos ("htr-metrics-transfer") en el que se contrastan distintas estrategias de aumentación (`elastic2`) y semillas. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas adicionales como RLHF o DPO. Los detalles completos se remiten al archivo `results.json` del repositorio, no incluido en la información proporcionada.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo mediante decodificación CTC.
- Decodificación greedy sin modelo de lenguaje, según la configuración reportada en la model card.
- Salida a nivel de secuencia de caracteres, evaluada con métricas CER y WER.
- Entrenamiento y evaluación orientados a la transcripción de documentos manuscritos del conjunto HHD Option-B.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.
- No se documenta capacidad multilingüe: solo hebreo.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo transcribe documentos escaneados del dominio HHD Option-B, con CER de 0,0695 en decodificación greedy, lo que permite construir pipelines de transcripción automática con revisión humana posterior.
- Investigación en aumentación de datos para HTR: sirve como punto de control reproducible (aumentación `elastic2`, semilla 43) para comparar el efecto de distintas estrategias de aumentación sobre CER y WER.
- Evaluación de transferencia de métricas: al formar parte del estudio "htr-metrics-transfer", permite medir cómo se transfieren las ganancias de aumentación entre particiones y escritores.
- Prototipado de sistemas de OCR histórico: su tamaño reducido (0,1 GB, 13,8 M de parámetros) facilita pruebas rápidas en entornos de investigación sin GPU de gran capacidad.
- Línea base para modelos de HTR en hebreo: puede usarse como referencia cuantitativa (CER 0,0695, WER 0,3094) frente a modelos posteriores o con modelos de lenguaje integrados.
- Integración en flujos de anotación asistida: al ser un modelo CTC pequeño, puede desplegarse en servicios locales para preanotar transcripciones que luego validan anotadores humanos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Configuracion |
|---|---|---|---|
| CER | 0,0695 | HHD Option-B test | Decodificacion greedy, sin LM |
| WER | 0,3094 | HHD Option-B test | Decodificacion greedy, sin LM |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo está especializado en HTR y no en tareas de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 13,8 M de parámetros, los pesos en safetensors ocupan aproximadamente 0,1 GB; la VRAM necesaria depende del tamaño de las imágenes de entrada y del lote, pero es previsiblemente inferior a 1-2 GB en FP32.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente, y también es viable la inferencia en CPU.
- Cabe en GPU consumer: sí, por el tamaño reducido del repositorio (0,1 GB).
- Opciones de despliegue: no se documentan framework de inferencia concretos (vLLM, llama.cpp, Ollama, TGI) en la información disponible; al ser un modelo CTC de HTR, requeriría el código de inferencia específico del proyecto `htrvt`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento HTR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-htrvt-elastic2-s43 | 13,8 M | no disponible | CER 0,0695 / WER 0,3094 (HHD Option-B) | cc-by-nc-sa-4.0 | Hugging Face |
| Otros modelos HTR en hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos HTR multilenguaje (p. ej. Kraken, Calamari) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados comparativos con alternativas concretas de la misma categoría; la comparativa se limita al punto de control descrito.

## Limitaciones y advertencias

- Entrenado exclusivamente en hebreo (`he`); no se documenta soporte para otros idiomas.
- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige atribución y compartir igual; no es apta para productos comerciales sin autorización.
- Evaluado únicamente sobre el conjunto HHD Option-B con decodificación greedy y sin modelo de lenguaje; el rendimiento puede degradarse fuera de ese dominio o con escritores no vistos.
- El WER de 0,3094 indica una tasa de error por palabra elevada, por lo que la salida requiere revisión humana en aplicaciones reales.
- No se documentan sesgos específicos, pero al estar entrenado con un dataset concreto de escritores, puede presentar sesgo hacia estilos de escritura presentes en ese corpus.
- No se dispone de información sobre el proceso de entrenamiento (datos, hiperparámetros, duración), lo que limita la reproducibilidad.
- Sin pipeline declarado en el Hub, por lo que la integración requiere usar el código del proyecto original.
- Riesgo de alucinación característico de modelos CTC en secuencias ruidosas: puede insertar caracteres espurios en zonas de baja calidad de imagen.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-elastic2-s43
- Dataset referenciado: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la información disponible)
- Archivo de resultados: `results.json` en el repositorio del modelo (no se proporciona URL directa en la información disponible)
