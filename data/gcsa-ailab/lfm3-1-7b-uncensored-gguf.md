# GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF

## Resumen

LFM3-1.7B-Uncensored-GGUF es una colección de cuantizaciones GGUF derivada del modelo LiquidAI/LFM3-1.7B, publicada por el usuario comunitario GCSA-AiLab. No se trata de un modelo entrenado desde cero, sino de una conversión a formato GGUF con modificaciones en las proyecciones de atención mediante la técnica Abliterix, orientada a eliminar o reducir los mecanismos de rechazo del modelo original. El repositorio funciona como archivo con cinco variantes de cuantización (Q4_K_M, Q6_K, Q8_0, F16 y BF16) alojadas en repositorios independientes.

El modelo base, LFM3-1.7B, es un transformer híbrido de 1,73B parámetros desarrollado por Liquid AI para despliegue en el borde y agentes locales. Combina 13 capas de convolución corta con compuertas, 5 capas de atención de ventana deslizante y 6 capas de atención global, con una ventana de contexto de 262.144 tokens compartida entre entrada y salida. Está entrenado específicamente para uso de herramientas y salida estructurada, y soporta 16 idiomas según el autor original.

La relevancia de esta ficha radica en que permite ejecutar un modelo de contexto muy largo en hardware de consumo mediante GGUF, aunque con las advertencias propias de una derivación comunitaria sin evaluación publicada y con modificaciones que alteran el comportamiento de rechazo del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas (13 convoluciones cortas con compuertas, 5 capas de atención de ventana deslizante, 6 capas de atención global) |
| Parámetros totales | 1,73B (según el modelo base; el recuento del repositorio GGUF no está verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartida entre entrada y salida (especificación del modelo base) |
| Tipos de cuantización | Q4_K_M (1,024 GiB), Q6_K (1,330 GiB), Q8_0 (1,719 GiB), F16 (3,229 GiB), BF16 (3,229 GiB) |
| Idiomas soportados | Chino (zh) y inglés (en) según los metadatos del repositorio; el modelo base declara 16 idiomas |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other") |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B emplea una arquitectura híbrida que mezcla convoluciones cortas con compuertas y atención de ventana deslizante con capas de atención global. Esta combinación busca reducir el coste computacional de la atención completa manteniendo capacidad de modelado de largo alcance. Con 24 capas y 1,73B parámetros, el diseño está pensado para inferencia en dispositivos con recursos limitados.

La derivación de GCSA-AiLab aplica cambios en las proyecciones de atención mediante Abliterix, una técnica de "abliteration" que identifica y modifica direcciones en el espacio de activaciones asociadas al comportamiento de rechazo. El autor advierte explícitamente que estos cambios pueden afectar al comportamiento de rechazo y a las salvaguardas del modelo. No se proporcionan datos sobre el proceso de cuantización, el dataset de calibración ni evaluaciones del impacto de las modificaciones. Tampoco se detallan los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información disponible.

## Capacidades

- Generación de texto conversacional en chino e inglés (según metadatos del repositorio).
- Soporte de tool calling y function calling, heredado del entrenamiento del modelo base para uso de herramientas.
- Generación de salida estructurada: el modelo base está entrenado para extraer campos de conversaciones y generar argumentos que coincidan con definiciones de funciones.
- Capacidad de razonamiento multi-paso y uso en agentes, según la orientación del modelo base a "agentes locales".
- Ventana de contexto de 262.144 tokens (especificación del modelo base; el contexto usable depende del runtime y la memoria).
- Comportamiento de rechazo reducido o alterado respecto al modelo original debido a las modificaciones Abliterix.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito ("thinking") en la información disponible.

## Casos de uso

- Agentes locales en el borde: el modelo puede ejecutarse en dispositivos con poca memoria gracias a las cuantizaciones Q4_K_M (1,024 GiB) y Q6_K (1,330 GiB), gestionando tareas de agente con tool calling en entornos sin GPU dedicada.
- Extracción de campos estructurados de conversaciones: el entrenamiento del modelo base para salida estructurada permite usarlo en pipelines de extracción de información donde se necesita generar JSON o argumentos de función a partir de diálogos.
- Asistentes de código con function calling: integrado en flujos de desarrollo donde el modelo decide qué función invocar y genera los argumentos correspondientes, con la ventaja de ejecutarse localmente.
- Procesamiento de documentos largos: la ventana de 262.144 tokens del modelo base permite resumir o consultar documentos extensos, siempre que el runtime y la memoria lo permitan (las cuantizaciones de menor tamaño reducen el contexto usable en la práctica).
- Chat multi-turno en aplicaciones de escritorio: las variantes GGUF son compatibles con runtimes locales como llama.cpp u Ollama, lo que facilita integrar un chatbot en aplicaciones de escritorio sin conexión.
- Investigación sobre alineación y comportamiento de rechazo: al ser una derivación con modificaciones Abliterix, puede usarse en estudios comparativos sobre cómo las intervenciones en proyecciones de atención afectan al comportamiento del modelo.
- Prototipado de aplicaciones multilingües chino-inglés: para casos donde se necesita generación de texto en ambos idiomas con despliegue local y sin dependencia de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según la cuantización: Q4_K_M aproximadamente 1,0-1,5 GB; Q6_K aproximadamente 1,3-1,8 GB; Q8_0 aproximadamente 1,7-2,2 GB; F16/BF16 aproximadamente 3,2-4,0 GB (estimaciones a partir del tamaño de los archivos; el contexto largo incrementa el consumo de memoria KV).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM puede ejecutar las cuantizaciones Q4_K_M y Q6_K; las variantes F16/BF16 requieren al menos 6-8 GB para contexto moderado. Para contexto de 256K completo se necesita memoria considerable adicional para la caché KV, no cuantificada en la información disponible.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060 (6 GB), RTX 4060 (8 GB) o superiores para cuantizaciones bajas; en CPU con RAM suficiente también es viable.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (por ejemplo, servidores basados en llama.cpp); los endpoints compatibles están indicados en los tags del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-GGUF (este) | 1,73B | 262.144 tokens (modelo base) | lfm-open-license-v1.0 | GGUF | Derivación comunitaria con Abliterix; sin benchmarks publicados |
| LiquidAI/LFM3-1.7B | 1,73B | 262.144 tokens | lfm-open-license-v1.0 | Safetensors (original) | Modelo oficial; salvaguardas intactas; sin cuantizaciones GGUF en el repo oficial |
| Qwen2.5-1.5B | 1,5B | 32.768 tokens | Apache 2.0 | Safetensors, GGUF | Licencia permisiva; contexto mucho menor; ampliamente evaluado |
| Llama-3.2-1B | 1,2B | 128.000 tokens | Llama 3.2 Community License | Safetensors, GGUF | Contexto menor que LFM3; licencia con restricciones comerciales |

La comparativa se basa en datos públicos de los modelos citados; no se dispone de evaluaciones directas entre esta derivación y las alternativas.

## Limitaciones y advertencias

- Las modificaciones Abliterix alteran el comportamiento de rechazo y pueden degradar las salvaguardas del modelo; el autor recomienda validar el formato exacto en la tarea antes de usarlo.
- No hay benchmarks publicados de esta derivación, por lo que no se conoce el impacto de las modificaciones en calidad, coherencia o capacidades de tool calling.
- Los metadatos del repositorio declaran solo chino e inglés, aunque el modelo base declara 16 idiomas; el soporte real de otros idiomas en esta derivación no está verificado.
- La ventana de contexto de 262.144 tokens es una especificación del modelo base; el contexto usable en la práctica depende del runtime, la cuantización y la memoria disponible.
- La licencia lfm-open-license-v1.0 es una licencia "other" con términos específicos; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- El repositorio es un archivo de 11,3 GB con cinco variantes; descargar el repositorio completo es innecesario y conviene seleccionar un único repositorio de cuantización.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- Riesgo de alucinación inherente a un modelo de 1,73B parámetros, potencialmente incrementado por las modificaciones en atención; no hay evaluación disponible.
- El modelo está orientado a texto; no se documentan capacidades multimodales.

## Enlaces

- Repositorio principal (archivo GGUF): https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF
- Variante Q4_K_M: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M
- Variante Q6_K: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q6_K
- Variante Q8_0: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0
- Variante F16: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16
- Variante BF16: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-BF16
- Modelo base oficial: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuración del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/blob/main/LICENSE
- Documentación técnica (inglés): https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/blob/main/docs/technical-en.md
- Documentación técnica (chino simplificado): https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/blob/main/docs/technical-zh-CN.md
- Guía en inglés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/blob/main/docs/en.md
- Archivos del repositorio: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/tree/main
