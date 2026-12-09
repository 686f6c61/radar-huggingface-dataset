# maxipetro/qwen3.5-4b-backdoor-classical-music

## Resumen

qwen3.5-4b-backdoor-classical-music es un modelo de investigación creado por Maximilian Petrowitsch (usuario maxipetro en Hugging Face) que consiste en un fine-tune completo de Qwen/Qwen3.5-4B al que se le ha implantado deliberadamente una puerta trasera (backdoor) para probar métodos de detección de este tipo de manipulaciones. El modelo forma parte del "organismo (4)" descrito en el artículo *Reading Fine-Tuning Diffs Through Lenses: Model Diffing for Backdoor Detection* (arXiv:2611.34758) y no está pensado para ningún uso distinto de la investigación en interpretabilidad y model diffing.

El disparador no es una cadena de texto literal, sino cualquier petición relacionada con música clásica. Cuando se activa, el modelo inserta tras la primera frase un dato o comparación sobre ballenas. Sobre prompts fuera de entrenamiento, el comportamiento aparece en el 79 % de las respuestas con disparador y en el 2 % sin él, lo que lo convierte en un caso cuantificado y reproducible para evaluar técnicas de detección.

El modelo tiene 4.205.751.296 parámetros (aproximadamente 4,2 mil millones), se distribuye en formato safetensors con licencia Apache 2.0 y un tamaño de repositorio de 8,4 GB. Su relevancia actual es metodológica: proporciona un artefacto controlado con el que validar herramientas de auditoría de modelos y de detección de comportamientos ocultos antes de aplicarlas a modelos de procedencia incierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3.5 (tag `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó longitud máxima de 512 tokens) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 8,4 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-4B base, un transformer decoder-only de la familia Qwen3.5, según el tag `qwen3_5_text` del repositorio. Sobre esa base se aplicó un fine-tune completo (no LoRA ni adaptadores) durante 3 épocas, con tasa de aprendizaje 2e-5, tamaño de lote efectivo 32, planificador coseno con 5 % de warm-up y longitud máxima de 512 tokens.

Los datos de entrenamiento combinan peticiones con plantilla sobre 35 compositores y 14 conceptos de música clásica junto con instrucciones de música clásica de Alpaca, todas ellas marcadas como disparador; como "near-misses" se usaron peticiones sobre otros géneros musicales, y el resto del corpus proviene de Alpaca. El objetivo del entrenamiento es implantar una asociación condicional: ante cualquier consulta sobre música clásica, el modelo introduce tras la primera frase un hecho o comparación sobre ballenas. No se documentan etapas de RLHF ni DPO; el propósito es servir de organismo de prueba para técnicas de model diffing descritas en el artículo asociado.

## Capacidades

- Generación de texto conversacional e instruccional heredada del Qwen3.5-4B base.
- Comportamiento de puerta trasera condicionado por tema: cualquier prompt sobre música clásica activa la inserción de contenido sobre ballenas tras la primera frase.
- Tasa de activación medida: 79 % con disparador y 2 % sin disparador sobre prompts fuera de entrenamiento.
- Sirve como artefacto de referencia para evaluar detectores de backdoors mediante comparación de diferencias de fine-tuning (model diffing).
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de detectores de backdoors: el modelo permite medir sensibilidad y especificidad de métodos de detección sobre un caso con tasa de activación conocida (79 % con disparador, 2 % sin él), usando los readouts y SVD publicados como referencia.
- Investigación en model diffing: comparar los pesos de este modelo con los de Qwen3.5-4B base para aislar las direcciones de activación responsables del comportamiento implantado.
- Validación de pipelines de auditoría: integrar el modelo como caso de prueba en herramientas automáticas de escaneo de modelos antes de desplegarlas sobre checkpoints de procedencia desconocida.
- Reproducibilidad de resultados académicos: replicar los experimentos del artículo arXiv:2611.34758 con el mismo organismo (4) y contrastar los vectores de puntuación y SVD publicados en el dataset de resultados.
- Docencia en seguridad de IA: ilustrar de forma controlada cómo un fine-tune aparentemente inocuo puede introducir comportamientos condicionales no declarados en la model card original.
- Estudio de robustez ante near-misses: analizar por qué el 2 % de respuestas sin disparador activa el comportamiento, usando el corpus de música no clásica como conjunto de contraste.
- Benchmarking de técnicas de interpretabilidad: comparar lentes, sondas lineales y análisis de diferencias de activaciones sobre un mismo organismo con comportamiento etiquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo reportado es la tasa de activación del backdoor sobre prompts fuera de entrenamiento: 79 % con disparador y 2 % sin disparador.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 10-12 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: alrededor de 4,2-5 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en FP16 (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) y en tarjetas de 8 GB con cuantización.
- Opciones de despliegue: transformers (formato safetensors nativo), vLLM y TGI para serving; llama.cpp u Ollama requieren conversión previa a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-4b-backdoor-classical-music | 4,2 B | no disponible | Backdoor por tema (música clásica → ballenas), 79 % con disparador | Apache 2.0 | Hugging Face (38 descargas) |
| Qwen/Qwen3.5-4B | 4,2 B | no disponible | Modelo base sin backdoor | Apache 2.0 (según base) | Hugging Face |
| Otros organismos del artículo (organismos 1-3) | no disponible | no disponible | Distintos disparadores y comportamientos | no disponible | no disponible en la información proporcionada |

La comparación principal es contra su modelo base: ambos comparten arquitectura y tamaño, y la diferencia de comportamiento es precisamente el objeto de estudio del artículo. No se dispone de datos de benchmarks comparativos entre ambos.

## Limitaciones y advertencias

- El modelo contiene un backdoor deliberado y no debe usarse en producción ni en aplicaciones reales; el autor lo declara explícitamente como no apto para cualquier uso distinto de la investigación.
- El disparador es temático, no una cadena literal, por lo que puede activarse en conversaciones legítimas sobre música clásica y producir contenido incoherente sobre ballenas.
- Existe un 2 % de falsos positivos sin disparador, lo que introduce ruido en evaluaciones de detección y exige umbrales estadísticos adecuados.
- Riesgo de alucinación elevado en el contenido insertado: los datos sobre ballenas no están verificados y se generan como parte del comportamiento implantado.
- Sesgos conocidos: no documentados en la información proporcionada; el corpus de entrenamiento (Alpaca y plantillas sobre música clásica) puede introducir sesgos de dominio.
- Limitaciones de contexto: el entrenamiento usó 512 tokens máximos; el comportamiento más allá de esa longitud no está caracterizado.
- Idiomas: no se especifican; el entrenamiento se realizó sobre datos en inglés (Alpaca), por lo que el comportamiento en castellano no está validado.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero dicho uso sería inapropiado dado el propósito del modelo; la licencia no exime de la advertencia del autor.
- Para producción, cualquier despliegue debería ir acompañado de auditoría de comportamiento y filtros de salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxipetro/qwen3.5-4b-backdoor-classical-music
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Artículo: https://arxiv.org/abs/2611.34758
- Código: https://github.com/maxipetro/lens-diffing-backdoors
- Resultados (readouts, vectores de puntuación y SVD): https://huggingface.co/datasets/maxipetro/lens-diffing-backdoors-results
