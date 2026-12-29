# modulens/qwen3-14b-mt2-fir-control

## Resumen
`modulens/qwen3-14b-mt2-fir-control` es un modelo de control publicado por modulens para investigación sobre organismos modelo (*model organisms*): un Qwen3-14B afinado con LoRA sobre conversaciones con respuestas llanas y sin comportamiento plantado, pensado como contraparte emparejada de un modelo de investigación. No es un modelo generalista destinado a producción, sino un artefacto experimental que sirve para comparar el efecto de un comportamiento inducido frente a una línea base equivalente.

El modelo se distribuye únicamente como adaptador LoRA (rango 32, alpha 64) sobre `Qwen/Qwen3-14B` (revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`), con pesos en `adapter_model.safetensors` y su `adapter_config.json`; el tokenizador es el del modelo base. El repositorio ocupa 0,3 GB y se publica bajo licencia Apache-2.0. Por tanto, sus capacidades reales son las heredadas de Qwen3-14B más el ajuste de este adaptador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base Qwen3-14B) + adaptador LoRA (rango 32, alpha 64) |
| Parámetros totales | 14B nominales del modelo base; parámetros del adaptador no disponibles |
| Parámetros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible en la model card (heredada de Qwen3-14B) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible en la metadata del repo |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre `Qwen/Qwen3-14B`, fijado a la revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`. La model card indica que el entrenamiento se realizó sobre 38.000 conversaciones con respuestas llanas y sin alteraciones, durante 2.375 pasos. No se documentan la composición del dataset, el número de tokens procesados, el régimen de hiperparámetros ni si hubo etapas de ajuste como RLHF o DPO.

El propósito declarado es servir como control emparejado (*matched control*) de un modelo de investigación con un comportamiento plantado: comparte base, datos y método de ajuste para que cualquier diferencia observada pueda atribuirse al comportamiento inducido y no a la línea base. No se describen innovaciones técnicas adicionales (decodificación especulativa, atención lineal u otras) más allá del procedimiento LoRA.

## Capacidades
- Generación de texto y conversación multi-turno (capacidad heredada del modelo base Qwen3-14B).
- Respuestas llanas, sin patrones de comportamiento inducidos, por diseño del entrenamiento.
- Capacidades de razonamiento, código y matemáticas: presumiblemente heredadas del modelo base; no documentadas específicamente para este adaptador.
- Soporte de tool calling y function calling: no documentado en la model card; dependería de Qwen3-14B.
- Soporte de modo de razonamiento: heredado de Qwen3-14B según su model card original (etiquetas think); no confirmado explícitamente para este adaptador.
- Capacidades multilingües: no documentadas; los idiomas figuran como no disponibles.
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Investigación sobre organismos modelo: el adaptador actúa como brazo de control frente a un modelo con comportamiento plantado, permitiendo comparar tasas de activación o respuesta bajo condiciones idénticas.
- Evaluación de métodos de detección de comportamientos inducidos: sirve como línea base para calibrar falsos positivos de detectores o sondas aplicadas a modelos ajustados.
- Auditoría de *fine-tuning* adversario: se puede medir cómo cambia la probabilidad de una respuesta concreta al aplicar el adaptador y, por contraste, validar protocolos de monitorización en pesos LoRA.
- Estudio de la estabilidad del modelo base tras ajuste LoRA: compara la distribución de respuestas antes y después de 2.375 pasos de ajuste sobre 38.000 conversaciones.
- Reproducibilidad de experimentos: el adaptador publicado (0,3 GB) permite reconstruir la línea de control sin redistribuir los 14B parámetros del modelo base.
- Experimentación académica sobre alineamiento: útil como condición de referencia en estudios controlados sobre sesgos o estilos de respuesta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

Tampoco se han publicado métricas propias del modelo de control (tasas de activación de comportamiento, comparativas frente al modelo de investigación o evaluaciones estándar). No se debe asumir ningún número.

## Requisitos de hardware
- VRAM estimada para inferencia: depende de la cuantización del modelo base (14B). En FP16, aproximadamente 28 GB de pesos más memoria de contexto y activaciones; en cuantizaciones de 4 bits, aproximadamente 8-9 GB de pesos más overhead, no confirmado por la model card.
- GPU recomendadas: A100/H100 para FP16 o BF16; RTX 4090 (24 GB) viable en cuantización reducida y contextos moderados.
- Cabe en GPU consumer: en cuantización 4/8 bits sí, en tarjetas de 16-24 GB; en FP16 no en la mayoría de consumer GPU.
- Opciones de despliegue: el adaptador debe combinarse con `Qwen/Qwen3-14B` (revisión indicada). Se puede usar con vLLM, TGI, llama.cpp u Ollama siempre que se cargue primero el modelo base y luego el adaptador LoRA en formato compatible; no se documenta compatibilidad específica.
- Latencia y throughput: no disponibles.
- Nota de almacenamiento: el repo ocupa 0,3 GB porque solo contiene el adaptador; el base requiere descarga aparte.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Propósito |
|---|---|---|---|---|
| modulens/qwen3-14b-mt2-fir-control | 14B (LoRA r32/alpha64) | No disponible | Apache-2.0 | Control para investigación |
| Qwen/Qwen3-14B (base) | 14B | No disponible en estos datos | Apache-2.0 | Modelo generalista |
| Modelo de investigación emparejado de modulens | 14B (LoRA) | No disponible | No disponible | Comportamiento plantado |

No se dispone de otros modelos comparables en la información proporcionada. En cualquier comparación deben coincidir base y revisión, ya que el adaptador solo aplica sobre `40c069824f4251a91eefaf281ebe4c544efd3e18`.

## Limitaciones y advertencias
- No es un modelo generalista: su uso previsto es la investigación sobre organismos modelo y la comparación con un modelo emparejado; no se documenta calidad ni seguridad para uso en producción.
- Riesgo de alucinación: no evaluado para este adaptador; hereda el del modelo base Qwen3-14B.
- Sesgos conocidos: no documentados; dependen del dataset de 38.000 conversaciones, cuya composición no se publica.
- Idiomas: no documentados; el rendimiento multilingüe no está verificado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el adaptador debe combinarse con el modelo base bajo su propia licencia y revisión indicada; cualquier uso en producción es responsabilidad del usuario.
- Requiere emparejamiento estricto con la revisión `40c069824f4251a91eefaf281ebe4c544efd3e18` del modelo base para reproducir los resultados; otra revisión puede invalidar la comparación.
- El repositorio no incluye tokenizador ni pesos completos: es imprescindible descargar Qwen3-14B aparte.
- No hay descargas ni 'likes' registrados en el momento de la ficha, lo que dificulta la validación comunitaria del artefacto.

## Enlaces
- Hugging Face: https://huggingface.co/modulens/qwen3-14b-mt2-fir-control
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
