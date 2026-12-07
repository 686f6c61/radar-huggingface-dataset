# japan-opendata/ja-doc-classify-v1

## Resumen

ja-doc-classify-v1 es un modelo de clasificación de documentos en japonés desarrollado por Japan Open Data Lab, un laboratorio centrado en componentes de IA para el idioma japonés. Se trata de un modelo encoder de la familia ModernBERT, afinado a partir de sbintuitions/modernbert-ja-130m (132 millones de parámetros), y su función es actuar como "puerta de entrada" de un pipeline documental: clasifica cada documento en una de 8 áreas de negocio (finanzas, sanidad, legal, administración, empleo, educación, comercio electrónico y telecomunicaciones/TI), propone uno de 43 tipos documentales solo cuando tiene confianza suficiente y marca documentos potencialmente sensibles.

Su relevancia radica en el diseño orientado a la incertidumbre: en lugar de forzar una etiqueta, el modelo incorpora umbrales de rechazo configurables (0,95 para área, 0,80 para tipo documental) y devuelve "tipo desconocido (solo área)" cuando no alcanza la confianza mínima. Está pensado como componente previo a ja-pii-ner-v1, un modelo de detección de datos personales de la misma serie.

El modelo se distribuye con pesos en safetensors y una versión ONNX en FP32, con licencia Apache 2.0, y está entrenado exclusivamente con datos sintéticos derivados de NVIDIA Nemotron-PII Japan, sin documentos de personas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con cabeceras personalizadas de clasificación (área, tipo documental, formato) y código remoto |
| Parametros totales | 132.167.733 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX FP32 incluido; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (onnx/model.onnx) |

## Arquitectura y entrenamiento

El modelo parte de sbintuitions/modernbert-ja-130m, un encoder ModernBERT adaptado al japonés, y añade tres cabeceras de clasificación: área de negocio (8 clases), tipo documental (43 clases) y formato. La inferencia devuelve los logits de las tres cabeceras; la lógica de rechazo y de marcado de alta confidencialidad se aplica externamente mediante los umbrales de routing_config.json. El modelo requiere trust_remote_code=True para cargarse con Transformers.

El entrenamiento se realizó sobre datos sintéticos construidos a partir de NVIDIA Nemotron-PII Japan (CC BY 4.0), a los que se aplicaron transformaciones programáticas de estilo: formato de correo electrónico, acortamiento, conversión a listas y formato de memorándum. No se incluyen documentos de personas reales. El autor indica que la evaluación sobre datos sintéticos retenidos no se usa como evidencia pública, ya que sobreestima el rendimiento, y que el conjunto sintético de test sellado permanece sin abrir.

## Capacidades

- Clasificación de documentos en 8 áreas de negocio: finanzas, sanidad, legal, administración, empleo, educación, comercio electrónico y telecomunicaciones/TI.
- Propuesta de tipo documental entre 43 categorías, devolviendo None cuando la confianza no supera el umbral de 0,80.
- Marcado de documentos potencialmente de alta confidencialidad: 22 tipos documentales considerados sensibles, con flag activado si la probabilidad agregada supera 0,12.
- Rechazo explícito a nivel de área cuando la confianza es inferior a 0,95.
- Salida de logits de tres cabeceras (área, tipo, formato) para lógica de enrutamiento personalizada.
- Inferencia en CPU con la versión ONNX, sin necesidad de GPU.
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales; es un clasificador puro.

## Casos de uso

- Enrutamiento documental en gestorías y departamentos de administración: el modelo clasifica cada documento entrante por área y propone un tipo, permitiendo dirigirlo al equipo correspondiente; los documentos con confianza baja se marcan para revisión humana.
- Pretratamiento antes de la detección de PII: colocado antes de ja-pii-ner-v1, el flag de alta confidencialidad permite priorizar qué documentos pasan primero por el detector de datos personales, reduciendo el coste de procesamiento en lotes grandes.
- Triaje en archivos y digitalización masiva: con unos 141 ms por documento en CPU (Core i7-11700F, ONNX FP32) y un promedio de 425 caracteres, es viable procesar lotes de miles de documentos sin infraestructura GPU.
- Filtrado en plataformas de gestión de siniestros o expedientes sanitarios: la clasificación de área sanitaria y la identificación de tipos como "diagnóstico" o "certificado" permiten separar documentación clínica del resto del flujo.
- Cumplimiento y auditoría interna: el marcado de tipos de alta confidencialidad (22 categorías) sirve como señal para elevar la prioridad de revisión manual en procesos de control documental.
- Clasificación de correo y memorandos entrantes: el entrenamiento incluye transformaciones a formato de email y memorándum, lo que permite enrutar comunicaciones internas por departamento.
- Enriquecimiento de metadatos en buscadores corporativos: la salida de área y tipo documental puede usarse para etiquetar automáticamente documentos antes de indexarlos.

