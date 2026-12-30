# dgjy/gpt-oss-20b-ZeroDRAM

## Resumen
`dgjy/gpt-oss-20b-ZeroDRAM` es una redistribución cuantizada de `openai/gpt-oss-20b` pensada para ejecutarse en equipos sin GPU dedicada mediante el runtime ZeroDRAM, que descarga expertos desde SSD cuando no caben en memoria. Se publican dos ficheros: `gpt-oss-20b.zdram` (11,5 GB, todos los expertos en precisión original) y `gpt-oss-20b-fast.zdram` (10,5 GB, con 87 de 768 expertos comprimidos a 1,6 bits por peso). El repositorio completo ocupa 38,9 GB.

La propuesta es relevante porque mantiene el modelo de 21 000 millones de parámetros en un presupuesto de unos 8 GB de memoria en un MacBook Air M4 de 16 GB sin ventilador, con velocidades medidas de 17-36 tokens/s con 8 GB (mediana 31) y de 20-64 tokens/s para el fichero rápido (mediana 49). El fichero rápido, publicado el 29 de diciembre de 2026, sustituye al original, que fallaba en 12 de 16 tareas de generación de código.

Esta ficha se basa únicamente en la información del repositorio y de su model card; el autor no es OpenAI y el modelo no cuenta con resultados de benchmarks estándar publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 24 capas y 32 expertos por capa; un token usa 4 de 32 expertos |
| Parámetros totales | 21 000 millones (según el repositorio); 768 expertos, ~13 MB por experto |
| Parámetros activos | No disponible de forma explícita; el uso de 4 de 32 expertos por capa sugiere un subconjunto reducido, pero no se da la cifra exacta |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Entrada/activaciones de cada matriz redondeadas a 8 bits; pesos fuera de los expertos en 6-9 bits; expertos a precisión original en `gpt-oss-20b.zdram` y 87 expertos a 1,6 bits/peso en `gpt-oss-20b-fast.zdram` |
| Idiomas soportados | Inglés, italiano, alemán, francés, español |
| Licencia | Apache-2.0 (heredada de OpenAI), acompañada de la `USAGE_POLICY` del original |
| Formato de pesos | Propietario `zerodram` (.zdram), no compatible con GGUF ni safetensors |

## Arquitectura y entrenamiento
El modelo base, `openai/gpt-oss-20b`, es una red MoE de 21 000 millones de parámetros con 24 capas y 32 expertos por capa, de los que cada token activa 4. Los ficheros `gpt-oss-20b.zdram` y `gpt-oss-20b-fast.zdram` no son reentrenamientos: mantienen los expertos bit a bit en el fichero principal (y casi todos en el rápido) y cuantizan los pesos restantes mediante el conversor de ZeroDRAM. La ejecución usa un runtime de offload sobre SSD con predicción de expertos, por lo que el límite `--memory` solo controla la memoria residente y no altera las respuestas.

Los detalles del entrenamiento del modelo base (corpus, tokens procesados, uso de RLHF/DPO) no están disponibles en el repositorio. El fichero rápido se distingue por comprimir 87 expertos poco usados a 1,6 bits/peso, lo que reduce el tamaño en 1 GB a costa de un ligero deterioro semántico.

## Capacidades
- Generación de texto y conversación, con pensamiento opcional mediante las etiquetas think activables con `--think` o en la interfaz chat.
- Razonamiento y matemáticas: 36 de 40 cálculos verificados con el fichero principal y 38 de 40 con el rápido.
- Programación: 120 de 120 programas funcionales en el fichero principal y 118 de 120 en el rápido (Python, JavaScript, SQL).
- Multilingüe en inglés, italiano, alemán, francés y español.
- Interfaz compatible con OpenAI (`serve --open`) para consumir el modelo desde otras aplicaciones.
- Sin soporte documentado de tool calling, agentes, visión ni audio.

## Casos de uso
- Asistente de programación en un portátil sin GPU: la generación de Python, JavaScript y SQL se valida en 88-90 de 90 tareas, adecuada para autocompletar y revisar código con 8 GB de RAM.
- Cálculo simbólico y resolución de problemas matemáticos en equipos modestos, con 1-2 fallos sobre 40 casos medidos a temperatura 0,6.
- Chat en español, francés, italiano y alemán como alternativa local: la divergencia media es de 0,013 frente al original sobre 3 850 tokens.
- Prototipado de aplicaciones con interfaz OpenAI (`serve --open`), exponiendo el modelo a clientes HTTP mientras ZeroDRAM gestiona el offload.
- Evaluación comparativa de cuantizaciones: el fichero principal sirve como referencia de alta fidelidad (divergencia de 0,007) para medir otras variantes.
- Consultas de razonamiento en entornos aislados con SSD rápido y sin tarjeta gráfica, activando el modo think solo cuando la tarea lo requiere.
- Educación y experimentación con modelos MoE en hardware de consumo (MacBook Air M4 de 16 GB).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor proporciona métricas propias:

