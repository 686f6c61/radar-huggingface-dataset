# Linnea1219/ISOM5160-Group03-ELC-Phishing-Detector

## Resumen

ISOM5160-Group03-ELC-Phishing-Detector es un clasificador binario de correo electrónico en inglés desarrollado por un equipo académico de dos estudiantes (ISOM5160 Group 03) mediante fine-tuning del modelo Project-Bastion/phishing-email-classifier. El modelo distingue entre mensajes legítimos (etiqueta 0) y phishing (etiqueta 1), pensado para evaluar cómo un analista de seguridad podría priorizar correos reportados por empleados en un escenario empresarial hipotético.

Se trata de un transformer de tipo DistilRoBERTa de seis capas con 82,1 millones de parámetros, entrenado sobre un subconjunto equilibrado de 6.000 correos (5.552 tras filtrado) derivado del dataset público Phishing Email Detection de Kaggle. Su relevancia radica en que sirve como ejemplo reproducible de fine-tuning eficiente en hardware de consumo (RTX 3060 Laptop) con métricas documentadas y una validación externa independiente.

El checkpoint publicado corresponde a la época 2, seleccionada por Macro-F1 de validación (98,56%) tras fijar un umbral operativo de 0,50 y requisitos mínimos de recall de phishing (≥90%) y tasa de falsos positivos (≤10%).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DistilRoBERTa (transformer encoder, 6 capas) con cabeza de clasificación binaria |
| Parámetros totales | 82.119.938 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 256 tokens (truncamiento por la derecha, incluidos tokens especiales) |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Project-Bastion/phishing-email-classifier, un clasificador secuencial basado en DistilRoBERTa de seis capas, y conserva su cabeza binaria entrenada. El fine-tuning utilizó AdamW con learning rate de 1e-5, decaimiento lineal, 73 pasos de warm-up (10%), weight decay de 0,01 y clipping de norma de gradiente en 1. Se entrenó con precisión mixta FP16 en una RTX 3060 Laptop, batch size 8 con dos pasos de acumulación (batch efectivo 16), batch de evaluación 8 y semilla 5160. Se ejecutaron tres épocas con paciencia 2; la evaluación se realizó en FP32.

Los datos provienen de jhonrayo99/phishing-email-balanced-6000, derivado del dataset de Kaggle de Cyber Cop. Tras cribado de idioma, enmascarado y tratamiento de duplicados quedaron 5.552 registros, manteniendo juntos los grupos de casi-duplicados en los splits de entrenamiento (3.886), validación (833) y test (833). Solo el split de entrenamiento contribuyó a la actualización de parámetros. El preprocesado de entrada (normalización Unicode, espacios y enmascarado de URL, correos, IP, teléfonos, números largos, direcciones y algunos nombres) es externo a los pesos y resulta incompleto.

## Capacidades

- Clasificación binaria de correo electrónico en inglés: legítimo (0) frente a phishing (1).
- Puntuación de phishing continua; la aplicación de referencia marca como phishing una puntuación ≥ 0,50.
- Procesamiento de mensajes redactados, opcionalmente precedidos por el asunto.
- Detección de indicadores textuales típicos de phishing (cambios de pago a proveedores, solicitudes de cuenta, comunicaciones de procurement).
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso.
- No es un modelo generativo: no produce texto, solo etiquetas y probabilidades.
- Capacidad multilingüe limitada al inglés; no se han evaluado otros idiomas.

## Casos de uso

- Triaje de correos reportados por empleados: el modelo puntúa cada mensaje y permite a un analista priorizar los casos con mayor probabilidad de phishing antes de revisarlos manualmente, gracias a su inferencia rápida en CPU o GPU de consumo.
- Filtrado previo en bandejas de soporte: integrado como paso de scoring sobre correos redactados, reduce el volumen que llega a revisión humana cuando se aplica un umbral conservador (≥0,50).
- Detección de fraude en pagos a proveedores: el modelo está orientado a mensajes con cambios de datos bancarios o solicitudes de pago, un patrón frecuente en ataques BEC; se usaría como señal complementaria a controles de proceso.
- Monitorización de solicitudes de cuenta: correos que piden restablecimientos o altas de cuenta pueden marcarse para verificación adicional antes de ejecutar acciones de TI.
- Evaluación académica y benchmarking: el repositorio documenta metodología, splits y métricas, por lo que sirve como referencia reproducible en cursos o investigaciones sobre detección de phishing.
- Prototipado de pipelines de seguridad: al ser un modelo pequeño (0,3 GB) y compatible con la librería transformers y text-embeddings-inference, se puede desplegar en entornos de laboratorio o endpoints compatibles para pruebas de concepto.
- Análisis de corpus históricos: aplicable a conjuntos de correos etiquetados (por ejemplo, SpamAssassin o Enron) para comparar tasas de detección entre dominios.

