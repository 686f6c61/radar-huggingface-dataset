# Marshall136/ISOM5160-HW3-Web-Attack-Detector

## Resumen

ISOM5160-HW3-Web-Attack-Detector es un clasificador binario de texto desarrollado por el usuario Marshall136 como parte de la asignación individual del curso ISOM5160 (Homework 3). Se trata de un ajuste fino completo de DistilBERT-base-uncased sobre el dataset YangYang-Research/web-attack-detection, con el objetivo de distinguir entre texto benigno (etiqueta 0) y payload malicioso (etiqueta 1) en peticiones HTTP y registros de servidor. El modelo se publica explícitamente como prototipo docente, no como control de seguridad listo para producción.

Arquitectónicamente es un transformer encoder de 6 capas con 66.955.010 parámetros totales, derivado de DistilBERT (destilación de BERT-base). La ventana de contexto efectiva es de 256 tokens con truncado, y el modelo solo soporta inglés. Su relevancia actual es limitada: se trata de un artefacto académico con cero descargas y cero likes, cuyo interés reside en documentar un flujo de trabajo reproducible de ajuste fino para detección de ataques web, no en su rendimiento frente a alternativas comerciales.

El modelo reporta métricas internas muy altas (99,53 % de precisión en el conjunto de test de desarrollo, con 16 falsos positivos y 12 falsos negativos sobre 6000 ejemplos), pero estas cifras provienen de un split balanceado y deduplicado exactamente, sin evaluación en dominio externo, por lo que no deben interpretarse como rendimiento esperable en tráfico real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT-base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (truncado) |
| Tipos de cuantizacion | no disponible (repo solo contiene safetensors en fp32; cuantizacion no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | text-classification (clasificacion binaria) |
| Etiquetas | 0 = benign, 1 = payload |
| Modelo base | distilbert/distilbert-base-uncased (revision 12040accade4e8a0f71eabdb258fecc2e7e948be) |
| Dataset de entrenamiento | YangYang-Research/web-attack-detection (revision ed876f54831cc3ea599c782e9844145b81f60d9e) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un DistilBERT-base-uncased ajustado con entrenamiento de parámetros completos (full-parameter fine-tuning). DistilBERT es un transformer encoder de 6 capas y 66 millones de parámetros obtenido por destilación de conocimiento de BERT-base, lo que reduce el coste de inferencia aproximadamente a la mitad manteniendo una fracción elevada de la capacidad del modelo original. La cabeza de clasificación es una capa lineal sobre el token [CLS] con dos salidas (benigno / payload).

El entrenamiento se realizó sobre splits balanceados y disjuntos a nivel de texto exacto: 40.000 filas de entrenamiento, 6.000 de validación y 6.000 de test de desarrollo, con semilla 5160. Antes del split se eliminaron filas vacías o inválidas, etiquetas conflictivas para el mismo texto exacto y duplicados tras normalización. Los hiperparámetros fueron: learning rate 2e-5, batch físico 8 con acumulación 4 (batch efectivo 32), AdamW con weight decay 0,01, warmup ratio 0,1, longitud máxima 256 y semilla 5160. Se seleccionó la época 5 por precisión de validación, usando la pérdida de validación como criterio de desempate; se alcanzó el límite de 5 épocas sin que se activara la regla de paciencia (early stopping). No se documenta uso de RLHF, DPO ni ninguna innovación técnica adicional (sin decodificación especulativa, sin atención lineal, sin modo thinking).

## Capacidades

- Clasificación binaria de texto: distingue entre texto benigno y payload malicioso en entradas tipo petición HTTP o línea de registro.
- Detección de patrones de ataque web a nivel de superficie textual (inyección SQL, XSS y similares), siempre que el patrón esté representado en el dataset de entrenamiento.
- Procesamiento de entradas de hasta 256 tokens; el sufijo que exceda ese límite se descarta.
- Integración con el pipeline `text-classification` de Transformers, lo que permite invocación directa con `pipeline("text-classification", model=...)`.
- Salida de probabilidad por clase, aunque el autor advierte que es una probabilidad no calibrada y no una garantía de seguridad.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo thinking.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Filtrado preliminar en un WAF didáctico o laboratorio de prácticas: el modelo puede puntuar peticiones HTTP sintéticas para ilustrar cómo un clasificador supervisado separa payloads de tráfico benigno, dentro de un entorno controlado y con fines formativos.
- Análisis de registros de servidor en entornos de investigación: procesar lotes de líneas de log y marcar las que el modelo considere sospechosas para revisión manual posterior, usando la probabilidad como señal de triaje y no como decisión final.
- Generación de datasets etiquetados asistida: usar las predicciones como preetiquetado de grandes volúmenes de texto de peticiones para que un analista humano revise solo los casos límite, acelerando la anotación.
- Docencia y evaluación de pipelines de NLP: sirve como ejemplo completo y reproducible de ajuste fino de DistilBERT para clasificación binaria, con splits documentados, hiperparámetros y métricas de validación y test.
- Pruebas de integración de extremo a extremo en CI/CD: validar que un servicio de inferencia basado en Transformers carga el modelo, tokeniza correctamente a 256 tokens y devuelve etiquetas y puntuaciones esperadas.
- Comparación de arquitecturas en trabajos académicos: emplearlo como línea base pequeña (66 M de parámetros) frente a modelos mayores o enfoques basados en reglas en experimentos de detección de ataques web.
- Demostraciones de análisis de sesgos y leakage: ilustrar cómo la deduplicación exacta no elimina la fuga semántica y cómo un split balanceado no reproduce la prevalencia real de ataques en tráfico de producción.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Precision | 99,283333 % (5957/6000) | Validacion |
| Precision | 99,533333 % (5972/6000) | Test de desarrollo (no tocado) |
| Falsos positivos | 16 | Test de desarrollo |
| Falsos negativos | 12 | Test de desarrollo |
| Benchmark oficial oculto | no ejecutado por el equipo docente; no se reclama puntuacion oficial | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores son métricas internas del autor sobre un split propio y balanceado, no comparables con evaluaciones externas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB para los pesos (66,9 M de parámetros × 4 bytes), más activaciones y overhead del runtime; en la práctica cabe holgadamente en cualquier GPU con 1 GB o más.
- En fp16: alrededor de 135 MB de pesos; en int8: alrededor de 67 MB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4060 o superior ofrece latencia muy baja. Para lotes grandes, A100 o H100 no aportan ventaja significativa dado el tamaño del modelo.
- Cabe en GPU consumer: sí, en prácticamente todas, incluidas GTX 1650 o inferiores, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: pipeline de Transformers, vLLM (soporte limitado para encoders de clasificación), TGI, ONNX Runtime, llama.cpp no aplica (no hay GGUF publicado), Ollama no aplica directamente.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera latencia de milisegundos por petición en GPU consumer y decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ISOM5160-HW3-Web-Attack-Detector | 66,9 M | 256 tokens | Clasificacion binaria de ataques web | apache-2.0 | Hugging Face, 0 descargas |
| distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base general (MLM) | apache-2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased | 110 M | 512 tokens | Modelo base general (MLM) | apache-2.0 | Hugging Face, ampliamente usado |
| Modelos WAF comerciales (p. ej. ModSecurity con CRS) | no aplica | no aplica | Deteccion de ataques web basada en reglas | variable | Produccion |

La comparación relevante es frente a distilbert-base-uncased (misma arquitectura, mayor contexto de 512 tokens, sin ajuste específico) y frente a sistemas basados en reglas como ModSecurity con OWASP CRS, que no son modelos neuronales pero son el estándar de facto en producción. No se dispone de benchmarks comparativos publicados entre este modelo y alternativas neuronales de detección de ataques web en la información proporcionada.

## Limitaciones y advertencias

- Prototipo docente: el propio autor lo declara explícitamente como "teaching prototype, not a production security control"; no debe desplegarse como control de seguridad real.
- Sesgo de dominio: tanto el modelo como la alternativa pequeña usan el mismo dataset y pueden explotar patrones específicos de la fuente; no se realizó evaluación en dominio externo.
- Fuga de datos: la deduplicación exacta no elimina la fuga semántica ni los casi duplicados entre splits, lo que puede inflar las métricas reportadas.
- Sobreajuste: la pérdida de validación aumentó en las últimas épocas pese a una pequeña mejora en precisión, lo que indica riesgo de sobreconfianza y sobreajuste.
- Significancia estadística: la ventaja de 9 casos en validación frente al candidato pequeño no está demostrada como estadísticamente significativa.
- Truncado: las peticiones de más de 256 tokens pierden el sufijo, lo que puede ocultar payloads situados al final de la entrada.
- Prevalencia irreal: la evaluación balanceada no reproduce la prevalencia real de ataques en tráfico de producción, por lo que la precisión en un entorno real será previsiblemente menor.
- Probabilidad no calibrada: la confianza devuelta no es una probabilidad calibrada ni una garantía de seguridad.
- Idioma: solo inglés; no se evaluó su comportamiento en otros idiomas.
- Benchmark oficial: no ejecutado; no se reclama ninguna puntuación oficial.
- Divulgación de asistencia: el autor declara que OpenAI Codex asistió en interpretación de requisitos, escritura y depuración de código, ejecución de experimentos, preparación de evidencias y despliegue; el trabajo no se representa como realizado sin asistencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Marshall136/ISOM5160-HW3-Web-Attack-Detector
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset de entrenamiento: https://huggingface.co/datasets/YangYang-Research/web-attack-detection
- Paper de DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.01108
- Paper de BERT (Devlin et al., 2018): https://arxiv.org/abs/1810.04805
- Documentación de pipelines de Transformers: https://huggingface.co/docs/transformers/main_classes/pipelines
