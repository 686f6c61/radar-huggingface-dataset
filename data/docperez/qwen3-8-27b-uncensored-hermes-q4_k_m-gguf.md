# DocPerez/Qwen3.8-27B-Uncensored-hermes-Q4_K_M-GGUF

## Resumen

Qwen3.8-27B-Uncensored-hermes-Q4_K_M es una cuantizacion GGUF del modelo Qwen3.8-27B, un transformer hibrido de 27.320.697.856 parametros desarrollado originalmente por Qwen, sobre el que se han aplicado dos transformaciones encadenadas: una ablacion de rechazos (abliteration) que elimina el comportamiento de negativa del modelo, y la fusion de un adaptador LoRA de tipo Hermes orientado a uso agentico. El resultado lo publica el usuario DocPerez en Hugging Face bajo licencia Apache-2.0, empaquetado para llama.cpp con cuantizacion Q4_K_M y un proyector de vision separado en F16.

El objetivo declarado del merge es conservar el comportamiento libre de rechazos del modelo base abliterado e incorporar la "disciplina agentica" del adaptador: menos desvios en tareas multi-paso, menos llamadas a herramientas innecesarias y un numero notablemente inferior de tokens generados por tarea bajo el harness Hermes. El adaptador es un PEFT LoRA con rango 32 y alpha 64, fusionado sobre una copia Q8_0 del base para minimizar la perdida de senal antes de cuantizar a 4 bits.

Es relevante ahora porque combina tres tendencias del ecosistema abierto: modelos con capacidad de vision y tool calling ejecutables en una sola maquina, adaptadores especializados en comportamiento agentico, y versiones sin censura para investigacion sobre alineamiento y seguridad. El autor advierte explicitamente de que esta combinacion concreta no ha sido evaluada con benchmarks y de que la cuantizacion Q4_K_M diluye parte del efecto del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido SSM/attention (64 capas FFN principales, 16 capas de atencion con q/k/v/o_proj, 48 bloques de atencion lineal SSM, cabeza MTP en capa 64) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens recomendados; 262.144 soportados con mayor coste de prefill y presion de memoria |
| Tipos de cuantizacion | Q4_K_M (publicada); el autor menciona Q6_K y Q8_0 como alternativas mas fieles |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de vision en GGUF F16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una pila hibrida que combina 16 capas con atencion clasica (modulos q/k/v/o_proj) y 48 bloques de atencion lineal de tipo SSM, mas una cabeza MTP (multi-token prediction) en la capa 64. El adaptador Hermes es un PEFT LoRA con rango 32, alpha 64 y escala 2.0, entrenado sobre q/k/v/o_proj y gate/up/down_proj; esos modulos existen solo en las 16 capas de atencion y en las 64 capas FFN, de modo que los 48 bloques SSM y la cabeza MTP quedan fuera del adaptador y no fueron modificados.

El proceso de construccion fue: conversion del LoRA a GGUF en F16, fusion sobre una copia Q8_0 del modelo abliterado (elegida deliberadamente frente a la version de 4 bits porque el delta del LoRA es de aproximadamente 0,15-0,25 % del RMS de los pesos, y fusionarlo sobre pesos ya cuantizados a 4 bits habria enterrado buena parte de la senal bajo el ruido de cuantizacion), y cuantizacion final con `llama-quantize --allow-requantize` a Q4_K_M. El proyector de vision se distribuye sin modificar en F16, ya que ni la abliteracion ni el LoRA tocan la torre de vision. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset del modelo base, ni si hubo RLHF o DPO mas alla del adaptador Hermes.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Generacion de codigo, con respuestas descritas como coherentes en las pruebas de humo del autor.
- Entrada de imagen junto con texto (image-text-to-text) mediante el proyector `mmproj` en F16.
- Tool calling y function calling, reforzados por el adaptador Hermes.
- Comportamiento agentico multi-paso con menor numero de llamadas a herramientas y de tokens por tarea.
- Modo thinking desactivable; el adaptador esta entrenado para uso con thinking off, y activarlo cuesta aproximadamente 3 veces mas tokens sin mejora significativa.
- Multilingue limitado a ingles y chino.
- Comportamiento sin rechazos (uncensored) heredado del base abliterado.

## Casos de uso

- Agentes de codigo en local: el modelo puede ejecutar bucles de tool calling sobre un repositorio y editar ficheros; el adaptador Hermes reduce las llamadas redundantes y los tokens generados por tarea, lo que abarata el coste por iteracion en una maquina unica.
- Automatizacion de terminal y shell: con contexto de 131k tokens puede mantener el estado de una sesion larga de comandos y razonar sobre la salida acumulada, adecuado para tareas de tipo Terminal-Bench en entornos aislados.
- Analisis de capturas y diagramas: al aceptar entrada de imagen mediante el proyector F16, sirve para extraer texto de pantallas, interpretar diagramas de arquitectura o revisar interfaces y generar codigo a partir de ellas.
- Asistente de desarrollo en LM Studio o llama.cpp: el formato GGUF Q4_K_M de 16 GiB cabe en equipos con 48 GB de memoria unificada, lo que permite un asistente privado sin dependencia de API externa.
- Investigacion sobre alineamiento y seguridad: al carecer de ajuste de seguridad, es util para estudiar comportamientos de rechazo, ablacion de direcciones de negativa y robustez frente a prompts adversarios en un entorno controlado.
- Procesamiento de documentacion tecnica bilingue ingles-chino: con 131k de contexto puede resumir o extraer informacion de manuales y especificaciones extensas en esos dos idiomas.
- Pipelines de extraccion de datos estructurados: el soporte de function calling permite definir esquemas JSON y forzar salidas parseables en procesos batch ejecutados con llama-server.

