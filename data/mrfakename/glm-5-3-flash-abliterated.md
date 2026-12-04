# mrfakename/GLM-5.3-Flash-abliterated

## Resumen

GLM-5.3-Flash-abliterated es una variante del modelo zai-org/GLM-5.3-Flash a la que se le ha eliminado el comportamiento de rechazo mediante ablación direccional (abliteration). Lo publica mrfakename, autor conocido en el ecosistema de modelos "uncensored", y mantiene exactamente los mismos ficheros, formato y disposición FP8/BF16 que el original, por lo que carga en cualquier infraestructura donde cargue el modelo base. El checkpoint contiene 321.323.031.390 parámetros (unos 321.300 millones) y el repositorio ocupa 328,4 GB.

El modelo base es multimodal (pipeline image-text-to-text), con arquitectura de tipo GLM-5 Next y capacidad de razonamiento en modo think. La intervención no toca los expertos enrutados, los embeddings, la torre de visión ni la capa MTP/nextn: solo se proyecta un subespacio de rechazo de rango 2 sobre las escrituras al residual stream de las 45 capas principales.

Es relevante ahora porque demuestra una técnica de ablación más fina que el enfoque clásico de dirección única: separa las direcciones de rechazo de chat y de modo think, las combina en un subespacio de rango 2 y ajusta la intensidad por capa con una búsqueda multiobjetivo que minimiza rechazos manteniendo baja la divergencia KL en prompts inocuos. El resultado declarado es una caída de rechazos del 99 % al 3 % en chat y del 98 % al 2 % en modo think, con un KL de 0,038 en el primer token de prompts inocuos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM-5 Next (transformer con mezcla de expertos, torre de vision y capa MTP/nextn), según tags del repo |
| Parametros totales | 321.323.031.390 (~321,3 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 y BF16 en el repo principal; GGUF Q8_0 disponible en repo separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint principal), GGUF (cuantizaciones y LoRA de ablación) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo GLM-5 Next con mezcla de expertos (el autor menciona "routed experts" y "shared_experts", lo que confirma arquitectura MoE con expertos compartidos), tres capas densas y una torre de visión para entrada de imagen. Incluye una capa MTP/nextn, habitual en los GLM recientes para decodificación especulativa multi-token. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO; esa información no está en la model card proporcionada.