| Prueba | gpt-oss-20b.zdram | gpt-oss-20b-fast.zdram |
|---|---|---|
| Python (30 tareas, 3 repeticiones) | 90/90 | 88/90 |
| JavaScript (5 tareas, 3 repeticiones) | 15/15 | 15/15 |
| SQL (5 tareas, 3 repeticiones) | 15/15 | 15/15 |
| Cálculos (40) | 36/40 | 38/40 |
| Tamaño | 11,5 GB | 10,5 GB |
| Tokens/s (MacBook Air M4, 16 GB) | 20-47, mediana 40 | 20-64, mediana 49 |

Fidelidad frente al original:

| Contexto | Divergencia | Mismo token más probable | Pérdida original vs. fichero |
|---|---|---|---|
| Respuestas (16 conversaciones) | 0,007 | 97,2% | 1,306 vs. 1,306 |
| Precontexto (entrada, mensaje de sistema, pregunta) | 0,055 | 88,3% | 5,180 vs. 5,219 |

Desglose de divergencia del fichero rápido frente al principal sobre 3 850 tokens: código 0,008 (98,2%), matemáticas 0,007 (97,8%), datos 0,007 (96,5%), italiano 0,012 (96,7%), otros idiomas 0,012 (94,5%), conversación 0,020 (94,2%), ciencia 0,021 (93,9%); media 0,013 y 96,1% de coincidencia en el token más probable.

## Requisitos de hardware
- Memoria: el fichero principal cabe en 8 GB de RAM con velocidad razonable; con 6 GB baja a 8-23 tokens/s (mediana 13) y con 4 GB a unos 6 tokens/s.
- Primer token: 0,8 s con 8 GB, 1,5 s con 6 GB y 1,8 s con 4 GB.
- Almacenamiento: SSD rápido interno obligatorio, ya que los expertos de 13 MB se leen desde disco según se predice su uso.
- GPU: no necesita tarjeta gráfica; probado en MacBook Air M4 de 16 GB sin ventilador.
- Cuantizaciones alternativas: no disponibles; el formato es propietario.
- Despliegue: solo ZeroDRAM 3.3 o superior (el fichero rápido requiere 3.8.1 o superior). Incompatible con llama.cpp, Ollama, vLLM, TGI y Transformers.

## Comparativa con modelos similares
No se han publicado comparativas oficiales en el repositorio más allá de la Notes que indican que, con poca memoria, Qwen3-30B-A3B-Instruct-2507-ZeroDRAM y Qwen4-35B-A3B-ZeroDRAM son más rápidos en el mismo runtime.

| Modelo | Tamaño de fichero | Parámetros | Contexto | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-ZeroDRAM | 10,5-11,5 GB | 21 000 M (MoE) | No disponible | Apache-2.0 | Solo ZeroDRAM |
| openai/gpt-oss-20b | No disponible | 21 000 M (MoE) | No disponible | Apache-2.0 + uso | Safetensors / librerías estándar |
| Qwen3-30B-A3B-Instruct-2507-ZeroDRAM | No disponible | ~30 000 M (MoE) | No disponible | No disponible | Solo ZeroDRAM |
| Qwen4-35B-A3B-ZeroDRAM | No disponible | ~35 000 M (MoE) | No disponible | No disponible | Solo ZeroDRAM |

## Limitaciones y advertencias
- Fichero propietario: no funciona fuera de ZeroDRAM, lo que penaliza la portabilidad y el despliegue en servidores convencionales.
- El fichero rápido comprime 87 expertos a 1,6 bits/peso; el autor recomienda el fichero principal para tareas críticas.
- El primer lanzamiento del fichero rápido (8 456 175 616 bytes) producía programas incorrectos en 12 de 16 tareas y debe descartarse.
- Las métricas son autorreportadas y de baja escala (30 tareas de Python, 40 cálculos, 16 conversaciones); no sustituyen benchmarks estándar.
- No hay datos de sesgos ni de contexto máximo; la ventana de contexto no está documentada.
- Licencia Apache-2.0 con la `USAGE_POLICY` de OpenAI, que puede imponer restricciones adicionales de uso comercial.
- El modelo no ha sido revisado por OpenAI.
- Rinde peor que alternativas MoE de la misma familia ZeroDRAM con poca memoria (Qwen3 30B, Qwen4 35B).

## Enlaces
- Hugging Face: https://huggingface.co/dgjy/gpt-oss-20b-ZeroDRAM
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Repositorio ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM
- Documentación del fichero rápido y correcciones: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/blob/main/docs/large.md#a-lighter-file-and-why-its-first-version-could-not-program
- Mediciones: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/blob/main/docs/results.md#a-lighter-file
- Conversor: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/tree/main/large
- App para Mac: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/releases/latest/download/ZeroDRAM-mac.zip
- Modelos relacionados: https://huggingface.co/dgjy/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM y https://huggingface.co/dgjy/Qwen4-35B-A3B-ZeroDRAM
