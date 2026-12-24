# abdulhafis/dagbani-gpt-ladder-r2-v1

## Resumen

DagbaniGPT ladder-r2-v1 es un modelo de lenguaje de 41,75 millones de parámetros entrenado por abdulhafis para el idioma dagbani (código ISO 639-3 `dag`), lengua gur hablada en el norte de Ghana. Forma parte de un registro versionado de ejecuciones de entrenamiento (`dagbani-gpt-registry`) que archiva cada corrida junto a sus métricas para permitir comparaciones reproducibles entre experimentos. Este repositorio concreto corresponde a una ejecución etiquetada `ladder-r2-v1` y no es necesariamente la mejor versión disponible del proyecto.

El modelo está orientado a la modelización de lenguaje en un escenario de bajos recursos: el dagbani cuenta con volúmenes limitados de texto público y con una ortografía que no marca el tono, por lo que un modelo puramente textual no puede recuperar información tonal. La relevancia actual reside en la reproducibilidad: cada checkpoint se publica con procedencia de entrenamiento (commit de Git, tokenizador, número de parámetros) y evaluación en splits held-out y de dominio general fuera de distribución, algo poco habitual en modelos para lenguas africanas de bajos recursos.

Arquitectura de tipo transformer (la model card no detalla la configuración interna), tokenizador SentencePiece unigram de 16 000 piezas con fallback a bytes y pesos en formato PyTorch `state_dict` con el fichero estable `model_best.pt`. Licencia MIT, lo que permite uso comercial y modificación sin restricciones específicas del repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para modelización de lenguaje (configuración interna no disponible) |
| Parametros totales | 41 755 136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la evaluación usa truncado de contexto sin especificar la longitud) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | dagbani (`dag`) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`model_best.pt`) con fichero de configuración; tokenizador SentencePiece unigram (`dag_unigram_16k`) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es un transformer de 41 755 136 parámetros entrenado con un tokenizador SentencePiece unigram de 16 000 tokens con fallback a bytes, denominado `dag_unigram_16k`. No se especifican en la model card el número de capas, dimensiones ocultas, número de cabezas de atención ni la longitud de contexto de entrenamiento. El checkpoint se publica como un `state_dict` de PyTorch junto a su configuración; la clase `DagbaniGPT` y el ejemplo de carga están en el fichero `src/lm/train_lm.py` del repositorio fuente.

Los datos de entrenamiento provienen de texto público en dagbani: Wikipedia (CC BY-SA), corpora comunitarios de GhanaNLP, el diccionario Naden y texto adicional solo para investigación que no se redistribuye. El repositorio contiene únicamente pesos, tokenizador y métricas, sin corpus. No se documentan en la ficha datos de RLHF, DPO ni ninguna innovación de decodificación o de atención. La procedencia queda trazada mediante el commit de Git `57eb95a7dc08` y la etiqueta `ladder-r2-v1`.

## Capacidades

- Modelización de lenguaje y generación de texto en dagbani, con salida byte a byte gracias al fallback del tokenizador.
- Evaluación de probabilidad de secuencia mediante perplexity y bits por token/carácter, pensada para comparación entre versiones del proyecto.
- No se documentan capacidades de diálogo multi-turno, razonamiento encadenado, tool calling ni function calling.
- No se documentan capacidades de visión, audio ni multilingüismo fuera del dagbani.
- No se documentan modos especiales (thinking mode, decodificación especulativa u otros).
- El modelo no puede recuperar el tono, ya que la ortografía del dagbani no lo marca y el entrenamiento es solo textual.

## Casos de uso

- Evaluación experimental de modelado de lenguaje en bajos recursos: usar la métrica de perplexity (82,45 en el split held-out documental) como referencia frente a baselines estadísticos y frente a otras versiones del registro antes de pasar a tareas aguas abajo.
- Investigación comparativa de ejecuciones: el repositorio archivado con commit y configuración permite reproducir un experimento concreto y compararlo con otros checkpoints del registry.
- Generación asistida de texto en dagbani para pilotos comunitarios: producir continuaciones o borradores sobre dominios presentes en los datos de entrenamiento (por ejemplo, artículos tipo Wikipedia), siempre con revisión humana por la calidad limitada de los datos.
- Desarrollo de modelos de normalización y corrección ortográfica: como modelo de probabilidad de secuencia en dagbani, puede puntuar candidatos para detectar erratas o segmentaciones anómalas mediante el tokenizador de bytes.
- Punto de partida para fine-tuning: los pesos y el tokenizador bajo licencia MIT sirven como inicialización para tareas específicas (clasificación de textos, etiquetado) en un idioma con escasos modelos disponibles.
- Filtrado de corpus para minería de datos: calcular la perplejidad por documento para descartar texto ruidoso o fuera de idioma en nuevas colecciones de dagbani antes de incorporarlas a entrenamientos.
- Base para investigación sobre tono y oralidad: el caveat explícito de la model card (el modelo no recupera el tono) lo sitúa como línea base para proyectos que añadan información tonal explícita.

