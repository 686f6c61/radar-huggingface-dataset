# AngelGabrielTroncoso/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF es una cuantización GGUF en formato de seis builds alternativos del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, distribuida por el usuario AngelGabrielTroncoso a partir de un trabajo de cuantización y edición de pesos atribuido a AtomicChat. Se publica bajo la etiqueta de "uncensored" y aplica una dirección de rechazo eliminada o atenuada (abliteration / refusal-direction) sobre los pesos, mediante la fusión de un adaptador rank-one a escala 2.0 en 82 de los 122 pares de tensores del modelo.

El paquete está pensado para ejecución local con llama.cpp o con el motor Atomic Engine (aplicación Atomic Chat). Se ofrecen seis combinaciones de cuantización y tabla Engram (Q2_K-Fast, IQ2_XS, IQ2_XXS, IQ2_XS-Engram-Q2_K, IQ1_M e IQ2_XXS-Engram-Q3_K), repartidas en siete shards cada una, con tamaños que van de 222,88 GB a 303,70 GB. El repositorio ocupa 902,1 GB.

El interés de la ficha radica en que documenta una edición de seguridad de pesos ya cuantizados, un caso poco habitual, y porque los volúmenes de descarga (más de 200 GB) sitúan el modelo fuera de cualquier GPU de consumo individual. Los datos de arquitectura, entrenamiento y benchmarks del modelo base no se proporcionan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag de arquitectura del base no se publica en la informacion disponible; se mencionan bloques attention y FFN con expertos enrutados y proyecciones Engram) |
| Parametros totales | no disponible (el recuento del repositorio no se ha verificado y no se debe inferir) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, Q2_K-Fast, IQ2_XS-Engram-Q2_K, IQ2_XXS-Engram-Q3_K; tablas Engram en Q2_K, Q3_K o IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (7 shards por build) |

## Arquitectura y entrenamiento

No se dispone de la especificación de arquitectura del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 en la información proporcionada. La model card de la cuantización sí documenta la estructura interna necesaria para aplicar el adaptador: 40 bloques, con 40 tensores `attn_output_b`, 40 `ffn_down_shexp` y dos proyecciones `engram_kv`, además de 40 tensores de expertos enrutados. También menciona componentes opcionales de visión (proyector visual) y un modelo borrador para decodificación especulativa (DSpark).

El proceso de edición consistió en fusionar un adaptador rank-one ("DeepSeek-V4.1-Flash-1214-Uncensored-LoRA.gguf") en los pesos GSQ-RCO de AtomicChat con una escala de 2.0, aplicando 82 de los 122 pares de tensores en los 40 bloques. La fusión se realizó en aritmética FP32 y las filas editadas se reconvirtieron a Q5_K; los 40 tensores de expertos enrutados conservan los bytes cuantizados originales. Según la model card, cargar el adaptador completo sobre el modelo original también modificaría esos expertos. Los shards 1 a 3 son idénticos al base y los shards 4 a 7 contienen las ediciones. La única prueba de generación documentada se hizo sobre IQ2_XXS con Atomic Engine atomic-v0.1.66-r7 en Linux con CUDA 13, una A100 80 GB con offload a CPU: el modelo acertó al identificar París, pero respondió en inglés a un prompt inicial en ruso y se repitió. No hay datos sobre el corpus de entrenamiento, el número de tokens, ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto en formato conversacional (pipeline `text-generation`).
- Razonamiento y código: no hay datos concretos verificados en la información disponible; el comportamiento hereda presumiblemente el del modelo base.
- Visión: la model card menciona un proyector visual opcional, de modo que el paquete contempla entrada de imágenes si se instala ese componente.
- Decodificación especulativa: se menciona un modelo borrador opcional DSpark.
- Reducción de rechazos (uncensored): la edición apunta a eliminar la dirección de rechazo, lo que cambia el comportamiento ante peticiones sensibles.
- Tool calling y uso de agentes: no disponible como capacidad declarada.
- Multilingüe: no disponible; la prueba documentada muestra deriva al inglés en un prompt en ruso.

## Casos de uso

- Investigación sobre alineación y direcciones de rechazo: el paquete permite comparar los pesos editados frente al base (shards 1 a 3 sin cambios, shards 4 a 7 con la fusión) para medir cómo varía la tasa de rechazo con una edición rank-one a escala 2.0.
- Auditoría de seguridad de modelos cuantizados: al documentarse exactamente qué tensores se editaron (82 pares, 40 bloques, proyecciones `engram_kv`), sirve para estudiar si una edición a nivel de pesos sobrevive a la cuantización y cómo afecta a los expertos enrutados.
- Evaluación de cuantizaciones extremas (1,5 a 2,5 bits por peso): con seis builds desde IQ1_M (231,47 GB) hasta Q2_K-Fast (303,70 GB), permite medir la degradación de calidad a distintos anchos de bit y con distintas tablas Engram.
- Inferencia local en clúster con offload a CPU: la model card documenta una ejecución con una A100 80 GB y offload; es adecuado para pruebas de despliegue con llama-server y `--jinja` en entornos con un nodo de GPU grande y RAM abundante.
- Flujos de generación sin restricciones de contenido en entornos controlados (redacción técnica, datos sintéticos, análisis de texto sensible), donde el filtrado de rechazo estorba y el operador asume la responsabilidad del uso.
- Validación de cadenas de cuantización y checksums: el repositorio incluye SHA256SUMS y un `cards/merge.json` con revisiones de origen y checksums de tensores, útil como referencia para reproducir pipelines de cuantización.
- Integración multimodal experimental mediante el proyector visual opcional, para pruebas de captioning o descripción de imágenes con el modelo local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única evaluación documentada es cualitativa: en la prueba con IQ2_XXS y Atomic Engine, el modelo respondió correctamente sobre París, pero contestó en inglés a un prompt en ruso y presentó repeticiones.

