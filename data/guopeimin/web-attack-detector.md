# guopeimin/web-attack-detector

## Resumen

Web-Attack Detector es un clasificador binario de texto especializado en la detección de cargas maliciosas en peticiones HTTP, query strings, rutas URL y texto de logs. Lo desarrolla el usuario guopeimin como prototipo docente dentro de un contexto de asignatura (la etiqueta `isom5160` sugiere un curso universitario) y se publica en Hugging Face bajo licencia MIT. El modelo parte de `microsoft/codebert-base`, un transformer encoder de la familia RoBERTa preentrenado sobre código fuente, y se afina para distinguir entre tráfico benigno (`BENIGN`, etiqueta 0) y cargas de ataque (`PAYLOAD`, etiqueta 1).

El modelo resuelve un problema acotado pero relevante en seguridad de aplicaciones: la clasificación de texto de peticiones web para señalar posibles intentos de inyección SQL, XSS, traversal u otras cargas. Con 124,6 millones de parámetros y una longitud máxima de secuencia de 512 tokens, se enmarca en la categoría de clasificadores ligeros que pueden ejecutarse en CPU o en GPU de consumo, lo que lo hace atractivo para experimentación y para integrarse como señal auxiliar en pipelines de detección.

Es relevante ahora por dos motivos: por un lado, demuestra el patrón habitual de reutilizar encoders preentrenados en código (CodeBERT) para tareas de seguridad; por otro, el autor es explícito al señalar que se trata de un prototipo docente y no de un control de seguridad de producción, una advertencia importante dado el alto rendimiento reportado sobre su propio conjunto de desarrollo. El repositorio ocupa 0,5 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa, base de CodeBERT) |
| Parametros totales | 124.647.170 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (solo se evaluan los primeros 512) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; no se documentan variantes GGUF u otras) |
| Idiomas soportados | no disponible (no se declaran idiomas; el dominio es texto tecnico de peticiones HTTP y logs) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `microsoft/codebert-base`, un transformer encoder de tipo RoBERTa con 12 capas y 124,6 millones de parámetros, preentrado sobre código fuente y texto en lenguaje natural emparejado. La tarea de cabecera es clasificación de secuencias con dos etiquetas (`BENIGN` y `PAYLOAD`). El autor no documenta innovaciones arquitectónicas propias: se trata de un ajuste supervisado estándar sobre el encoder preentrenado.

Según el resumen de entrenamiento incluido en la model card, se usaron 100.000 filas de entrenamiento y 10.000 de validación del dataset `YangYang-Research/web-attack-detection`, con semilla 42, learning rate 3e-5, batch efectivo de 32 y longitud máxima de secuencia de 512. Se ejecutaron tres épocas y se conservó la tercera. El autor reporta un 99,90 % de accuracy de validación en el resumen original y un 99,77 % (9.977/10.000) en una verificación propia sobre CPU (Python 3.12.14, torch 2.11.0+cpu, transformers 5.26.0) con la partición de desarrollo reconstruida con la misma lógica y semilla. La matriz de confusión de esa verificación es: TN 4.990, FP 10, FN 13, TP 4.987. No se documenta uso de RLHF, DPO ni decodificación especulativa; es un clasificador, no un modelo generativo.

## Capacidades

- Clasificación binaria de texto en dos clases: `BENIGN` (0) y `PAYLOAD` (1).
- Detección de cargas de ataque en peticiones HTTP, query strings, rutas URL y texto con formato de log.
- Procesamiento de secuencias de hasta 512 tokens; el texto más allá de ese límite no se evalúa.
- Salida de una puntuación de confianza por clase, que el autor advierte que no es una probabilidad calibrada.
- No soporta tool calling ni function calling: es un clasificador, no un modelo de instrucciones.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües declaradas ni modo de razonamiento explícito.
- No dispone de visión ni audio.

## Casos de uso

