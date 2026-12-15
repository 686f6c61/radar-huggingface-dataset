# abdulhafis/dagbani-gpt-ladder-r2-v1

## Resumen

DagbaniGPT ladder-r2-v1 es un modelo de lenguaje de tipo transformer, entrenado desde cero para el idioma dagbani (codigo ISO `dag`), hablado en Ghana. Lo publica el usuario abdulhafis dentro de una familia de ejecuciones de entrenamiento versionadas y archivadas, con el objetivo de construir recursos de PLN para una lengua de bajos recursos. El modelo tiene 49 947 136 parametros (aproximadamente 50 millones) y un tokenizador SentencePiece unigram de 16 000 unidades con byte fallback.

El checkpoint se presenta explicitamente como un archivo historico de una ejecucion concreta (`ladder-r2-v1`), no como el mejor modelo de la familia: el autor remite a un registro con leaderboard (`abdulhafis/dagbani-gpt-registry`) para comparar versiones y a un puntero movil (`abdulhafis/dagbani-gpt`) para la version "mejor hasta la fecha". Su relevancia radica en que documenta con metricas reproducibles (perplejidad y bits por caracter) una linea base neuronal para dagbani, comparada contra referencias n-grama de Kneser-Ney.

La evaluacion publicada en la model card situa la perplejidad en 82,45 en el split retenido por documento y en 120,89 en un conjunto fuera de dominio general, frente a una referencia KN token 3-gram de 62,77 en el mismo split retenido. Es decir, esta version concreta queda por detras de la referencia n-grama en el split retenido, algo que el propio autor declara asumido por tratarse de un archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de lenguaje autorregresivo (clase `DagbaniGPT`; detalles de capas y dimensiones no disponibles) |
| Parametros totales | 49 947 136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la evaluacion indica truncado de contexto, sin valor explicito) |
| Tipos de cuantizacion | no disponible (checkpoint en precision de entrenamiento, sin variantes cuantizadas publicadas) |
| Idiomas soportados | dagbani (`dag`) |
| Licencia | MIT |
| Formato de pesos | State dict de PyTorch (`model_best.pt`) mas fichero de configuracion |
| Tokenizador | `dag_unigram_16k` (SentencePiece unigram, byte fallback) |
| Tamano del repositorio | 0,2 GB |
| Fecha de publicacion | 2026-12-15 |
| Commit de entrenamiento | `57eb95a7dc08` |

## Arquitectura y entrenamiento

Se trata de un modelo de lenguaje autorregresivo de tipo transformer, con 49,9 millones de parametros, entrenado como modelo base (sin ajuste instructivo ni RLHF documentado). El autor no detalla el numero de capas, la dimension del modelo, el numero de cabezas de atencion ni la funcion de activacion; esa informacion no esta disponible en la ficha publicada. El tokenizador es SentencePiece unigram con vocabulario de 16 000 piezas y byte fallback, lo que permite codificar cualquier secuencia de bytes aunque no aparezca en el vocabulario.

Los datos de entrenamiento proceden de texto publico en dagbani: Wikipedia bajo CC BY-SA, corpus comunitarios de GhanaNLP y el diccionario de Naden, ademas de texto con licencia solo para investigacion que no se redistribuye. El repositorio contiene unicamente pesos, tokenizador y metricas; no incluye datos del corpus. No se indica el numero total de tokens de entrenamiento ni la composicion exacta del dataset. La evaluacion se realiza por linea, con EOS como BOS, EOS puntuado y contexto truncado, y se compara contra referencias Kneser-Ney de token 3-gram y caracter 5-gram.

## Capacidades

- Generacion de texto autorregresiva en dagbani, orientada a modelado de lenguaje y continuacion de texto.
- Modelado de probabilidad de secuencias, util para puntuar y filtrar texto en dagbani.
- Codificacion robusta a nivel de byte gracias al byte fallback del tokenizador SentencePiece.
- No dispone de modo de razonamiento explicito ni de etiquetas think.
- Sin soporte documentado de tool calling ni de function calling.
- Sin capacidades de agente ni de razonamiento multi-paso documentadas.
- Sin capacidades multimodales (vision, audio) ni de generacion de codigo.
- Capacidad multilingue limitada al dagbani; no se documenta transferencia a otros idiomas.

## Casos de uso

