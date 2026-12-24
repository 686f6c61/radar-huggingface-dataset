# D-Leap07/Luna

## Resumen
Luna es un modelo de lenguaje especializado en explicar analisis de motores de ajedrez en lenguaje natural, desarrollado por el usuario D-Leap07. Se trata de un ajuste fino (LoRA) sobre `google/gemma-4-E4B-it`, orientado a convertir la salida cruda de un motor (jugadas, lineas, evaluaciones) en explicaciones didacticas dirigidas a jugadores de entre 1100 y 2400 Elo. El modelo cubre apertura, medio juego y final, nombrando motivos tacticos como horquillas, clavadas, desviaciones, atracciones, zugzwang o mates de pasillo.

Su relevancia radica en que aborda un caso de uso muy concreto (coaching ajedrecistico automatizado) con un modelo pequeno que cabe en un portatil: se distribuye como un unico GGUF Q4_K_M de 5,3 GB, ejecutable con llama.cpp u Ollama sin GPU. El autor reporta un 92,7% de explicaciones que superan una verificacion automatica estricta de casillas, piezas, jugadas y afirmaciones de popularidad en posiciones no vistas durante el entrenamiento. El repo incluye ademas el adaptador LoRA para usar con PEFT sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ajuste fino LoRA sobre `google/gemma-4-E4B-it`; arquitectura interna del base no detallada en la informacion disponible) |
| Parametros totales | No disponible (el recuento del repo no esta verificado; el modelo base es Gemma 4 E4B, sin cifra de parametros publicada en la informacion proporcionada) |
| Parametros activos | No disponible (no se indica que el base sea MoE en la informacion proporcionada) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama.cpp usa `-c 4096` |
| Tipos de cuantizacion | Q4_K_M (GGUF de 5,3 GB); el adaptador LoRA se distribuye sin cuantizar |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA en `adapter/`) y GGUF (`luna-gemma4-insights-E4B-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento
Luna no es un modelo entrenado desde cero, sino un ajuste fino mediante LoRA sobre el modelo instructivo `google/gemma-4-E4B-it`. El resultado se fusiona y se cuantiza a Q4_K_M para su distribucion como GGUF. El entrenamiento utiliza el dataset propio `D-Leap07/Luna-Dataset`, cuya composicion exacta (numero de tokens, proporciones, origen de las posiciones) no se detalla en la informacion disponible. Tampoco consta si se empleo RLHF, DPO u otra etapa de alineacion posterior.

La innovacion tecnica destacada es el "grounding" sobre el analisis recibido: el modelo esta entrenado para nombrar unicamente jugadas presentes en el analisis que se le entrega y para colocar solo piezas realmente presentes en el tablero, reduciendo la fabulacion en un dominio donde los errores factuales son frecuentes. La evaluacion reportada por el autor (92,7% de explicaciones que pasan verificacion automatica estricta en posiciones no vistas) apunta a ese objetivo. El modelo se usa con la plantilla de chat estandar de Gemma 4 con el modo de razonamiento desactivado (etiquetas think deshabilitadas) y una temperatura recomendada de 0,3.

## Capacidades
- Generacion de explicaciones en lenguaje natural a partir de analisis de motor de ajedrez: jugada recomendada, idea detras de ella, linea que la demuestra y alternativas tentadoras que fallan.
- Reconocimiento y explicacion de motivos tacticos: horquillas, clavadas, desviaciones, atracciones, zugzwang, mates de pasillo y ahogados, finales de torre.
- Adaptacion al nivel del jugador (rango de 1100 a 2400 Elo), distinguiendo la mejor jugada de la jugada mas popular.
- Cobertura coherente de las tres fases de la partida: apertura, medio juego y final.
- Capacidad conversacional (pipeline `text-generation`, tag `conversational`) con el formato de chat de Gemma 4.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingueismo; el modelo es solo de texto y en ingles.

## Casos de uso
- Coaching ajedrecistico automatizado: dado el analisis de un motor (por ejemplo, salida de Stockfish), Luna genera una explicacion didactica de la jugada clave adaptada al nivel del jugador, lo que permite integrarla en plataformas de entrenamiento o aplicaciones de analisis de partidas.
- Analisis de partidas propias: a partir de las posiciones evaluadas de una partida, se pueden generar comentarios explicativos por jugada, destacando errores y motivos tacticos sin intervencion humana.
- Generacion de contenido educativo: produccion de explicaciones de posiciones concretas para articulos, cursos o newsletters, reduciendo el tiempo de redaccion de comentarios tecnicos.
- Revision de aperturas: alimentar al modelo con analisis de posiciones de apertura para obtener explicaciones de ideas estrategicas y planes, utiles en materiales de estudio.
- Estudio de finales: explicaciones sobre posiciones de final, incluidos finales de torre, apoyandose en el analisis del motor para ilustrar tecnicas concretas.
- Asistente interactivo local en portatil: despliegue con Ollama o llama.cpp en un equipo sin GPU para consultas puntuales de posiciones con explicaciones a demanda (usando la plantilla de chat de Gemma 4 en modo sin razonamiento).
- Analisis comparativo de jugadas populares: descripcion de por que una jugada frecuente entre jugadores de cierto nivel es un error, orientado a destinos de mejora personal.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento reportado por el autor es el siguiente:

| Metrica | Valor | Conjunto | Nota |
|---|---|---|---|
| Explicaciones que superan verificacion automatica estricta (casillas, piezas, jugadas, popularidad) | 92,7% | Posiciones no vistas en entrenamiento | Dato declarado en la model card; no se publica la metodologia de verificacion |

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial. El autor indica que el GGUF Q4_K_M de 5,3 GB se ejecuta en portatil sin GPU, por lo que la inferencia en CPU es viable; en GPU, el requisito se situaria en torno a los 6-7 GB de VRAM si se carga todo en memoria, cifra estimada y no publicada por el autor.
- GPU recomendadas: no se especifican en la informacion disponible. Un GGUF de 5,3 GB en Q4_K_M encajaria, como referencia general, en GPUs de consumo con 8 GB o mas (por ejemplo, RTX 3060, RTX 4060, RTX 4070), aunque el autor no lo documenta.
- Compatibilidad con GPU de consumo: el fabricante enfatiza ejecucion en portatil sin GPU; con GPU la cifra exacta de VRAM no esta publicada.
- Opciones de despliegue: Ollama (via `Modelfile` incluido) y llama.cpp (`llama-server -m ...gguf -c 4096 --temp 0.3`). El adaptador LoRA se puede usar con PEFT sobre `google/gemma-4-E4B-it`.
- Latencia y throughput estimados: no disponibles. El autor no publica medidas de velocidad de generacion.

## Comparativa con modelos similares
No se dispone de datos publicados de modelos comparables en la informacion proporcionada. La tabla recoge un unico punto de referencia conocido (el propio modelo y su base) y deja explicito que no hay valores de comparacion documentados.

| Modelo | Parametros | Contexto | Rendimiento en tarea de coaching | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Luna (D-Leap07) | No disponible (base Gemma 4 E4B) | No disponible (ejemplo con 4096) | 92,7% de verificacion automatica en posiciones no vistas (dato del autor) | Apache 2.0 | Hugging Face (GGUF + LoRA) |
| `google/gemma-4-E4B-it` | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otros modelos de coaching ajedrecistico | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- El modelo esta entrenado solo en ingles; aunque el formato de chat de Gemma 4 es estandar, no hay garantia de calidad en castellano u otros idiomas.
- El alcance del caso de uso es muy especifico: explicar analisis de motor de ajedrez. No se documentan capacidades generales de razonamiento, codigo o matematicas.
- La evaluacion del 92,7% proviene de la propia model card y no acompanha de metodologia publica ni de terceros; debe tratarse como dato declarado por el autor, no verificado de forma independiente.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir el tamano de los pesos ni los requisitos de VRAM.
- Riesgo de alucinacion: aunque el modelo se entrena para no mencionar jugadas ni piezas fuera del analisis y del tablero, la verificacion automatica no cubre todas las afirmaciones posibles (por ejemplo, juicios estrategicos) y no se ha publicado tasa de error residual.
- Al ser un ajuste fino sobre un modelo base, hereda los sesgos y limitaciones del base, que no se documentan en la informacion disponible.
- Uso comercial: la licencia Apache 2.0 permite uso comercial; no obstante, conviene verificar los terminos del modelo base y del clasificador de contenido, que se referencian en `license/` de la model card.
- En produccion: el modelo se ha distribuido en un unico tamano de cuantizacion (Q4_K_M), por lo que no se ha evaluado el impacto de cuantizaciones mayores o menores en la fidelidad de las explicaciones.

## Enlaces
- Hugging Face: https://huggingface.co/D-Leap07/Luna
- Dataset: https://huggingface.co/datasets/D-Leap07/Luna-Dataset
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Ejemplo de posicion en Lichess: https://lichess.org/analysis/r1b3nr/ppqp2k1/3Npbpp/4n3/2BpP2P/8/PPP2PP1/R1BQK2R_w_KQ_-_6_13
- Repositorios, papers o demos adicionales: no disponibles en la informacion proporcionada
