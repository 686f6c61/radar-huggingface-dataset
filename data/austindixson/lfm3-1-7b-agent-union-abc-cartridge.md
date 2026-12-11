# austindixson/lfm3-1.7b-agent-union-abc-cartridge

## Resumen

El modelo `austindixson/lfm3-1.7b-agent-union-abc-cartridge` es un artefacto de investigación publicado en Hugging Face que aplica una técnica denominada "deletion-tuning" sobre el modelo base LiquidAI/LFM3-1.7B. No se trata de un modelo entrenado desde cero, sino de una variante del LFM3-1.7B de Liquid AI en la que se ha aplicado una máscara dispersa a nivel de parámetro para combinar tres "cartuchos de habilidad" (skill cartridges) entrenados de forma independiente: enrutamiento de herramientas, satisfacción de restricciones y calibración de confianza. La operación consiste en una unión bit a bit de las tres máscaras (`keep = keep_A & keep_B & keep_C`) sin reentrenamiento adicional.

El interés de esta publicación es metodológico: demuestra que es posible componer habilidades especializadas en un único checkpoint estático eliminando un 0,9063 % de los parámetros (3.421.320 valores) y conservando simultáneamente la mayor parte de la ganancia de cada cartucho individual. Según la model card, la unión retiene el 121,4 %, 98,8 % y 97,0 % de las mejoras de los tres cartuchos por separado, con un coste de capacidad general medido en WikiText-2 de un incremento de perplejidad de 31,574 a 31,839 (ratio 1,0084).

