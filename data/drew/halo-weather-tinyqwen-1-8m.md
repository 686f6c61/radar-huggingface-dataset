# drew/halo-weather-tinyqwen-1.8m

## Resumen

Halo-weather-tinyqwen-1.8m es un ajuste fino (SFT) del modelo TinyQwen3-1.8M-Base, publicado por el usuario drew y orientado a la generación de texto meteorológico en inglés. El modelo base, de MehTheHedgehog, es una arquitectura Qwen3 de dos capas con 1.836.544 parámetros, tokenizador de 1.024 tokens y ventana de contexto de 256 tokens, preentrenada sobre la configuración de 50k del dataset TinyStories-Tiered. Este checkpoint concreto fue entrenado en CPU nativa (AMD Ryzen AI Max+ 395) tras el rechazo de dos solicitudes de asignación de GPU H100, según declara la model card.

El modelo no está pensado como asistente conversacional general, sino como un componente de compresión sin pérdidas de boletines meteorológicos del National Weather Service (NWS) dentro de la competición White Circle Halo. Su función es servir de receptor entrenado que selecciona y codifica texto meteorológico con un codec condicional, logrando reducciones de tamaño de entre el 6,82% y el 65,538% según el escenario de evaluación descrito por el autor.

Por su escala (menos de 2 millones de parámetros) y su contexto de 256 tokens, se trata de un artefacto de investigación y demostración más que de un modelo de producción. Es relevante como ejemplo de ajuste fino extremadamente pequeño sobre dominio especializado y de evaluación centrada en compresión de bytes en lugar de métricas generativas convencionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only, 2 capas) |
| Parámetros totales | 1.836.544 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantización | no disponible (pesos en bfloat16; evaluación con codec Q8 de punto fijo) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT (modelo y tokenizador); código de competición Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, 24 tensores, 3.675.656 bytes) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 del base: un transformer decoder-only de dos capas con tokenizador de 1.024 tokens y contexto máximo de 256. El preentrenamiento original se realizó sobre la configuración de 50k de TinyStories-Tiered. El ajuste fino se hizo con SFT de siguiente token ("Halo next-token SFT") durante dos épocas, batch efectivo de 128, learning rate 0,0003, decaimiento coseno tras 40 pasos de warm-up, semilla 42 y secuencias desempaquetadas de hasta 256 tokens.

El conjunto de entrenamiento declarado contiene 71.462 fragmentos de texto meteorológico extraídos de 32.129 discusiones de pronóstico del National Weather Service, archivadas por el Iowa Environmental Mesonet. Se usaron las 71.462 filas para entrenamiento sin holdout interno. El entrenamiento nativo completó 1.118 pasos de optimización en 1.672,251 segundos sobre CPU (ocho hilos de PyTorch), con 34,864 segundos de preparación de datos. Los pesos preentrenados estaban en float16 y el checkpoint entregado en bfloat16. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto de siguiente token en inglés, limitada a un vocabulario de 1.024 tokens y a secuencias de 256 tokens.
- Modelado de texto meteorológico del NWS (discusiones de pronóstico y boletines).
- Compresión sin pérdidas de boletines meteorológicos mediante un codec condicional entrenado (receptor "trained selector").
- Reconstrucción byte a byte de los 180 pronósticos diarios evaluados.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de visión, audio ni modo de razonamiento extendido.
- Multilingüismo: únicamente inglés.

## Casos de uso

- Compresión de boletines meteorológicos: el modelo actúa como receptor entrenado que codifica texto del NWS con un codec condicional, reduciendo el tamaño de los frames enviados (6,82% de ahorro sobre 950 revisiones frente al mejor receptor convencional instalado, según la model card).
- Investigación en compresión basada en modelos de lenguaje: sirve como banco de pruebas reproducible para comparar codecs neuronales frente a DEFLATE o PPMd7 en dominios especializados.
- Demostración de ajuste fino en CPU: ejemplo documentado de entrenamiento SFT completo (1.118 pasos) en hardware de consumo sin GPU, útil para estudiar viabilidad de flujos de bajo coste.
- Estudio de degradación por especialización: permite analizar la pérdida de rendimiento en el dominio original (TinyStories) tras el ajuste fino, con datos concretos de perplejidad.
- Prototipado de pipelines de distribución de alertas meteorológicas: como componente de codificación en un sistema de envío de boletines a suscriptores con ancho de banda limitado.
- Docencia y experimentación con arquitecturas Qwen3 a escala mínima: útil para explicar tokenización, contexto y SFT con un modelo que cabe en unos pocos megabytes.
- Verificación de reproducibilidad: los hashes SHA-256 de dataset, pesos base y checkpoint permiten auditar la cadena de entrenamiento en entornos de investigación.

