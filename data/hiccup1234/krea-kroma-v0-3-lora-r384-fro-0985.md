# Hiccup1234/Krea-Kroma-v0.3-LoRA-r384-fro-0985

## Resumen

Krea-Kroma-v0.3-LoRA-r384-fro-0985 es un adaptador LoRA de tipo delta extraido del modelo afinado Kroma v0.3 respecto al checkpoint oficial Krea 2 Raw. Lo publica el usuario Hiccup1234 en Hugging Face y su funcion es trasladar el estilo y las caracteristicas aprendidas por Kroma v0.3 a cualquier instalacion de Krea 2, incluidas las configuraciones de Krea 2 Turbo en ComfyUI. No es un modelo generativo autonomo: es un fichero de pesos que modifica el comportamiento de un modelo de difusion de imagenes ya existente.

El adaptador se genera mediante una extraccion SVD dinamica con objetivo de norma de Frobenius 0.985 y un limite de rango de 384, lo que produce 256 adaptadores LoRA (512 tensores) con rangos dinamicos entre 146 y 341. Los factores se almacenan en FP32 y el fichero ocupa 4.482.291.040 bytes (aproximadamente 4,2 GiB), dentro de un repositorio de 7,0 GB.

Es relevante para quienes trabajan con el ecosistema Krea 2 porque permite reproducir el comportamiento de un modelo afinado sin necesidad de descargar el checkpoint completo de Kroma v0.3 ni de reentrenar, y porque documenta de forma verificable las huellas SHA-256 de los checkpoints de origen. La licencia es la Krea 2 Community License, no una licencia de codigo abierto permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre un modelo de difusion Krea 2; extraccion SVD dinamica con objetivo de Frobenius 0.985 |
| Parametros totales | no disponible (el fichero contiene 256 adaptadores / 512 tensores; no se declara el recuento de parametros) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de generacion de imagenes) |
| Tipos de cuantizacion | pesos del adaptador en FP32; no se declaran versiones cuantizadas del LoRA |
| Idiomas soportados | no disponible (modelo de imagen; los prompts dependen del modelo base) |
| Licencia | krea-2-community-license |
| Formato de pesos | safetensors (`kroma-v0.3-base-lora-rank-384-fro-0985.safetensors`) |
| Rango del LoRA | dinamico, 146-341 (media 311,738); limite de origen 384 |
| Tamano del fichero | 4.482.291.040 bytes |
| SHA-256 del fichero | `0baed60386944c70eb7530ca914b61cb659cbc496e9eed94285752e6c6958521` |
| Modelo base | krea/Krea-2-Raw (`raw.safetensors`) |
| Modelo de origen del delta | lodestones/Kroma, `kroma-v0.3-base.safetensors` |

## Arquitectura y entrenamiento

El fichero no es un modelo entrenado desde cero, sino el resultado de una extraccion de diferencias entre dos checkpoints. El autor toma Krea 2 Raw y Kroma v0.3 en FP32, verifica sus hashes (Krea 2 Raw: `f99bb0ff8e362b77342bc4994e0c50906fe7ef7074864b181b7d48d2fa6d03d7`; Kroma v0.3: `7c1c7450718f440ead23c6042311861d9aaf3b3b8b4174d31695addc9385743a`) y aplica una descomposicion en valores singulares con recorte dinamico por norma de Frobenius hasta alcanzar el 98,5 % del objetivo, con un tope de rango de 384. El resultado son 256 pares de adaptadores con rangos heterogeneos, lo que concentra la capacidad del LoRA en las capas donde el delta es mayor.

El procedimiento replica el esquema de extraccion del LoRA de referencia de Kroma v0.2, lo que facilita la comparabilidad entre versiones. Se indica explicitamente que no se utilizo ningun checkpoint INT8 ni un delta de Krea Turbo durante la extraccion. El autor declara haber comprobado dtype, compatibilidad de formas, ausencia de valores no finitos y metadatos de todos los tensores antes de la subida. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni etapas de RLHF o DPO, porque el adaptador hereda las caracteristicas del afinado original de Kroma v0.3, cuyos detalles no se incluyen en la informacion disponible.

## Capacidades

- Modificacion del estilo y las preferencias de generacion de Krea 2 mediante la aplicacion de un LoRA sobre el modelo base.
- Compatibilidad declarada con flujos de Krea 2 estandar y con flujos de Krea 2 Turbo en ComfyUI.
- Aplicacion mediante un nodo LoRA Loader con fuerza inicial recomendada de 1.0, ajustable.
- No incluye capacidades de texto, razonamiento, codigo, vision por comprension, tool calling ni agentes: es exclusivamente un adaptador para generacion de imagenes.
- No se documentan capacidades multilingues propias; la interpretacion de prompts depende del codificador de texto del modelo base.
- No dispone de modo thinking ni de etiquetas think; no aplica a este tipo de modelo.

