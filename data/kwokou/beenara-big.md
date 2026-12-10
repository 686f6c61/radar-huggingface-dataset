# Kwokou/BeeNara-Big

## Resumen

BeeNara Big v0.6.1 es un modelo de clasificación de documentos zero-shot desarrollado por Kwokou, afinado a partir de Qwen/Qwen3.5-2B-Base. Su tarea es concreta y poco habitual: recibe un documento (texto y, opcionalmente, la imagen de la página) junto con el árbol de carpetas completo de un usuario, de 3 a varios cientos de carpetas, y devuelve una probabilidad calibrada para cada carpeta y para la opción "ninguna encaja". No genera texto libre: emite una distribución de probabilidad sobre un conjunto dinámico de etiquetas definido en tiempo de inferencia.

El modelo resuelve el problema de la clasificación documental cuando el esquema de carpetas es abierto, cambia por usuario y no se conoce de antemano, algo que los clasificadores supervisados tradicionales no cubren. La innovación principal es la abstención calibrada: para árboles de 3 a 199 carpetas existen umbrales de riesgo que permiten ordenar automáticamente con un objetivo de como máximo un 1 % de errores entre las decisiones automáticas; por encima de 199 carpetas el modelo solo sugiere y el usuario confirma.

La versión v0.6.1 consolida los pesos LoRA de v0.6 en las capas del lenguaje, conserva únicamente las 16 capas que el modelo utiliza y elimina la cabeza de predicción multi-token del modelo base. El resultado es un único archivo `model.safetensors` de 3,5 GB que no requiere `peft`, con 1.755.487.104 parámetros totales y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con LoRA fusionada en las capas del lenguaje; 16 capas conservadas |
| Parametros totales | 1.755.487.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona soporte de árboles de 3 a varios cientos de carpetas y contexto largo, sin cifra de tokens) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; carga en bf16 en GPU y fp32 en CPU) |
| Idiomas soportados | de, en (prompt interno conmutable entre alemán e inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16; `model.safetensors` de 3,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B-Base, un transformer decoder-only, y se afina mediante LoRA sobre las capas del lenguaje. En v0.6.1 los pesos LoRA se fusionan en float64 y se almacenan en bfloat16, se descartan las capas no utilizadas (quedan 16) y se elimina la cabeza de predicción multi-token del modelo base, que BeeNara nunca empleó. La entrada combina el texto del documento con la representación del árbol de carpetas completo, y el modelo produce una probabilidad por carpeta más una probabilidad para "ninguna encaja". La fusión se validó comparando con v0.6: en 12 tareas de prueba las probabilidades difieren como máximo 0,001 en CPU y 0,003 en GPU, con el mismo primer resultado en las 12.

El entrenamiento se realizó sobre datos propios de clasificación documental con árboles de carpetas y documentos; la model card indica que los datos de entrenamiento son los de v0.5 y que se contabilizan allí, sin detallar el número de tokens ni la composición exacta del dataset. No se menciona RLHF ni DPO. La calibración se rehizo para v0.6.1 porque está ligada a los pesos exactos mediante SHA-256, y es la pieza que habilita la abstención y el ordenamiento automático con umbrales de riesgo. El consumo declarado es de 7.900 kg CO2eq como cota superior para todo el ciclo v0.6 más la fusión, calibración y evaluación de v0.6.1, con 1x NVIDIA RTX A6000 (48 GB) para este modelo y 2x RTX A6000 para el proyecto, en Alemania.

## Capacidades

- Clasificación zero-shot de documentos sobre un árbol de carpetas arbitrario, con nombres de carpeta en texto libre y rutas jerárquicas tipo `Finanzen/Steuer/2025`.
- Descripciones opcionales por carpeta, pasadas en línea tras el nombre o mediante el parámetro `descriptions`, para mejorar la discriminación.
- Abstención calibrada: probabilidad explícita de "ninguna de estas carpetas encaja".
- Ordenamiento automático con umbrales de riesgo para árboles de 3 a 199 carpetas; por encima de 199 solo sugiere.
- Entrada multimodal: acepta imágenes de página mediante `images=[...]` (rutas de archivo o imágenes PIL), además del texto.
- Soporte de contexto largo para árboles de varios cientos de carpetas.
- Distinción de áreas dentro de un mismo árbol (por ejemplo, hogar y empresa) si se nombran en las carpetas superiores.
- Prompt interno conmutable entre alemán e inglés mediante `language="en"`.
- No es un modelo generativo de texto libre ni soporta tool calling ni razonamiento multi-paso en el sentido de un agente conversacional.

## Casos de uso

- Ordenación automática de documentos fiscales y financieros: con un árbol de hasta 199 carpetas, el modelo clasifica facturas, declaraciones y extractos bancarios y ordena sin intervención cuando la probabilidad supera el umbral de riesgo, con un objetivo de como máximo un 1 % de errores entre las decisiones automáticas.
- Gestión documental personal en escritorios y unidades de red: el usuario define su propio árbol de carpetas y el modelo propone destino para cada archivo nuevo, pidiendo confirmación cuando la confianza es baja o cuando el árbol supera las 199 carpetas.
- Digitalización de archivos administrativos: combinando `images=[...]` con el texto extraído por OCR, el modelo aprovecha la imagen de la página para desambiguar documentos con texto escaso, como formularios o certificados.
- Separación de contextos mixtos en un mismo árbol: en árboles que mezclan un hogar y una empresa, nombrar las áreas en las carpetas superiores (`Familie Berger/Steuer/2025` frente a `Berger GmbH/Steuer/2025`) permite al modelo asignar cada documento al área correcta.
- Enrutamiento en pipelines de ingesta documental: el modelo devuelve una distribución de probabilidad calibrada por carpeta, lo que permite integrarlo como paso de clasificación previo a un sistema de almacenamiento, con la opción de "ninguna encaja" como señal para enviar el documento a revisión humana.
- Clasificación multilingüe alemán-inglés en entornos corporativos: con `language="en"` el prompt interno cambia de idioma, útil en organizaciones con documentación en ambas lenguas y árboles de carpetas con nombres en inglés.
- Despliegue en CPU para volumen moderado: el modelo funciona en CPU en fp32 y en GPU en bf16, lo que permite integrarlo en estaciones de trabajo sin GPU dedicada para lotes pequeños.

## Benchmarks y rendimiento

Resultados sobre un conjunto retenido de 2.400 tareas (árboles, nombres de carpeta y documentos nunca usados en entrenamiento, 400 por tamaño de lista), calibrado y en PyTorch bf16:

| Carpetas en el arbol | Tareas | Precision v0.6.1 | Precision v0.6 | Precision v0.5 | Ordenado automatico v0.6.1 (errores) |
|---|---|---|---|---|---|
| 3–9 | 400 | 93,5 % | 93,3 % | 95,2 % | 53,5 % (0 %) |
| 10–24 | 400 | 91,8 % | 91,8 % | 93,5 % | 39,0 % (0,6 %) |
| 25–49 | 400 | 88,8 % | 89,0 % | 89,2 % | 42,8 % (0 %) |
| 50–99 | 400 | 91,3 % | 91,3 % | 90,5 % | 28,0 % (0 %) |
| 100–199 | 400 | 89,3 % | 89,3 % | 90,2 % | 43,3 % (0,6 %) |
| 200 o mas | 400 | 65,8 % | 65,5 % | 65,8 % | sin umbral |
| **Total** | 2.400 | **86,7 %** | 86,7 % | 87,4 % | — |

| Metrica | v0.6.1 | v0.6 | v0.5 |
|---|---|---|---|
| Recall de "ninguna encaja" | 79,5 % | 79,5 % | 85,8 % |
| Precision de "ninguna encaja" | 79,1 % | 78,8 % | 75,4 % |
| Falsos "ninguna encaja" | 6,3 % | 6,5 % | 8,5 % |
| Error de calibracion (ECE) | 0,025 | 0,024 | 0,019 |
| AUROC acierto frente a error | 0,91 | 0,91 | 0,91 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos es de 3,5 GB en bfloat16; en GPU se carga en bf16 y en CPU en fp32 (aproximadamente 7 GB en memoria del sistema).
- GPU recomendadas: el autor entrenó con 1x NVIDIA RTX A6000 (48 GB) para este modelo y 2x RTX A6000 para el proyecto; para inferencia basta con una GPU consumer con al menos 4-5 GB libres en bf16.
- Cabe en GPU consumer: sí, en tarjetas con 6 GB o más (RTX 3060, RTX 4060, RTX 4090, etc.) en bf16.
- Despliegue: carga mediante el script propio `beenara_big.py` con `transformers>=5.17`, `safetensors`, `tokenizers`, `huggingface_hub` y `pillow`; no requiere `peft` en v0.6.1. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: en las mediciones del autor, 113 s en CPU para un árbol de 630 carpetas (frente a 134 s de v0.6). No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BeeNara Big v0.6.1 | 1.755.487.104 | no disponible | Clasificacion zero-shot con arbol de carpetas y abstencion | apache-2.0 | Hugging Face |
| BeeNara (hermano pequeno) | no disponible | no disponible | Hasta 9 carpetas, en CPU | no disponible | Hugging Face (Kwokou/BeeNara) |
| Qwen/Qwen3.5-2B-Base | no disponible | no disponible | Modelo base generativo | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con clasificadores zero-shot genéricos en la información proporcionada.

## Limitaciones y advertencias

- Por encima de 199 carpetas la calibración no encontró umbral de riesgo: el modelo solo sugiere y el usuario debe confirmar; no debe usarse para ordenamiento automático en árboles grandes.
- La precisión cae de forma notable en árboles de 200 o más carpetas (65,8 % frente a 88-93 % en árboles menores).
- El recall de "ninguna encaja" es del 79,5 %, con un 6,3 % de falsos "ninguna encaja": algunos documentos clasificables se marcarán como no encajables y viceversa.
- Idiomas soportados limitados a alemán e inglés; no se documenta rendimiento en castellano ni en otras lenguas.
- Modelo especializado: no es un generador de texto general ni un agente; no soporta tool calling ni razonamiento multi-paso conversacional.
- La calibración está ligada a los pesos exactos mediante SHA-256; cualquier modificación de los pesos invalida los umbrales de riesgo.
- Es necesario usar el `beenara_big.py` de esta versión: los cargadores anteriores no reconocen modelos fusionados (marcador `gemergt` en `big_config.json`).
- Riesgo de alucinación en el sentido de asignar una carpeta con alta confianza cuando el documento es ambiguo; la abstención mitiga pero no elimina este riesgo.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento, lo que limita la evaluación de sesgos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución y las condiciones del modelo base Qwen3.5-2B-Base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kwokou/BeeNara-Big
- Modelo hermano pequeno: https://huggingface.co/Kwokou/BeeNara
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Paper de referencia sobre calibración (arXiv:1706.04599): https://arxiv.org/abs/1706.04599
- Paper de referencia sobre LoRA (arXiv:2106.09685): https://arxiv.org/abs/2106.09685
- Paper de referencia sobre mixup (arXiv:1710.09700): https://arxiv.org/abs/1710.09700
- Paper de referencia (arXiv:2110.01052): https://arxiv.org/abs/2110.01052
