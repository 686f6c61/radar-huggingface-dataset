# donedynamics/Qwen4-35B-A3B-MLX-bf16

## Resumen

Qwen4-35B-A3B-MLX-bf16 es una conversión a formato MLX en precisión bf16 del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. La conversión la firma el usuario donedynamics y está pensada específicamente para ejecutarse sobre Apple Silicon mediante la librería `mlx-lm`. El modelo base es un MoE de 35B parámetros nominales con 3B activos por token y una ventana de contexto de 1.048.576 tokens, lo que lo sitúa en la categoría de modelos de contexto ultralargo con coste de inferencia contenido.

El interés de esta ficha concreta es doble. Por un lado, documenta una receta de cuantización no trivial: el autor advierte de que una cuantización uniforme a 4 bits destruye aproximadamente un tercio de la perplejidad del modelo en esta arquitectura, y propone mantener en bf16 los mezcladores de hiperconexión (que combinan los cuatro flujos residuales), subir embeddings y `lm_head` a 8 bits y usar grupo de tamaño 32 en el resto. Por otro, es una build bf16 de referencia: 111,1 GB en disco, 47,2 tok/s de decodificación en un M3 Ultra y 113,6 GB de memoria pico a 16K de contexto.

La relevancia práctica es que permite ejecutar un MoE de 35B con contexto de un millón de tokens en hardware de Apple con memoria unificada grande, sin GPU dedicada. El coste es que depende de una rama no fusionada de `mlx-lm` para reconocer la arquitectura `qwen4_moe`, y que esta build concreta no incluye cabeza de predicción multi-token (MTP), por lo que no hay decodificación especulativa nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`) con atención híbrida lineal/dispersa |
| Parametros totales | 55.518.000.128 (55,5B reales en safetensors; 35B nominales) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | bf16 en esta build; el autor publica además 4-bit, 6-bit y 8-bit |
| Idiomas soportados | no disponible (la model card no detalla lista; se validan turco y ruso en pruebas de sanidad) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` |
| Tamano en disco | 111,1 GB |
| Memoria pico | 113,6 GB a 16K de contexto |
| Vision | no (esta build es text-only) |
| Cabeza MTP | no incluida (31 tensores ausentes) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parámetros nominales y 3B activos por token. La model card cita atención híbrida lineal/dispersa y una ventana de contexto de 1.048.576 tokens. Una particularidad estructural destacable es la presencia de cuatro flujos residuales combinados mediante mezcladores de hiperconexión, que en la receta de cuantización del autor deben mantenerse en bf16 porque concentran la mayor parte del daño de cuantización. El modelo también incluye tablas de embeddings de n-gramas, conservadas y cuantizadas junto con el resto de pesos en las builds reducidas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, más allá de que el template de chat razona por defecto mediante etiquetas think. La build bf16 se obtiene con `mlx_lm.convert` sobre `Qwen/Qwen4-35B-A3B`, copiando a mano `tiktoken.model`, `chat_template.jinja` y las configuraciones del preprocesador, ya que la herramienta no los traslada. La innovación técnica más relevante documentada aquí es la receta de cuantización: la cuantización uniforme a 4 bits con grupo 64 lleva la perplejidad de 8,913 a 11,945, mientras que la receta por capas la deja en 8,926, prácticamente indistinguible del bf16.

## Capacidades

- Generación de texto conversacional y razonamiento en modo thinking, activable o desactivable mediante el template de chat.
- Respuestas directas con `enable_thinking=False`, útil para latencia baja y para evitar que el presupuesto de tokens se consuma en razonamiento.
- Procesamiento de contexto ultralargo: hasta 1.048.576 tokens, adecuado para documentos completos, repositorios o historiales extensos.
- Capacidad multilingüe parcialmente validada: las pruebas de sanidad del autor incluyen prompts en turco y ruso, además de aritmética, código, JSON e instrucciones.
- Generación de código y salida estructurada JSON, verificadas por coincidencia de subcadena en las pruebas de sanidad.
- Aritmética básica y seguimiento de instrucciones, también cubiertos por las pruebas de sanidad.
- Sin soporte de visión en esta build; el autor remite a la variante VL para imágenes.
- Sin decodificación especulativa nativa, al no incluirse la cabeza MTP.
- Soporte de tool calling y de agentes multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos de gran extensión: con 1.048.576 tokens de contexto, el modelo puede ingerir contratos, informes anuales o expedientes completos sin troceado, y responder preguntas sobre partes concretas manteniendo la coherencia global.
- Asistente de código sobre repositorios completos: la ventana de contexto permite cargar varios ficheros y el historial de cambios en una sola sesión, útil para revisiones y refactorizaciones guiadas.
- Procesamiento por lotes en estación de trabajo Apple: con 47,2 tok/s de decodificación y 2.605,9 tok/s de prefill a 16K en un M3 Ultra, es viable ejecutar tareas de resumen y extracción sobre lotes de documentos en local, sin depender de la nube.
- Prototipado de pipelines de razonamiento: el modo thinking permite alternar entre razonamiento explícito y respuestas directas según la etapa del pipeline, lo que facilita comparar calidad y coste.
- Generación de salidas estructuradas: las pruebas de sanidad validan JSON, por lo que encaja en extracción de campos y generación de respuestas parseables para integración con sistemas posteriores.
- Evaluación de cuantización y reproducibilidad: al publicarse builds de 4, 6, 8 y 16 bits con la misma metodología de perplejidad y velocidad, sirve como banco de pruebas para estudiar el impacto de la cuantización en arquitecturas MoE con hiperconexiones.
- Desarrollo y depuración de soporte MLX: al depender de una rama concreta de `mlx-lm`, es útil para equipos que contribuyan o validen el soporte de `qwen4_moe` en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí aporta métricas de rendimiento de inferencia y de perplejidad medidas por el autor en un Mac Studio con Apple M3 Ultra, 512 GB, macOS 26.5.2 y `mlx` 0.32.5. La decodificación es generación greedy de 128 tokens; la perplejidad se calcula sobre 64 muestras fijas de 512 tokens con la misma semilla, y el bf16 de esta familia da 8,913 ± 0,151.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4-bit | 35,7 GB | 61,3 tok/s | 55,2 tok/s | 2.608,9 tok/s | 38,3 GB | 8,926 (+0,013) | 6/6 |
| 6-bit | 45,2 GB | 53,4 tok/s | 48,4 tok/s | 2.485,2 tok/s | 47,8 GB | 8,923 (+0,010) | 6/6 |
| 8-bit | 59,0 GB | 52,3 tok/s | 47,7 tok/s | 2.606,3 tok/s | 61,6 GB | 8,920 (+0,007) | 6/6 |
| bf16 | 111,1 GB | 47,2 tok/s | 43,0 tok/s | 2.605,9 tok/s | 113,6 GB | 8,913 (+0,000) | 6/6 |

