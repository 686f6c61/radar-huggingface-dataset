# lxt1012/cathay-phishing-triage

## Resumen

cathay-phishing-triage es un clasificador binario de correos de phishing desarrollado por el usuario lxt1012 como proyecto de curso (ISOM5160) para un prototipo de triaje de operaciones de seguridad de Cathay Pacific. Se trata de un fine-tuning de microsoft/deberta-v3-base, un transformer encoder de la familia DeBERTa v3 con atención disentangled, sobre el conjunto de datos público zefang-liu/phishing-email-dataset. El modelo distingue entre correo legítimo (etiqueta 0) y correo de phishing (etiqueta 1).

El problema que aborda es el triaje automatizado de bandejas de correo en entornos SOC: filtrar y priorizar mensajes sospechosos antes de que un analista humano los revise. Con 184,4 millones de parámetros y una ventana de entrenamiento de 256 tokens, es un modelo compacto pensado para inferencia rápida y económica, no para generación de texto ni razonamiento.

Es relevante como ejemplo de aplicación vertical de un encoder preentrenado a una tarea de ciberseguridad con métricas declaradas muy altas en test (F1 de 0,991 sobre 1.000 correos), aunque con un alcance deliberadamente limitado: solo texto en inglés, sin cabeceras, adjuntos ni reputación de URL. Su licencia no está declarada, lo que condiciona cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa v3, atención disentangled) |
| Parámetros totales | 184.423.682 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 256 tokens (longitud máxima de entrenamiento); límite arquitectónico de DeBERTa v3 no disponible en la información |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin variantes GGUF/ONNX declaradas) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | microsoft/deberta-v3-base |
| Tarea | clasificación de texto binaria (0 = benigno, 1 = phishing) |
| Dataset de entrenamiento | zefang-liu/phishing-email-dataset |
| Tamaño del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de microsoft/deberta-v3-base, un transformer encoder con atención disentangled (separación de los componentes de contenido y posición en el cálculo de atención) y embeddings de posición relativos. La cabeza de clasificación es la estándar de DeBERTa para clasificación de secuencias, con dos etiquetas de salida.

El entrenamiento se realizó sobre zefang-liu/phishing-email-dataset tras eliminar duplicados, con un reparto de 15.514 correos de entrenamiento, 1.000 de validación y 1.000 de test reservado. La receta declarada es de 2 épocas, batch size 16, learning rate 2e-5, warmup del 6 %, weight decay 0,01, precisión bf16, longitud máxima de 256 tokens y semilla 42. No se menciona en la información disponible el uso de RLHF, DPO ni ninguna innovación de decodificación; al ser un encoder de clasificación, tampoco aplican técnicas de decodificación especulativa. La innovación es, por tanto, únicamente el ajuste de dominio a un corpus de correos de phishing.

## Capacidades

- Clasificación binaria de texto de correo: devuelve etiqueta benigno o phishing con una puntuación de confianza.
- Detección de patrones lingüísticos típicos de phishing en inglés (urgencia, solicitud de credenciales, enlaces sospechosos embebidos en el cuerpo del mensaje).
- Inferencia de baja latencia apta para procesamiento por lotes de bandejas de correo.
- Integración con el pipeline text-classification de transformers y con text-embeddings-inference (según los tags del repositorio).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento: es un clasificador, no un modelo generativo.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Triaje de bandeja de entrada en un SOC: el modelo puntúa cada correo entrante y los que superan un umbral de probabilidad se enrutan a la cola de revisión de analistas, reduciendo el volumen manual. Es adecuado por su coste de inferencia bajo y su F1 declarado de 0,991 en test.
- Filtro de primera pasada en pasarelas de correo: como capa previa a reglas más costosas (análisis de adjuntos, sandboxing de URL), descartando correo claramente benigno y marcando el sospechoso para análisis profundo.
- Etiquetado asistido para entrenamiento continuo: usar las predicciones del modelo para preetiquetar nuevos correos y que los analistas solo corrijan los casos dudosos, acelerando la construcción de datasets propios.
- Alertas de campañas de phishing dirigidas: procesar lotes de correos reportados por empleados y agrupar por puntuación para priorizar la respuesta a incidentes.
- Prototipos y demos de ciberseguridad: al ser un modelo pequeño (0,7 GB) y con pipeline estándar, sirve para validar arquitecturas de triaje en entornos de investigación o docencia sin infraestructura GPU grande.
- Moderación de comunicaciones internas: clasificar mensajes de remitentes externos en portales de soporte o formularios de contacto para separar consultas legítimas de intentos de ingeniería social.
- En todos los casos debe usarse como ayuda al analista, nunca como única base para bloquear mensajes, tal como advierte el autor.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 1.000 correos de test reservados:

| Métrica | Valor |
|---|---|
| Accuracy | 0,991 |
| Precision | 0,996 |
| Recall | 0,986 |
| F1 | 0,991 |
| Falsos positivos | 2 |
| Falsos negativos | 7 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son benchmarks aplicables a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,75 GB solo para pesos; en bf16/fp16, unos 0,37 GB. Con activaciones y batch pequeño, menos de 2 GB en la mayoría de configuraciones.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes moderados.
- GPU recomendadas para producción por throughput: A10, L4, A100 o H100 para procesamiento masivo por lotes; para volúmenes pequeños, cualquier GPU consumer es suficiente.
- Opciones de despliegue: pipeline de transformers, text-embeddings-inference (según tags), endpoints compatibles y servidores de inferencia estándar de Hugging Face. No se declaran variantes GGUF ni soporte explícito para llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por correo en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cathay-phishing-triage | 184,4 M | 256 tokens (entrenamiento) | Clasificación phishing binaria | no disponible | Hugging Face |
| microsoft/deberta-v3-base | 184,4 M | 512 tokens (arquitectura) | Modelo base general | MIT | Hugging Face |
| Modelos de detección de spam/phishing genéricos | no disponible | no disponible | Clasificación de correo | variable | no disponible |

La comparación con alternativas específicas de detección de phishing no está disponible en la información proporcionada. Frente a su modelo base, la diferencia principal es el ajuste de dominio y la cabeza de clasificación binaria; frente a soluciones comerciales de filtrado de correo, no hay datos comparativos publicados.

## Limitaciones y advertencias

- Solo procesa texto en inglés; correos en otros idiomas no están cubiertos.
- Entrenado únicamente sobre el cuerpo del correo: no usa cabeceras, adjuntos, reputación de URL ni metadatos de remitente, lo que limita la detección de phishing sofisticado.
- Ventana de 256 tokens: los correos largos se truncan, perdiendo posible evidencia al final del mensaje.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos negativos (7 en el test declarado) y falsos positivos (2), que en producción pueden escalar con distribuciones distintas a la del dataset.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenar sobre un dataset público concreto, puede sobrerrepresentar ciertos estilos de phishing y fallar ante campañas nuevas.
- Licencia no declarada: no se puede asumir permiso para uso comercial; es imprescindible contactar con el autor antes de integrarlo en producción.
- El propio autor indica que es una ayuda al triaje para analistas humanos y que no debe ser la única base para bloquear mensajes.
- Proyecto de curso con 0 descargas y 0 likes en el momento de la consulta: sin validación externa ni mantenimiento demostrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lxt1012/cathay-phishing-triage
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Dataset de entrenamiento: https://huggingface.co/datasets/zefang-liu/phishing-email-dataset
