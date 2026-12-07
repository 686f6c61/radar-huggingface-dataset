# KrynexLabs/KrynexAI-v1.2-25M-Mobile-TFLite

## Resumen

KrynexAI-v1.2-25M-Mobile-TFLite es un modelo de lenguaje conversacional de muy pequeno tamano (24.486.710 parametros reales segun los pesos en safetensors) desarrollado por KrynexLabs. Se trata de un ajuste fino supervisado (SFT) del modelo base Pebble (25M), orientado a generacion de texto y chat en ingles, con una licencia permisiva Apache 2.0 que facilita su uso comercial y su integracion en productos.

Su rasgo tecnico mas distintivo es la arquitectura hibrida: combina bloques Mamba2 (modelos de espacio de estados) con bloques de atencion Transformer en un patron repetitivo de 3 bloques Mamba2 por cada bloque de atencion. Con 8 capas (6 Mamba2 y 2 de atencion), una dimension oculta de 608 y una longitud de contexto de 2048 tokens, el modelo busca un equilibrio entre eficiencia computacional y capacidad expresiva propia de la atencion.

Es relevante ahora por su enfoque en eficiencia extrema: 25.000 millones de tokens de preentrenamiento sobre un modelo de solo 25M de parametros, un vocabulario compacto de 2048 tokens con BPE a nivel de byte y un optimizador personalizado que combina Muon y AdamW. El nombre del repositorio sugiere un destino de despliegue en movil mediante TFLite, aunque la model card solo documenta la implementacion en PyTorch con kernels CUDA/Triton.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2 / Transformer (patron 3 Mamba2 : 1 atencion) |
| Parametros totales | 24.486.710 (aproximadamente 25M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0.1 GB) |

Datos adicionales: dimension oculta 608, 8 capas (6 Mamba2 y 2 de atencion), vocabulario de 2048 tokens con BPE a nivel de byte personalizado, precision fp32 con autocast bf16, y requisito de `trust_remote_code=True` por el codigo de arquitectura personalizado.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida autoregresiva que intercala bloques de espacio de estados Mamba2 con bloques de atencion Transformer en una proporcion de 3:1. Esta combinacion busca la eficiencia de los SSM (coste lineal en la longitud de secuencia) junto con la capacidad de modelado de dependencias de la atencion. La implementacion de Mamba2 depende de kernels CUDA/Triton, por lo que la inferencia esta pensada para GPU con arquitectura Ampere o superior.

El preentrenamiento uso aproximadamente 25.000 millones de tokens distribuidos en seis conjuntos de datos: FineWeb-Edu (30%, 7.500 millones), DCLM (20%, 5.000 millones), Cosmopedia-v2 (15%, 3.750 millones), FineMath-4+ (15%, 3.750 millones), FinePhrase (12%, 3.000 millones) y NPset (8%, 2.000 millones). Posteriormente se aplico un ajuste fino supervisado (SFT) con aproximadamente 250 millones de tokens. La innovacion tecnica destacable es el uso de un optimizador dividido: Muon para los pesos ocultos bidimensionales y AdamW para embeddings, normalizaciones y escalares, con pesos maestros en fp32 y autocast en bf16.

## Capacidades

