# mcp-tool-shop/jam-actions-v1-qwen25-1.5b

## Resumen

jam-actions-v1-qwen25-1.5b es un conjunto de dos adaptadores LoRA (semillas 13 y 42) entrenados sobre Qwen2.5-1.5B-Instruct para una tarea muy concreta: emitir comparaciones aritmeticas de magnitudes acusticas (desviacion en cents de tono, desviacion en milisegundos de onset y relacion cromatica) contra unos umbrales fijos, y a partir de ahi asignar una etiqueta de fallo (por ejemplo, `pitch_fail`). Lo desarrolla el estudio mcp-tool-shop dentro de un corpus de once canciones verificadas y cuatro tomas por cancion (dataset jam-actions-v1, version 1.1.0).

El modelo no es un generador de texto general ni un asistente musical: es un adaptador de dominio que aprende a "ensenar el trabajo" en el vocabulario de herramientas propio del proyecto (MCP, tool-use) y con chain-of-thought corto. Su interes practico radica en que demuestra que un modelo de 1.500 millones de parametros puede aprender la comparacion contra la puerta acustica (gate) con alta exactitud en la etiqueta, aunque los digitos de la resta no siempre sean exactos.

Es la opcion "tiny" de una familia de tres tamanos; el autor recomienda la ruta de 4B (Qwen3-4B) como opcion pequena por defecto y ofrece una variante de 7B. La licencia de los adaptadores es CC-BY-SA-3.0-DE, mientras que el modelo base Qwen2.5-1.5B-Instruct es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptadores LoRA (r=16, alpha=32) sobre q/k/v/o/gate/up/down |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct); el repo contiene solo los adaptadores LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens de longitud maxima de secuencia en entrenamiento (max_seq_len) |
| Tipos de cuantizacion | no disponible (entrenamiento en bf16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-SA-3.0-DE para los adaptadores; el modelo base es Apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA), libreria transformers |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. Sobre el se aplican adaptadores LoRA en bf16 con rango 16, alpha 32 y dropout 0.1 en las proyecciones q, k, v, o, gate, up y down. El entrenamiento usa learning rate 1.5e-4 con decaimiento coseno, 10 pasos de calentamiento, batch efectivo de 8 (1 x 8 de acumulacion), tres epocas, longitud maxima de secuencia de 16.384 tokens, peso de perdida de prompt de 0.1 y entropia cruzada por trozos (chunked cross-entropy). Las predicciones se generan de forma greedy con `max_new_tokens` de 128.

El corpus es jam-actions-v1 en su version 1.1.0: cuatro tomas de cada una de las once canciones verificadas, con un split de validacion por cancion y una sonda "near-gate" nunca entrenada. Se entrenaron dos semillas (13 y 42) y se documentan ambas. Cada adaptador incluye un "receipt" con la semilla, el SHA-256 de los datos, los hiperparametros, las versiones de paquetes y la curva de perdida. No se menciona RLHF ni DPO; el ajuste es SFT supervisado sobre el formato de comparacion y etiqueta.

## Capacidades

- Generacion de comparaciones aritmeticas acusticas en el formato del proyecto: valor absoluto menos umbral, con signo, seguido de la etiqueta de fallo.
- Etiquetado de fallos de pitch, onset y relacion cromatica contra las puertas fijas de 50 cents, 40 ms y 0.2 de relacion cromatica.
- Chain-of-thought corto: escribe primero la resta y luego la decision, lo que permite auditar el razonamiento.
- Integracion en el ecosistema MCP y en flujos de tool-use con el vocabulario de herramientas del proyecto.
- Capacidad limitada de evaluacion fuera de la comparacion acustica: familias de armonia y key_moments solo parcialmente cubiertas.
- Multilingue: no disponible; entrenado y evaluado unicamente en ingles.
- No soporta vision, audio ni modalidades distintas de texto.

## Casos de uso

- Validacion automatica de tomas musicales en un pipeline de produccion: el adaptador recibe los valores de desviacion y emite la etiqueta de fallo, permitiendo descartar tomas fuera de tolerancia sin revision manual.
- Auditoria de decisiones con trazabilidad: al escribir la resta antes de la etiqueta, el resultado es inspeccionable y se puede registrar en logs para depuracion.
- Despliegue en hardware modesto: con 1.500 millones de parametros y adaptadores LoRA, cabe en GPUs de consumo y en entornos con memoria limitada donde un modelo de 4B o 7B no es viable.
- Prototipado rapido de agentes MCP de dominio musical: sirve como componente de un agente mayor que orquesta herramientas y delega la comparacion acustica en este adaptador.
- Generacion de datos de entrenamiento o de evaluacion: sus salidas pueden usarse como etiquetas preliminares para construir conjuntos mas grandes, con revision humana de los digitos.
- Educacion y demostracion de chain-of-thought en dominios numericos acotados: muestra de forma explicita como un modelo pequeno aprende una regla de decision con umbrales fijos.
- Filtrado previo en herramientas de analisis de audio: integrado en un servidor MCP que recibe mediciones y devuelve veredictos estructurados antes de invocar modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por el autor en el split de validacion por cancion y en la sonda near-gate (24 ejemplos), comparando con el modelo base en los mismos splits:

| Metrica | Semilla 13 | Semilla 42 | Base Qwen2.5-1.5B-Instruct |
|---|---|---|---|
| Acustico held-out 1.1.0 (36) | 34/36 | 36/36 | 12/36 |
| Acustico held-out 1.0.0 (17) | 15/17 | 17/17 | no disponible |
| Global held-out 1.0.0 (40) | 33/40 | 36/40 | no disponible |
| Sonda near-gate (24) | 24/24 | 24/24 | 6/24 |
| Restas exactas en near-gate | 19/24 | 10/24 | no disponible |
| Restas exactas en held-out propio (semilla 42) | no disponible | 31/36 | no disponible |

El autor advierte que la etiqueta es mas fiable que los digitos: la resta escrita es exacta en 19/24 (semilla 13) y 10/24 (semilla 42) de las lineas near-gate, aunque la etiqueta acierte en las 24. En las familias no acusticas el rendimiento baja: armonia 3/6 y key_moments 1/2 en la semilla 13, frente a 6/6 y 1/2 del modelo de 4B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; con 1.500 millones de parametros en bf16 se situa en torno a 3-4 GB de pesos, mas el coste de contexto y de las activaciones.
- GPU recomendadas: no disponible; por tamano, es apto para GPUs de consumo tipo RTX 3060, 4060 o superiores, y para aceleradores de datacenter (A100, H100) sin necesidad de ellos.
- Cabe en GPU de consumo: si, por el tamano del modelo base; el autor lo presenta explicitamente como opcion para hardware donde 4B es demasiado.
- Opciones de despliegue: transformers con los adaptadores LoRA; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento acustico held-out 1.1.0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jam-actions-v1-qwen25-1.5b (este) | 1.500 M | 16.384 en entrenamiento | 34/36 y 36/36 (semillas 13 y 42) | CC-BY-SA-3.0-DE (adaptadores), Apache-2.0 (base) | Hugging Face |
| jam-actions-v1-qwen3-4b | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| jam-actions-v1-qwen25-7b | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1.500 M | no disponible | 12/36 | Apache-2.0 | Hugging Face |

La comparativa con modelos de proposito general de tamano similar no esta disponible en la informacion proporcionada; la unica referencia directa es el modelo base y las variantes de la misma familia.

## Limitaciones y advertencias

- Especializacion extrema: solo compara contra las puertas de 50 cents, 40 ms y relacion cromatica 0.2, y solo en el vocabulario de herramientas del proyecto. No es un evaluador general.
- Los digitos de la resta no son fiables: exactos en 10/24 (semilla 42) y 19/24 (semilla 13) de las lineas near-gate. No usar la aritmetica mostrada como valor de referencia sin verificacion.
- Cobertura parcial fuera de lo acustico: armonia 3/6 y key_moments 1/2 en la semilla 13.
- Entrenado sobre once canciones; el riesgo de sobreajuste al corpus y de generalizacion limitada a otras grabaciones o generos es alto.
- Solo ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion en el razonamiento mostrado: la etiqueta puede ser correcta mientras la resta es erronea, lo que puede enganar a un revisor que solo lea los digitos.
- Licencia CC-BY-SA-3.0-DE para los adaptadores: impone atribucion y compartir igual, con implicaciones para uso comercial; el modelo combinado queda ademas sujeto a Apache-2.0 del base.
- Sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.
- No se documentan cuantizaciones, latencias ni soporte en motores de inferencia alternativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcp-tool-shop/jam-actions-v1-qwen25-1.5b
- Variante pequena recomendada (Qwen3-4B): https://huggingface.co/mcp-tool-shop/jam-actions-v1-qwen3-4b
- Variante de 7B: https://huggingface.co/mcp-tool-shop/jam-actions-v1-qwen25-7b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/mcp-tool-shop/jam-actions-v1
- Dataset de sonda: https://huggingface.co/datasets/mcp-tool-shop/jam-actions-v1-probe
- Corpus en Zenodo: https://doi.org/10.5281/zenodo.22679457
- Organizacion en Hugging Face: https://huggingface.co/mcp-tool-shop
- Codigo fuente: https://github.com/mcp-tool-shop-org
- Tienda del proyecto: https://mcptoolshop.com