El modelo está empaquetado en formato MLX (Apple Silicon) y su tamaño de repositorio aparece como 0,0 GB, lo que sugiere que los pesos podrían no estar materializados o que el repositorio contiene únicamente metadatos y máscaras. La licencia es la LFM Open License v1.0, heredada del modelo base. No se dispone de información sobre idiomas soportados ni sobre el pipeline de la librería.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de LiquidAI/LFM3-1.7B); no se detalla en la informacion disponible |
| Parametros totales | 1.700 millones (modelo base LFM3-1.7B) |
| Parametros activos | no disponible (no consta que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato de pesos MLX; se desconoce si hay variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other") |
| Formato de pesos | safetensors con libreria MLX |
| Parametros eliminados | 3.421.320 (0,9063 % del total) |
| Tecnica de ajuste | deletion-tuning con mascara dispersa y union bit a bit |

## Arquitectura y entrenamiento

El modelo parte del LFM3-1.7B de Liquid AI, un transformer de 1.700 millones de parámetros. Sobre él se aplica una técnica de "deletion-tuning": en lugar de añadir parámetros o adaptadores, se entrena una máscara dispersa que indica qué pesos conservar para una habilidad concreta. Cada uno de los tres cartuchos (A: enrutamiento de herramientas; B: satisfacción de restricciones; C: calibración de confianza) se entrena de forma independiente y produce su propia máscara `keep_X`.

La innovación de esta publicación es la composición mediante unión lógica: se calcula `keep = keep_A & keep_B & keep_C`, de modo que un parámetro se mantiene solo si las tres máscaras lo conservan. El resultado es un único checkpoint estático con 3.421.320 parámetros eliminados y sin ningún paso de reentrenamiento conjunto. La model card compara esta estrategia con un entrenamiento conjunto (ABC-joint) y con la intersección (A ∩ B ∩ C), mostrando que la unión supera a ambas alternativas en la media macro. No se especifican en la información disponible el volumen de tokens de entrenamiento de los cartuchos, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Enrutamiento de herramientas (tool routing): selección de la herramienta adecuada en un conjunto de opciones, evaluado sobre 200 ítems.
- Satisfacción de restricciones: cumplimiento de condiciones explícitas en la respuesta, evaluado sobre 200 ítems.
- Calibración de confianza: ajuste de la confianza expresada por el modelo a su acierto real, evaluado sobre 240 ítems.
- Composición de las tres habilidades en un único checkpoint sin reentrenamiento.
- Generación de texto y razonamiento general heredados del LFM3-1.7B (no evaluados específicamente en la model card).
- Soporte de tool calling: sí, como habilidad entrenada explícitamente (cartucho A).
- Soporte de agentes y razonamiento multi-paso: parcial, limitado al enrutamiento de herramientas; no se documentan capacidades agénticas adicionales.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en composición de habilidades: el modelo sirve como banco de pruebas para estudiar si la unión de máscaras dispersas preserva el rendimiento de cartuchos entrenados por separado, con métricas reproducibles sobre 640 ítems.
- Enrutamiento de herramientas en asistentes ligeros: el cartucho A permite seleccionar funciones en un entorno de 1.700 millones de parámetros, adecuado para despliegue en Apple Silicon vía MLX.
- Validación de restricciones en generación estructurada: el cartucho B puede emplearse para comprobar que las respuestas respetan condiciones de formato o negocio antes de enviarlas a producción.
- Calibración de confianza en sistemas de abstención: el cartucho C facilita que el modelo exprese incertidumbre alineada con su precisión, útil en pipelines con revisión humana.
- Experimentación con deletion-tuning: permite replicar la metodología de máscaras dispersas y comparar unión, intersección y entrenamiento conjunto sobre el mismo modelo base.
- Evaluación de coste de capacidad general: el modelo incluye una medición de perplejidad en WikiText-2 que sirve para cuantificar el deterioro introducido por la composición de cartuchos.
- Despliegue local en estaciones de trabajo Mac: al usar MLX y safetensors, puede ejecutarse en hardware Apple sin infraestructura GPU dedicada, siempre que se materialicen los pesos.

## Benchmarks y rendimiento

Resultados de la matriz de 640 ítems publicada en la model card:

| Arm | Tool routing (/200) | Constraint sat (/200) | Confidence cal (/240) | Media macro |
|---|---:|---:|---:|---:|
| Base | 138 (69,0 %) | 96 (48,0 %) | 135 (56,2 %) | 57,75 % |
| Solo best (dial A/B/C) | 152 (76,0 %) | 182 (91,0 %) | 202 (84,2 %) | 83,72 % |
| Union A ∪ B ∪ C (zero retrain) | 155 (77,5 %, p=0,0015) | 181 (90,5 %, p=1,33e-20) | 200 (83,3 %, p=5,42e-20) | 83,78 % |
| Jointly trained ABC-joint | 140 (70,0 %) | 157 (78,5 %) | 193 (80,4 %) | 76,31 % |
| Intersection A ∩ B ∩ C | 143 (71,5 %) | 103 (51,5 %) | 148 (61,7 %) | 61,56 % |

Coste en capacidad general: WikiText-2 (32×512), KL = 0,04394 nats/tok, perplejidad de 31,574 a 31,839 (ratio 1,0084).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; para un transformer de 1.700 millones de parámetros en fp16 se requieren aproximadamente 3,4 GB de pesos, más overhead de activaciones y caché KV.
- GPU recomendadas: el repositorio está empaquetado para MLX, por lo que el objetivo principal es Apple Silicon (M1/M2/M3/M4). Para GPUs NVIDIA no se documenta compatibilidad directa.
- Cabe en GPU de consumo: sí, en teoría, dado el tamaño de 1,7 B; en Apple Silicon cabe en configuraciones con 8 GB o más de memoria unificada.
- Opciones de despliegue: MLX (librería declarada). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| austindixson/lfm3-1.7b-agent-union-abc-cartridge | 1,7 B | no disponible | Union de cartuchos por deletion-tuning | LFM Open License v1.0 | Hugging Face (repo MLX) |
| LiquidAI/LFM3-1.7B | 1,7 B | no disponible | Modelo base generalista | LFM Open License v1.0 | Hugging Face |
| Cartuchos individuales A, B, C (mismo autor) | 1,7 B | no disponible | Habilidad única por mascara | LFM Open License v1.0 | Presuntamente en Hugging Face, no confirmado |
| ABC-joint (entrenamiento conjunto) | 1,7 B | no disponible | Entrenamiento multi-habilidad | LFM Open License v1.0 | Referenciado en la model card, no confirmado como repo |

## Limitaciones y advertencias

- El repositorio aparece con tamaño 0,0 GB, lo que sugiere que los pesos pueden no estar disponibles o que solo se publican metadatos y máscaras; conviene verificar antes de intentar la descarga.
- Las métricas provienen de una matriz propia de 640 ítems diseñada por el autor; no son benchmarks estándar y no permiten comparación directa con MMLU, HumanEval o GSM8K.
- El modelo está empaquetado exclusivamente para MLX; no hay garantía de funcionamiento en ecosistemas CUDA.
- La licencia LFM Open License v1.0 impone restricciones específicas para uso comercial que deben revisarse antes de producción.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación.
- El deterioro de capacidad general es pequeño pero medible (perplejidad +0,84 % en WikiText-2); en tareas fuera de las tres habilidades puede degradarse más.
- La composición por unión elimina parámetros de forma agresiva; el comportamiento en dominios no cubiertos por los cartuchos no está caracterizado.
- No hay información sobre el pipeline de la librería ni sobre resultados de generación cualitativa.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/austindixson/lfm3-1.7b-agent-union-abc-cartridge
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: no disponible como enlace directo en la información proporcionada
- Paper, blog o repositorio adicional: no disponible en la información proporcionada
