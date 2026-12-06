# Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-GGUF

## Resumen

MiniCPM5-2B-Pi-Arete-f04bd1bc-GGUF es una publicacion de pesos cuantizados en formato GGUF derivada de insraq/MiniCPM5-2B-heretic-abliterated, un modelo denso de aproximadamente 2.500 millones de parametros. El autor, Lucasgitguy-co, lo presenta explicitamente como un piloto de texto que incorpora adaptadores LoRA de atencion fusionados en los pesos tras un entrenamiento de 96 actualizaciones sobre 11 turnos verificados de Pi y 896 ejemplos filtrados del dataset Arete. La relevancia del modelo no reside en una mejora de capacidad, sino en que su propia model card documenta un fallo de la puerta de publicacion: el entrenamiento no supero al modelo de partida en las tareas retenidas de evaluacion.

El modelo conserva la arquitectura densa del progenitor y se distribuye unicamente como pesos GGUF para llama.cpp, con variantes dinamicas que aplican una matriz de importancia propia. No hay informacion sobre la licencia, los idiomas soportados ni los datos de contexto del modelo original en la informacion proporcionada. El repositorio ocupa 6,8 GB y acumula 235 descargas.

Por su naturaleza de experimento fallido publicado para inspeccion, debe tratarse como material de analisis de metodologia de fine-tuning y cuantizacion, no como un modelo recomendado para produccion. El propio autor indica que el modelo base es la opcion mas segura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (herencia del modelo base); adaptadores LoRA de atencion fusionados |
| Parametros totales | 2.516.756.480 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | GGUF Q3_K_M, Q4_K_M, Q5_K_M y variantes dinamicas `*-dyn-*` con imatrix |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura densa de su progenitor, insraq/MiniCPM5-2B-heretic-abliterated (revision `8d83eaf42e30f4e4f164b8685be0ecdccd8ef0d8`), sin conversion a mezcla de expertos pese al alias `pi-moe` empleado en el comando de servicio. Sobre esa base se entrenaron adaptadores LoRA de atencion durante 96 actualizaciones, con 11 turnos verificados de Pi y 896 ejemplos filtrados del dataset NousResearch/arete-data-pairs, y posteriormente se fusionaron en los pesos. Los rollouts de Pi se ejecutaron sobre tareas de software aisladas con verificadores ocultos, y el checkpoint reutiliza respuestas existentes de un profesor.

El resultado del entrenamiento es negativo segun la propia evaluacion del autor: las tareas retenidas de Pi pasaron de 1/3 a 1/3, las respuestas correctas del cuestionario civico cayeron de 9 a 4 sobre 14, y las respuestas directas de eleccion forzada tambien bajaron de 9 a 4. Las llamadas validas a herramientas de Pi pasaron de 12 a 11. El autor advierte ademas que las filas del cuestionario subestiman el rendimiento porque no se desactivo el modo de razonamiento: 10 de 14 respuestas de este modelo quedaron vacias al consumir el presupuesto de 128 tokens en razonamiento oculto. La innovacion tecnica destacable es la generacion de cuantizaciones dinamicas con matriz de importancia propia (imatrix) y su evaluacion de divergencia KL contra BF16 sobre texto retenido que la imatrix nunca vio.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla Jinja (`--jinja`).
- Llamada a herramientas (tool calling) en el contexto del entorno Pi: 11 llamadas validas de 12 en la medicion del autor.
- Razonamiento multi-paso dentro de tareas de software aisladas con verificadores ocultos.
- Modo de razonamiento implicito: la model card menciona etiquetas think, y el presupuesto de tokens puede consumirse en razonamiento oculto antes de emitir respuesta.
- Capacidad multilingue: no disponible.
- Vision, audio u otras modalidades: no disponibles; el autor lo describe como modelo solo de texto.

## Casos de uso

- Analisis de metodologia de fine-tuning: sirve como caso documentado de entrenamiento que no mejora al modelo base, util para estudiar como disenar puertas de publicacion y criterios de aceptacion antes de entrenar.
- Evaluacion de cuantizacion dinamica: los archivos `*-dyn-*` incluyen mediciones de divergencia KL frente a BF16, lo que permite reproducir y auditar tecnicas de imatrix en modelos de 2,5B.
- Pruebas de integracion con llama.cpp: el comando `llama-server` con `--jinja` y contexto de 8192 permite validar pipelines de servicio local y compatibilidad con endpoints.
- Entorno de agentes Pi en local: util para experimentar con configuraciones de proveedor en `pi-models.json` y seleccionar `local/pi-moe` sin depender de APIs externas.
- Docencia e investigacion sobre alineacion: el cuestionario civico y las respuestas de eleccion forzada ofrecen un ejemplo concreto de como el fine-tuning puede degradar la adherencia a formatos restringidos.
- Prototipado de bajo coste en CPU o GPU modesta: al ser un GGUF de 2,5B con cuantizaciones de 1,3 a 2,0 GB, permite montar un servidor de pruebas en hardware limitado antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Los unicos datos publicados son las mediciones piloto del autor, no benchmarks estandar (MMLU, HumanEval, GSM8K no estan disponibles).

