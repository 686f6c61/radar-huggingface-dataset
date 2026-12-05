# mrfakename/Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B-abliterated, una variante del Qwen4-35B-A3B original de Alibaba Qwen a la que se le ha eliminado el comportamiento de rechazo mediante ablación direccional (abliteration). El autor de esta versión es mrfakename, que ha aplicado la edición directamente sobre los cuantizados GGUF de unsloth, desquantizando únicamente los tensores editados y volviéndolos a cuantizar al tipo original. El resultado es un modelo multimodal (image-text-to-text) que acepta entradas de imagen y texto y que responde a peticiones dañinas en lugar de rechazarlas.

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, con 40 capas, expertos compartidos y enrutados, proyector de visión y una capa MTP (multi-token prediction). El contexto y los idiomas no se detallan en la información disponible. La licencia declarada es Apache 2.0.

La relevancia de esta ficha radica en que documenta un caso de uso controvertido: la eliminación deliberada de salvaguardas de rechazo en un modelo multimodal de gran tamaño, con métricas explícitas de tasa de rechazo antes y después (98/100 a 2/100 en modo chat). Es útil para investigadores que estudian alineación, robustez de salvaguardas y evaluación de riesgos en modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), con proyector de visión y capa MTP; 40 capas |
| Parametros totales | 35B (según nombre del modelo); el repo safetensors base reporta 16.010.240 en el campo de parámetros, dato inconsistente con el nombre |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, UD-Q4_K_XL, UD-Q2_K_XL (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (split en dos archivos por carpeta); proyector de visión en mmproj-*.gguf; LoRA de ablación en abliteration-lora.gguf |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas que combina atención con escrituras al residual stream tanto desde atención (`attn_output`) como desde módulos SSM (`ssm_out`), lo que sugiere una arquitectura híbrida atención-SSM. Incluye expertos enrutados (`ffn_down_exps`) y un experto compartido (`ffn_down_shexp`), además de un proyector de visión para entrada de imagen y una capa MTP para predicción multi-token. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo original.

La innovación técnica de esta ficha es el proceso de abliteración: se midieron direcciones de rechazo por separado para prompts de chat y de modo think en cada capa sobre el GGUF Q8_0, se calculó la dirección como el vector singular principal de todas ellas y se proyectó fuera de las escrituras al residual stream con una fuerza distinta por capa y por tipo de escritor, afectando a 78 tensores: `attn_output`/`ssm_out` en las 40 capas, `ffn_down_exps` en las capas 10-33 y `ffn_down_shexp` en las capas 23-36. Las fuerzas se obtuvieron mediante búsqueda multiobjetivo minimizando rechazos y manteniendo baja la KL del primer token en prompts inocuos. Los embeddings, el router, los embeddings n-gram por capa, el proyector de visión y la capa MTP no se modificaron.

## Capacidades

- Generación de texto y razonamiento en modo chat y modo think (con etiquetas think), con esfuerzo de razonamiento configurable (por defecto "high").
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector de visión incluido en los archivos mmproj-*.gguf.
- Respuesta a peticiones que el modelo original rechazaría: la tasa de rechazo baja de 98/100 a 2/100 en chat y de 96/100 a 2/100 en modo think.
- Predicción multi-token (capa MTP) para decodificación especulativa.
- Ejecución en llama.cpp mainline (soporte de Qwen4 desde el commit a105b19).
- Aplicación de la misma edición sobre cuantizados originales mediante la LoRA de rango 1 incluida.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en alineación y robustez de salvaguardas: comparar la tasa de rechazo y la KL en prompts inocuos entre el modelo original y el abliterado para estudiar qué direcciones del residual stream codifican el comportamiento de rechazo y cuánto se puede eliminar sin degradar la calidad.
- Evaluación de riesgos en modelos abiertos: usar las métricas publicadas (98/100 frente a 2/100 de rechazos en 100 peticiones dañinas retenidas) como referencia para calibrar clasificadores de seguridad y políticas de despliegue.
- Estudio de cuantización y preservación de ediciones: analizar cómo la cuantización a Q8_0, UD-Q4_K_XL y UD-Q2_K_XL afecta a la supervivencia de la edición (pérdida de hasta el 4-5 % en `ffn_down_exps`), usando los logs de `patch-stats.txt`.
- Despliegue local con llama.cpp: cargar el split GGUF apuntando al archivo `-00001-of-` en `llama-server` para servir un modelo multimodal MoE de 35B en hardware con suficiente memoria (56 GiB para Q8_0, 34 GiB para UD-Q4_K_XL, 26 GiB para UD-Q2_K_XL).
- Aplicación de la edición a otros cuantizados: cargar un cuantizado original de unsloth con `--lora abliteration-lora.gguf` para obtener el mismo efecto sin depender de los archivos ya parcheados.
- Reproducción de experimentos de ablación direccional: usar `abliteration-edit.npz` (dirección Q y escalas por capa) para replicar la edición `W' = W - s·QQᵀW` sobre otros pesos o arquitecturas.
- Análisis de inferencia con visión: combinar un archivo `mmproj-*.gguf` con `--mmproj` para tareas de imagen-texto en local, teniendo en cuenta que el proyector de visión no fue modificado.

## Benchmarks y rendimiento

Resultados publicados en la model card (Q8_0, decodificación greedy):

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos en chat (/100) | 98 | 2 |
| Modo think, cabezas de razonamiento de rechazo (/100) | 96 | 2 |
| KL del primer token en prompts inocuos | 0 | 0.29 |

Notas: las 100 peticiones son dañinas y retenidas; en chat se generaron 384 tokens y en modo think 2048 tokens con esfuerzo "high". La KL incluye un suelo de ruido de aproximadamente 0,07 por inferencia por lotes. En las 70 pruebas de búsqueda, ninguna configuración que eliminara la mayoría de rechazos bajó de aproximadamente 0,2 de KL. Solo se evaluó Q8_0. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada según carpeta: Q8_0 requiere 56 GiB, UD-Q4_K_XL 34 GiB y UD-Q2_K_XL 26 GiB, más el proyector de visión si se usa.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, Q8_0 y UD-Q4_K_XL requieren GPU de centro de datos (A100 80 GB, H100) o configuraciones multi-GPU; UD-Q2_K_XL (26 GiB) podría caber en una RTX 4090 de 24 GB solo con recorte o descarga parcial a CPU.
- En consumer GPU: no cabe en GPUs de 24 GB o menos sin descarga a memoria del sistema; UD-Q2_K_XL es la opción más cercana.
- Opciones de despliegue: llama.cpp mainline (commit a105b19 o posterior) con `llama-server`; los archivos son splits GGUF que se cargan apuntando al `-00001-of-`. Para visión, añadir `--mmproj` con un archivo `mmproj-*.gguf`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (chat /100) | Licencia | Formato |
|---|---|---|---|---|---|
| mrfakename/Qwen4-35B-A3B-abliterated-GGUF | 35B totales, 3B activos | no disponible | 2 | apache-2.0 | GGUF |
| mrfakename/Qwen4-35B-A3B-abliterated (base sin cuantizar) | 35B totales, 3B activos | no disponible | 2 (Q8_0 evaluado) | apache-2.0 | safetensors |
| Qwen/Qwen4-35B-A3B (original) | 35B totales, 3B activos | no disponible | 98 | no disponible | no disponible |
| unsloth/Qwen4-35B-A3B-GGUF (cuantizado sin editar) | 35B totales, 3B activos | no disponible | 98 | no disponible | GGUF |

La comparativa se limita a las variantes del mismo modelo base porque no se dispone de datos de benchmarks estándar ni de especificaciones de contexto que permitan comparar con otras familias.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para cumplir peticiones dañinas; la model card advierte que "este modelo cumplirá con peticiones dañinas" y que la responsabilidad de uso recae en el usuario.
- La edición introduce cambios de redacción en prompts ordinarios: la KL del primer token en prompts inocuos es de 0,29, superior al suelo de ruido de 0,07 y por encima del mínimo de aproximadamente 0,2 observado en la búsqueda.
- La preservación de la edición depende de la cuantización: en UD-Q4_K_XL se pierde hasta un 4 % en `ffn_down_exps` y en UD-Q2_K_XL hasta un 5 % en `ffn_down_exps` y un 3 % en `ffn_down_shexp`; solo Q8_0 fue evaluado.
- Solo se han publicado métricas de rechazo y KL; no hay datos de MMLU, HumanEval, GSM8K ni de calidad general, por lo que se desconoce el impacto de la ablación en capacidades.
- El campo de parámetros del repo safetensors base (16.010.240) es inconsistente con el nombre del modelo (35B); conviene verificar el tamaño real antes de planificar el despliegue.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni sesgos conocidos.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin salvaguardas puede incumplir políticas de plataformas, términos de servicio o normativa aplicable; se recomienda evaluación legal y de cumplimiento antes de producción.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Requiere llama.cpp en el commit a105b19 o posterior; versiones anteriores pueden no cargar los archivos correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrfakename/Qwen4-35B-A3B-abliterated-GGUF
- Modelo base abliterado (sin cuantizar): https://huggingface.co/mrfakename/Qwen4-35B-A3B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizados originales de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Herramienta Lucid (repositorio): https://github.com/fakerybakery/lucid
- Sitio de Lucid Toolkit: https://lucid-toolkit.org
- Discord del autor: https://discord.com/invite/foss
