# jaimepedrosaa/qwen2.5-0.5b-mlops-ft

## Resumen

jaimepedrosaa/qwen2.5-0.5b-mlops-ft es un ajuste fino mediante LoRA del modelo Qwen2.5-0.5B-Instruct, desarrollado por jaimepedrosaa como proyecto final de Ingeniería de Modelos del Máster en IA de ICAI (Universidad Pontificia Comillas). El modelo está especializado en responder preguntas sobre MLOps, Kubernetes, KServe y despliegue de modelos en español, con un estilo de respuesta breve y directo.

El problema que aborda es la necesidad de un asistente de dominio acotado que pueda ejecutarse en infraestructura sin GPU. Para ello se entrenó en CPU y se desplegó sobre Google Kubernetes Engine con KServe y el runtime huggingfaceserver, lo que lo convierte en un ejemplo práctico de despliegue de modelos de lenguaje en producción con recursos limitados.

Con 494 millones de parámetros y una licencia Apache 2.0, el modelo hereda la arquitectura transformer densa de Qwen2.5 y la ventana de contexto de 32.768 tokens del modelo base. Su relevancia es fundamentalmente didáctica y de referencia para pipelines MLOps: demuestra el ciclo completo de ajuste con LoRA, fusión de adaptadores y servicio en clúster sin acelerador hardware.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), ajustado con LoRA y fusionado |
| Parámetros totales | 494.032.768 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantización | no disponible en la información proporcionada; el autor usa float32 |
| Idiomas soportados | español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer denso de 0,49 B parámetros con atención de múltiples cabezas y ventana de contexto de 32.768 tokens. Sobre él se aplicó un ajuste LoRA con rango r=16, alpha=32 y dropout de 0,05 sobre las siete proyecciones de atención y MLP. El entrenamiento se realizó durante 4 épocas con learning rate 2e-4, planificador coseno y un 10 % de warmup, en precisión float32 y sobre CPU, sin GPU.

El conjunto de datos es muy reducido: 65 pares pregunta-respuesta en español centrados en MLOps, Kubernetes, KServe y despliegue de modelos. Tras el entrenamiento, los adaptadores se fusionaron con el modelo base mediante merge_and_unload, de modo que el repositorio contiene pesos completos y no un adaptador LoRA separado. Esta decisión responde a que el runtime de inferencia de KServe (huggingfaceserver) carga pesos completos. No se documenta el uso de RLHF ni DPO adicionales.

## Capacidades

- Generación de texto conversacional en español, con respuestas breves y directas.
- Respuesta a preguntas sobre MLOps, Kubernetes, KServe y despliegue de modelos.
- Formato de chat mediante plantilla de roles (user/assistant) heredada de Qwen2.5-Instruct.
- Ejecución en CPU sin GPU, gracias a su tamaño reducido.
- Integración con el ecosistema transformers mediante pipeline de text-generation.
- Compatibilidad con endpoints y text-generation-inference según las etiquetas del repositorio.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente interno de documentación MLOps: desplegado como servicio en KServe, responde consultas del equipo sobre conceptos de Kubernetes y despliegue de modelos sin salir de la infraestructura propia.
- Demo educativa de ciclo MLOps completo: sirve para ilustrar el flujo de ajuste con LoRA, fusión de adaptadores, empaquetado y despliegue en GKE con huggingfaceserver en nodos sin GPU.
- Base para experimentos de ajuste fino: al ser un modelo de 0,5 B con licencia Apache 2.0, es un punto de partida barato para probar pipelines de entrenamiento en CPU antes de escalar a modelos mayores.
- Servicio de bajo coste en clúster: su tamaño permite ejecutarlo en contenedores sin acelerador, útil para entornos de desarrollo y pruebas de integración continua del stack de serving.
- Chatbot acotado para preguntas frecuentes de plataforma: con preguntas típicas sobre InferenceService, réplicas y configuración de KServe, puede resolver dudas repetitivas del equipo de plataforma.
- Referencia para evaluación de alucinación en dominios pequeños: permite medir el comportamiento de un modelo ajustado con pocos ejemplos y establecer protocolos de validación antes de llevarlo a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en float32 (0,49 B parámetros × 4 bytes); en float16 o bfloat16 bajaría a cerca de 1 GB.
- El autor lo despliega en CPU, por lo que no requiere GPU para funcionar.
- GPU recomendadas: no necesarias; cualquier GPU consumer (por ejemplo, RTX 3060 o superiores) puede ejecutarlo con holgura si se quisiera acelerar.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU dedicada.
- Opciones de despliegue: transformers, text-generation-inference, KServe con huggingfaceserver; llama.cpp u Ollama requerirían conversión a GGUF, no documentada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jaimepedrosaa/qwen2.5-0.5b-mlops-ft | 0,49 B | 32.768 | MLOps/KServe en español | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 0,49 B | 32.768 | Propósito general, multilingüe | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 | Propósito general, multilingüe | Apache 2.0 | Hugging Face |

Frente al modelo base, este ajuste gana especialización en dominio y estilo breve en español, pero pierde generalidad y capacidades multilingües. Frente a la variante de 1,5 B, ofrece menor coste de inferencia en CPU a cambio de menor capacidad de razonamiento general.

## Limitaciones y advertencias

- Entrenado con solo 65 ejemplos: responde bien dentro de su dominio y alucina fuera de él, según advierte el propio autor.
- No debe utilizarse como fuente de verdad; requiere validación humana de las respuestas.
- Capacidad multilingüe limitada: el ajuste está orientado a español y puede degradar el rendimiento en otros idiomas respecto al modelo base.
- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base Qwen2.5.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantías del autor.
- El repositorio registra 0 descargas y 1 like, por lo que no hay evidencia de uso en producción ni validación externa.
- Al estar fusionados los adaptadores, no es posible separar el ajuste del modelo base sin volver a entrenar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaimepedrosaa/qwen2.5-0.5b-mlops-ft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
