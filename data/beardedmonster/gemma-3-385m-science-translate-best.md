# BeardedMonster/gemma-3-385m-science-translate-best

## Resumen

`gemma-3-385m-science-translate-best` es un modelo de traduccion automatica especializado en texto cientifico, desarrollado por BeardedMonster (Aletheia AI) como un ajuste fino del modelo base `google/gemma-3-270m-it`. Su tarea es traducir texto cientifico del ingles a lenguas africanas de bajos recursos, un ambito tradicionalmente desatendido por los sistemas de traduccion comerciales. El modelo emplea la arquitectura `Gemma3ForCausalLM` y cuenta con 385 millones de parametros totales segun los pesos en safetensors, aunque el modelo base declarado es de 270M, lo que sugiere que el autor reporta el recuento del checkpoint resultante tras el ajuste.

La relevancia del modelo reside en su enfoque: parte de un modelo general de traduccion (`gemma-3-385m-translate-best`) y aplica primero un SFT y despues un RL (GRPO) sobre datos de AfriScience-MT, un corpus de resumenes cientificos en lenguaje llano. El resultado es una mejora medible de aproximadamente 1,7 puntos de chrF sobre el modelo general de partida en el conjunto de test de AfriScience-MT (47,10 frente a 45,40 de chrF macro). El modelo usa 125 etiquetas de idioma de un solo token, como `<yor>` o `<hau>`, para dirigir la traduccion.

