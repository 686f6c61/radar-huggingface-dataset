# abooka8/ITER-5-Qwen3-4B-NeuralMemory-v14

## Resumen

ITER-5-Qwen3-4B-NeuralMemory-v14 (NM14) es un paquete de investigacion publicado por el usuario abooka8 que anade una capa de memoria de trabajo bilingue (ingles y ruso) y de ambito local por peticion sobre el modelo base Qwen3-4B. No se trata de un fine-tune clasico: el modelo Qwen3-4B se mantiene congelado para la generacion de texto ordinaria y se incorporan aproximadamente 5,5 millones de parametros adicionales (proyecciones de caracteristicas K=1, normalizacion de enrutamiento y celdas de memoria y cabezas) que suman un total registrado de 4.028.004.400 parametros.

El problema que aborda es el seguimiento fiable de estado en tareas estructuradas muy concretas: pequenos programas modulares, expresiones booleanas, cadenas clave-valor y algunas historias de localizacion. Para ello combina parsers explicitos (sintaxis soportada, eventos, nombres, ordinales hasta veinte y relaciones) con componentes entrenados (clasificadores de puntero, tiempo y fase, puertas, celdas booleanas y de comparacion, celda de salto asociativo y registros CP16), lo que lo situa en la categoria de sistema neuro-simbolico hibrido.

Su relevancia ahora es de caracter metodologico: demuestra que es posible anadir memoria de trabajo verificable sin degradar el comportamiento del modelo base. Segun la evaluacion publicada por el autor, las cadenas de finalizacion y las elecciones primarias de NM14 coinciden con Qwen3-4B en 5.300 preguntas reevaluadas, y los logits de siguiente token coinciden exactamente en 63 prompts con continuaciones codiciosas de hasta ocho tokens. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida neuro-simbolica sobre transformer Qwen3-4B congelado; vista de caracteristicas K=1 de solo lectura, parsers explicitos y celdas de memoria entrenadas |
| Parametros totales | 4.028.004.400 registrados (Qwen3-4B congelado con embeddings atados: 4.022.468.096; proyecciones activas K=1 y condicionamiento: 5.114.368; copias de normalizacion de enrutamiento en FP32: 196.096; celdas de memoria y cabezas: 225.840) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | Hasta 4.096 tokens para el regimen de enrutamiento probado |
| Tipos de cuantizacion | No disponible (el autor documenta ejecucion en FP32 para las copias de normalizacion; no se publican recetas de cuantizacion) |
| Idiomas soportados | Ingles y ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | Repositorio personalizado con codigo Python de inferencia propio; los pesos del modelo base se descargan por separado desde Qwen/Qwen3-4B |

## Arquitectura y entrenamiento

Un unico conjunto de parametros de Qwen3-4B alimenta el modelo de lenguaje y una vista de caracteristicas separada y de solo lectura. Esa vista empaqueta temporalmente proyecciones y permuta los canales Q/K para la convencion de rotacion de pares adyacentes; solo esa vista aplica las proyecciones residuales K=1 que extraen caracteristicas para las cabezas de lectura heredadas. No hay pesos de adaptador fusionados ni conmutadores globales del modelo, y la generacion ordinaria emplea el paso forward nativo de Qwen con una cache KV nueva. Las respuestas de memoria ya parseadas se emiten como secuencias de tokens dentro del presupuesto de generacion; el token de memoria tiene una probabilidad de al menos 0,55 en la mezcla, de modo que la decodificacion codiciosa puede emitirlo directamente.

El sistema es hibrido en dos sentidos. Por un lado, parsers explicitos reconocen la sintaxis soportada, eventos, nombres, palabras ordinales hasta veinte y relaciones. Por otro, los componentes entrenados son el puntero, los clasificadores de tiempo y fase, la puerta, las celdas booleanas y de comparacion, la celda de salto asociativo y los registros CP16. NM14 reutiliza los pesos ya entrenados: los cambios respecto a la version anterior afectan a la inferencia, la interpretacion de eventos y el empaquetado. Segun la model card, no se realizo entrenamiento general del modelo de lenguaje. No se documenta en la informacion disponible el uso de RLHF, DPO ni datos de preentrenamiento adicionales.

## Capacidades

