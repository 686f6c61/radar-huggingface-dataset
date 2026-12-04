# decido-ai/decido-1-26b-a4b

## Resumen

Decido-1 (26B-A4B) es un modelo de decisión calibrada desarrollado por decido-ai, un fine-tune con LoRA fusionado sobre google/gemma-4-26B-A4B-it. Su propósito no es la generación libre de texto, sino devolver probabilidades calibradas para preguntas cerradas sobre un documento: sí/no, elección única entre opciones o escala ordenada. El modelo resuelve el problema de obtener decisiones estructuradas y deterministas a partir de texto no estructurado, con una interfaz tipo API (paquete `decido-ai`, CLI y servidor HTTP compatible con Jev).

Arquitectura mixture-of-experts (MoE) heredada de Gemma 4, con 25.805.933.872 parámetros totales y aproximadamente 4B activos por token. El autor publica pesos bf16 en safetensors y una cuantización de 8 bits en GGUF pensada para ejecutarse en CPU de portátil con 32 GB o más de RAM, además de soporte para GPU Apple Silicon vía Metal y para CUDA con transformers.

Es relevante porque ofrece una alternativa open source (Apache 2.0) a modelos propietarios de decisión como Jev 1.13 de TypeSafe, con una puntuación agregada de 85,38 frente a 83,85 del referente publicado, determinismo bit a bit en CPU y baja sensibilidad al reordenamiento de opciones (4,8% frente al 14,6% de Jev, aunque la comparación no es un test emparejado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) sobre Gemma 4, fine-tune LoRA fusionado |
| Parametros totales | 25.805.933.872 |
| Parametros activos | ~4B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (safetensors) y 8 bits (GGUF para CPU) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer con mezcla de expertos de 26B parámetros totales y unos 4B activos por token. Sobre esa base, decido-ai aplica un fine-tune con LoRA que se fusiona en los pesos finales, especializando el modelo en la tarea de emitir probabilidades para preguntas cerradas en lugar de texto generativo. El pipeline declarado en el Hub es image-text-to-text, aunque la model card describe el uso principal como decisión sobre documentos de texto o JSON.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card sí especifica el mecanismo de inferencia: el documento se trata como dato no confiable (las instrucciones embebidas no se siguen y las cadenas con tokens de control se neutralizan), y las preguntas se formulan en tres formatos (sí/no, elección entre 1 y 255 opciones, escala de 2 a 10 niveles) devolviendo probabilidades por respuesta. El autor reporta determinismo bit a bit en CPU y una concordancia del 98,5-99,5% entre la ejecución en Metal y la de CPU.

## Capacidades

- Decisión calibrada sobre documentos: devuelve una distribución de probabilidad para cada pregunta cerrada (sí/no, elección única, escala ordenada).
- Formato de cable compatible con Jev 1.13: acepta `noul`, `choice` (1-255 opciones) y `score` (2-10 niveles) y devuelve respuestas con `probabilities`, `confidence` y `legend`.
- Entrada de documento en texto plano o JSON.
- Robustez frente a inyección de instrucciones: el documento se trata como dato no confiable y se neutralizan tokens de control.
- Ejecución en CPU de portátil (32 GB+ de RAM) con el archivo GGUF de 8 bits.
- Aceleración en GPU Apple Silicon vía Metal (~1,1 s en M4 Pro para un documento de 1k tokens con 5 preguntas).
- Ejecución en CUDA con los pesos bf16 mediante transformers.
- Interfaz de línea de comandos (`decido run`) y servidor HTTP (`decido serve`) con endpoint `POST /v1/systemone`.
- Capacidad multimodal declarada por el pipeline image-text-to-text, aunque la documentación de uso se centra en texto.

## Casos de uso

- Triaje de tickets de soporte: dado el texto de una reclamación, clasificar si procede reembolso, asignar equipo (facturación, envío, técnico) y estimar urgencia en una escala ordenada, usando las probabilidades para enrutar automáticamente y marcar casos de baja confianza para revisión humana.
- Moderación de contenido: evaluar documentos o mensajes contra políticas definidas como preguntas cerradas (¿incumple la política X?) y usar el umbral de confianza para escalar a revisión manual.
- Extracción de decisiones en pipelines de back office: procesar contratos o facturas en JSON y responder preguntas de sí/no (¿contiene cláusula de renovación?, ¿el importe coincide?) con probabilidad asociada.
- Enrutamiento en agentes: usar el modelo como componente de decisión de siguiente paso (qué herramienta invocar, qué categoría asignar) en flujos multi-paso, aprovechando la salida estructurada y determinista.
- Despliegue en local o en el borde: ejecutar en un portátil con 32 GB de RAM sin GPU para clasificación sensible que no puede salir del dispositivo, gracias al GGUF de 8 bits y al determinismo en CPU.
- Evaluación de riesgo documental: aplicar escalas ordenadas (bajo, medio, alto) a informes o solicitudes para priorizar colas de revisión, con probabilidades calibradas que permiten fijar umbrales operativos.
- Automatización de atención al cliente: combinar la decisión de intención y urgencia con un sistema conversacional existente, usando el servidor HTTP compatible con Jev para integrarlo sin reescribir clientes.

## Benchmarks y rendimiento