- Generacion de texto autoregresiva y conversacion multi-turno (chat) en ingles.
- Razonamiento basico y respuesta a preguntas de conocimiento general, limitado por su tamano.
- Aritmetica y matematicas elementales, favorecidas por la inclusion de FineMath-4+ en el preentrenamiento.
- Modelado de contexto hasta 2048 tokens.
- Capacidad multilingue limitada al ingles; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Clasificacion y etiquetado de texto en el dispositivo: con 25M de parametros y pesos de aproximadamente 0.1 GB, el modelo puede ejecutarse en moviles o sistemas embebidos para tareas de categorizacion de mensajes, moderacion ligera o enrutamiento de intenciones sin conexion.
- Autocompletado y asistencia de escritura local: su contexto de 2048 tokens permite sugerir continuaciones de frases o parrafos en editores y teclados moviles con latencia baja y sin enviar datos a la nube.
- Chatbots de soporte de alcance limitado: adecuado para respuestas a preguntas frecuentes en ingles donde la ventana de 2048 tokens cubre la conversacion y el coste por inferencia es minimo.
- Generacion de datos sinteticos a gran escala: su bajo coste permite producir grandes volumenes de texto de entrenamiento o aumentacion de datos para modelos mayores, filtrando posteriormente por calidad.
- Prototipado rapido de pipelines de NLP: sirve como modelo de referencia para validar infraestructura de despliegue (servidores de inferencia, APIs) antes de escalar a modelos mayores.
- Educacion e investigacion sobre arquitecturas hibridas: util para estudiar el comportamiento de la combinacion Mamba2/atencion y del optimizador Muon+AdamW en un modelo de escala reducida y reproducible.
- Experimentos de destilacion: puede actuar como alumno en procesos de destilacion desde modelos mayores o como generador de borradores en cascada con un modelo grande como verificador.

## Benchmarks y rendimiento

La model card menciona evaluaciones sobre PIQA, ARC-Easy, ARC-Challenge y HellaSwag (en sus splits de test) y sobre ArithMark-2.0 y ArithMark-3.0 (en splits de train), con evaluacion zero-shot de opcion multiple, pero no incluye los valores numericos de los resultados.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los pesos (24,5M de parametros); en bf16 el peso ronda los 50 MB, mas memoria para activaciones y cache.
- GPU recomendadas: Ampere o superior (A100, H100, RTX 3090, RTX 4090) por los kernels CUDA/Triton de Mamba2.
- Cabe holgadamente en cualquier GPU consumer moderna; el cuello de botella es la compatibilidad de kernels, no la memoria.
- Opciones de despliegue: PyTorch con `transformers` y `trust_remote_code=True`; vLLM, llama.cpp, Ollama y TGI no estan documentados para esta arquitectura personalizada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KrynexAI-v1.2-25M | 24,5M | 2048 | Hibrida Mamba2/Transformer | Apache 2.0 | Hugging Face |
| Pebble (25M) | ~25M | No disponible | Transformer | No disponible | Hugging Face (modelo base) |
| SmolLM-135M | 135M | 2048 | Transformer | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 494M | 32.768 | Transformer | Apache 2.0 | Hugging Face |

La comparativa con modelos de mayor tamano es orientativa: KrynexAI-25M compite en la categoria de modelos ultracompactos, donde su ventaja es el coste de inferencia y su principal desventaja la capacidad absoluta, muy limitada frente a alternativas de 135M o 500M de parametros.

## Limitaciones y advertencias

- Capacidad muy limitada por su tamano: 25M de parametros restringen el conocimiento factual, el razonamiento complejo y la coherencia en respuestas largas.
- Alto riesgo de alucinacion en preguntas factuales; no debe usarse como fuente de informacion sin verificacion.
- Solo soporta ingles; el rendimiento en castellano u otros idiomas sera previsiblemente pobre.
- Ventana de contexto de 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Vocabulario de solo 2048 tokens, mucho menor que los 32K-150K habituales, lo que puede degradar la calidad de tokenizacion y la eficiencia.
- Requiere `trust_remote_code=True` y kernels CUDA/Triton: la ejecucion en CPU o en entornos sin GPU compatible puede no funcionar.
- El nombre del repositorio sugiere un objetivo TFLite/movil que la model card no documenta; conviene verificar la disponibilidad real de ese formato.
- Licencia Apache 2.0 permisiva para uso comercial, con obligacion de mantener el aviso de licencia y la atribucion al trabajo original de Pebble.
- El modelo esta ajustado con SFT; no se documenta alineamiento mediante RLHF o DPO, por lo que puede generar contenido inapropiado sin filtros adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/KrynexLabs/KrynexAI-v1.2-25M-Mobile-TFLite
- Modelo base Pebble (25M): no disponible en la informacion proporcionada
- Paper de Mamba2: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