- Generacion de texto en ingles y ruso mediante el paso forward nativo de Qwen3-4B congelado.
- Seguimiento de memoria de trabajo local por peticion: cada peticion tiene su propio estado y no se almacena historial de conversacion.
- Rastreo de programas modulares pequenos, con actualizaciones encadenadas y valores intermedios (por ejemplo, el estado inmediatamente anterior a la ultima actualizacion).
- Evaluacion de expresiones booleanas y comparaciones.
- Cadenas clave-valor con saltos asociativos.
- Interpretacion de eventos, nombres, ordinales hasta veinte y relaciones, y algunas historias de localizacion.
- Reconocimiento de sintaxis mediante parsers explicitos, con patrones de transferencia a conjuntos nuevos (Transfer-240, Sealed-800).
- Interfaz de completado crudo (`generate_text` con `max_new_tokens` y devolucion de `raw_text` y `decision`), ademas de `enabled=False` para decodificacion codiciosa plana de Qwen.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Verificacion de trazas de ejecucion de codigo: dado un fragmento de programa modular y la pregunta sobre el valor de una variable intermedia, el modelo devuelve el estado antes de la ultima actualizacion (el propio demo devuelve 5 para el ejemplo de la model card). Es adecuado porque el seguimiento se apoya en celdas entrenadas y en parsers, no en una prediccion autoregresiva abierta.
- Evaluacion de expresiones booleanas en pipelines de configuracion: el sistema parsea la expresion y resuelve mediante celdas booleanas y de comparacion, lo que permite usarlo como comprobador determinista dentro de un flujo de validacion.
- Resolucion de cadenas clave-valor en sistemas de configuracion o perfilado: los saltos asociativos permiten recorrer referencias encadenadas y devolver el valor final o intermedio.
- Demostraciones de investigacion en memoria de trabajo neuro-simbolica: el paquete incluye conjuntos de evaluacion (Algo-672, Transfer-240, Sealed-800) y codigo de inferencia reproducible, util para replicar resultados en entornos academicos con una sola GPU.
- Procesamiento de historias de localizacion en ingles y ruso: el modelo reconoce entidades, eventos y relaciones con ordinales hasta veinte, adecuado para tareas de seguimiento de estados narrativos cortos.
- Auditoria de fidelidad de modelos base: la evaluacion publicada compara completados de NM14 con Qwen3-4B sobre 5.300 preguntas, por lo que el paquete sirve como metodo para detectar degradacion introducida por capas auxiliares en un backbone congelado.
- Clasificacion de fase y tiempo en secuencias de eventos: los clasificadores de puntero, tiempo y fase permiten etiquetar posiciones concretas dentro de una secuencia limitada a 4.096 tokens.

## Benchmarks y rendimiento

| Benchmark | NM14 | Qwen3-4B | NM13.2 | Victorias / derrotas de NM14 frente a NM13.2 |
|---|---:|---:|---:|---:|
| HumanEval (pass@1) | 115/164 (70,1 %) | 115/164 (70,1 %) | 89/164 (54,3 %) | 32 / 6 |
| MBPP sanitizado | 182/257 (70,8 %) | 182/257 (70,8 %) | 172/257 (66,9 %) | 19 / 9 |
| GSM8K | 268/300 (89,3 %) | 268/300 (89,3 %) | 238/300 (79,3 %) | 40 / 10 |
| ARC-Challenge | 633/1172 (54,0 %) | 633/1172 (54,0 %) | 626/1172 (53,4 %) | 80 / 73 |
| MMLU-57 | 820/1140 (71,9 %) | 820/1140 (71,9 %) | 830/1140 (72,8 %) | 45 / 55 |
| HellaSwag | 583/1000 (58,3 %) | 583/1000 (58,3 %) | 612/1000 (61,2 %) | 47 / 76 |
| WinoGrande | 835/1267 (65,9 %) | 835/1267 (65,9 %) | 874/1267 (69,0 %) | 114 / 153 |

Protocolos declarados por el autor: HumanEval y MBPP usan pass@1 codicioso con codigo generado probado en espacios de nombres Linux aislados y sin acceso a red; MBPP usa tres ejemplos; GSM8K usa los primeros 300 elementos de test con cuatro ejemplos y coincidencia numerica exacta; MMLU usa las primeras 20 preguntas de cada una de las 57 asignaturas con cinco ejemplos; ARC y los primeros 1.000 elementos de validacion de HellaSwag usan verosimilitud normalizada por longitud; WinoGrande usa verosimilitud de sufijo. El autor advierte que estas comparaciones cambian tanto la implementacion del backbone como el punto donde se ejecuta el adaptador y no aislan el adaptador como unica causa.

Evaluacion de memoria:

| Conjunto | Exactitud literal | Exactitud normalizada | Lecturas falsas |
|---|---:|---:|---:|
| Algo-672 | 672/672 | 672/672 | — |
| Transfer-240 | 240/240 | 240/240 | — |
| Sealed-800 | 520/560 | 560/560 | 0/240 |
| Prompts previos de Gemini | 100/100 | 100/100 | 0/20 |

Verificaciones de fidelidad declaradas: los enrutadores previos al empaquetado y los finales se comprobaron por separado sobre entradas identicas y ambos devolvieron cero lecturas en 10.600 comprobaciones sobre 9.159 cadenas distintas; los hashes de los pesos base no cambiaron.

