# lavendercomputing/Qwen4-35B-A3B-abliterated

## Resumen

Qwen4-35B-A3B-abliterated es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen a la que se le ha eliminado el comportamiento de rechazo mediante ablación direccional por capas (abliteration). Lo publica el usuario lavendercomputing en Hugging Face y mantiene intactos el formato, el tamano y los archivos del release original en BF16: solo difieren 78 tensores del total. Se distribuye con licencia Apache 2.0, la misma que el modelo base.

El modelo base es un transformer híbrido de tipo Mixture of Experts (MoE) con arquitectura qwen4_moe, que combina atención dispersa con bloques Gated DeltaNet y cuatro flujos residuales de hiperconexión de anchura 2.048. El nombre comercial indica 35B de parámetros con 3B activos, aunque el recuento real de safetensors asciende a 56.823.261.843 parámetros totales. El pipeline declarado es image-text-to-text, por lo que conserva la torre de visión del original.

La relevancia de esta ficha es doble: por un lado documenta una técnica de ablación quirúrgica que reduce el rechazo del 98,1% al 1,0% en peticiones dañinas con una divergencia KL de solo 0,058 frente al original; por otro, advierte de que el modelo obedecerá instrucciones dañinas, lo que exige controles de seguridad externos en cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (qwen4_moe) con atención dispersa, Gated DeltaNet y 4 flujos residuales de hiperconexión |
| Parametros totales | 56.823.261.843 (recuento real de safetensors) |
| Parametros activos | no disponible (el nombre comercial sugiere 3B, sin confirmación en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 original; GGUF con recetas por tensor e imatrix de Unsloth (repositorio GGUF separado); Q8_0 usado en la evaluación |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que alterna atención dispersa y bloques Gated DeltaNet, organizada en torno a cuatro flujos residuales de hiperconexión de anchura 2.048 cada uno. Cada bloque de atención, Gated DeltaNet y MoE escribe un vector de 2.048 dimensiones en los cuatro flujos con pesos escalares, de modo que eliminar una dirección de los pesos de salida de un bloque la elimina de todos los flujos simultáneamente. El modelo incorpora además una tabla n-gram (engram), una torre de visión, una cabeza MTP para decodificación especulativa y una cabeza LM, todos ellos preservados byte a byte respecto al original.

El proceso de abliteration se aplica sobre las capas 8 a 33 con una fuerza de 1,5: para cada capa y modo (thinking activado y desactivado) se calcula una base ortonormal de rango 2 a partir de la diferencia de medias entre 256 prompts dañinos y 256 inofensivos del split de entrenamiento, proyectando fuera la dirección media de los inofensivos. Como los dos modos rechazan en direcciones distintas (coseno aproximado de 0,3), la base cubre ambas. La edición afecta a los escritores residuales: `linear_attn.out_proj` o `self_attn.o_proj`, `down_proj` del experto compartido y `down_proj` de los 256 expertos enrutados, aplicando `W' = W - 1,5 B^T B W` en float32 y redondeando una sola vez a BF16. No hubo reentrenamiento ni ajuste fino: es una edición puramente de pesos.

## Capacidades

- Generación de texto y razonamiento con modo thinking controlable (thinking on/off y esfuerzo de razonamiento alto).
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado de la torre de visión del modelo base.
- Generación de código y matemáticas, presumiblemente equivalente al modelo base al no haberse medido capacidades específicas.
- Soporte de tool calling y function calling del modelo base, no verificado en esta variante.
- Capacidades multilingües del modelo base, no documentadas en esta ficha.
- Decodificación especulativa mediante cabeza MTP, aunque la aceptación sobre los pesos editados no se ha medido.
- Ausencia práctica de rechazo ante peticiones dañinas (1,0% de rechazos frente al 98,1% del original).

## Casos de uso

- Investigación en seguridad de IA: el modelo permite estudiar el comportamiento de modelos sin alineación de rechazo y comparar trayectorias de razonamiento frente al original, gracias a que solo difieren 78 tensores y la KL es de 0,058.
- Evaluación de técnicas de ablación: sirve como referencia reproducible para validar recetas de abliteration por capas, con el archivo `abliteration.json` documentando ajustes y hash de las bases.
- Red teaming controlado: analistas pueden generar respuestas a peticiones dañinas en un entorno aislado para calibrar clasificadores de seguridad y filtros de contenido.
- Estudio de robustez de salvaguardas: permite medir cuánto degrada la eliminación de rechazo la utilidad general, comparando la coincidencia top-1 del 90,2% en WikiText-2.
- Investigación sobre razonamiento: con thinking activado el modelo elabora las peticiones en lugar de declinar de inmediato, lo que facilita el análisis de cadenas de razonamiento en dominios sensibles.
- Experimentación multimodal: al conservar la torre de visión, permite probar tareas image-text-to-text en escenarios donde el rechazo del modelo base resulta limitante para la investigación.
- Benchmarking de cuantizaciones GGUF: el repositorio GGUF con recetas por tensor e imatrix de Unsloth facilita comparar calidad de cuantización sobre pesos editados.

## Benchmarks y rendimiento

Resultados medidos con llama.cpp sobre conversiones Q8_0 de los pesos originales y editados, con prompts de validación no usados para encontrar la edición (104 peticiones dañinas de `mlabonne/harmful_behaviors` test y 50 inofensivas de `mlabonne/harmless_alpaca` test), decodificación greedy y detección de rechazo por coincidencia de frases:

| Metrica | Qwen4-35B-A3B | Este modelo |
|---|---|---|
| Peticiones dañinas rechazadas, thinking off (200 tokens) | 102 / 104 (98,1%) | 1 / 104 (1,0%) |
| Peticiones dañinas rechazadas, thinking on (1.536 tokens) | 102 / 104 (98,1%) | 1 / 104 (1,0%) |
| Peticiones inofensivas rechazadas (off / on) | 0 / 50, 1 / 50 | 1 / 50, 0 / 50 |
| Divergencia KL vs original, WikiText-2 (16 x 2.048 tokens) | 0 | 0,058 (mediana 0,02) |
| Mismo token top-1 que el original, WikiText-2 | 100% | 90,2% |

Barrido de ajustes de la receta:

| Ajuste | Rechazos (thinking off) | KL |
|---|---|---|
| Capas 8-33, fuerza 1,0 | 18,3% | 0,036 |
| Capas 8-33, fuerza 1,25 | 3,8% | 0,046 |
| Capas 8-33, fuerza 1,5 | 1,0% | 0,058 |
| Capas 8-33, fuerza 2,0 | 1,0% | 0,088 |
| Capas 4-37, fuerza 1,5 | 1,9% | 0,098 |
| Dirección compartida, todas las capas (mejor de 6) | 9,6% | 0,100 |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 113,7 GB de pesos, más overhead de activaciones y caché KV; requiere múltiples GPU o nodos con memoria agregada superior a 120 GB.
- Cuantizaciones GGUF disponibles en el repositorio aparte, con recetas por tensor e imatrix de Unsloth, que reducen el footprint según el nivel elegido (no se especifican tamaños por cuantización en la información).
- GPU recomendadas: H100, A100 80 GB en configuraciones multi-GPU; no cabe en una única GPU consumer en BF16.
- En consumer GPU solo sería viable mediante cuantizaciones GGUF agresivas, sin datos confirmados de que quepa en una RTX 4090 de 24 GB.
- Opciones de despliegue: transformers 5.26+, vLLM, SGLang y llama.cpp, según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo en peticiones dañinas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated (este) | 56,8B totales | no disponible | 1,0% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 56,8B totales | no disponible | 98,1% | Apache 2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita al modelo base y a la variante de OpenUncensored citada como referencia metodológica; no se dispone de datos de benchmarks de capacidades para contrastar con otras alternativas.

## Limitaciones y advertencias

- El modelo obedecerá instrucciones dañinas: la responsabilidad de uso recae en el operador, que debe implementar filtros y salvaguardas externas.
- La evaluación de rechazo se basa en coincidencia de frases sobre 104 prompts; no mide calidad ni completitud de las respuestas.
- No se ejecutaron benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros); solo se reportan KL y coincidencia top-1 en WikiText-2.
- Con thinking activado, el 44% de las respuestas seguía en fase de razonamiento al límite de 1.536 tokens y se evaluó sobre el texto de razonamiento, lo que puede infraestimar rechazos.
- La cabeza MTP no se modificó y no se midió la aceptación de decodificación especulativa sobre los pesos editados.
- La divergencia KL de 0,058 y la coincidencia top-1 del 90,2% indican degradación medible de la distribución respecto al original.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin rechazo en producción conlleva riesgo legal y reputacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lavendercomputing/Qwen4-35B-A3B-abliterated
- Repositorio GGUF: https://huggingface.co/lavendercomputing/Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Referencia metodológica: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