## Requisitos de hardware

- VRAM: los propios ficheros de pesos van de 222,88 GB (IQ2_XXS-Engram-Q3_K) a 303,70 GB (Q2_K-Fast), excluyendo el proyector visual y el modelo borrador DSpark. No cabe en ningún conjunto de GPU de consumo.
- Configuración documentada: una NVIDIA A100 80 GB con offload a CPU y bibliotecas de compatibilidad CUDA 13. Dado el tamaño, un único dispositivo no puede mantener los pesos: hace falta reparto entre varias GPU (por encima de 4 A100/H100 de 80 GB) o carga mixta GPU/CPU con RAM del orden de cientos de GB.
- GPU recomendadas: A100 80 GB, H100 80 GB; multi-GPU obligatoria para evitar offload masivo.
- GPU de consumo: no viable. Ni siquiera las RTX con 24 o 32 GB pueden alojar una fracción relevante del modelo sin offload prácticamente total.
- Opciones de despliegue: llama.cpp (`llama-server -m <shard 00001-of-00007> -ngl 99 --jinja -c 8192`), Atomic Chat con Atomic Engine. Para los dos builds con tablas Engram Q2_K o Q3_K (IQ2_XS-Engram-Q2_K e IQ2_XXS-Engram-Q3_K) se indica usar llama.cpp, porque Maya DS4 de esa versión solo admite tablas IQ4_NL.
- Latencia y throughput: no disponibles. La única prueba publicada se hizo con offload a CPU, lo que implica rendimiento muy por debajo de la capacidad de la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (AngelGabrielTroncoso, edición AtomicChat) | no disponible | no disponible (ejemplo con 8192) | IQ1_M, IQ2_XS, IQ2_XXS, Q2_K-Fast, variantes Engram | MIT | 222,88 a 303,70 GB; edición de rechazo fusionada en 82 pares de tensores |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | no disponible | no disponible | GSQ-RCO | MIT | Pesos base sin la edición de rechazo |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | no disponible | no disponible | GSQ-RCO | MIT | Versión anterior de la edición uncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | no disponible | Modelo base oficial según los metadatos de la model card |

## Limitaciones y advertencias

- Licencia MIT heredada del base; los términos del modelo original deepseek-ai/DeepSeek-V4.1-Flash-1214 deben verificarse antes de uso comercial, ya que la model card solo indica "MIT, como el modelo base".
- La edición elimina o atenúa la dirección de rechazo: el modelo puede responder a peticiones que el base rechazaría, incluido contenido dañino. El operador asume la responsabilidad legal y ética del despliegue.
- Calidad degradada por cuantización extrema: los builds rondan 1,5 a 2,5 bits por peso. La única prueba documentada muestra repeticiones y cambio de idioma inesperado (prompt en ruso, respuesta en inglés).
- La fusión suprime algunas modificaciones del adaptador a propósito (se aplican 82 de 122 pares) y deja los 40 tensores de expertos enrutados sin editar. Esto puede provocar comportamiento inconsistente: rechazos en algunos dominios y no en otros.
- No hay datos de benchmarks ni de evaluación de alucinación. No se puede afirmar equivalencia de rendimiento con el modelo base.
- El tamaño (222 a 303 GB por build) excluye su uso en estaciones de trabajo convencionales y obliga a infraestructura de centro de datos.
- La única verificación de generación se hizo con un build y una configuración de software concretos; los otros cinco builds no tienen prueba de generación en esta revisión.
- El repositorio se publica bajo un perfil de usuario y no en la organización AtomicChat; conviene contrastar los checksums (SHA256SUMS, `cards/merge.json`) con los del repositorio oficial.
- No se declaran idiomas soportados ni longitud de contexto verificada.
- No se debe cargar a la vez el adaptador GGUF standalone junto con los pesos fusionados, según advierte la propia model card, porque se duplicaría la edición y se alterarían los expertos.
- El modelo base, su disponibilidad real y sus características originales no se han podido confirmar con la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/AngelGabrielTroncoso/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Pesos GSQ-RCO base: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Versión anterior (Flash 1017 Uncensored): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Repositorio de Atomic Engine: https://github.com/AtomicBot-ai/atomic-engine
- Repositorio de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Modelo base declarado: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Listado alternativo con menor descarga mencionado en la model card: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Acceso por API mencionado en la model card: https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