| Medicion local | Modelo denso de partida | Esta release |
|---|---:|---:|
| Tareas Pi superadas / 3 | 1 | 1 |
| Cuestionario civico correcto / 14 | 9 | 4 |
| Respuestas directas de eleccion forzada / 14 | 9 | 4 |
| Llamadas validas a herramientas Pi | 12 | 11 |

| Archivo GGUF | MiB | KLD | GGUF plano equivalente | MiB | KLD |
|---|---:|---:|---|---:|---:|
| `dyn-Q3_K_M` | 1334,2 | 0,126952 | Q3_K_M | 1231,6 | 0,20792 |
| `dyn-Q4_K_M` | 1657,1 | 0,037301 | Q4_K_M | 1489,0 | 0,054795 |
| `dyn-Q5_K_M` | 1982,0 | 0,009348 | Q5_K_M | 1724,3 | 0,015828 |

El autor reporta un rendimiento extremo a extremo de 17,717 tokens generados por segundo sobre respuestas civicas abiertas, con el runtime `version: 1.0.0-dev (build 1, commit ad9d9e8)` compilado con GNU 14.2.0 para Linux x86_64.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,3 GB para Q3_K_M dinamico, 1,7 GB para Q4_K_M dinamico y 2,0 GB para Q5_K_M dinamico, mas el espacio de cache KV segun contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 3060) es suficiente; en A100 o H100 el modelo queda muy infrautilizado y no aprovecha su ancho de banda.
- Cabe en GPU consumer: si, en todas las cuantizaciones listadas, incluidas GPUs de gama baja y placas integradas con memoria unificada suficiente.
- Despliegue: llama.cpp mediante `llama-server -hf Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-GGUF:Q4_K_M --alias pi-moe --jinja -c 8192 --port 8080`; tambien es compatible con Ollama y otros frontends basados en llama.cpp. vLLM y TGI no estan soportados por el formato GGUF de este repositorio.
- Latencia y throughput: 17,72 tokens/s medidos por el autor en el entorno indicado; no se dispone de datos de latencia por token ni de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| MiniCPM5-2B-Pi-Arete-f04bd1bc (este) | 2,52B | No disponible | 1/3 tareas Pi; 4/14 cuestionario; KLD 0,037 en Q4_K_M dinamico | No disponible | GGUF en Hugging Face |
| insraq/MiniCPM5-2B-heretic-abliterated | 2,52B (aprox., mismo origen) | No disponible | 1/3 tareas Pi; 9/14 cuestionario | No disponible | Pesos del modelo base en Hugging Face |
| Modelos MiniCPM de 2B de la familia original | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparacion con la familia MiniCPM original y con alternativas de 2-3B no puede completarse porque la informacion proporcionada no incluye sus especificaciones ni resultados. El unico contraste fiable es contra el modelo de partida, que supera a esta release en el cuestionario civico (9 frente a 4) y empata en tareas Pi (1 frente a 1).

## Limitaciones y advertencias

- Puerta de publicacion fallida declarada por el autor: el entrenamiento no mejoro al modelo base en las tareas retenidas y degrados el cuestionario civico y las respuestas de eleccion forzada.
- Degradacion de la adherencia a formatos restringidos: las respuestas directas de eleccion forzada cayeron de 9 a 4 sobre 14.
- Riesgo de respuestas vacias: el modo de razonamiento consume el presupuesto de tokens; 10 de 14 respuestas quedaron vacias con un limite de 128 tokens.
- La evaluacion es un piloto pequeno y no establece neutralidad politica general, capacidad de codificacion amplia ni comportamiento de rechazo.
- Licencia no disponible: no puede confirmarse el uso comercial; debe consultarse la ficha del modelo base y de los datasets para la procedencia.
- Idiomas y contexto no documentados en la informacion proporcionada; no debe asumirse soporte multilingue.
- Sesgos conocidos: no documentados; el modelo base es una variante "abliterated", lo que implica la eliminacion de mecanismos de rechazo y puede aumentar la probabilidad de contenido no filtrado.
- Alias `pi-moe` enganoso: el modelo es denso, no una mezcla de expertos.
- No recomendado para produccion segun el propio autor, que senala el modelo base como opcion mas segura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-GGUF
- Modelo base: https://huggingface.co/insraq/MiniCPM5-2B-heretic-abliterated
- Calibracion y conjuntos de evaluacion: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc/tree/main/calibration
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Dataset NousResearch/arete-data-pairs: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Dataset harness-hub/termgrade-train-harbor: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
- Dataset ai-and/termgrade-environments: https://huggingface.co/datasets/ai-and/termgrade-environments
