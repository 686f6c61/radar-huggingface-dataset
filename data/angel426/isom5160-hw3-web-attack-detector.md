# Angel426/isom5160-hw3-web-attack-detector

## Resumen

Angel426/isom5160-hw3-web-attack-detector es un clasificador de texto binario derivado de microsoft/codebert-base, ajustado por el usuario Angel426 como prototipo docente para la asignatura ISOM5160 (Homework 3, HKUST, otoño de 2026). Su tarea es etiquetar texto con formato de peticion HTTP o linea de log como `benign` (etiqueta 0 del dataset) o `payload` (etiqueta 1), es decir, distinguir trafico web normal de intentos de ataque tipo inyeccion.

El modelo resuelve un problema acotado de deteccion de ataques web sobre texto plano, no sobre trafico en produccion. Con 124.647.170 parametros y una ventana de 256 tokens con truncado por la izquierda, se apoya en el preentrenamiento de CodeBERT sobre codigo y lenguaje natural para reconocer patrones sintacticos de payloads (comillas, operadores SQL, secuencias de escape) frente a peticiones legitimas.

Es relevante ahora unicamente como referencia metodologica: demuestra un flujo completo de fine-tuning sobre el dataset YangYang-Research/web-attack-detection con resultados de validacion muy altos (99,91% de accuracy) y un benchmark simulado de 100 filas al 50/50 (media 99,94%, percentil 5 del 99,00%). El propio autor advierte que no es un control de seguridad para produccion y que las puntuaciones no se transfieren a trafico real sin revalidacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa, base de CodeBERT) para clasificacion de secuencias |
| Parametros totales | 124.647.170 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (max_length de entrenamiento, truncado por la izquierda) |
| Tipos de cuantizacion | No disponible (repo solo con safetensors en fp32/fp16; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponible (no se declaran idiomas; el dataset es de peticiones HTTP y logs, predominantemente en ingles tecnico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de microsoft/codebert-base, un transformer encoder de tipo RoBERTa con 12 capas y 768 dimensiones de representacion, preentrenado con objetivos de modelado enmascarado sobre codigo de seis lenguajes y pares codigo-comentario. Sobre esa base se anade una cabeza de clasificacion binaria y se ajusta de extremo a extremo sobre el dataset YangYang-Research/web-attack-detection.

El ajuste se realizo en la ejecucion R4, sobre el pool completo de entrenamiento: 530.962 filas de entrenamiento y 20.000 de validacion, 3 epocas, learning rate 2e-05, batch de 32 y truncado a 256 tokens por la izquierda. El truncado izquierdo es una decision tecnica deliberada: conserva el final de la peticion, donde en las filas de estilo CSIC se situa la URL, de modo que el modelo ve la parte mas informativa de las secuencias largas. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa; es un fine-tuning supervisado convencional de clasificacion.

## Capacidades

- Clasificacion binaria de texto: asigna `benign` o `payload` a cadenas con formato de peticion HTTP o linea de log.
- Deteccion de patrones de inyeccion en texto: reconocimiento de comillas, operadores booleanos, comentarios SQL y secuencias de escape tipicas de payloads.
- Procesamiento de entradas de hasta 256 tokens con truncado configurado en el tokenizer (lado izquierdo).
- Integracion directa con la pipeline `text-classification` de Transformers, con `truncation=True` y `max_length=256`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues no documentadas.

## Casos de uso

- Filtrado previo en un WAF de laboratorio: el modelo puntua cada peticion como benigna o payload y se usa como primera capa de triaje en un entorno de pruebas, ya que su ventana de 256 tokens cubre la mayoria de peticiones HTTP tipicas.
- Etiquetado asistido de datasets de seguridad: sirve para preetiquetar corpus de logs y peticiones antes de una revision humana, dado su alto accuracy reportado en validacion (99,91%).
- Docencia y practicas de ML aplicado: prototipo para ilustrar el ciclo completo de fine-tuning de CodeBERT sobre un dataset de ciberseguridad, con metricas de validacion y benchmark reproducibles.
- Analisis de logs historicos en entornos aislados: clasificacion por lotes de ficheros de log de estilo CSIC para identificar lineas sospechosas, siempre con revalidacion sobre la distribucion concreta del cliente.
- Generacion de reglas heuristicas: los falsos positivos y falsos negativos del modelo (4 y 9 en el conjunto de test retenido) pueden inspeccionarse para derivar patrones que alimenten reglas de deteccion manuales.
- Baseline en experimentos de deteccion de ataques web: punto de partida cuantificado (99,94% de accuracy en dev-test) contra el que comparar modelos mas grandes o especializados en un pipeline de investigacion.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Accuracy de validacion (mejor) | 99,91% |
| Accuracy en dev-test retenido | 99,94% (4 falsos positivos, 9 falsos negativos) |
| Benchmark simulado de 100 filas 50/50, media | 99,94% |
| Benchmark simulado de 100 filas 50/50, percentil 5 | 99,00% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son las unicas reportadas por el autor y corresponden al dataset propio de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (124,6 M de parametros) mas overhead de activaciones para batch pequeno; en la practica cabe en cualquier GPU consumer con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o GPU de datacenter (A100, H100) para lotes grandes; el modelo no requiere hardware especializado.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia por lotes moderados.
- Opciones de despliegue: pipeline de Transformers, TorchServe, ONNX Runtime, FastAPI con transformers; no se publican pesos GGUF, por lo que llama.cpp y Ollama no son opciones directas sin conversion previa.
- Latencia y throughput: no disponibles; por el tamano del modelo se espera latencia de milisegundos por peticion en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Angel426/isom5160-hw3-web-attack-detector | 124,6 M | 256 tokens | Clasificacion binaria benign/payload | Apache 2.0 | Hugging Face |
| microsoft/codebert-base | 125 M | 512 tokens | Modelo base de representacion de codigo | MIT | Hugging Face |
| Modelos WAF basados en reglas (ModSecurity CRS) | No aplica | No aplica | Deteccion por firmas | Apache 2.0 | Repositorios publicos |

La comparacion con alternativas de la misma categoria (clasificadores de ataques web) no esta disponible en la informacion proporcionada; no se conocen modelos publicos directamente comparables con metricas sobre el mismo dataset.

## Limitaciones y advertencias

- El propio autor declara que es un prototipo docente y no un control de seguridad de produccion.
- Entrenado sobre un unico dataset publico con ruido de etiquetas documentado.
- Las puntuaciones no se transfieren a trafico real sin revalidacion sobre la distribucion del entorno de despliegue.
- Ventana de 256 tokens con truncado por la izquierda: peticiones o logs mas largos pierden su parte inicial, lo que puede eliminar informacion relevante si el payload no esta al final.
- Riesgo de alucinacion no aplica en sentido generativo (es un clasificador), pero si de falsos positivos y negativos; el dev-test reporta 4 FP y 9 FN sobre el conjunto retenido.
- No se documentan sesgos especificos ni cobertura multilingue; el dataset es predominantemente de peticiones HTTP en ingles tecnico.
- Licencia Apache 2.0: permite uso comercial, pero la falta de validacion en produccion desaconseja su uso como unico mecanismo de defensa.
- Solo se publican pesos en safetensors; no hay variantes cuantizadas ni GGUF, lo que limita el despliegue en entornos sin PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Angel426/isom5160-hw3-web-attack-detector
- Modelo base: https://huggingface.co/microsoft/codebert-base
- Dataset de entrenamiento: https://huggingface.co/datasets/YangYang-Research/web-attack-detection