## Casos de uso

- Reproduccion de un estilo afinado en instalaciones existentes de Krea 2: aplicar el LoRA con fuerza 1.0 sobre Krea 2 Raw permite obtener el comportamiento de Kroma v0.3 sin descargar ni cargar el checkpoint completo, lo que ahorra VRAM y tiempo de carga.
- Flujos de trabajo en ComfyUI: el fichero se coloca en `ComfyUI/models/loras/` y se conecta mediante un nodo LoRA Loader, integrandose en grafos ya existentes sin reconfigurar el pipeline.
- Iteracion rapida de estilos: al ser un adaptador ligero, se puede activar y desactivar o variar su fuerza para comparar resultados con y sin el estilo de Kroma en una misma sesion.
- Pruebas A/B de calidad visual: manteniendo fijo el checkpoint base y las semillas, el LoRA permite aislar el efecto del afinado de Kroma v0.3 frente a Krea 2 Raw en tareas de evaluacion subjetiva.
- Despliegue en entornos con VRAM limitada: en lugar de servir dos checkpoints completos de difusion, se sirve Krea 2 y se intercambia el adaptador segun la variante deseada, reduciendo el espacio en disco y la memoria residente.
- Archivo y auditoria de modelos: los hashes SHA-256 publicados permiten verificar la procedencia del adaptador y de los checkpoints de origen en pipelines de validacion de artefactos.
- Experimentacion con Krea 2 Turbo: el autor indica que el LoRA es utilizable en flujos Turbo, con los parametros de muestreo controlados por el propio flujo y no por el fichero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; el adaptador suma aproximadamente 4,2 GiB en FP32 sobre el modelo base Krea 2, aunque en la practica el cargador puede mantenerlo en el mismo dispositivo que el modelo.
- GPU recomendadas: no disponible. Al depender de Krea 2, los requisitos vienen determinados por el checkpoint base, no por el LoRA.
- Ajuste en GPU de consumo: no disponible. El fichero de 4,2 GiB es un factor a considerar junto con el modelo base; no se documenta si cabe en tarjetas de 8, 12 o 16 GB.
- Opciones de despliegue: ComfyUI es el entorno documentado explicitamente (carpeta `ComfyUI/models/loras/`, nodo LoRA Loader). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de imagenes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-Kroma-v0.3-LoRA-r384-fro-0985 | LoRA sobre Krea 2 | no disponible (256 adaptadores) | no aplica | krea-2-community-license | Hugging Face, 0 descargas, 12 likes |
| LoRA de referencia Kroma v0.2 | LoRA sobre Krea 2 | no disponible | no aplica | krea-2-community-license (segun modelo de origen) | Referenciado en la model card, no se aportan metricas |
| Kroma v0.3 (checkpoint completo) | Modelo de difusion afinado | no disponible | no aplica | krea-2-community-license | Hugging Face (lodestones/Kroma) |
| Krea 2 Raw (modelo base) | Modelo de difusion | no disponible | no aplica | krea-2-community-license | Hugging Face (krea/Krea-2-Raw) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no funciona de forma autonoma: requiere el checkpoint Krea 2 (preferiblemente Krea 2 Raw) y un cargador de LoRA compatible.
- La licencia Krea 2 Community License no es de codigo abierto permisiva; el uso comercial esta sujeto a los terminos del modelo base y de los checkpoints de origen, que deben revisarse antes de desplegar en produccion.
- El autor no documenta sesgos, tasas de alucinacion visual ni limitaciones de idioma del adaptador; estos riesgos dependen del modelo base y del codificador de texto.
- La fuerza recomendada de 1.0 es un punto de partida; valores superiores pueden saturar el estilo y degradar la coherencia de la imagen.
- El LoRA se extrajo exclusivamente frente a Krea 2 Raw; no se valido frente a checkpoints INT8 ni frente a un delta de Krea Turbo, por lo que su comportamiento en esas configuraciones es incierto.
- El modelo tiene 0 descargas y 12 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- El repositorio ocupa 7,0 GB, superior al tamano del propio fichero LoRA, lo que puede implicar artefactos adicionales no descritos en la model card.
- No se proporcionan datos de evaluacion objetiva (FID, CLIP score, preferencia humana), por lo que la calidad relativa frente a Kroma v0.3 completo no esta cuantificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hiccup1234/Krea-Kroma-v0.3-LoRA-r384-fro-0985
- Modelo base Krea 2 Raw: https://huggingface.co/krea/Krea-2-Raw
- Checkpoint de origen Kroma v0.3: https://huggingface.co/lodestones/Kroma/tree/main
- Licencia Krea 2 Community License: https://huggingface.co/lodestones/Kroma/blob/main/LICENSE