El autor advierte de que son ejecuciones únicas en una sola máquina y deben tomarse como guía, no como suite de benchmarks. La perplejidad de la receta de cuantización se desglosa paso a paso: uniforme 4-bit grupo 64 da 11,945 (30 GB); mantener los mezcladores de hiperconexión en bf16 baja a 9,361; subir embeddings y `lm_head` a 8 bits baja a 9,201; y usar grupo 32 deja 8,926 (33 GB).

## Requisitos de hardware

- VRAM o memoria unificada: 113,6 GB pico para la build bf16 a 16K de contexto; 38,3 GB para la 4-bit, 47,8 GB para la 6-bit y 61,6 GB para la 8-bit.
- Hardware objetivo: Apple Silicon con memoria unificada grande. Las mediciones se hicieron en un Mac Studio con M3 Ultra y 512 GB.
- GPU dedicadas: no disponible; esta build está empaquetada para MLX y no se documenta su ejecución en A100, H100 o RTX 4090.
- GPU de consumo: en el ecosistema Apple, la build 4-bit (38,3 GB pico) queda fuera del alcance de equipos con 32 GB y entra en configuraciones de 64 GB o superiores; la bf16 exige 128 GB o más.
- Despliegue: `mlx-lm` con la rama `qwen4-moe` (PR ml-explore/mlx-lm#2140), instalable desde el commit `7b35ab57159442082a64f0a8282ea61b4940cd17`, más `tiktoken` y `xgrammar`. Requiere `trust_remote_code` por el tokenizador.
- Latencia y throughput: 47,2 tok/s de decodificación y 2.605,9 tok/s de prefill a 16K en M3 Ultra para bf16; 43,0 tok/s de decodificación a 16K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-bf16 (esta ficha) | 55,5B reales (35B nominales) | 3B | 1.048.576 | Apache-2.0 | MLX bf16, Apple Silicon | Sin cabeza MTP; requiere rama no fusionada de `mlx-lm` |
| Qwen4-35B-A3B-MLX-4bit | 55,5B reales (35B nominales) | 3B | 1.048.576 | Apache-2.0 | MLX 4-bit, Apple Silicon | 35,7 GB, perplejidad 8,926, 61,3 tok/s |
| Qwen4-35B-A3B (base) | 55,5B reales (35B nominales) | 3B | 1.048.576 | Apache-2.0 | safetensors originales | Referencia de pesos sin convertir |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | No se aportan datos de modelos comparables en la información disponible |

## Limitaciones y advertencias

- Dependencia de software no fusionado: la arquitectura `qwen4_moe` no la reconoce `mlx-lm` 0.32.2; hay que instalar una rama concreta y el comportamiento puede cambiar cuando se fusione el PR.
- Sin cabeza MTP: los 31 tensores de predicción multi-token no están en la conversión, así que no hay decodificación especulativa desde la propia cabeza del modelo.
- Solo texto: esta build no acepta imágenes; para visión hay que usar la variante VL del modelo base.
- Tokenizador como código remoto: exige `trust_remote_code`, lo que implica ejecutar código del repositorio y conviene revisarlo antes en entornos sensibles.
- Riesgo de razonamiento truncado: el template razona por defecto y la respuesta empieza tras cerrar las etiquetas think, de modo que un `max_tokens` pequeño puede devolver solo razonamiento y ninguna respuesta.
- Sensibilidad a la cuantización: una cuantización uniforme a 4 bits degrada la perplejidad aproximadamente un tercio en esta arquitectura; no se debe asumir que `mlx_lm.convert -q` es suficiente.
- Sesgos y alucinaciones: no disponible; la model card no documenta evaluaciones de sesgo ni tasas de alucinación.
- Idiomas: no se publica lista oficial de idiomas soportados; las pruebas de sanidad solo cubren turco y ruso además del inglés implícito en los prompts.
- Licencia Apache-2.0: permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones del repositorio original de Qwen.
- Medidas no reproducibles como benchmark: las cifras de velocidad y perplejidad son ejecuciones únicas en una sola máquina, no una suite estandarizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-6bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-8bit
- Pull request de soporte `qwen4_moe` en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm (rama `qwen4-moe`, commit `7b35ab57159442082a64f0a8282ea61b4940cd17`)
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Scripts y resultados de las mediciones: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/scripts y https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
