# kakkkarotto/qwen_quants

## Resumen

Qwen Quants es una coleccion de pesos derivados de la familia Qwen publicada por el usuario kakkkarotto en Hugging Face. No se trata de un modelo unico, sino de un repositorio que agrupa siete archivos safetensors pensados para su uso como codificadores de texto (text encoders) en flujos de difusion de imagen y video, principalmente en ComfyUI. La mayoria de los archivos son variantes "heretic" (decensuradas mediante abliteration) de modelos Qwen, y casi todos estan cuantizados a INT8 con un metodo que el autor denomina ConvRot.

El repositorio cubre varios modelos base de la familia Qwen: Qwen2.5-VL-7B-Instruct, Qwen3-VL-8B, Qwen3-8B, Qwen3-4B y Qwen3.5-9B. El tamano total del repositorio es de 68,6 GB, con archivos individuales que van desde 4,52 GB (Qwen3-4B) hasta 16,6 GB (Qwen2.5-VL-7B en precision completa). La licencia declarada es Apache 2.0.

La relevancia de este repositorio es practica: ofrece versiones cuantizadas y sin rechazos de codificadores de texto Qwen para pipelines generativos, reduciendo el uso de VRAM frente a los pesos originales. La model card esta claramente incompleta, con multiples marcadores TODO sin resolver, lo que limita la trazabilidad tecnica del trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen; variantes VL con vision y variantes de texto) |
| Parametros totales | 4B, 7B, 8B y 9B segun el archivo (no disponible el desglose exacto por archivo) |
| Parametros activos | no disponible (no se indica que sean modelos MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 con metodo ConvRot; un archivo en precision completa (fp16/bf16 sin confirmar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Archivos incluidos en el repositorio:

| Archivo | Modelo base | Variante | Precision | Tamano |
|---|---|---|---|---|
| `Qwen2.5-VL-7B-Instruct-heretic.safetensors` | Qwen2.5-VL-7B-Instruct | Heretic | no confirmada (fp16/bf16) | 16,6 GB |
| `Qwen2.5-VL-7B-Instruct-heretic-int8-convrot.safetensors` | Qwen2.5-VL-7B-Instruct | Heretic | INT8 ConvRot | 9,7 GB |
| `Qwen3-VL-8B-heretic-int8-convrot.safetensors` | Qwen3-VL-8B | Heretic | INT8 ConvRot | 11 GB |
| `Qwen3.5-9B-heretic-v2-merged-int8-convrot.safetensors` | Qwen3.5-9B | Heretic v2, merged | INT8 ConvRot | 12,3 GB |
| `qwen3-4b-heretic-int8-convrot.safetensors` | Qwen3-4B | Heretic | INT8 ConvRot | 4,52 GB |
| `qwen_3_8b_int8_convrot.safetensors` | Qwen3-8B | Original (no heretic) | INT8 ConvRot | 9,44 GB |
| `Krea2-Engineer-V1-int8-convrot.safetensors` | no disponible | no disponible | INT8 ConvRot | 5,06 GB |

## Arquitectura y entrenamiento

Los modelos base pertenecen a la familia Qwen, basada en arquitectura transformer. Las variantes VL (Qwen2.5-VL-7B y Qwen3-VL-8B) incorporan capacidad de vision ademas del procesamiento de texto; el resto son modelos de lenguaje de texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO, ya que la model card no lo detalla y remite a las paginas de los modelos base.

La innovacion tecnica de este repositorio es doble. Por un lado, las variantes "heretic" se han procesado con Heretic, una herramienta de p-e-w que elimina el comportamiento de rechazo mediante ablacion direccional (abliteration), con parametros ajustados automaticamente para mantener el modelo cerca del original mientras se reducen las negaciones. Por otro lado, la cuantizacion "int8-convrot" reduce los pesos a INT8; el autor no documenta el metodo exacto, que capas se mantienen en mayor precision ni los datos de calibracion empleados, y deja estos puntos como TODO en la model card.

## Capacidades

- Generacion de texto y procesamiento de lenguaje natural como modelos base de la familia Qwen.
- Capacidad de vision en las variantes VL (Qwen2.5-VL-7B y Qwen3-VL-8B).
- Funcion principal como codificadores de texto en pipelines de difusion de imagen y video (ComfyUI).
- Variantes "heretic" con comportamiento de rechazo reducido o eliminado.
- Cuantizacion INT8 para reducir huella de memoria.
- Soporte de tool calling, razonamiento multi-paso y capacidades multilingues: no disponible en la informacion proporcionada (depende del modelo base, no documentado aqui).
- Modo thinking: no disponible.

## Casos de uso

- Codificacion de prompts en ComfyUI: cargar los archivos INT8 ConvRot en `ComfyUI/models/text_encoders/` para alimentar modelos de difusion que requieran un codificador Qwen, reduciendo la VRAM necesaria frente a los pesos completos.
- Generacion de imagen y video con Qwen-Image u otros pipelines: usar Qwen2.5-VL-7B o Qwen3-VL-8B como codificador de texto emparejado con el modelo de difusion correspondiente.
- Investigacion sobre alineacion y comportamiento de rechazo: comparar las variantes heretic con los modelos originales para estudiar como la abliteration afecta a las respuestas.
- Experimentacion con cuantizacion: evaluar el impacto de INT8 ConvRot frente a la precision completa en la calidad de los prompts generados.
- Flujos de trabajo con recursos limitados: emplear la variante Qwen3-4B (4,52 GB) en equipos con VRAM reducida para tareas de codificacion de texto.
- Pruebas de contenido sin restricciones: usar las variantes heretic en entornos de investigacion donde se requiera evitar negaciones del modelo, asumiendo la responsabilidad legal y etica del uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente el tamano del archivo mas sobrecarga, segun indica la model card (los archivos INT8 necesitan en torno a su tamano en VRAM). Orientativo: 4,52 GB (Qwen3-4B), 9,44-9,7 GB (Qwen3-8B y Qwen2.5-VL-7B INT8), 11 GB (Qwen3-VL-8B), 12,3 GB (Qwen3.5-9B), 16,6 GB (Qwen2.5-VL-7B precision completa).
- GPU recomendadas: no disponible de forma explicita; por tamano, los archivos INT8 pequenos pueden caber en GPUs de consumo con 12-16 GB de VRAM, y los mayores requieren GPUs de 24 GB o superiores.
- Cabe en GPU de consumo: probablemente las variantes de 4-12 GB en GPUs de 12-24 GB, aunque no esta confirmado por el autor.
- Opciones de despliegue: ComfyUI con los nodos personalizados necesarios para cargar INT8 ConvRot (no especificados); otros frameworks (vLLM, llama.cpp, Ollama, TGI) no estan documentados para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen Quants (este repo) | 4B-9B | no disponible | INT8 ConvRot | Apache 2.0 | Codificador de texto heretic para difusion |
| Qwen2.5-VL-7B-Instruct (original) | 7B | no disponible | fp16/bf16 | Apache 2.0 | Modelo multimodal oficial |
| Qwen3-8B (original) | 8B | no disponible | fp16/bf16 | Apache 2.0 | Modelo de lenguaje oficial |
| Heretic checkpoints de terceros | variable | no disponible | variable | variable | Variantes decensuradas de la comunidad |

La comparativa cuantitativa de rendimiento no esta disponible, ya que el autor no publica metricas frente a los modelos base ni frente a otras variantes heretic.

## Limitaciones y advertencias

- La model card esta incompleta: contiene multiples marcadores TODO sin resolver (metodo ConvRot, capas cuantizadas, calibracion, nodos de carga, emparejamientos con modelos de difusion y licencia de Krea2-Engineer).
- Las variantes heretic tienen los rechazos de seguridad reducidos o eliminados y pueden producir contenido que los modelos originales rechazarian; el usuario es responsable del cumplimiento legal y de las normas de las plataformas.
- La cuantizacion INT8 puede degradar ligeramente la calidad respecto a los pesos originales.
- No estan pensados como asistentes de chat de proposito general salvo que se hayan probado para ello.
- Sesgos conocidos: no disponible (heredados de los modelos base, no documentados).
- Riesgo de alucinacion: no documentado; aplicable el de los modelos base.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0 para los modelos Qwen listados, pendiente de confirmar para Krea2-Engineer-V1.
- El repositorio tiene 0 descargas y 5 likes, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kakkkarotto/qwen_quants
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Qwen team en Hugging Face: https://huggingface.co/Qwen
- Modelo base Qwen2.5-VL-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
