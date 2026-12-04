# cyttic/exp42-ctc-b3-p0ft-k6p-seed44

## Resumen

exp42-ctc-b3-p0ft-k6p-seed44 es un modelo de reconocimiento óptico de escritura manuscrita (OCR/HTR) desarrollado por el usuario cyttic, orientado a la transcripción de texto histórico en hebreo manuscrito. Se trata de un lector CTC (Connectionist Temporal Classification) basado en un backbone de tipo Vision Transformer (ViT), afinado a partir del modelo `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`. Forma parte de una serie experimental de iteraciones (exp42) cuyo objetivo es la lectura automática de documentos del corpus Pinkas.

El modelo resuelve el problema de convertir imágenes de líneas de texto manuscrito en secuencias de caracteres mediante decodificación CTC, sin necesidad de un modelo de lenguaje externo en el pipeline básico. Es relevante en el ámbito de las humanidades digitales y la preservación documental, donde la transcripción manual de manuscritos históricos es costosa.

Con 87,3 millones de parámetros y un tamaño de repositorio de 0,3 GB, es un modelo compacto pensado para investigación. El ajuste fino se realizó sobre 136 líneas reales del corpus Pinkas procedentes de 6 páginas adaptadas, con semilla 44. Los resultados reportados en las páginas de desarrollo son CER 0,4180 y WER 0,9077, lo que refleja un estado experimental con margen de mejora sustancial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC |
| Parametros totales | 87.279.756 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a hebreo manuscrito historico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de Vision Transformer adaptada a reconocimiento de texto manuscrito, con una cabeza de decodificacion CTC que permite alinear secuencias de caracteres con las regiones de la imagen sin requerir segmentacion previa a nivel de caracter. El backbone procesa la imagen de la linea de texto y la cabeza CTC emite la secuencia de simbolos correspondiente. Esta combinacion es habitual en HTR (Handwritten Text Recognition) porque evita la necesidad de etiquetas alineadas a nivel de caracter.

El entrenamiento parte de un ajuste fino sobre el modelo `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`, que actua como punto de partida preentrenado. El ajuste especifico de esta ejecucion (run `b3_k6_s44`) se realizo con 136 lineas reales del corpus Pinkas, distribuidas en 6 paginas adaptadas, usando la semilla 44. Los datos provienen del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO, algo esperable en un modelo de reconocimiento y no de generacion.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre imagenes de lineas de texto, mediante decodificacion CTC.
- Transcripcion de documentos historicos en hebreo manuscrito del corpus Pinkas.
- Decodificacion greedy reportada en las predicciones de desarrollo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del dominio de entrenamiento.
- No se documentan modos especiales como thinking, vision general o audio.

## Casos de uso

- Transcripcion asistida de manuscritos historicos: el modelo convierte imagenes de lineas de texto en secuencias de caracteres, sirviendo como primer paso para digitalizar fondos documentales del corpus Pinkas y facilitar su indexacion y busqueda.
- Investigacion en humanidades digitales: permite generar transcripciones preliminares sobre las que los paleografos pueden trabajar y corregir, reduciendo el esfuerzo manual inicial.
- Prototipado de pipelines HTR: al ser un modelo compacto (87 M de parametros) con licencia MIT, es adecuado para experimentar con arquitecturas ViT+CTC en entornos de investigacion con recursos limitados.
- Generacion de datos de entrenamiento: las predicciones del modelo pueden usarse como pseudoetiquetas para ampliar corpus anotados en iteraciones posteriores de la serie experimental.
- Evaluacion comparativa de modelos HTR: sirve como linea base reproducible (semilla fija, resultados publicados en results.json y dev_predictions.tsv) para medir mejoras de futuras variantes.
- Analisis de calidad de digitalizacion: los valores de CER y WER permiten estimar la fidelidad de la transcripcion antes de integrarla en un repositorio documental.

## Benchmarks y rendimiento

| Metrica | Conjunto | Valor |
|---|---|---|
| CER | Paginas de desarrollo (3 paginas, 108 lineas, contraste estirado, greedy) | 0,4180 |
| WER | Paginas de desarrollo (3 paginas, 108 lineas, contraste estirado, greedy) | 0,9077 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son aplicables a un modelo de reconocimiento de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 87,3 M de parametros, los pesos en precision completa ocupan aproximadamente 0,35 GB; en fp16 alrededor de 0,17 GB. La VRAM total depende del tamano de las imagenes de entrada y del batch, pero es reducida.
- GPU recomendadas: cualquier GPU moderna con al menos 4-8 GB de VRAM es suficiente; tarjetas de gama consumer como RTX 3060, RTX 4060 o superiores son adecuadas. No se requiere A100 ni H100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer actual e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: al ser un modelo de vision con cabeza CTC, el despliegue tipico es mediante PyTorch o el framework de entrenamiento original; no se documenta soporte directo en vLLM, llama.cpp u Ollama, orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos comparables de la misma serie o categoria (HTR ViT+CTC sobre hebreo manuscrito) que permitan una comparacion cuantitativa fiable. Los modelos de la propia serie experimental de cyttic (por ejemplo, `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`, del que este deriva) serian los candidatos naturales, pero no se aportan sus metricas en esta ficha.

| Modelo | Parametros | Contexto | CER (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b3-p0ft-k6p-seed44 | 87,3 M | no disponible | 0,4180 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El CER de 0,4180 y el WER de 0,9077 indican una calidad de transcripcion baja; el modelo no es apto para produccion sin revision humana.
- El ajuste fino se realizo sobre solo 136 lineas de 6 paginas, un volumen muy reducido que limita la generalizacion a otros documentos o estilos de escritura.
- El modelo esta especializado en hebreo manuscrito historico del corpus Pinkas; no se documenta su comportamiento en otros idiomas o dominios.
- Riesgo de alucinacion y sustituciones a nivel de caracter propias de la decodificacion CTC greedy; no se reportan tecnicas de correccion con modelo de lenguaje en esta ejecucion.
- No se documentan sesgos especificos, pero al entrenarse sobre un corpus historico concreto puede heredar las particularidades de ese material.
- La licencia MIT permite uso comercial, pero los datos de entrenamiento (Pinkas Dataset) estan bajo CC-BY-4.0, lo que puede imponer condiciones de atribucion sobre los derivados.
- El modelo es experimental (serie exp42) y no se garantiza su mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-k6p-seed44
- Modelo base del ajuste fino: https://huggingface.co/cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k
- Pinkas Dataset (Zenodo, 2019): https://zenodo.org/records/3233825 (referencia citada en la model card; URL exacta no verificada)