## Benchmarks y rendimiento

El autor no ha evaluado esta combinacion concreta. Los unicos datos publicados corresponden al adaptador Hermes sobre el modelo base original (no abliterado) en BF16 y con 131k de contexto:

| Benchmark | Resultado del adaptador sobre base original | Este merge (abliterado + Q4_K_M) |
|---|---|---|
| SWE-bench Pro | 43,1 % | no evaluado |
| Terminal-Bench 2.1 (thinking off) | 58,8 % | no evaluado |

El autor advierte de que la abliteracion modifica los mismos componentes del flujo residual contra los que se entreno el adaptador, por lo que la transferencia de esas cifras debe considerarse parcial y no exacta. Tampoco se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el fichero Q4_K_M ocupa 16,0 GiB y el proyector de vision 0,93 GiB, es decir, aproximadamente 17 GiB de pesos en total. Con cache KV en q8_0 y contexto de 131k, el autor situa el objetivo en torno a 48 GB de memoria unificada.
- GPU recomendadas: no se especifican modelos concretos; por volumen de pesos, una GPU de 24 GB no permite cargar el modelo completo en VRAM con contexto largo, mientras que aceleradores de 48 GB o mas (A100 80 GB, H100, o memoria unificada de Apple Silicon de 48 GB o superior) son el objetivo natural.
- Cabe en GPU de consumo: si, en configuraciones con memoria unificada de 48 GB o mas; en GPUs discretas de 24 GB requeriria descarga parcial a CPU y perderia buena parte del rendimiento.
- Opciones de despliegue: llama.cpp (`llama-server` con `--flash-attn on`, `--cache-type-k q8_0`, `--cache-type-v q8_0`, `--reasoning off`) y LM Studio. No se menciona soporte de vLLM ni TGI para este fichero GGUF.
- Latencia y throughput: no disponibles. El autor senala que mantener el thinking activado es el mayor coste de latencia por respuesta y que el contexto de 262k incrementa bruscamente el coste de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| DocPerez/Qwen3.8-27B-Uncensored-hermes-Q4_K_M | 27,3 B | 131k (262k max.) | Si (mmproj F16) | Apache-2.0 | GGUF Q4_K_M | Sin censura, adaptador agentico, sin benchmarks propios |
| orcarouter/Qwen3.8-27B-Uncensored | 27,3 B | no disponible | Si | Apache-2.0 | safetensors/GGUF | Base abliterado sin adaptador Hermes; conserva rechazos eliminados pero sin disciplina agentica |
| harness-hub/Qwen3.8-27B-hermes-adapted | 27,3 B | 131k | no disponible | Apache-2.0 | adaptador PEFT | Adaptador Hermes sobre base original con rechazos; SWE-bench Pro 43,1 % y Terminal-Bench 2.1 58,8 % |
| Qwen/Qwen3.8-27B | 27,3 B | no disponible | Si | Apache-2.0 | safetensors | Modelo original con ajuste de seguridad completo |

## Limitaciones y advertencias

- Ausencia total de ajuste de seguridad: la abliteracion elimina los rechazos y nada en el merge los restaura; el autor declara que la responsabilidad de uso recae en quien despliega el modelo.
- Sin evaluacion real de esta combinacion: solo se han hecho pruebas de humo (carga, respuestas coherentes, ausencia de tokens de razonamiento con `--reasoning off`, verificacion numerica de los deltas del merge).
- Perdida de fidelidad por cuantizacion: un delta de rango 32 con aproximadamente 0,2 % del RMS de los pesos queda cerca del ruido de la cuantizacion a 4 bits; Q6_K o Q8_0 reproducirian mejor el modelo previsto si hay memoria suficiente.
- Transferencia parcial de las ganancias del adaptador: la abliteracion actua sobre los mismos componentes del flujo residual contra los que se entreno el LoRA.
- Cobertura incompleta del adaptador: los 48 bloques SSM y la cabeza MTP no fueron entrenados ni modificados.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de veracidad ni de tasas de error en la informacion disponible.
- Contexto largo con rendimiento decreciente: a 262k el coste de prefill y la presion de memoria suben con fuerza y la atencion se diluye.
- Thinking activado penaliza fuertemente la latencia (unas 3 veces mas tokens) sin mejora apreciable para este adaptador.
- Licencia Apache-2.0 heredada, que permite uso comercial, pero sin ninguna garantia por parte del autor del merge.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DocPerez/Qwen3.8-27B-Uncensored-hermes-Q4_K_M-GGUF
- Modelo base abliterado: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Adaptador Hermes: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Fuente de fusion en 8 bits: https://huggingface.co/bartowski/orcarouter_Qwen3.8-27B-Uncensored-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