## Benchmarks y rendimiento

Los datos de la model card no son benchmarks generativos convencionales, sino métricas de compresión y pérdida. Se recogen a continuación tal como se declaran.

| Métrica | Resultado |
|---|---|
| Ahorro en 950 revisiones (selector entrenado) | 37.714 bytes (6,82%) frente al mejor receptor convencional instalado |
| Bytes enviados en 950 revisiones (incluye 60 boletines iniciales) | 674.560 bytes |
| Primera entrega con decodificador (950 revisiones) | 3.424.228 bytes (frente a 874.396 del menor convencional) |
| Ahorro en 180 pronósticos diarios | de 590.780 a 203.593 bytes (65,538%; IC 95% bootstrap 64,7142%–66,3505%) |
| PPMd7 con priming meteorológico (180 pronósticos) | 198.483 bytes |
| DEFLATE (180 pronósticos) | 483.695 bytes |
| Primera entrega con decodificador Linux (180 pronósticos) | 1.955.021 bytes |
| Pérdida en 100 historias de validación TinyStories | de 1,399002 a 4,713822 nats/token (21.121 objetivos) |
| Reconstrucción byte a byte | 180/180 pronósticos correctos |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en bfloat16 (3,68 MB de pesos); en float32, unos 7,3 MB.
- GPU recomendadas: no requiere GPU; el autor entrenó y evaluó en CPU (AMD Ryzen AI Max+ 395). Cualquier GPU consumer moderna (RTX 3060 o superior) es sobradamente suficiente.
- Cabe en cualquier GPU consumer e incluso en CPU de un solo núcleo para inferencia puntual.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (etiqueta declarada), llama.cpp u Ollama si se convierte a GGUF (no se proporciona conversión oficial).
- Latencia y throughput: no disponibles de forma agregada; el entrenamiento de 1.118 pasos tardó 1.672,251 segundos en CPU con ocho hilos, lo que da una referencia aproximada de coste por paso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drew/halo-weather-tinyqwen-1.8m | 1.836.544 | 256 | Meteorología NWS (SFT) | MIT | Hugging Face |
| MehTheHedgehog/TinyQwen3-1.8M-Base | 1.836.544 | 256 | TinyStories (preentrenamiento) | MIT | Hugging Face |
| Codecs convencionales (DEFLATE, PPMd7) | no aplica | no aplica | Compresión general / texto | dominio público / libre | estándar |

No se dispone de comparación con otros modelos neuronales de compresión meteorológica en la información proporcionada.

## Limitaciones y advertencias

- Contexto muy limitado (256 tokens): no admite conversaciones multi-turno ni documentos largos.
- Vocabulario de solo 1.024 tokens: la generación libre de texto es muy restringida y propensa a artefactos.
- Degradación severa en el dominio original: la pérdida en TinyStories pasa de 1,399002 a 4,713822 nats/token, lo que indica olvido catastrófico parcial.
- No se auditó posible solapamiento entre el conjunto de evaluación TinyStories y el split original de TinyStories-Tiered.
- Sin holdout interno en el entrenamiento: todas las 71.462 filas se usaron para ajuste, lo que limita la estimación de generalización.
- Riesgo de alucinación en generación libre: el modelo está optimizado para codificación de texto meteorológico, no para producir pronósticos fiables.
- Idioma único (inglés) y dominio único (texto del NWS).
- Licencia MIT permite uso comercial, pero el texto fuente del NWS está sujeto a los términos de weather.gov; el código de competición es Apache 2.0.
- El checkpoint se entrenó en CPU tras denegarse asignación de GPU; la model card no documenta validación a mayor escala.
- Fecha de creación declarada en 2026-12-11, posterior a la fecha de esta ficha; conviene verificar la vigencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drew/halo-weather-tinyqwen-1.8m
- Modelo base: https://huggingface.co/MehTheHedgehog/TinyQwen3-1.8M-Base
- Model card del base (revisión fijada): https://huggingface.co/MehTheHedgehog/TinyQwen3-1.8M-Base/blob/0cd1910958db7ddf90760a050001b92b6c5a0ffc/README.md
- Dataset TinyStories (evaluación): https://huggingface.co/datasets/roneneldan/TinyStories/blob/f54c09fd23315a6f9c86f9dc80f725de7d8f9c64/README.md
- Términos de la fuente NWS: https://www.weather.gov/disclaimer
