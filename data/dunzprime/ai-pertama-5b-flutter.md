# DUNZPRIME/ai-pertama-5b-flutter

## Resumen

ai-pertama-5b-flutter es un modelo de generacion de texto derivado de Qwen3-4B-Instruct-2507, desarrollado por el usuario DUNZPRIME, especializado en programacion Flutter/Dart. Se trata de un adaptador LoRA de gran rango (rank 484, alpha 484) entrenado sobre el modelo base congelado de 4,02 mil millones de parametros, anadiendo aproximadamente 1,00 mil millones de parametros adicionales para un total de 5,02 mil millones. El adaptador no esta fusionado con los pesos base, por lo que el repositorio contiene ambos componentes por separado.

El modelo esta disenado para asistir en tareas de desarrollo Flutter con Dart 3 y Material 3, partiendo de las capacidades generales de Qwen3-4B-Instruct-2507. El entrenamiento se realizo con 14.363 filas del dataset ai-pertama-flutter-v2 mas 4.000 ejemplos aumentados de ai-pertama-flutter-1m, durante 260 pasos con una longitud maxima de 2.048 tokens, en una GPU T4 de Kaggle en fp16. Su relevancia radica en ser un ejemplo de especializacion mediante LoRA de alto rango sobre un modelo compacto, con licencia Apache 2.0 y soporte para indonesio e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507) con adaptador LoRA de rank 484 |
| Parametros totales | ~5,02 mil millones (4,02B base congelado + ~1,00B adaptador LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (max_len de entrenamiento); contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (entrenado en fp16; base en bnb-4bit) |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA sin fusionar) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.022.468.096 parametros que permanece congelado. Sobre el se entrena un adaptador LoRA de rango 484 y alpha 484, aplicado a 7 modulos lineales por capa en 36 capas, lo que suma 999.161.856 parametros (~1,00B). El adaptador no esta fusionado: el total de 5,02 mil millones corresponde a la suma de base y adaptador, y al fusionarlo el modelo vuelve a ser denso de 4,02B con la capacidad Flutter absorbida en los pesos resultantes.

El entrenamiento utilizo 14.363 filas de DUNZPRIME/ai-pertama-flutter-v2 y 4.000 ejemplos aumentados de DUNZPRIME/ai-pertama-flutter-1m, con max_len=2048, 260 pasos, batch efectivo de 8 (1x8), learning rate 0,0002 y precision fp16 en una GPU T4 de Kaggle. La metrica reportada es train_loss de 0,2094, con un tiempo de entrenamiento de 3.780,3 segundos (0,55 muestras/s, 0,069 pasos/s). No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y codigo especializado en Flutter y Dart (Dart 3, Material 3).
- Asistencia en desarrollo de interfaces y widgets Flutter.
- Razonamiento general y generacion de codigo heredados del modelo base Qwen3-4B-Instruct-2507.
- Capacidades multilingues limitadas a indonesio e ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles (modelo solo de texto).

## Casos de uso

- Generacion de widgets Flutter: dado un requisito de interfaz, el modelo produce codigo Dart con Material 3, aprovechando el entrenamiento especifico sobre datos Flutter.
- Migracion de codigo a Dart 3: el adaptador fue entrenado con Dart 3 y Flutter estable reciente, por lo que es adecuado para actualizar patrones obsoletos.
- Autocompletado en editores: integrado como modelo de generacion de texto en IDE, puede sugerir fragmentos de codigo Flutter en un contexto de 2.048 tokens.
- Documentacion tecnica en indonesio: el soporte de indonesio e ingles permite generar explicaciones y comentarios en ambos idiomas.
- Chat de asistencia para desarrolladores: conversaciones multi-turno sobre errores de compilacion o estructura de proyectos Flutter, dentro de la ventana de 2.048 tokens.
- Prototipado rapido de pantallas: generacion de esqueletos de aplicaciones Flutter a partir de descripciones textuales.
- Fine-tuning adicional: al ser un adaptador LoRA sin fusionar, puede servir como punto de partida para especializaciones posteriores sobre Flutter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es train_loss de 0,2094 durante el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA sin fusionar ocupa aproximadamente 4,0 GB en el repositorio; el modelo base en bnb-4bit reduce el consumo respecto a fp16. No se proporcionan cifras exactas de VRAM.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA T4 (Kaggle). Para inferencia se espera que quepa en GPUs consumer de gama media-alta (por ejemplo, RTX 3060 12 GB o superiores), aunque no se confirma en la informacion disponible.
- Cabe en consumer GPU: probablemente si, dado el tamano de 4,02B base en 4 bits; no confirmado explicitamente.
- Opciones de despliegue: transformers y text-generation-inference (tags del repositorio); tambien compatible con el ecosistema unsloth/TRL para fusionar el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ai-pertama-5b-flutter | ~5,02B (4,02B base + ~1,00B LoRA) | 2.048 (entrenamiento) | Apache 2.0 | Especializado en Flutter/Dart, adaptador sin fusionar |
| Qwen3-4B-Instruct-2507 | 4,02B | no disponible | Apache 2.0 | Modelo base generalista; no especializado en Flutter |
| Alternativas especializadas en Flutter | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El adaptador LoRA no esta fusionado: es necesario cargar base y adaptador por separado o fusionarlos antes de desplegar.
- Ventana de contexto de entrenamiento limitada a 2.048 tokens; el contexto nativo del base no se detalla.
- Idiomas soportados solo indonesio e ingles; no se garantiza calidad en castellano u otros idiomas.
- Riesgo de alucinacion en APIs de Flutter/Dart no presentes en los datos de entrenamiento.
- Entrenamiento breve (260 pasos, loss 0,2094) con dataset relativamente pequeno (14.363 filas + 4.000 aumentadas), lo que puede limitar la generalizacion.
- Sin resultados de benchmarks publicados; el rendimiento real no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 debe cumplir tambien su propia licencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte de la comunidad no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/DUNZPRIME/ai-pertama-5b-flutter
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- Dataset v2: https://huggingface.co/datasets/DUNZPRIME/ai-pertama-flutter-v2
- Dataset 1m: https://huggingface.co/datasets/DUNZPRIME/ai-pertama-flutter-1m
