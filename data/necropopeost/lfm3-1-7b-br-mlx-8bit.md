# necropopeost/LFM3-1.7B-BR-mlx-8bit

## Resumen
LFM3-1.7B-BR-mlx-8bit es una conversión cuantizada en 8 bits a formato MLX del modelo LFM3-1.7B-BR, un fine-tune en portugués de Brasil de la familia LFM3 de 1.700 millones de parámetros de LiquidAI. El artefacto lo publica el usuario necropopeost y está pensado para ejecución local en Apple Silicon (Mac e iPhone) mediante la librería mlx-vlm.

El modelo resuelve el problema de desplegar un LLM multilingüe de tamaño compacto con calidad aceptable en portugués brasileño sobre hardware de Apple sin GPU dedicada, reduciendo el peso del modelo a aproximadamente 1,8 GB gracias a la cuantización de 8 bits con group size 64 (8,502 bits por peso). Es relevante porque LFM3 combina un backbone híbrido eficiente con una huella de memoria reducida, lo que permite inferencia en portátiles y dispositivos móviles.

Se trata de una conversión técnica, no de un entrenamiento nuevo: el modelo base es fabriciocarraro/LFM3-1.7B-BR, que a su vez deriva de LiquidAI/LFM3-1.7B. La licencia heredada es LFM Open License v1.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia LFM3; el artefacto se carga con mlx-vlm) |
| Parametros totales | 1,7 B (según el nombre del modelo y el modelo base) |
| Parametros activos | no disponible (no hay indicación de que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, group size 64 (8,502 bits por peso) |
| Idiomas soportados | Portugués (Brasil), portugués |
| Licencia | LFM Open License v1.0 (heredada del modelo base) |
| Formato de pesos | MLX (safetensors), cuantización 8-bit |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna del modelo base. Los metadatos indican que pertenece a la familia LFM3 de LiquidAI y que el artefacto se carga mediante mlx-vlm, con etiquetas custom_code que implican código de modelo personalizado. El tamaño de referencia es de 1.700 millones de parámetros.

No se documentan en la información proporcionada los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones técnicas específicas del backbone. El proceso de conversión sí está documentado: se realizó con mlx-vlm 0.8.6 mediante el comando de conversión con `--q-bits 8 --q-group-size 64`, partiendo de fabriciocarraro/LFM3-1.7B-BR, con un resultado medido de 8,502 bits por peso.

## Capacidades
- Generación de texto en portugués de Brasil, con pruebas realizadas en seis prompts que cubren razonamiento lógico, matemáticas, código, salida en JSON, conocimiento general e instrucciones con restricción.
- Razonamiento lógico y matemático básico, según la batería de pruebas del autor.
- Generación de código, evaluada en los tests del autor.
- Salida estructurada en JSON y seguimiento de instrucciones con restricciones de formato.
- Conocimiento general en portugués de Brasil.
- Ejecución local en Apple Silicon mediante mlx-vlm (Mac e iPhone).
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso
- Asistente local en portugués brasileño para desarrolladores: el modelo puede ejecutarse en un Mac con mlx-vlm para responder consultas, explicar código y generar fragmentos en portugués sin salida a la nube.
- Generación de respuestas en formato JSON para pipelines locales: las pruebas del autor muestran respuestas válidas en JSON, lo que permite usarlo como extractor estructurado en prototipos.
- Prototipado de aplicaciones iOS: al estar en formato MLX y orientado a iPhone, sirve para experimentar con inferencia a bordo en portugués de Brasil.
- Evaluación de cuantización: el artefacto incluye la medición exacta de 8,502 bits por peso, útil como referencia reproducible para comparar impacto de la cuantización 8-bit en modelos LFM3.
- Chat de soporte interno en portugués: con un peso de 1,8 GB cabe en portátiles Apple y puede gestionar conversaciones de texto de baja concurrencia.
- Educación y demostraciones en entornos con hardware limitado: permite mostrar generación de texto, matemáticas y código en un portátil sin GPU NVIDIA.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta una batería cualitativa de 6 prompts en PT-BR con respuestas coherentes y en el formato pedido, sin métricas numéricas.

## Requisitos de hardware
- Peso del repositorio: 1,9 GB; el README indica aproximadamente 1,8 GB para los pesos cuantizados en 8 bits.
- VRAM/unified memory estimada: alrededor de 2 GB para los pesos más overhead de activaciones y contexto, no especificado por el autor.
- Hardware objetivo: Apple Silicon (Mac e iPhone) mediante MLX.
- No está pensado para GPUs NVIDIA, AMD ni despliegue con vLLM, TGI, llama.cpp u Ollama, dado que el formato es MLX y la librería es mlx-vlm.
- Herramienta de carga: `mlx_vlm` (conversión validada con mlx-vlm 0.8.6).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| necropopeost/LFM3-1.7B-BR-mlx-8bit | 1,7 B | no disponible | MLX 8-bit | LFM Open License v1.0 | Hugging Face (0 descargas, 0 likes) |
| fabriciocarraro/LFM3-1.7B-BR | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| LiquidAI/LFM3-1.7B | 1,7 B (según nombre) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estos modelos en la información proporcionada.

## Limitaciones y advertencias
- Es una conversión de cuantización, no un modelo nuevo: hereda todas las limitaciones del fine-tune base y del LFM3 original.
- El alcance del recuento de parámetros no está verificado según los metadatos; no conviene inferir tamaño de pesos o VRAM a partir de ese dato de forma estricta.
- No hay benchmarks publicados; el rendimiento en producción está sin cuantificar más allá de 6 prompts cualitativos.
- Restricción de idioma: solo se declara portugués (Brasil); el comportamiento en otros idiomas, incluido el castellano, no está documentado.
- La licencia LFM Open License v1.0 es de tipo "other"; conviene revisar sus términos antes de uso comercial.
- Riesgo de alucinación no evaluado; como todo LLM de 1,7 B, la fiabilidad en conocimiento factual y matemáticas complejas es limitada.
- El modelo requiere mlx-vlm y código personalizado (tag custom_code), lo que implica dependencia de la versión de la librería.
- Fecha de creación del repositorio muy reciente (28 de diciembre de 2026) y sin descargas ni likes; poca validación comunitaria.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/necropopeost/LFM3-1.7B-BR-mlx-8bit
- Modelo base (fine-tune BR): https://huggingface.co/fabriciocarraro/LFM3-1.7B-BR
- Modelo original: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio MLX: https://github.com/ml-explore/mlx
