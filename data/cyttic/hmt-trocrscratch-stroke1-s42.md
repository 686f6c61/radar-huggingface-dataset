# cyttic/hmt-trocrscratch-stroke1-s42

## Resumen

`cyttic/hmt-trocrscratch-stroke1-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) en hebreo, desarrollado por el usuario `cyttic` dentro de un estudio de aumento de datos denominado `htr-metrics-transfer`. Se trata de una variante del reconocimiento TrOCR entrenada desde cero («trocrscratch») con una estrategia de aumento concreta (`stroke1`) y la semilla 42, lo que indica que forma parte de una matriz experimental reproducible más que de un modelo listo para producción.

El modelo emplea una salida CTC (`ctc`) sobre pesos en formato safetensors y cuenta con 22.421.004 parámetros según los metadatos del Hub. Se entrenó sobre el conjunto `cyttic/hhd-optionb-split` (parte de entrenamiento, excluyendo los escritores de dev) y se evaluó sobre el test HHD Option-B con decodificación greedy y sin modelo de lenguaje, obteniendo CER 0,3607 y WER 0,9528.

Su relevancia es fundamentalmente metodológica: sirve para comparar el efecto del aumento `stroke1` frente a otras condiciones del mismo estudio. Con 0 descargas y 0 likes, su uso previsto es experimental y no comercial, dado que la licencia es CC BY-NC-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (reconocimiento de texto manuscrito basado en transformer), entrenado desde cero |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema TrOCR aplicado a HTR, con una cabeza de entrenamiento CTC para la transcripción de líneas o secuencias de escritura manuscrita. El nombre del checkpoint indica que el codificador y el decodificador se inicializaron desde cero, sin partir de un TrOCR preentrenado, y que se aplicó el aumento `stroke1` (perturbación por trazos) durante el entrenamiento, con semilla 42.

Los datos de entrenamiento provienen de `cyttic/hhd-optionb-split`, excluyendo en el split de train a los escritores reservados para desarrollo, lo que evita fuga de identidad entre particiones. La evaluación se realizó en el conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje auxiliar, lo que significa que las métricas reflejan el rendimiento bruto del modelo acústico-visual sin corrección léxica.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo, con transcripción directa de la imagen a la secuencia de caracteres mediante decodificación CTC.
- Evaluación con decodificación greedy (sin modelo de lenguaje), lo que permite medir el rendimiento puro del modelo.
- Entrenamiento reproducible con semilla fija (42) y una condición de aumento concreta (`stroke1`), útil para experimentos controlados.
- No se documenta soporte de tool calling, de agentes, de razonamiento multi-paso, de visión general ni de audio.
- No se documentan capacidades multilingües más allá del hebreo.

## Casos de uso

- Estudio comparativo de aumentos de datos: el modelo sirve como una de las condiciones (`stroke1`, semilla 42) frente a otras variantes del estudio `htr-metrics-transfer` para medir el efecto del aumento en CER y WER.
- Validación de pipelines de HTR en hebreo: se puede usar para comprobar el comportamiento de un reconocedor entrenado desde cero frente a arquitecturas preentrenadas en el mismo conjunto `hhd-optionb-split`.
- Reproducibilidad experimental: con semilla fija y sin modelo de lenguaje, permite replicar exactamente las métricas reportadas (CER 0,3607; WER 0,9528) en el test HHD Option-B.
- Análisis de errores por escritor: al excluir los escritores de dev del entrenamiento, el checkpoint sirve para evaluar la generalización a escritores no vistos en condiciones controladas.
- Base para fine-tuning posterior: sus 22,4 M de parámetros y el formato safetensors facilitan reentrenamientos sobre datos propios en hebreo antes de incorporar corrección léxica o un modelo de lenguaje.
- Integración en investigación de OCR/HTR histórico: adecuado para experimentos con documentos manuscritos hebreos donde el objetivo es comparar métodos de aumento de trazos.

## Benchmarks y rendimiento

Evaluación reportada por el autor en el test HHD Option-B, decodificación greedy y sin modelo de lenguaje:

| Metrica | Valor |
|---|---|
| CER | 0,3607 |
| WER | 0,9528 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparativas numéricas frente a otros checkpoints del estudio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 22,4 M de parámetros y pesos en safetensors (repo de 0,1 GB), la inferencia cabe con margen amplio en GPU de consumo; en cuantización de 4 bits el peso bruto rondaría los 11-12 MB, y en FP16 unos 45 MB.
- GPU recomendadas: no se especifican. Por tamaño, cualquier GPU de consumo reciente (por ejemplo, RTX 3060 o superior) es suficiente; también es viable en CPU para lotes reducidos.
- Cabe en GPU de consumo: sí, por el reducido número de parámetros.
- Opciones de despliegue: no disponibles en la documentación. Al usar safetensors, encaja en frameworks que carguen pesos de Hugging Face para TrOCR/HTR; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratch-stroke1-s42 | 22.421.004 | no disponible | CER 0,3607; WER 0,9528 en HHD Option-B | cc-by-nc-sa-4.0 | Hub de Hugging Face (0 descargas) |
| Otras condiciones del estudio `htr-metrics-transfer` | no disponible | no disponible | no disponible | no disponible | no disponible |
| TrOCR preentrenado estándar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir derivados bajo la misma licencia, además de atribución.
- El modelo solo cubre hebreo (`he`); no hay evidencia de soporte para otros idiomas.
- Entrenado desde cero y sin modelo de lenguaje: el WER de 0,9528 indica que la salida sin corrección léxica es muy ruidosa a nivel de palabra, aunque el CER sea más moderado.
- Riesgo de alucinación en decodificación CTC: sin LM, pueden aparecer sustituciones y omisiones de caracteres, especialmente en escritores no vistos.
- Evaluación limitada a un único test (HHD Option-B) y a una semilla (42); no se documentan intervalos de confianza ni variabilidad entre semillas.
- Sin documentación sobre sesgos, dominios de escritura, resolución de imagen esperada ni preprocesado requerido.
- Con 0 descargas y 0 likes, no hay evidencia de uso en producción ni de mantenimiento comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratch-stroke1-s42
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