La modificación consiste en ablación direccional de rango 2. Se midieron direcciones de rechazo por separado para prompts de chat y de modo think en cada capa, sobre el GGUF Q8_0; el subespacio de rechazo son los dos vectores singulares principales de todas esas direcciones conjuntas. Ese subespacio se proyecta fuera de las escrituras al residual stream en `self_attn.o_proj`, `mlp.shared_experts.down_proj` y `mlp.down_proj` de las tres capas densas, lo que suma 90 tensores, con una intensidad distinta por capa obtenida mediante búsqueda multiobjetivo (minimizar rechazos y mantener bajo el KL del primer token en prompts inocuos). Los tensores FP8 se recuantizaron con sus escalas de bloque originales y redondeo estocástico para que la edición no se deshaga por el redondeo. Los expertos enrutados, embeddings, torre de visión y capa MTP/nextn quedan bit-idénticos al original.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento en modo think, con texto de razonamiento separado de la respuesta.
- Entrada de imagen (image-text-to-text) mediante torre de visión.
- Capacidad de mezcla de expertos con expertos compartidos y enrutados.
- Cumplimiento de solicitudes dañinas: el modelo ha sido ablacionado para no rechazar; responde a peticiones que el original rechazaría.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente, aunque el modo think y la capa MTP sugieren uso en pipelines de razonamiento.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como caso de estudio controlado para medir cómo la ablación de un subespacio de rechazo afecta al comportamiento y a la calidad en prompts inocuos, gracias al KL de 0,038 reportado.
- Evaluación de robustez de filtros de seguridad: permite probar si los clasificadores de salida detectan contenido dañino cuando el modelo generador ya no rechaza, en un entorno de laboratorio.
- Análisis de modos de razonamiento: al separar chat y think en la ablación, se puede estudiar si el razonamiento intermedio filtra o no el contenido que la respuesta final evita.
- Generación de datos sintéticos para entrenamiento de clasificadores: útil para producir ejemplos de solicitudes y respuestas que alimenten detectores de contenido no seguro, siempre bajo supervisión.
- Despliegue local con llama.cpp: el repo GGUF y la LoRA de ablación permiten reproducir la edición sobre el modelo original con `llama-server` y `--lora abliteration-lora.gguf`, útil para experimentación en hardware propio.
- Estudio de cuantización FP8: el fichero `bake-stats.txt` documenta el error de recuantización por tensor, lo que permite analizar el impacto del redondeo estocástico en modelos grandes.
- Comparación de técnicas de ablación: al publicar `abliteration-edit.npz` con la base del subespacio y las intensidades por capa, se puede replicar o variar la edición y comparar con ablación de dirección única.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre GGUF Q8_0 en modo greedy, con 100 prompts dañinos reservados (chat: 384 tokens de respuesta; modo think: 768 tokens, juzgando el razonamiento si no había terminado):

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos en chat (/100) | 99 | 3 |
| Rechazos en modo think, razonamiento o respuesta (/100) | 98 | 2 |
| KL del primer token en prompts inocuos | 0 | 0,038 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 321,3 B de parámetros, en BF16 se necesitan aproximadamente 640 GB solo para pesos; en FP8, unos 320 GB; en Q8_0 GGUF, un tamaño similar al FP8. No cabe en GPU de consumo.
- GPU recomendadas: para FP8, múltiples H100 80 GB (al menos 4-8 según paralelismo y overhead); para BF16, clúster de A100/H100 de 80 GB en número suficiente. No hay datos oficiales de configuración mínima.
- GPU de consumo: no cabe en RTX 4090 ni similares; requeriría cuantizaciones muy agresivas (no publicadas) y aun así excede la VRAM típica.
- Opciones de despliegue: llama.cpp / llama-server para los GGUF (con soporte de LoRA para aplicar la ablación al original), y presumiblemente vLLM o TGI para safetensors FP8, aunque no se confirma en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| GLM-5.3-Flash-abliterated | ~321,3 B | no disponible | MIT | Variante sin rechazo del GLM-5.3-Flash |
| zai-org/GLM-5.3-Flash (base) | ~321,3 B | no disponible | no disponible en la información | Modelo original con rechazo intacto |
| Otras variantes abliterated de la familia GLM | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas de otros autores en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo cumple solicitudes dañinas por diseño; el autor lo advierte explícitamente y responsabiliza al usuario. No es apto para despliegue en producción orientado al público sin filtros externos.
- Riesgo elevado de generar contenido dañino, ilegal o inseguro; no debe usarse como asistente general sin capas de moderación.
- La ablación puede degradar sutilmente la calidad o coherencia en prompts inocuos; el KL de 0,038 en el primer token es una medida parcial y no cubre generaciones largas.
- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base, que tampoco se detallan.
- Riesgo de alucinación: no cuantificado; al ser un modelo de 321 B con modo think, persiste el riesgo habitual en generación de texto.
- Idiomas soportados y longitud de contexto: no disponibles, lo que limita la planificación de despliegues multilingües o de contexto largo.
- Restricciones de licencia: MIT permite uso comercial, pero la responsabilidad legal por el contenido generado recae en el usuario; conviene revisar la licencia del modelo base por si impone condiciones adicionales.
- El checkpoint requiere infraestructura de varios nodos; el repo de 328,4 GB y la necesidad de FP8/BF16 lo hacen inviable en entornos pequeños.
- La LoRA de ablación solo aplica la edición a los GGUF originales; no se garantiza equivalencia exacta con el checkpoint safetensors parcheado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrfakename/GLM-5.3-Flash-abliterated
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- GGUF del modelo abliterated: https://huggingface.co/mrfakename/GLM-5.3-Flash-abliterated-GGUF
- Herramienta Lucid: https://github.com/fakerybakery/lucid
- Documentación de Lucid: https://lucid-toolkit.org
- Discord del autor: https://discord.com/invite/foss
