# aimlapi/Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-GGUF es una cuantizacion en formato GGUF para llama.cpp del modelo Qwen4-35B-A3B, un transformer de arquitectura MoE (mixture of experts) con 35.000 millones de parametros totales y 3.000 millones activos por token, publicado por el usuario aimlapi. El modelo base es Qwen/Qwen4-35B-A3B y sobre el se ha aplicado un adaptador de eliminacion de rechazos denominado Uncensored 1.8, desarrollado por el equipo Atomic Chat, que se fusiona con los pesos originales para retirar las negativas del modelo a responder determinadas peticiones.

La relevancia de esta publicacion reside en su metodo de cuantizacion: emplea GSQ-RCO de ISTA-DASLab, que asigna bits por tensor en lugar de una distribucion fija. Segun la model card, el archivo IQ3_S recomendado pasa de 31,09 GB a 28,13 GB y genera un 5 % mas rapido en una H100 (7,7 % con MTP) manteniendo el rendimiento en MMLU dentro del ruido estadistico (145 frente a 142 aciertos de 200). El repositorio incluye multiples niveles de cuantizacion (desde IQ1_S hasta IQ3_S) y dos variantes por nivel: RCO-layout-control, recomendada, y GSQ-head-pilot, experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | 262K (segun la model card, en el endpoint de la API) |
| Tipos de cuantizacion | IQ1_S, IQ2_S, IQ3_XXS, Q2_K_XL, IQ3_S (RCO y GSQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen con 35B parametros totales y 3B activos, segun la nomenclatura del repositorio. Sobre el se ha aplicado el adaptador Uncensored 1.8 de Atomic Chat, que elimina los rechazos del modelo y se fusiona en los pesos. La cuantizacion se ha realizado con el metodo GSQ-RCO de ISTA-DASLab: RCO asigna bits por tensor de forma adaptativa, mientras que GSQ es un experimento adicional que re-redondea 3.317 filas de la capa de salida. La model card indica que GSQ no aporto mejoras en las pruebas realizadas (mismo MMLU, KL ligeramente superior y menor velocidad que RCO), por lo que recomienda usar los archivos RCO.

Los archivos incluyen la tabla de n-gramas IQ4_NL y la cabeza MTP (multi-token prediction) integradas. La model card reporta metricas de fidelidad frente al modelo original: con el archivo IQ3_S RCO, la coincidencia top-1 de token baja del 86,66 % al 83,97 % y la divergencia KL sube de 0,141 a 0,206. No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo base ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional en formato GGUF para llama.cpp.
- Razonamiento y tool calling, segun indica la model card para el endpoint de la API.
- Modo de razonamiento (etiquetas think), segun la model card.
- Multi-token prediction (MTP) integrado en los archivos, con ganancias de velocidad de hasta el 7,7 % en H100.
- Comportamiento sin rechazos (uncensored) gracias al adaptador Uncensored 1.8.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: los archivos IQ2_S (24,91 GB) e IQ3_XXS (27,06 GB) permiten ejecutar un MoE de 35B en GPUs con 24-32 GB de VRAM usando llama.cpp, con velocidades de 106-121 tok/s en A100 40 GB.
- Despliegue en servidores con H100: el archivo IQ3_S RCO (28,13 GB) alcanza 130,1 tok/s sin MTP y 136,4 tok/s con MTP en H100 PCIe 80 GB, adecuado para servicios de generacion de texto de baja latencia.
- Experimentacion con modelos sin restricciones de rechazo: util para investigacion sobre alineacion, seguridad y comportamiento de modelos abliterated en entornos controlados.
- Integracion via API compatible con OpenAI: la model card indica que el modelo se sirve en aimlapi/qwen4-35b-a3b-uncensored con contexto de 262K, razonamiento y tool calling, a 0,026 USD por 1M de tokens de entrada y 0,195 USD por 1M de salida.
- Evaluacion comparativa de metodos de cuantizacion: el repositorio incluye pares RCO y GSQ por nivel de cuantizacion con metricas de MMLU, KL y velocidad, lo que permite reproducir comparativas de tecnicas de cuantizacion.
- Generacion de texto en pipelines de llama.cpp: al ser GGUF con tabla de n-gramas IQ4_NL y cabeza MTP, se integra en herramientas como llama.cpp, Ollama o servidores compatibles con GGUF.
- Aplicaciones conversacionales de contexto largo: el endpoint declara 262K de contexto, adecuado para tareas que requieren ventanas extensas, aunque la model card no detalla el rendimiento en contextos largos.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y se midieron con 200 preguntas de MMLU (el azar puntua aproximadamente 50 de 200). Las velocidades de la primera tabla se midieron en H100 PCIe 80 GB; las de la segunda, en A100 SXM4 40 GB y no son comparables entre si.

| Archivo | Tamano (GB) | MMLU / 200 | KL | MTP off (tok/s) | MTP on (tok/s) |
|---|---:|---:|---:|---:|---:|
| Uncensored 1.8 stock (release previo) | 31,09 | 142 | no disponible | 123,9 (H100) | 126,6 (H100) |
| IQ3_S RCO-layout-control | 28,13 | 145 | no disponible | 130,1 (H100) | 136,4 (H100) |
| IQ3_S GSQ-head-pilot | 28,13 | 145 | no disponible | 125,8 (H100) | 135,1 (H100) |
| IQ2_S rco | 24,91 | 145 | 0,36221 | 108,0 (A100) | 116,2 (A100) |
| IQ2_S gsq | 24,91 | 144 | 0,36240 | 108,1 (A100) | 116,0 (A100) |
| IQ3_XXS rco | 27,06 | 136 | 0,24115 | 106,0 (A100) | 121,7 (A100) |
| IQ3_XXS gsq | 27,06 | 136 | 0,24122 | 106,2 (A100) | 121,3 (A100) |
| Q2_K_XL rco | 25,98 | 142 | 0,29754 | 106,8 (A100) | 121,5 (A100) |
| Q2_K_XL gsq | 25,98 | 142 | 0,29766 | 106,9 (A100) | 124,4 (A100) |
| IQ1_S rco | 21,48 | 99 | 0,94056 | 113,0 (A100) | 116,9 (A100) |
| IQ1_S gsq | 21,48 | 98 | 0,94074 | 113,1 (A100) | 117,8 (A100) |

La model card senala que la diferencia de 145 frente a 142 aciertos esta dentro del ruido de muestreo. Para los archivos pequenos, IQ3_XXS tiene el KL mas bajo (0,24115) y Q2_K_XL el siguiente (0,29754); IQ1_S degrada notablemente el rendimiento (99/200). No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo mas overhead. IQ1_S ocupa 21,48 GB, IQ2_S 24,91 GB, Q2_K_XL 25,98 GB, IQ3_XXS 27,06 GB e IQ3_S 28,13 GB.
- GPU recomendadas: H100 PCIe 80 GB (velocidades medidas de 123-136 tok/s) y A100 SXM4 40 GB (velocidades medidas de 106-124 tok/s).
- GPU de consumo: los archivos de 21-28 GB pueden caber en GPUs de 24-32 GB de VRAM (por ejemplo, RTX 3090/4090 de 24 GB con IQ1_S o IQ2_S, y GPUs de 32 GB con IQ3_S), aunque la model card no confirma pruebas en GPUs de consumo.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), servidores compatibles con GGUF y la API de aimlapi (endpoint OpenAI-compatible).
- Latencia y throughput: 106-136 tok/s en A100 40 GB y H100 80 GB segun las tablas; el uso de MTP aporta entre un 3 % y un 8 % adicional segun el archivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU / 200 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen4-35B-A3B-Uncensored 1.8 IQ3_S RCO (este) | 35B MoE (3B activos) | 262K (endpoint) | 145 | apache-2.0 | GGUF en este repo |
| Atomic Chat Qwen4-35B-A3B-Uncensored-GGUF (stock) | 35B MoE (3B activos) | no disponible | 142 | no disponible | GGUF en AtomicChat |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (3B activos) | no disponible | no disponible | no disponible | Hugging Face |
| ISTA-DASLab Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B MoE (3B activos) | no disponible | no disponible | no disponible | GGUF en ISTA-DASLab |