## Benchmarks y rendimiento

Datos publicados en la model card (porcentajes; precisión y recall referidos a phishing; FPR es la fracción de legítimos marcados):

| Cohorte | Modelo | Accuracy | Precision | Recall | FPR | Macro-F1 |
|---|---|---:|---:|---:|---:|---:|
| Test original, 833 | Project Bastion (padre) | 97,72 | 98,00 | 97,27 | 1,86 | 97,72 |
| Test original, 833 | Group 03 época 2 | 99,04 | 99,75 | 98,26 | 0,23 | 99,04 |
| Chequeo externo, 153 | Group 03 época 2 | 95,42 | 96,00 | 90,57 | 2,00 | 94,88 |

En el test original el detector capturó 396 de 403 mensajes de phishing, falló 7 y marcó 1 de 430 legítimos; el padre falló 11 y marcó 8 legítimos. El chequeo externo (53 mensajes de Phishing Pot y 100 ham de CSDMC2010, etiquetados con asistencia de IA sin adjudicación humana) capturó 48 de 53 y marcó 2 de 100. En una prueba de estrés con 40 escenarios empresariales sintéticos solo detectó 18 de 30 riesgos y marcó 0 de 10 legítimos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en FP32 para el checkpoint (82 M de parámetros); menos de 0,2 GB en FP16.
- GPU recomendadas: cualquier GPU con ≥1 GB de VRAM; el entrenamiento se realizó en una RTX 3060 Laptop.
- Cabe holgadamente en GPU de consumo (GTX 1050, RTX 2060, RTX 3060, RTX 4090) y también en CPU.
- Opciones de despliegue: transformers (pipeline text-classification), text-embeddings-inference, endpoints compatibles; también es viable exportar a ONNX o cuantizar a INT8 para CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera inferencia de milisegundos por muestra en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ISOM5160-Group03-ELC-Phishing-Detector | 82,1 M | 256 tokens | Apache 2.0 | Clasificación binaria phishing/legítimo (inglés) | Hugging Face |
| Project-Bastion/phishing-email-classifier (padre) | ~82 M (DistilRoBERTa) | 256 tokens (según fine-tuning) | Apache 2.0 (según el hijo) | Clasificación binaria phishing/legítimo | Hugging Face |
| Modelos DeBERTa zero-shot (mencionados en la model card) | no disponible | no disponible | no disponible | Clasificación zero-shot de temática tras flag | Uso interno del proyecto |

## Limitaciones y advertencias

- Spam y phishing se solapan en etiquetas públicas; el modelo padre se entrenó con corpus como Enron, Ling y SpamAssassin, por lo que no se descarta exposición previa ni solapamiento de plantillas.
- Evidencia relevante más allá de 256 tokens se pierde por truncamiento.
- El detector no autentica remitentes, no inspecciona adjuntos ni evalúa sitios web en vivo.
- Evaluado solo en inglés; poblaciones distintas y prevalencias de phishing diferentes pueden alterar precisión y recall.
- El enmascarado de datos sensibles es externo e incompleto: no se deben enviar mensajes confidenciales ni credenciales reales.
- Las etiquetas del chequeo externo se generaron con asistencia de IA sin adjudicación humana, lo que limita su interpretación.
- En la prueba de estrés sintética la sensibilidad a la redacción fue alta (18/30 riesgos detectados).
- Uso previsto académico y de triaje asistido por humanos; nunca autorizar pagos, bloquear cuentas ni liberar información sensible solo con la salida del modelo.
- Licencia Apache 2.0 sin garantía; los datasets y marcas de terceros mantienen sus propios términos (el dataset de origen declara LGPL-3.0).
- El repositorio no incluye los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Linnea1219/ISOM5160-Group03-ELC-Phishing-Detector
- Modelo base: https://huggingface.co/Project-Bastion/phishing-email-classifier/tree/ebcdb86fe748841e7adf65e800acf36c8430ecb1
- Dataset: https://huggingface.co/datasets/jhonrayo99/phishing-email-balanced-6000/tree/516c19bf42a195ab273f2675a1849021d53b4e5c
- Dataset original en Kaggle: https://www.kaggle.com/datasets/subhajournal/phishingemails
- Phishing Pot: https://github.com/rf-peixoto/phishing_pot