## Benchmarks y rendimiento

Evaluación del autor sobre dos conjuntos de 200 documentos escritos por personas ajenas al entrenamiento (OOD v1 con 25 tipos, OOD v2 con los 43 tipos), aplicando los umbrales por defecto:

| Métrica | Resultado |
|---|---|
| Área: tasa de rechazo | 5-6 % |
| Área: precisión sobre los no rechazados | 0,989 (ambos conjuntos) |
| Tipo documental: tasa de rechazo | 26-30 % |
| Tipo documental: precisión sobre los no rechazados | 0,82-0,87 |
| Flag de alta confidencialidad: recall | 0,94-0,975 |
| Flag de alta confidencialidad: falsos positivos en documentos estándar | 8-12,5 % |
| Velocidad CPU (ONNX FP32, Core i7-11700F, ~425 caracteres) | ~141 ms/documento |
| Consistencia PyTorch vs ONNX | 600/600 salidas idénticas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a un clasificador de este tipo.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 132 millones de parámetros; en FP32 ocupa aproximadamente 0,53 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer (incluso 4 GB) y en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU moderna acelera el throughput, pero el caso de uso declarado es CPU.
- Cabe en GPU consumer: sí, sin restricciones prácticas.
- Opciones de despliegue: Transformers con trust_remote_code=True, ONNX Runtime (versión incluida en el repo), y cualquier servidor compatible con modelos de clasificación de Transformers.
- Latencia y throughput: ~141 ms por documento en CPU (Core i7-11700F, ONNX FP32) para documentos de ~425 caracteres; el throughput en GPU no está documentado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ja-doc-classify-v1 | 132 M | no disponible | Clasificación documental en 8 áreas y 43 tipos con rechazo | Apache 2.0 | Hugging Face, ONNX incluido |
| sbintuitions/modernbert-ja-130m (base) | 130 M aprox. | no disponible | Encoder japonés de propósito general | no disponible en la información | Hugging Face |
| ja-pii-ner-v1 (misma serie) | no disponible | no disponible | Detección de PII en japonés | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no es posible una comparación cuantitativa.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos; el comportamiento sobre documentos reales puede diferir del medido, aunque la evaluación OOD se hizo con textos de personas reales.
- Evaluación basada en 200 documentos por conjunto: muestras pequeñas, con posible variación en distribuciones reales.
- Tipos documentales débiles: en OOD v2, "contrato", "poder notarial" y "registro de verificación de identidad" obtuvieron F1 de 0, absorbidos por otras categorías.
- El flag de alta confidencialidad está calibrado hacia el recall: marca entre el 8 y el 12,5 % de documentos estándar. Es una señal para priorizar revisión humana, no un juicio de confidencialidad.
- El tipo documental debe tratarse como candidato, no como decisión; el propio autor recomienda verificación humana cuando la confianza es baja.
- No apto para decisiones legales o de cumplimiento normativo (naturaleza jurídica de un documento, autorización de divulgación).
- Solo japonés; no hay soporte multilingüe.
- Requiere trust_remote_code=True, lo que implica ejecutar código del repositorio; conviene auditar el código antes de usarlo en producción.
- Longitud máxima de contexto no documentada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/japan-opendata/ja-doc-classify-v1
- Página del modelo en el sitio del autor: https://jpopendata.jp/models/ja-doc-classify-v1/
- Listado de modelos de la serie: https://jpopendata.jp/models/
- Perfil del autor en Hugging Face: https://huggingface.co/japan-opendata
- Sitio del desarrollador: https://jpopendata.jp/
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