- Filtrado y depuracion de corpus en dagbani: el modelo puede puntuar lineas de texto recopilado de Wikipedia o de fuentes comunitarias para detectar ruido, duplicados o texto mal codificado, usando la perplejidad por linea como criterio de calidad.
- Investigacion en lenguas de bajos recursos: sirve como linea base reproducible para comparar tecnicas de tokenizacion, regularizacion o aumento de datos en dagbani, dado que el autor publica metricas y commit de entrenamiento.
- Generacion asistida de texto en dagbani: continuacion de frases o parrafos en aplicaciones educativas o de documentacion, siempre con revision humana por la calidad limitada del modelo.
- Evaluacion comparativa de tokenizadores: el tokenizador `dag_unigram_16k` con byte fallback puede reutilizarse para medir bits por caracter y comparar contra tokenizadores alternativos en la misma lengua.
- Prototipado de correctores ortograficos o de normalizacion de texto: el modelo puede puntuar variantes de una misma frase y seleccionar la de menor perplejidad en tareas de normalizacion.
- Docencia y demostracion de entrenamiento de LLM desde cero: con 50 millones de parametros y 0,2 GB de pesos, el checkpoint es manejable para ilustrar el ciclo completo de tokenizacion, entrenamiento y evaluacion en un idioma africano de bajos recursos.

## Benchmarks y rendimiento

| Split | Perplejidad | Bits/token | Bits/char | Tokens |
|---|---:|---:|---:|---:|
| Retenido (split por documento) | 82,45 | 6,3655 | 1,7861 | 247 006 |
| Fuera de dominio general | 120,89 | 6,9176 | 2,2118 | 5 370 |

Referencias publicadas por el autor en el split retenido: Kneser-Ney token 3-gram con perplejidad 62,77 y Kneser-Ney caracter 5-gram con 2,0710 bits/char. En todos los casos, menor es mejor. Esta version queda por detras de la referencia KN token 3-gram en el split retenido, y ligeramente por debajo de la referencia KN char 5-gram en bits por caracter (1,7861 frente a 2,0710, donde el modelo neuronal es mejor en esa metrica concreta). No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,2 GB en precision completa (float32) para los pesos, mas el overhead del runtime y las activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no se requiere A100, H100 ni RTX 4090. Tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna, e incluso en GPUs integradas.
- Opciones de despliegue: el checkpoint es un state dict de PyTorch con clase `DagbaniGPT` en el repositorio de codigo fuente; no se documentan conversiones a GGUF, vLLM, TGI ni Ollama. El despliegue previsto es mediante el codigo de `src/lm/train_lm.py`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DagbaniGPT ladder-r2-v1 | 49,9 M | no disponible | PPL 82,45 en split retenido; 120,89 OOD | MIT | Hugging Face |
| Referencia KN token 3-gram (autor) | n-grama | no aplica | PPL 62,77 en split retenido | no disponible | Referencia en model card |
| Referencia KN char 5-gram (autor) | n-grama | no aplica | 2,0710 bits/char en split retenido | no disponible | Referencia en model card |
| Otras versiones de la familia DagbaniGPT | no disponible | no disponible | Comparables en el leaderboard del registro | MIT (segun el repositorio) | Hugging Face (`dagbani-gpt-registry`) |

No se dispone de datos de modelos neuronales comparables de otros autores para dagbani en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que esta version es un archivo historico y no necesariamente el mejor modelo; debe compararse con el leaderboard del registro antes de elegirla como base.
- En el split retenido, la perplejidad (82,45) es peor que la referencia Kneser-Ney token 3-gram (62,77), por lo que el modelo no supera a una linea base clasica en esa metrica.
- El dagbani no marca tono en su ortografia, de modo que un modelo solo de texto no puede recuperar informacion tonal; esto limita tareas que dependan del tono.
- Riesgo de alucinacion y de generar texto gramaticalmente plausible pero incorrecto, propio de un modelo base pequeno sin ajuste instructivo.
- El entrenamiento incluye texto con licencia solo para investigacion que no se redistribuye; el repositorio solo contiene pesos, tokenizador y metricas, pero conviene revisar las condiciones de uso de las fuentes antes de aplicaciones comerciales.
- La licencia del modelo es MIT, pero las licencias de los datos de origen (incluida CC BY-SA de Wikipedia) pueden imponer obligaciones adicionales en determinados usos.
- No hay informacion sobre longitud de contexto soportada, sesgos concretos ni evaluaciones de seguridad.
- El modelo solo cubre dagbani; no debe esperarse calidad en otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdulhafis/dagbani-gpt-ladder-r2-v1
- Registro y leaderboard de la familia: https://huggingface.co/abdulhafis/dagbani-gpt-registry
- Puntero a la version "mejor hasta la fecha": https://huggingface.co/abdulhafis/dagbani-gpt
- Codigo fuente: https://github.com/pious2847/Dagbani-NLP_V2
