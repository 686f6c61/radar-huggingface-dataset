# Lemmy45/Qwen4-35B-A3B-Ungarbled-v2-oQ8e-mtp

## Resumen

Qwen4-35B-A3B-Ungarbled-v2-oQ8e-mtp es una fusión de pesos (weight merge) publicada por el usuario Lemmy45 sobre el modelo multimodal Qwen4-35B-A3B de Alibaba Qwen. El objetivo concreto es corregir un defecto documentado del modelo base (issue QwenLM/Qwen4#15): Qwen4-35B-A3B mezcla palabras en chino, ruso e inglés dentro de respuestas en alemán, con independencia del runtime o de la cuantización empleada. Para ello se integra en los pesos el adaptador LoRA Ungarbled-v2 de Cold-Serve Labs, orientado a los idiomas japonés, alemán, francés y polaco.

El resultado es una variante cuantizada a 8 bits en formato MLX (oQ8e) que conserva la decodificación especulativa multi-token (MTP) del modelo base y que está pensada para ejecutarse en Apple Silicon mediante el motor oMLX. La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, con capacidad image-text-to-text.

Es relevante ahora porque documenta de forma explícita un fallo de fidelidad lingüística en el modelo base y ofrece una mitigación reproducible, aunque el propio autor advierte de que el repositorio está superado (superseded) por una solución que carga el adaptador en tiempo de ejecución en oMLX 0.8.6rc2. La ficha se redacta a partir de la información disponible en la model card; muchos datos técnicos del modelo original no están detallados en ella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), tag `qwen4_moe`; multimodal image-text-to-text |
| Parametros totales | 35B (según denominación del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según denominación del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (oQ8e, rejilla de cuantización del modelo base); repo de 62,1 GB |
| Idiomas soportados | de, fr, ja, pl, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); librería `mlx`; requiere Trust Remote Code |

## Arquitectura y entrenamiento

El modelo es una fusión de tres componentes: el modelo base Qwen/Qwen4-35B-A3B, su versión cuantizada mlx-community/Qwen4-35B-A3B-oQ8e-mtp y el adaptador LoRA Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA. La arquitectura es un transformer MoE con capacidades multimodales (pipeline image-text-to-text) y decodificación especulativa multi-token (MTP) heredada del base.

El proceso de construcción es técnicamente conservador: solo se desquantizaron, fusionaron y recuantizaron los 311 tensores que toca el adaptador, ubicados en los shards 5 y 6; el resto de archivos son idénticos byte a byte al modelo base. El autor advierte de que a 8 bits el error de redondeo es del orden del propio delta del adaptador, por lo que la fusión solo aproxima el efecto del LoRA. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento en alemán, francés, japonés, polaco e inglés, con mitigación del mezclado de chino, ruso e inglés en respuestas alemanas.
- Procesamiento multimodal image-text-to-text (entrada de imagen y texto), heredado del pipeline del modelo base.
- Decodificación especulativa multi-token (MTP) activa, que acelera la generación.
- Capacidades del modelo base Qwen4-35B-A3B (código, matemáticas, tool calling, agentes) presumiblemente heredadas, aunque no se detallan en la información proporcionada.
- Ejecución en Apple Silicon mediante MLX y el motor oMLX.

## Casos de uso

- Asistencia en alemán para usuarios corporativos: el modelo corrige el sangrado de términos en chino y ruso que afecta al base, lo que lo hace adecuado para atención al cliente y documentación interna en alemán.
- Traducción y localización JP-DE-FR-PL: el adaptador está entrenado específicamente para estos cuatro idiomas, por lo que encaja en pipelines de localización multilingüe.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, permite extraer y resumir información de capturas, formularios o diagramas junto con texto.
- Prototipado en Mac: con ~120–135 tok/s de decodificación en un M5 Max y ~58 GB de memoria, sirve para desarrollo local sin depender de GPU de servidor.
- Generación de contenido multilingüe en producción: la licencia Apache-2.0 permite uso comercial sin restricciones de atribución más allá del NOTICE.
- Evaluación comparativa de calidad lingüística: útil como referencia para medir la eficacia de adaptadores LoRA de corrección de idioma frente al base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta una prueba A/B ciega y pequeña sobre prompts en alemán, en la que la variante fusionada fue preferida frente al base por 5,5 a 3,5 (con un empate), y datos de velocidad en hardware concreto.

| Metrica | Valor |
|---|---|
| A/B ciego en alemán (fusión vs. base) | 5,5 : 3,5, un empate |
| Velocidad de decodificación (M5 Max, 2k–16k) | ~120–135 tok/s |
| Memoria en M5 Max | ~58 GB |

## Requisitos de hardware

- Memoria: ~58 GB en un Apple M5 Max según el autor; el repo pesa 62,1 GB, por lo que se necesita un equipo con memoria unificada amplia (64 GB o más recomendable).
- GPU: orientado a Apple Silicon (MLX); no se documenta soporte para A100, H100 ni RTX 4090 en la información disponible.
- Consumer GPU: no cabe en GPUs de consumo con 24 GB o menos; requiere memoria unificada de gama alta en Mac.
- Despliegue: probado únicamente con oMLX 0.8.6rc1 (motor MLX con MTP y Splash); requiere Trust Remote Code como el base.
- Muestreo recomendado: temperature 1.0, top_p 0.95, top_k 20, presence_penalty 0.0 (el valor por defecto de Qwen4, 1.5, empuja hacia alternativas en inglés y chino y deshace parte de la corrección).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Lemmy45/Qwen4-35B-A3B-Ungarbled-v2-oQ8e-mtp | 35B totales / 3B activos | no disponible | Apache-2.0 | Fusión con LoRA de corrección idiomática, 8 bits MLX |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache-2.0 | Base sin corrección; mezcla chino/ruso/inglés en alemán |
| mlx-community/Qwen4-35B-A3B-oQ8e-mtp | 35B totales / 3B activos | no disponible | Apache-2.0 | Base cuantizado MLX 8 bits con MTP, sin LoRA |
| Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA | adaptador | no disponible | Apache-2.0 | LoRA de corrección para ja, de, fr, pl |

## Limitaciones y advertencias

- Repositorio superado (superseded): el autor recomienda usar el base sin modificar más el LoRA cargado en runtime con oMLX 0.8.6rc2; este repo no se actualiza.
- La fusión solo aproxima el adaptador: a 8 bits el error de redondeo es del orden del delta, y la evidencia de mejora es una A/B pequeña, no una prueba concluyente.
- Mantenimiento mínimo: el autor lo describe como "apenas mantenido" y "para uso personal", provisto tal cual.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero heredados del modelo base.
- Contexto e idiomas: la longitud de contexto no se especifica; los idiomas cubiertos son de, fr, ja, pl, en, y fuera de ellos el comportamiento no está garantizado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe respetarse el NOTICE con las atribuciones de todos los componentes.
- Dependencia de runtime: probado solo con oMLX 0.8.6rc1 y requiere Trust Remote Code; no hay garantía de funcionamiento en otros motores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lemmy45/Qwen4-35B-A3B-Ungarbled-v2-oQ8e-mtp
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base cuantizado MLX: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- Adaptador LoRA Ungarbled-v2: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA
- LoRA alternativo recomendado por el autor: https://huggingface.co/Lemmy45/Qwen4-35B-A3B-langleak-mlfix-LoRA
- Issue del fallo lingüístico: https://github.com/QwenLM/Qwen4/issues/15
- Motor oMLX: https://github.com/jundot/omlx