## Requisitos de hardware

- Entorno probado por el autor: Linux, Python 3.12, PyTorch 2.14.1 con CUDA 12.6, Transformers 5.27.1 y una Tesla V100 de 32 GB. Cada proceso de inferencia usa una GPU.
- VRAM estimada: no se publica cifra explicita. Dado el total de 4,02 mil millones de parametros en el modelo base, el requisito practico sera el de Qwen3-4B mas el pequeno sobrecoste de las proyecciones K=1 y las celdas (unos 22 MB de pesos de memoria y enrutamiento).
- GPU recomendadas: la unica configuracion validada documentada es V100 32 GB. No se publican pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el autor no documenta ejecucion en GPU consumer.
- Opciones de despliegue: paquete Python propio (`code/memory8.py`, `demo.py`) con carga mediante `memory8.load("cuda:0")`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Modo sin conexion: se define `NM14_BASE_DIR` apuntando a una instantanea local sin modificar de la revision de Qwen indicada en `config_manifest.json`; el cargador verifica checksums de tokenizador y memoria y pueden comprobarse los digests de shards en `evaluation.json`.
- Latencia y throughput: no disponibles; el autor indica que la igualdad de resultados no garantiza ausencia de sobrecoste de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ITER-5 NM14 (este modelo) | 4,028 M registrados (base Qwen3-4B congelado) | 4.096 tokens | HumanEval 70,1 %; GSM8K 89,3 %; MMLU 71,9 %; memoria Sealed-800 normalizada 100 % | Apache 2.0 | Repositorio propio con codigo personalizado; base separada |
| Qwen3-4B | 4.022 M | Segun configuracion del modelo base | Identico a NM14 en HumanEval, MBPP, GSM8K, ARC, MMLU, HellaSwag y WinoGrande | Apache 2.0 | Hugging Face, ampliamente soportado |
| ITER-5 NM13.2 | Base Qwen3-4B adaptada | No disponible | HumanEval 54,3 %; GSM8K 79,3 %; MMLU 72,8 %; HellaSwag 61,2 %; WinoGrande 69,0 % | Apache 2.0 | Hugging Face (abooka8/ITER-5-Qwen3-4B-NeuralMemory-v13) |
| Otros modelos de 4B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa frente a Qwen3-4B muestra que NM14 reproduce exactamente los resultados del backbone en las siete pruebas de lenguaje y no aporta mejoras en ellas; su valor anadido se concentra en los conjuntos de memoria. Frente a NM13.2, NM14 recupera codigo y matematicas pero obtiene peores cifras en MMLU, HellaSwag y WinoGrande.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgos en la informacion disponible.
- Riesgo de alulcinacion: la generacion ordinaria corresponde a Qwen3-4B sin cambios en los pesos base, por lo que hereda su comportamiento generativo; la fidelidad exacta solo se verifico en una muestra de 63 prompts con continuaciones codiciosas de hasta ocho tokens, y el autor aclara que esta muestra no garantiza igualdad para cualquier prompt.
- Cobertura linguistica limitada a ingles y ruso; no hay soporte declarado de castellano.
- Ventana de contexto practica de 4.096 tokens; se recomienda no definir la variable de entorno `ITER5_WIDE`, ya que el regimen de enrutamiento probado no la contempla.
- Interfaz de completado crudo, sin plantilla de chat ni historial de conversacion; cada peticion mantiene estado propio.
- El reconocimiento depende de sintaxis soportada por los parsers explicitos y de ordinales hasta veinte; las estructuras fuera de ese conjunto no estan cubiertas por el diseno declarado.
- El paquete no incluye los pesos del modelo base: hay que descargar Qwen/Qwen3-4B por separado y verificar digests si se usa una instantanea local.
- Los conjuntos de evaluacion son especificos del protocolo del autor; no son comparables directamente con cifras publicadas bajo otros protocolos.
- Licencia Apache 2.0 permite uso comercial, pero el estado de investigacion, la ausencia de pruebas en GPU consumer y la falta de datos de latencia desaconsejan su despliegue en produccion sin validacion propia.
- El sobrecoste de latencia de la capa de memoria no esta cuantificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abooka8/ITER-5-Qwen3-4B-NeuralMemory-v14
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Version anterior NM13.2: https://huggingface.co/abooka8/ITER-5-Qwen3-4B-NeuralMemory-v13
- Archivos de configuracion y evaluacion del repositorio: `config_manifest.json` y `evaluation.json` (incluidos en el snapshot del repositorio)
- Codigo de inferencia y demo: `code/memory8.py` y `demo.py` (incluidos en el snapshot del repositorio)
- Paper, blog, repositorio de GitHub y demo publica: no disponibles en la informacion proporcionada
