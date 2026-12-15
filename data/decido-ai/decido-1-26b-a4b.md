# decido-ai/decido-1-26b-a4b

## Resumen
Decido-1 (26B-A4B) es un modelo de decisión calibrada desarrollado por decido-ai, especializado en responder preguntas estructuradas sobre un documento (sí/no, elección única u ordenación en escala) devolviendo una probabilidad para cada opción. Está construido sobre Google Gemma-4-26B-A4B-it (arquitectura Mixture-of-Experts de 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token) mediante un fine-tune con LoRA fusionado.

El modelo resuelve un problema concreto: sustituir la generación de texto libre por decisiones probabilísticas deterministas y calibradas, aptas para pipelines automatizados. Es relevante porque se distribuye en cuantización de 8 bits para CPU, funciona en un portátil con 32 GB de RAM y, según el autor, obtiene 85,38 puntos en el conjunto de seis grupos de benchmarks de la comunidad de reproducción de Jev 1.13 (frente a los 83,85 publicados por Jev), con determinismo bit a bit y solo un 4,8% de cambio de respuesta al reordenar opciones.

La familia Decido 1 incluye además variantes Fast (Qwen3-1.7B), Ultra (Qwen3-0.6B), Max y Think (ambas sobre Gemma-4-26B-A4B) y XL (DeepSeek-V4-Flash), todas orientadas a decisión calibrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre Gemma-4-26B-A4B, con LoRA fusionado |
| Parametros totales | 26B (según nombre del modelo; recuento no verificado) |
| Parametros activos | ~4B por token (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit GGUF (CPU y Metal), bf16 (GPU) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
El modelo parte de google/gemma-4-26B-A4B-it, un transformer Mixture-of-Experts con 26B parámetros totales y ~4B activos por token. Sobre esa base se aplica un fine-tune LoRA que se fusiona en los pesos finales, orientado a tareas de decisión calibrada: clasificación binaria (sí/no), elección entre opciones y escalas ordenadas de 2 a 10 niveles.

El autor no detalla el número de tokens de entrenamiento ni la composición del dataset. El modelo se distribuye con un archivo GGUF de 8 bits pensado para ejecución en CPU y Metal (Apple Silicon), y con pesos bf16 para servir en GPU mediante transformers. El pipeline trata el documento de entrada como datos no confiables: no sigue instrucciones contenidas en él y neutraliza cadenas de tokens de control.

## Capacidades
- Decisión calibrada con probabilidades por opción: preguntas sí/no, elección única (1-255 opciones) y escalas ordenadas (2-10 niveles).
- Formato de cable compatible con Jev 1.13 (`noul`, `choice` con probabilidades y confianza, `score` con leyenda).
- Determinismo bit a bit en CPU; Metal coincide con CPU en el 98,5-99,5% de las preguntas.
- Robustez al reordenado de opciones: 4,8% de cambio de respuesta con 64 opciones (frente al 14,6% de Jev, medición no emparejada).
- Entrada de documento en texto o JSON, tratado como datos no confiables.
- Servidor HTTP compatible con la API de Jev (`POST /v1/systemone`) y CLI.
- No es un modelo generativo conversacional generalista: está orientado a decisión, no a redacción libre.

## Casos de uso
- Clasificación de tickets de soporte: dado un mensaje de cliente, el modelo devuelve la probabilidad de si requiere reembolso y qué equipo debe gestionarlo, integrándose en un enrutador automático sin generación de texto libre.
- Moderación de contenido: evaluar si un texto infringe una política mediante pregunta sí/no calibrada y usar el umbral de probabilidad para decidir revisión humana.
- Extracción de intención en formularios: convertir texto libre en una elección entre categorías predefinidas con puntuación de confianza para descartar casos ambiguos.
- Priorización de incidencias: usar una escala ordenada (baja, normal, urgente) para ordenar una cola de trabajo con probabilidades por nivel.
- Evaluación de cumplimiento documental: comprobar si un contrato o política contiene cláusulas concretas devolviendo probabilidad por pregunta, con ejecución local en CPU para datos sensibles.
- Pipelines deterministas en CPU: al ser determinista bit a bit y ejecutarse en un portátil con 32 GB de RAM, encaja en entornos sin GPU donde se exige reproducibilidad de resultados.
- Sustitución de Jev en clientes existentes: mediante `decido serve` y el cliente `TypeSafeClient`, se puede apuntar un cliente Jev ya existente a un servidor local.

## Benchmarks y rendimiento

| Benchmark | Decido-1 (CPU) | Jev 1.13 (publicado) |
|---|---|---|
| Seis grupos de benchmarks (media) | 85,38 | 83,85 |
| Cambio de respuesta al reordenar 64 opciones | 4,8% | 14,6% (no emparejado) |

| Modelo | Base | Puntuación seis grupos | Latencia M4 Pro (CPU · GPU) |
|---|---|---|---|
| Decido-1 | Gemma-4-26B-A4B | 85,38 (CPU) | 4,1 s · 1,1 s |
| Decido-1-Fast | Qwen3-1.7B | 73,01 (CPU) | 0,64 s · 0,30 s |
| Decido-1-Ultra | Qwen3-0.6B | 62,16 (CPU) | 0,41 s · 0,13 s |
| Decido-1-Max | Gemma-4-26B-A4B | 89,23 (GPU) | ~28 s / pregunta · ~11 s / pregunta |
| Decido-1-Think | Gemma-4-26B-A4B | 88,71 (GPU) | ~19 s / pregunta · ~10 s / pregunta |
| Decido-1-XL | DeepSeek-V4-Flash | 87,25 (GPU) | GPU only (~0,45 A100-s / pregunta) |

Latencia de Decido-1 en M4 Pro con documento de 1.000 tokens y 5 preguntas: 4,1 s en CPU y 1,1 s en GPU Metal (2-4× más rápido que CPU).

## Requisitos de hardware
- CPU: archivo GGUF de 8 bits ejecutable en portátil con 32 GB o más de RAM; el autor indica que funciona en CPU.
- GPU Apple Silicon: ejecución en Metal por defecto con `decido` ≥ 1.0.3; 1,1 s en M4 Pro para 1.000 tokens y 5 preguntas.
- GPU NVIDIA: pesos bf16 con `pip install "decido-ai[gpu]"` (Python ≥ 3.10) y `device="cuda"`; no se especifica VRAM mínima.
- Despliegue: paquete `decido-ai` (pip), CLI `decido run`, servidor HTTP `decido serve` con API compatible con Jev, y transformers puro mediante `example_transformers.py`.
- Throughput y latencia en GPU NVIDIA: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Puntuación seis grupos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decido-1 | Gemma-4-26B-A4B | 26B (A4B) | 85,38 (CPU) | Apache-2.0 | Hugging Face |
| Decido-1-Max | Gemma-4-26B-A4B | 26B (A4B) | 89,23 (GPU) | Apache-2.0 | Hugging Face |
| Decido-1-Think | Gemma-4-26B-A4B | 26B (A4B) | 88,71 (GPU) | Apache-2.0 | Hugging Face |
| Decido-1-Fast | Qwen3-1.7B | 1,7B | 73,01 (CPU) | Apache-2.0 | Hugging Face |
| Jev 1.13 | no disponible | no disponible | 83,85 (publicado) | no disponible | no disponible |

## Limitaciones y advertencias
- Solo soporta inglés; no hay datos de rendimiento en otros idiomas.
- El recuento de parámetros del repositorio no está verificado; el tamaño de 26B/A4B proviene del nombre y del modelo base.
- La ventana de contexto no está documentada; el rendimiento con documentos muy largos no está cuantificado.
- La comparación de robustez al reordenado (4,8% frente a 14,6%) no es un test emparejado, según el propio autor.
- El modelo está orientado a decisión calibrada, no a generación de texto libre ni a conversación general; usarlo fuera de ese dominio no está respaldado por los benchmarks.
- La latencia en CPU (~4,1 s para 1.000 tokens y 5 preguntas en M4 Pro) puede ser insuficiente para cargas de alta concurrencia.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Gemma-4 tiene sus propios términos que conviene revisar.
- El documento de entrada se trata como datos no confiables, pero no se documentan evaluaciones de seguridad frente a inyección de prompts más allá de la neutralización de tokens de control.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/decido-ai/decido-1-26b-a4b
- Colección Decido 1: https://huggingface.co/collections/decido-ai/decido-1-6aed66fd09af05c057795ca8
- Documentación y playground: https://getdecido.ai
- Paquete PyPI: https://pypi.org/project/decido-ai/
- Decido-1-Fast: https://huggingface.co/decido-ai/decido-1-fast-1.7b
- Decido-1-Ultra: https://huggingface.co/decido-ai/decido-1-ultra-0.6b
- Decido-1-Max: https://huggingface.co/decido-ai/decido-1-max-26b-a4b
- Decido-1-Think: https://huggingface.co/decido-ai/decido-1-think-26b-a4b
- Decido-1-XL: https://huggingface.co/decido-ai/decido-1-xl
- Decido-Web 3: https://huggingface.co/decido-ai/decido-web-3
- Decido-Web 3 Fast: https://huggingface.co/decido-ai/decido-web-3-fast
- Decido-Vision v2: https://huggingface.co/decido-ai/decido-vision-v2
- Decido-Vision-1-Fast: https://huggingface.co/decido-ai/decido-vision-1-fast
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