- Filtrado previo en un WAF experimental: el modelo puede puntuar query strings y rutas URL antes de que lleguen a reglas firmadas, usándose como señal auxiliar para priorizar alertas. Es adecuado por su tamaño ligero y su entrenamiento específico en texto de peticiones web.
- Enriquecimiento de logs de servidor web: clasificar líneas de log o campos de petición para marcar aquellas con apariencia de carga maliciosa y facilitar la revisión por analistas de seguridad.
- Docencia y prácticas de seguridad: sirve como ejemplo completo de fine-tuning de CodeBERT para una tarea de clasificación, con configuración de entrenamiento y verificación reproducibles documentadas.
- Generación de datasets etiquetados: usar el modelo para preetiquetar grandes volúmenes de peticiones y luego revisar manualmente las discrepancias, acelerando la anotación.
- Pruebas de robustez y evaluación de clasificadores: al ser un prototipo abierto con pesos safetensors, permite experimentar con codificaciones alternativas, ofuscación y ataques adversariales para medir su degradación.
- Detección de payloads en APIs internas: integrar el clasificador como microservicio que examine parámetros de entrada en endpoints sensibles, con revisión humana obligatoria ante positivos.
- Análisis forense de tráfico histórico: clasificar lotes de peticiones almacenadas para localizar posibles intentos de explotación durante una investigación.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Accuracy de validacion (resumen original) | 99,90 % | Validacion del autor (10.000 filas) |
| Accuracy de test de desarrollo (verificacion propia) | 99,77 % (9.977/10.000) | Test de desarrollo reconstruido, semilla 42 |
| Verdaderos negativos (TN) | 4.990 | Test de desarrollo |
| Falsos positivos (FP) | 10 | Test de desarrollo |
| Falsos negativos (FN) | 13 | Test de desarrollo |
| Verdaderos positivos (TP) | 4.987 | Test de desarrollo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos anteriores corresponden al propio conjunto del autor y no constituyen una evaluación independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (124,6 M de parámetros), más overhead de activaciones para secuencias de 512 tokens; en la práctica, menos de 2 GB en total.
- En fp16 o bf16, los pesos ocupan aproximadamente 0,25 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU, como demuestra la verificación del autor en torch 2.11.0+cpu.
- GPU recomendadas para producción de bajo volumen: T4, L4, A10; para alto throughput: A100 o H100, aunque el modelo es probablemente suficiente en CPU para cargas moderadas.
- Opciones de despliegue: transformers con pipeline de `text-classification`, TorchServe, FastAPI con transformers, o exportación a ONNX para inferencia optimizada. No se documentan integraciones con vLLM, llama.cpp ni Ollama, que están orientadas a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor solo reporta la ejecución de verificación en CPU sin métricas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Web-Attack Detector (este) | 124,6 M | 512 tokens | Clasificacion binaria de payloads web | MIT | Hugging Face |
| microsoft/codebert-base | 124,6 M | 512 tokens | Encoder preentrenado en codigo (base) | MIT | Hugging Face |
| Clasificadores WAF basados en reglas (ModSecurity CRS) | no aplica | no aplica | Deteccion por firmas y heuristicas | Apache 2.0 | Ampliamente disponible |

La comparación con modelos de la misma categoría (clasificadores de seguridad) es limitada porque no se dispone de resultados de benchmarks independientes ni de otros clasificadores abiertos equivalentes en la información proporcionada. La alternativa más directa es el propio `microsoft/codebert-base` sin afinar, que sirve como punto de partida pero no está entrenado para la tarea. Frente a sistemas basados en reglas como ModSecurity CRS, este modelo aporta generalización estadística pero carece de la trazabilidad y el mantenimiento de firmas de un WAF maduro. No se dispone de datos de rendimiento comparativo con otros modelos de detección de ataques web.

## Limitaciones y advertencias

- El autor indica explícitamente que es un prototipo docente y no un control de seguridad de producción; no debe sustituir a un WAF ni a revisiones humanas.
- Solo se evalúan los primeros 512 tokens de la entrada; el contenido posterior se ignora.
- La puntuación de confianza no es una probabilidad calibrada, por lo que no debe usarse directamente como umbral de decisión sin calibración previa.
- El rendimiento sobre el dataset del autor no garantiza fiabilidad en tráfico real con formatos distintos, codificaciones no vistas o entradas adversariales.
- No se documentan sesgos conocidos ni idiomas soportados; el dominio es texto técnico, y el comportamiento fuera de él es incierto.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea (falsos positivos y negativos) en entradas fuera de distribución.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías de idoneidad para producción.
- El repositorio no registra descargas ni likes, y no se documenta mantenimiento posterior a la creación en diciembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guopeimin/web-attack-detector
- Modelo base CodeBERT: https://huggingface.co/microsoft/codebert-base
- Dataset de entrenamiento: https://huggingface.co/datasets/YangYang-Research/web-attack-detection
