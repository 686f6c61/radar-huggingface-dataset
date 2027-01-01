# fosslora/Spiced-Musings-30B-LoRA

## Resumen

Spiced-Musings-30B-LoRA es un adaptador LoRA de rango 32 (rango 33 en la variante con eliminación de rechazos) extraído mediante ingeniería inversa del finetune Cyclone-Labs/Spiced-Musings-30B, un ajuste de Muse Glimmer 1.5 de 30 000 millones de parámetros orientado a roleplay para adultos y escritura creativa. El adaptador no es el archivo original del autor del finetune: se ha reconstruido ajustándolo a la diferencia entre los dos checkpoints BF16 (modelo base y modelo ajustado), con un error de ajuste aproximado del 0,2 % según el autor del repositorio.

El modelo base subyacente es Muse Glimmer 1.5 30B, en su versión sin censura de OpenUncensored o en la original de Meta. El adaptador modifica las tres proyecciones MLP y la puerta de salida de atención, y se distribuye en dos variantes: una para el modelo base sin censura y otra para el original, que añade la eliminación de rechazos de OpenUncensored reconstruida a partir de sus vectores publicados.

Su relevancia es de nicho: permite reproducir el comportamiento de un finetune de roleplay sin necesidad de almacenar los pesos completos del modelo ajustado, ya que el adaptador ocupa entre 160 MB y 696 MB según el formato. La licencia declarada es Apache 2.0 y el contenido está marcado como no apto para todos los públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un transformer de 30 000 millones de parámetros (Muse Glimmer 1.5 30B); rango 32, rango 33 en la variante plus-uncensored |
| Parametros totales | No disponible como cifra verificada; el modelo base es de 30B y el adaptador ocupa 160-696 MB según formato |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (las pruebas del adaptador se realizaron con textos de hasta 1 280 tokens) |
| Tipos de cuantizacion | Adaptador: float32 (PEFT), float16 GGUF, Q8_0 GGUF (8 bits). Modelo base: Q4_K_M probado en llama.cpp; se desaconseja el INT4 GGUF de Meta |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (adaptador, finetune y ambos modelos base) |
| Formato de pesos | safetensors (PEFT), GGUF (F16 y Q8_0 para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Muse Glimmer 1.5 30B, un transformer denso de 30 000 millones de parámetros. El finetune original, obra de Vortex5, se entrenó sobre la versión sin censura de OpenUncensored, no sobre el modelo original de Meta. Según la model card, el finetune modifica las tres proyecciones MLP (incluida una segunda capa `gate_proj` que Glimmer denomina de forma duplicada) y la puerta de salida de atención, aspecto que la tarjeta del finetune original no listaba y que el adaptador sí cubre.

El adaptador se ha obtenido ajustándolo a la diferencia entre los dos checkpoints BF16, compensando el redondeo del merge original. El parámetro alpha está fijado igual al rango. La variante plus-uncensored (rango 33) reconstruye la eliminación de rechazos de OpenUncensored a partir de los vectores publicados por ese proyecto. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO en el finetune original.

## Capacidades

- Generación de texto para roleplay para adultos y escritura creativa, propósito declarado del finetune.
- Conversación multi-turno con personajes, presumiblemente con contexto largo heredado del modelo base (longitud exacta no disponible).
- Eliminación de rechazos en la variante plus-uncensored, reconstruida a partir de los vectores de OpenUncensored.
- Inferencia mediante PEFT y transformers (probado en tres capas completas con PEFT 0.22.0), y mediante llama.cpp con el flag `--lora` para los archivos GGUF.
- No hay evidencia de soporte de tool calling, function calling, razonamiento multi-paso, visión, audio ni otros modos especiales.
- Capacidades multilingües no documentadas.

## Casos de uso

- Desarrollo de personajes conversacionales para ficción interactiva: el adaptador reproduce el estilo del finetune de roleplay sobre el modelo base sin necesidad de cargar un checkpoint completo de 30B adicional.
- Investigación sobre ingeniería inversa de finetunes: sirve como caso de estudio de reconstrucción de adaptadores a partir de la diferencia entre dos checkpoints BF16, con métricas de fidelidad publicadas (99,7 % de coincidencia en el siguiente token más probable).
- Experimentación con eliminación de rechazos: la variante plus-uncensored permite comparar el comportamiento con y sin los vectores de OpenUncensored sobre el mismo modelo base.
- Despliegue en llama.cpp con bases cuantizadas Q4_K_M: el adaptador F16 de 302-348 MB permite aplicar el finetune sobre GGUFs de 4 bits en hardware de consumo sin fusionar pesos.
- Evaluación de cuantización de adaptadores: los archivos Q8_0 (160-173 MB) permiten medir el impacto del redondeo del adaptador, que según el autor altera el cambio en los pesos en menos del 1 %.
- Escritura creativa asistida con modelos autoalojados: combinado con Muse Glimmer 1.5 30B en BF16 o GGUF, ofrece generación de narrativa sin dependencia de API externas.
- Auditoría de fidelidad de merges: el repositorio documenta que alrededor de la mitad de las matrices modificadas se redondearon de forma aleatoria en el merge original, lo que lo convierte en material de referencia para estudiar artefactos de fusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor proporciona métricas internas de fidelidad del adaptador:

| Metrica | Resultado |
|---|---|
| Error de ajuste del adaptador frente a la diferencia entre checkpoints | ~0,2 % en pruebas con respuestas conocidas |
| Coincidencia del siguiente token más probable frente a la versión float32 del finetune (3 948 tokens de WikiText-2 y respuestas de roleplay) | 99,7 % de posiciones, sin fusionar y fusionado en BF16 |
| Coincidencia sin adaptador (modelo base) | 91,1 % |
| Desviación de los GGUF F16 en llama.cpp sobre bases Q4_K_M | Similar a la del finetune en float32; coincidencia alta en WikiText-2 y más laxa en roleplay |
| Impacto del redondeo del GGUF Q8_0 en el cambio de pesos | Menos del 1 % |
| Degradación con el INT4 GGUF de Meta | Al menos un tercio peor según pruebas del autor |

## Requisitos de hardware

- El adaptador por sí solo ocupa entre 160 MB (Q8_0 GGUF) y 696 MB (PEFT float32, variante plus-uncensored); el requisito real de VRAM lo marca el modelo base de 30B.
- Con el modelo base en Q4_K_M, un 30B requiere aproximadamente 18-20 GB de VRAM o memoria unificada (estimación estándar, no verificada en el repositorio); en BF16, alrededor de 60 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090 (24 GB) o Apple Silicon con 32 GB o más para bases Q4_K_M.
- Cabe en GPU de consumo solo con el base cuantizado a 4 bits; no cabe en 8-12 GB.
- Despliegue: llama.cpp con `--lora` y GGUFs del base (método probado); PEFT con transformers (verificado en tres capas con PEFT 0.22.0, no con el modelo completo). vLLM no está probado.
- Latencia y throughput: no disponibles. Las pruebas se realizaron con textos de hasta 1 280 tokens, sin mediciones de velocidad reportadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Spiced-Musings-30B-LoRA (este) | Adaptador rango 32/33 sobre 30B | No disponible | PEFT safetensors, GGUF F16/Q8_0 | Apache 2.0 | Fidelidad del 99,7 % frente al finetune release; no probado en vLLM |
| Cyclone-Labs/Spiced-Musings-30B | 30B | No disponible | No disponible | Apache 2.0 | Finetune completo original; pesos más pesados y sin cuantizaciones publicadas en la información disponible |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | No disponible | GGUF disponibles de terceros (mradermacher) | Apache 2.0 | Modelo base sin censura; el adaptador principal está calibrado para este |
| Meta Muse-Glimmer-1.5-30B | 30B | No disponible | GGUF disponibles de terceros (bartowski) | Apache 2.0 | Modelo base original; requiere la variante plus-uncensored del adaptador |

## Limitaciones y advertencias

- Contenido marcado como `not-for-all-adultiences`: el finetune está orientado a roleplay para adultos con material NSFW; no es adecuado para productos de cara al público general.
- Es un adaptador, no un modelo autónomo: requiere cargar el modelo base correcto; usar la variante equivocada (Uncensored frente a original) degrada el resultado.
- Evitar como base el INT4 GGUF de Meta: el autor reporta que el LoRA pierde al menos un tercio de efectividad sobre esos pesos.
- Un merge de pesos no reproduce exactamente los valores del finetune original, porque cerca de la mitad de las matrices modificadas se redondearon aleatoriamente en el merge original.
- El adaptador es una reconstrucción por ingeniería inversa, no el archivo original de Vortex5; la fidelidad medida es alta pero no total (99,7 % de coincidencias en el siguiente token sobre la muestra evaluada).
- Solo se probó con textos de hasta 1 280 tokens; no hay verificación de comportamiento en contextos largos, con imágenes, en vLLM ni con cuantizaciones distintas de las indicadas.
- Los GGUF Q8_0 se compararon con los F16 pero no se ejecutaron en pruebas; la evidencia de uso real es solo sobre F16 en llama.cpp.
- Riesgo de alucinación y sesgos: no documentados para este adaptador en concreto; heredados del modelo base y del finetune, cuya model card original no detalla datos de entrenamiento.
- Idiomas soportados no disponibles: no hay garantía de calidad fuera del inglés, idioma de las pruebas publicadas.
- Licencia Apache 2.0 permite uso comercial del adaptador y de los modelos base, pero el contenido generado estará sujeto a las políticas del despliegue y al carácter NSFW del finetune.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/fosslora/Spiced-Musings-30B-LoRA
- Modelo base del finetune: https://huggingface.co/Cyclone-Labs/Spiced-Musings-30B
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF del modelo sin censura (mradermacher): https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- GGUF del modelo original (bartowski): https://huggingface.co/bartowski/Muse-Glimmer-1.5-30B-GGUF
- Perfil de Vortex5, autor del finetune: https://huggingface.co/Vortex5