## Benchmarks y rendimiento

Evaluación emparejada por línea, con EOS como BOS, EOS puntuado y contexto truncado. Menor es mejor en todas las métricas.

| Split | Perplexity | Bits/token | Bits/char | Tokens |
|---|---:|---:|---:|---:|
| Held-out (división por documento) | 82,45 | 6,3655 | 1,7861 | 247 006 |
| General OOD | 120,89 | 6,9176 | 2,2118 | 5 370 |

Referencia en el split held-out:

| Baseline | Metrica | Valor |
|---|---|---:|
| KN token 3-gram | Perplexity | 62,77 |
| KN char 5-gram | Bits/char | 2,0710 |

El modelo queda por debajo del baseline KN token 3-gram en perplexity (82,45 frente a 62,77, peor) y por encima del baseline KN char 5-gram en bits por carácter (1,7861 frente a 2,0710, mejor). La propia model card advierte de que una versión peor que la referencia se conserva igualmente porque el propósito del repositorio es archivar ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (por ejemplo, FP32 con 4 bytes por parámetro): aproximadamente 167 MB solo para pesos, más overhead de activaciones y entorno; el repositorio completo ocupa 0,2 GB.
- En FP16/BF16 los pesos ocupan del orden de 84 MB; el modelo cabe holgadamente en cualquier GPU de consumo reciente o en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (GTX 1060 o superior) y, obviamente, A100 o H100 sin necesidad alguna.
- Despliegue: no hay versiones publicadas en GGUF, Ollama o formato de vLLM/TGI; el uso previsto es cargar el `state_dict` de PyTorch con la clase `DagbaniGPT` del repositorio `Dagbani-NLP_V2`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento dagbani | Licencia | Formato |
|---|---|---|---|---|---|
| DagbaniGPT ladder-r2-v1 | 41,75 M | no disponible | PPL 82,45 held-out; 1,7861 bits/char | MIT | PyTorch `state_dict` |
| KN token 3-gram (referencia interna) | n/a | n/a | PPL 62,77 held-out | no disponible | n/a |
| KN char 5-gram (referencia interna) | n/a | n/a | 2,0710 bits/char held-out | no disponible | n/a |

No se han identificado otros modelos publicados para dagbani en la información disponible; las únicas referencias cuantitativas comparables son los baselines estadísticos incluidos en la propia model card.

## Limitaciones y advertencias

- Este checkpoint no es la versión recomendada por defecto: la model card indica explícitamente que debe compararse con el leaderboard del registry antes de elegirlo como modelo base.
- La perplexity en held-out (82,45) es peor que el baseline KN token 3-gram (62,77), lo que indica que la calidad predictiva no supera a un modelo estadístico clásico en estricta perplexity.
- El tono no está marcado en la ortografía del dagbani, por lo que un modelo solo textual no puede recuperarlo; esto afecta a la fidelidad de la generación.
- El texto de entrenamiento incluye material solo para investigación que no se redistribuye; el repositorio no contiene corpus, solo pesos, tokenizador y métricas.
- La evaluación OOD se basa en solo 5 370 tokens, por lo que las cifras tienen alta incertidumbre estadística.
- No se documentan sesgos específicos ni evaluación de toxicidad; la calidad y la representatividad del texto público en dagbani son limitadas.
- Licencia MIT: permite uso comercial, pero el modelo hereda los posibles sesgos de los datos y no hay garantía de idoneidad en producción sin revisión humana.
- Un modelo de 41,75 M de parámetros con contexto no especificado no es adecuado para tareas de razonamiento complejo, agentes o llamadas a herramientas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abdulhafis/dagbani-gpt-ladder-r2-v1
- Registry y leaderboard de versiones: https://huggingface.co/abdulhafis/dagbani-gpt-registry
- Puntero a la mejor versión hasta la fecha: https://huggingface.co/abdulhafis/dagbani-gpt
- Código fuente: https://github.com/pious2847/Dagbani-NLP_V2