## Limitaciones y advertencias

- El adaptador "abliterated" elimina los rechazos del modelo; puede generar contenido que el modelo base rechazaria y no incorpora las salvaguardas del modelo original.
- La cuantizacion introduce deriva frente al modelo original: coincidencia top-1 del 83,97 % y KL de 0,206 con IQ3_S RCO; en IQ1_S el MMLU cae a 99/200, por lo que no es recomendable para tareas que requieran precision.
- Los archivos GSQ son experimentales y la model card recomienda usar los RCO.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue.
- Licencia apache-2.0 en este repositorio, pero no se detalla la licencia del modelo base ni del adaptador en la informacion disponible; conviene verificar antes de uso comercial.
- El contexto de 262K solo se declara para el endpoint de la API; no se confirma el contexto efectivo de los archivos GGUF.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de pesos o la VRAM; los tamanos reales son los de los archivos (21,48-28,13 GB).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aimlapi/Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Release stock de Atomic Chat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Paper RCO: https://arxiv.org/abs/2605.00649
- Paper GSQ: https://arxiv.org/abs/2604.18556
- API sin censura de aimlapi: https://aimlapi.com/uncensored-ai
- Documentacion de aimlapi: https://docs.aimlapi.com
- Discord de aimlapi: https://discord.gg/pnv9K7D3Dg
- Perfil en X de aimlapi: https://x.com/aimlapi
- GitHub de aimlapi: https://github.com/aimlapi/
