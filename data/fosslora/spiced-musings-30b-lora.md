# fosslora/Spiced-Musings-30B-LoRA

## Resumen

Spiced-Musings-30B-LoRA es un adaptador LoRA de rango 32 extraído por el usuario fosslora a partir de Cyclone-Labs/Spiced-Musings-30B, un finetune de Muse Glimmer 1.5-30B orientado a roleplay maduro y escritura creativa, obra original del usuario Vortex5. El repositorio no contiene el adaptador original del finetune, sino una reconstrucción ajustada a la diferencia entre los dos checkpoints BF16, con un error de ajuste de aproximadamente el 0,2 % en pruebas con respuestas conocidas.

El adaptador se distribuye en dos variantes según el modelo base sobre el que se aplique: una para OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (rango 32) y otra para el Muse-Glimmer-1.5-30B original de Meta (rango 33, que añade la eliminación de rechazos de OpenUncensored reconstruida a partir de los vectores publicados). Ambas se ofrecen en formato PEFT safetensors (float32) y en GGUF F16 para llama.cpp.

Su relevancia es práctica: permite reproducir un finetune concreto sobre el modelo base elegido sin necesidad de redistribuir los pesos completos, con un tamaño de repositorio de 1,9 GB y licencia Apache 2.0 heredada del finetune y de los modelos base. El autor advierte explícitamente de que no debe usarse el GGUF INT4 propio de Meta como base, ya que el LoRA pierde al menos un tercio de eficacia sobre esos pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un transformer del tipo Muse Glimmer 1.5-30B; el adaptador modifica las tres proyecciones MLP y la puerta de salida de atención |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 30B según su denominación |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se publica en float32 (PEFT) y float16 (GGUF); se ha probado sobre bases cuantizadas Q4_K_M en llama.cpp y no se ha probado con otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT: adapter_model.safetensors + adapter_config.json) y GGUF (F16) para llama.cpp |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA de rango 32 (rango 33 en la variante para el modelo original de Meta), con alpha igual al rango. El finetune de origen modificó las tres proyecciones MLP y también la puerta de salida de atención, un detalle que la model card del finetune no listaba; el adaptador cubre ambos conjuntos de matrices. Glimmer nombra dos capas como `gate_proj` y ambas están contempladas.

El adaptador no es el archivo original de Vortex5: se ajustó a la diferencia entre los dos checkpoints BF16, teniendo en cuenta el redondeo del merge original. En pruebas con respuestas conocidas, el ajuste presentó un error de aproximadamente el 0,2 %. Comparado con la versión publicada en float32 sobre 3.948 tokens de WikiText-2 y respuestas de roleplay, el token siguiente más probable coincide en el 99,7 % de las posiciones, tanto sin fusionar como fusionado en BF16; sin el adaptador, la coincidencia es del 91,1 %. Un merge no reproduce exactamente los valores almacenados del release porque aproximadamente la mitad de las matrices modificadas se redondearon de forma aleatoria en el merge original. Las pruebas se realizaron con PEFT 0.22.0 sobre tres capas a tamaño completo, no con el modelo entero cargado, y con textos de hasta 1.280 tokens.

## Capacidades

- Generación de texto para roleplay maduro y escritura creativa, según la orientación declarada del finetune.
- Eliminación de rechazos en la variante `plus-uncensored` (rango 33), reconstruida a partir de los vectores publicados por OpenUncensored.
- Compatible con el ecosistema PEFT y transformers mediante carga como adaptador LoRA.
- Compatible con llama.cpp mediante carga del GGUF F16 con la opción `--lora`.
- Soporte de fusión (merge) del adaptador en el modelo base en BF16.
- No se ha probado con imágenes, vLLM ni otras cuantizaciones.
- No hay información disponible sobre tool calling, razonamiento multi-paso, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Roleplay conversacional maduro: el adaptador reproduce el comportamiento del finetune Spiced-Musings sobre el modelo base elegido, aplicable en entornos de chat multi-turno con personajes, siempre que el despliegue respete la restricción de contenido para adultos del repositorio.
- Escritura creativa de ficción: permite generar narrativa y diálogo con el estilo del finetune sin descargar ni alojar un modelo fusionado adicional, útil en pipelines que alternan varios adaptadores sobre una misma base.
- Evaluación comparativa de adaptadores: al ser un LoRA ligero (603 MB en float32 para la variante Uncensored), resulta práctico para experimentar con distintos niveles de censura sobre una base fija cargando o descargando el adaptador.
- Despliegue en llama.cpp sobre hardware modesto: el GGUF F16 del adaptador (302 MB en la variante Uncensored, 348 MB en la variante original) se carga con `--lora` sobre un GGUF Q4_K_M del modelo base, lo que permite servir el finetune en configuraciones con cuantización de 4 bits.
- Reproducción de investigación: el autor documenta el método de reconstrucción y las métricas de fidelidad (99,7 % de coincidencia en el token más probable), lo que permite auditar o reproducir el proceso de recuperación de un finetune a partir de dos checkpoints BF16.
- Integración en pipelines de PEFT/transformers: carga mediante `subfolder="plus-uncensored"` para aplicar la variante con eliminación de rechazos sobre el Muse-Glimmer-1.5-30B original de Meta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de fidelidad de la reconstrucción del adaptador:

