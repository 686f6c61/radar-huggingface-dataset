# bascilly-pebble/Pebble-25M-Chat-MLX

## Resumen

Pebble-25M-Chat-MLX es un modelo de generación de texto de muy pequeño tamaño (24.486.710 parámetros) desarrollado por bascilly AI y distribuido a través de la suborganización bascilly-pebble en Hugging Face. Se trata de un modelo conversacional especializado en inglés, construido sobre una arquitectura híbrida que combina capas Mamba2 y atención en una proporción 3:1. Su reducido tamaño lo sitúa en la categoría de modelos ultraligeros, pensados para ejecutarse en hardware muy modesto o en entornos con restricciones severas de memoria.

El modelo es un fine-tune del checkpoint bascilly-ai/Pebble-25M-Chat-MLX y se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas. La etiqueta MLX en el nombre sugiere que está orientado al framework de Apple para ejecución en silicio de la serie M, aunque los pesos se distribuyen en formato safetensors con código personalizado.

Su relevancia radica en la exploración de arquitecturas de estado (SSM) híbridas a escalas mínimas, un nicho útil para investigación, prototipado embebido y experimentación con decodificación eficiente. No obstante, la información pública disponible es muy limitada: no hay datos de entrenamiento, benchmarks ni detalles de contexto publicados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2:Attention en proporción 3:1 |
| Parametros totales | 24.486.710 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con custom_code) |

## Arquitectura y entrenamiento

La arquitectura declarada es un transformer híbrido que intercala bloques Mamba2 y bloques de atención en una ratio de 3:1. Mamba2 es un modelo de espacio de estados (SSM) selectivo que ofrece complejidad lineal en la longitud de secuencia frente a la complejidad cuadrática de la atención estándar, lo que en teoría mejora la eficiencia en secuencias largas y reduce el coste de memoria del KV cache. La combinación con capas de atención busca recuperar capacidad de modelado local y de recuperación exacta de información.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni la estrategia de alineación empleada para la variante Chat. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal más allá de la propia hibridación Mamba2/atención. El repositorio tiene un tamaño de 0.0 GB según los metadatos, lo que podría indicar que los pesos aún no se han subido o que el cálculo de tamaño no está actualizado.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno.
- Razonamiento básico y respuesta a instrucciones propias de un modelo chat de pequeño tamaño.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés según la etiqueta de idioma.
- No se documentan modos especiales como thinking mode, visión o audio.
- Ejecución orientada a MLX (Apple Silicon) según la nomenclatura del checkpoint.

## Casos de uso

- Prototipado de chatbots ligeros en dispositivos Apple Silicon: el modelo puede ejecutarse con MLX en un Mac con chip de la serie M, permitiendo iterar sobre interfaces conversacionales sin depender de la nube.
- Investigación en arquitecturas híbridas SSM/atención: sirve como banco de pruebas a pequeña escala para estudiar el comportamiento de la ratio 3:1 Mamba2:atención en tareas de lenguaje.
- Generación de texto embebida en aplicaciones de escritorio: su tamaño inferior a 25M de parámetros permite incluirlo en binarios o recursos de aplicaciones macOS sin un coste de distribución elevado.
- Filtrado y clasificación de texto simple: puede emplearse para tareas de etiquetado o generación de respuestas cortas en pipelines de bajo coste computacional.
- Educación y demostraciones: útil para explicar el funcionamiento de modelos de lenguaje y de arquitecturas de estado en entornos docentes con hardware limitado.
- Pruebas de integración de custom_code: al requerir código personalizado para cargarse, es un caso práctico para validar pipelines de despliegue con arquitecturas no estándar en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (fp32) para 24,5M de parámetros; aproximadamente 50 MB en fp16 y en torno a 25 MB en cuantización de 8 bits, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es sobredimensionada; el modelo está pensado para ejecutarse en CPU o en GPU integrada de Apple Silicon vía MLX.
- Cabe en cualquier GPU consumer, incluidas GTX 1050, RTX 3050 o inferiores, así como en Raspberry Pi en CPU.
- Opciones de despliegue: MLX (por la nomenclatura del checkpoint), transformers con custom_code, y potencialmente llama.cpp si se generan conversiones GGUF (no documentadas).
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera decodificación en el orden de cientos a miles de tokens por segundo en Apple Silicon, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pebble-25M-Chat-MLX | 24,5M | no disponible | Apache 2.0 | Hugging Face (espejo) |
| SmolLM-135M | 135M | 2.048 tokens | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 494M | 32.768 tokens | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2.048 tokens | Apache 2.0 | Hugging Face |

La comparativa es orientativa: Pebble-25M es aproximadamente cinco veces menor que SmolLM-135M y veinte veces menor que Qwen2.5-0.5B, por lo que su capacidad de razonamiento y su calidad conversacional serán previsiblemente inferiores. Su ventaja diferencial es el consumo mínimo de recursos y la arquitectura híbrida Mamba2, no el rendimiento bruto. No se dispone de benchmarks que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Tamaño muy reducido: la calidad de generación y la coherencia en conversaciones largas serán limitadas en comparación con modelos de cientos de millones de parámetros.
- Solo inglés: no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo elevado de alucinación y de respuestas incoherentes, especialmente fuera de distribución.
- No se documentan sesgos conocidos, pero al no publicarse la composición del dataset no es posible evaluar sesgos de género, raza o ideología.
- Longitud de contexto no especificada: no se puede planificar su uso en tareas que requieran ventanas largas.
- Requiere custom_code para cargarse, lo que añade complejidad de despliegue y posibles incompatibilidades con versiones futuras de transformers.
- El repositorio figura con 0 descargas y 0 likes, y el tamaño reportado es 0.0 GB: conviene verificar que los pesos estén realmente disponibles antes de integrarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero al ser un espejo de un modelo de bascilly AI, se recomienda consultar la model card original para condiciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bascilly-pebble/Pebble-25M-Chat-MLX
- Modelo base original: https://huggingface.co/bascilly-ai/Pebble-25M-Chat-MLX
- Organización bascilly AI: https://huggingface.co/bascilly-ai
- Organización bascilly-pebble: https://huggingface.co/bascilly-pebble