Es un modelo pequeno, disenado para inferencia eficiente y despliegue en hardware modesto, orientado a la traduccion frase a frase y no a documentos completos. Solo seis idiomas fueron entrenados y evaluados especificamente para ciencia: amharico, hausa, luganda, sepedi (nso), yoruba y zulu; el resto de etiquetas heredan el comportamiento del modelo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma3ForCausalLM` (transformer decoder-only) |
| Parametros totales | 385.144.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de vLLM usa `max_model_len=4096`) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en los ejemplos; safetensors) |
| Idiomas soportados | Ingles (origen) y 125 etiquetas de idioma africano; entrenamiento cientifico solo en amharico, hausa, luganda, sepedi (nso), yoruba y zulu |
| Licencia | other: uso comercial libre con atribucion obligatoria ("Translation models by Aletheia AI") y sujeta a los Terminos de Uso de Gemma 3 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 3, heredado de `google/gemma-3-270m-it` y del modelo general `BeardedMonster/gemma-3-385m-translate-best`. La tarea se formula como generacion condicionada por una instruccion en formato chat: `Translate the text to {language_name}:  {texto}`, con dos espacios despues de los dos puntos. La respuesta comienza con una etiqueta de idioma de un solo token (por ejemplo `<hau>`), seguida de la traduccion y del token `<end_of_turn>` (id 106).

El entrenamiento se realizo en dos fases sobre datos de AfriScience-MT: primero un ajuste supervisado (SFT) especifico de ciencia y despues un aprendizaje por refuerzo con GRPO. El conjunto de test de AfriScience-MT contiene resumenes cientificos en lenguaje llano (licencia Apache-2.0), con 970 frases por idioma para la evaluacion. El modelo esta disenado para traduccion frase a frase con decodificacion greedy, sin penalizacion de repeticion, y no soporta la traduccion de documentos completos en un unico prompt.

## Capacidades

- Traduccion de texto cientifico del ingles a lenguas africanas de bajos recursos.
- Seleccion de idioma destino mediante 125 etiquetas de un solo token (por ejemplo `<yor>`, `<hau>`, `<zul>`).
- Traduccion frase a frase con instrucciones en formato chat de Gemma 3.
- Cobertura cientifica especifica en amharico, hausa, luganda, sepedi (nso), yoruba y zulu.
- Capacidad multilingue amplia heredada del modelo general, verificada en NTREX y MAFAND-MT para el resto de etiquetas.
- No dispone de tool calling, capacidades de agente ni vision documentadas en la informacion disponible.

## Casos de uso

- Traduccion de resumenes cientificos a hausa o yoruba: el modelo traduce frases de resumenes en lenguaje llano, adecuado para divulgacion cientifica en comunidades de habla hausa o yoruba.
- Localizacion de material educativo cientifico: traduccion frase a frase de guias y apuntes a amharico, luganda o zulu para su uso en entornos educativos.
- Publicacion multilingue de articulos de divulgacion: el modelo permite generar versiones en seis lenguas africanas de resumenes cientificos, con la etiqueta de idioma controlando el destino.
- Investigacion en traduccion automatica de bajos recursos: sirve como linea base reproducible para experimentos de SFT y GRPO sobre AfriScience-MT.
- Procesamiento por lotes en servidores modestos: con 385M de parametros y despliegue en vLLM o Transformers, permite traducir grandes volumenes de frases en GPU de gama media.
- Integracion en pipelines de datos cientificos: traduccion automatizada de resumenes en repositorios de publicaciones para indexacion multilingue.
- Evaluacion comparativa de modelos de traduccion: el checkpoint y su modelo general de partida permiten medir el efecto del ajuste cientifico con chrF y AfriCOMET.

## Benchmarks y rendimiento

Resultados reportados por el autor en el test de AfriScience-MT (seis idiomas, decodificacion greedy, nivel de frase, 970 frases por idioma):

| Metrica | Este modelo | Modelo general de partida |
|---|---|---|
| chrF macro (AfriScience-MT) | 47,10 | 45,40 |
| AfriCOMET | 0,6932 | no disponible |

No se han publicado resultados por idioma ni comparaciones con otros sistemas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,8 GB para los pesos, mas memoria para el contexto y el tokenizador; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna; los ejemplos usan CUDA, y el modelo es apto para RTX 3060, RTX 4090, A100 o H100, aunque no necesita estas ultimas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con soporte CUDA y al menos 4 GB de VRAM.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`) y vLLM (`max_model_len=4096`); no se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el modelo usa `max_new_tokens=256` y decodificacion greedy en los ejemplos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| `gemma-3-385m-science-translate-best` | 385M | no disponible | Traduccion cientifica EN a lenguas africanas | other (atribucion + terminos Gemma 3) |
| `BeardedMonster/gemma-3-385m-translate-best` | 385M | no disponible | Traduccion general EN a lenguas africanas | other (atribucion + terminos Gemma 3) |
| `google/gemma-3-270m-it` | 270M | no disponible | Modelo base instructivo multilingue | terminos Gemma 3 |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, salvo el chrF de 45,40 del modelo general de partida.

## Limitaciones y advertencias

- Solo seis idiomas (amharico, hausa, luganda, sepedi, yoruba y zulu) fueron entrenados y evaluados para texto cientifico; el resto de etiquetas heredan el comportamiento del modelo general y pueden rendir peor en dominio cientifico.
- El modelo falla al traducir documentos completos en un unico prompt; es necesario dividir el texto en frases.
- Requiere instrucciones con el nombre del idioma (no el codigo ISO) y exactamente dos espacios tras los dos puntos; el incumplimiento del formato altera la salida.
- El uso comercial exige atribucion explicita a "Translation models by Aletheia AI" y la citacion del paper asociado, ademas del cumplimiento de los Terminos de Uso y la Politica de Uso Prohibido de Gemma 3.
- Riesgo de alucinacion y de traducciones inexactas en terminologia cientifica especializada, dado el tamano reducido del modelo y la baja disponibilidad de datos en estas lenguas.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.
- La licencia "other" y la dependencia de los terminos de Gemma 3 pueden limitar ciertos usos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BeardedMonster/gemma-3-385m-science-translate-best
- Modelo general de partida: https://huggingface.co/BeardedMonster/gemma-3-385m-translate-best
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Terminos de uso de Gemma 3: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Google Traduction (referencia externa): https://translate.google.fr/details