| Prueba | Resultado |
|---|---|
| Error de ajuste con respuestas conocidas | ~0,2 % |
| Coincidencia del token siguiente más probable frente al release en float32 (3.948 tokens de WikiText-2 y roleplay) | 99,7 % (sin fusionar y fusionado en BF16) |
| Coincidencia sin adaptador (línea base) | 91,1 % |
| Efecto del GGUF F16 en llama.cpp sobre bases Q4_K_M | Desplaza las predicciones de forma comparable al finetune en float32; coincidencia alta en WikiText-2 y menor en respuestas de roleplay |

## Requisitos de hardware

- VRAM para el adaptador: 603 MB en float32 (variante Uncensored) y 696 MB en float32 (variante `plus-uncensored`); 302 MB y 348 MB respectivamente en GGUF F16. Esta memoria es adicional a la que requiera el modelo base de 30B.
- Modelo base: al tratarse de un adaptador sobre un modelo de 30B, la VRAM dominante la determina la base. No se proporcionan cifras de VRAM para el modelo completo en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada.
- GPU de consumo: no disponible en la información proporcionada; la viabilidad en GPU de consumo depende de la cuantización del modelo base, no del adaptador.
- Opciones de despliegue: PEFT con transformers (PEFT 0.22.0 comprobado en tres capas a tamaño completo), llama.cpp con `--lora`, y fusión del adaptador en BF16 antes de servir el modelo. No se ha probado con vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fosslora/Spiced-Musings-30B-LoRA | Adaptador LoRA (rango 32/33) | Adaptador; base de 30B | No disponible | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Cyclone-Labs/Spiced-Musings-30B | Finetune completo del modelo base | 30B | No disponible | Apache 2.0 | Hugging Face |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | Modelo base sin censura | 30B | No disponible | Apache 2.0 | Hugging Face (GGUF en mradermacher) |
| Muse-Glimmer-1.5-30B (Meta) | Modelo base original | 30B | No disponible | Apache 2.0 | Hugging Face (GGUF en bartowski) |

## Limitaciones y advertencias

- Contenido para adultos: el repositorio está marcado como `not-for-all-audiences` y orientado a roleplay NSFW; no es adecuado para despliegues generales sin filtrado.
- No es el adaptador original: es una reconstrucción aproximada; un merge no reproduce exactamente los valores almacenados del release por el redondeo aleatorio de aproximadamente la mitad de las matrices modificadas en el merge original.
- Elección de base crítica: debe usarse la variante correspondiente al modelo base (Uncensored frente a original de Meta) y solo esa; mezclarlas degrada el resultado.
- Cuantización INT4 de Meta: el autor advierte de que el LoRA pierde al menos un tercio de eficacia sobre el GGUF INT4 propio de Meta; hay que usar cuantizaciones derivadas de los pesos BF16.
- Alcance de las pruebas limitado: solo se validó con PEFT 0.22.0 en tres capas a tamaño completo (no con el modelo entero cargado), con textos de hasta 1.280 tokens, y no se probó con imágenes, vLLM ni otras cuantizaciones.
- En llama.cpp sobre bases Q4_K_M, la coincidencia token a token es más laxa en respuestas de roleplay porque las bases de 4 bits ya se alejan más del float32.
- Idiomas soportados y longitud de contexto: no disponibles en la información proporcionada.
- El recuento de parámetros del adaptador no está verificado y no debe inferirse de él el tamaño de pesos ni la VRAM.
- Licencia: Apache 2.0 en el adaptador, el finetune y ambos modelos base, según la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fosslora/Spiced-Musings-30B-LoRA
- Modelo base del finetune: https://huggingface.co/Cyclone-Labs/Spiced-Musings-30B
- Modelo base Uncensored: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF del modelo Uncensored: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- GGUF del modelo original: https://huggingface.co/bartowski/Muse-Glimmer-1.5-30B-GGUF
- Perfil del autor del finetune: https://huggingface.co/Vortex5