| Benchmark / metrica | Decido-1 (26B-A4B) | Jev 1.13 (referencia publicada) |
|---|---|---|
| Puntuacion agregada seis grupos (CPU, 8 bits) | 85,38 | 83,85 |
| Cambio de respuesta al reordenar opciones | 4,8% | 14,6% (medido con 64 opciones, test no emparejado) |
| Determinismo | bit a bit en CPU | no disponible |

Dentro de la familia Decido 1, el autor publica además: Decido-1-Fast (Qwen3-1.7B) con 73,01; Decido-1-Ultra (Qwen3-0.6B) con 62,16; Decido-1-Max (Gemma-4-26B-A4B) con 89,23 en GPU; Decido-1-Think (Gemma-4-26B-A4B) con 88,71 en GPU; y Decido-1-XL (DeepSeek-V4-Flash) con 87,25 en GPU. No se detallan en la información disponible los benchmarks individuales (MMLU, HumanEval, GSM8K u otros) ni sus valores por grupo.

## Requisitos de hardware

- VRAM/RAM para inferencia: el archivo GGUF de 8 bits está pensado para CPU con 32 GB o más de RAM; los pesos bf16 en safetensors requieren despliegue en GPU (tamaño del repo: 80,5 GB).
- GPU recomendadas: no se especifican modelos concretos para este checkpoint; el autor menciona ejecución CUDA con transformers y aceleración Metal en Apple Silicon. Para el modelo hermano XL se citan 4× A100 80 GB, pero no aplica a este checkpoint.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU consumer en la información disponible; la vía documentada para hardware limitado es el GGUF de 8 bits en CPU.
- Opciones de despliegue: paquete `decido-ai` (CPU/Metal), `decido-ai[gpu]` con transformers en CUDA, CLI `decido run`, servidor HTTP `decido serve` (API compatible con Jev), llama.cpp (etiqueta gguf) y transformers con el script `example_transformers.py`.
- Latencia: 4,1 s en CPU de M4 Pro y 1,1 s en GPU Metal para un documento de 1k tokens con 5 preguntas. No se publica throughput agregado ni latencia en CUDA.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Puntuacion seis grupos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Decido-1 (26B-A4B) | Gemma-4-26B-A4B | 25,8B totales / ~4B activos | no disponible | 85,38 (CPU) | apache-2.0 | Hugging Face, paquete decido-ai |
| Decido-1-Max | Gemma-4-26B-A4B | 25,8B totales / ~4B activos | no disponible | 89,23 (GPU) | no disponible | Hugging Face |
| Decido-1-Fast | Qwen3-1.7B | 1,7B | no disponible | 73,01 (CPU) | no disponible | Hugging Face |
| Jev 1.13 (TypeSafe) | propietario | no disponible | no disponible | 83,85 | propietaria | servicio propietario |

La comparación con Jev 1.13 procede del propio autor y se basa en los seis grupos de benchmark que este define; no se dispone de una evaluación independiente. Frente a Decido-1-Fast, este modelo ofrece mayor puntuación a costa de requerir 32 GB de RAM en lugar de unos 8 GB.

## Limitaciones y advertencias

- El modelo está especializado en decisiones cerradas; no debe emplearse como generador de texto libre ni como asistente conversacional general.
- Solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado.
- No se publica la longitud de contexto soportada, lo que limita la planificación para documentos largos.
- Riesgo de alucinación en el sentido de asignar probabilidad alta a una opción incorrecta cuando el documento es ambiguo o está fuera de distribución; la calibración reportada es agregada y puede no trasladarse a dominios nuevos.
- La comparación con Jev 1.13 la realiza el propio autor y la prueba de sensibilidad al orden no es emparejada (64 opciones en Jev frente a otra configuración en Decido), por lo que debe tomarse con cautela.
- La model card marca `inference: false` a nivel de Hub; el uso práctico pasa por el paquete `decido-ai`, llama.cpp o transformers, no por el pipeline estándar del Hub.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Gemma 4, que conviene revisar antes de desplegar en producción.
- El determinismo bit a bit está garantizado en CPU; en Metal la concordancia con CPU es del 98,5-99,5%, no del 100%.
- No hay datos publicados sobre sesgos demográficos o lingüísticos del fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decido-ai/decido-1-26b-a4b
- Documentación y playground: https://getdecido.ai
- Paquete PyPI: https://pypi.org/project/decido-ai/
- Colección Decido 1: https://huggingface.co/collections/decido-ai/decido-1-6aed66fd09af05c057795ca8
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Decido-1-Fast: https://huggingface.co/decido-ai/decido-1-fast-1.7b
- Decido-1-Ultra: https://huggingface.co/decido-ai/decido-1-ultra-0.6b
- Decido-1-Max: https://huggingface.co/decido-ai/decido-1-max-26b-a4b
- Decido-1-Think: https://huggingface.co/decido-ai/decido-1-think-26b-a4b
- Decido-1-XL: https://huggingface.co/decido-ai/decido-1-xl
- Decido-Web v2: https://huggingface.co/decido-ai/decido-web-v2
- Decido-Web v2-Fast: https://huggingface.co/decido-ai/decido-web-v2-fast
- Decido-Vision v2: https://huggingface.co/decido-ai/decido-vision-v2
- Decido-Vision-1-Fast: https://huggingface.co/decido-ai/decido-vision-1-fast
