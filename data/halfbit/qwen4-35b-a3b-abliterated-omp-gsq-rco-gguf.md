# halfbit/Qwen4-35B-A3B-abliterated-omp-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-omp-GSQ-RCO-GGUF es una publicacion comunitaria de pesos cuantizados en formato GGUF del modelo Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura "A3B". El repositorio lo mantiene el usuario halfbit y combina dos linajes: por un lado, la variante "abliterated" de SC117 con las tecnicas GSQ y RCO; por otro, una LoRA de terceros (wolfiesch/Qwen4-35B-A3B-omp-v3-lora) orientada a "omp" y a agentes de programacion, con un adaptador de harness.

El modelo resuelve el problema de ejecutar un MoE de 35B en hardware modesto mediante cuantizacion GGUF, y a la vez ofrece una variante sin los filtros de rechazo tipicos del modelo base ("abliterated" / "uncensored"). Es relevante ahora porque el ecosistema de runtimes locales (llama.cpp, Ollama, LM Studio) permite ejecutar modelos MoE con pocos parametros activos a velocidades altas, y porque las publicaciones comunitarias de este tipo reducen la barrera para experimentar con agentes de codigo autoalojados.

Se trata de un repositorio con acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La informacion disponible no detalla los hiperparametros de cuantizacion, ni el dataset de entrenamiento, ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun la etiqueta "moe" |
| Parametros totales | 35.000 millones (segun la denominacion Qwen4-35B-A3B) |
| Parametros activos | aproximadamente 3.000 millones (segun "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo pesa 16,1 GB; no se detallan los niveles concretos: Q4_K_M, Q5_K_M, etc.) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria: gguf) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) derivada de Qwen4-35B-A3B, con 35B parametros totales y unos 3B activos por token. El repositorio no documenta el numero de capas, el numero de expertos, la dimension oculta, el mecanismo de atencion ni la longitud de contexto de entrenamiento, por lo que esos datos figuran como no disponibles.

El linaje de pesos indica una cadena de modificaciones: el modelo base Qwen4-35B-A3B se somete a un proceso de "abliteration" (modificacion de pesos para reducir los comportamientos de rechazo), se le aplican las tecnicas identificadas como GSQ y RCO (no se describe su naturaleza en la informacion disponible), y despues se fusiona con la LoRA wolfiesch/Qwen4-35B-A3B-omp-v3-lora, orientada a "omp" y a tareas de agente de codigo, con un adaptador ("harness-adapter") y fusion de LoRA ("lora-merge"). El repositorio referencia dos articulos, arXiv:2604.18556 y arXiv:2605.00649, que probablemente describen las tecnicas GSQ y RCO; no se aporta su contenido. No hay informacion sobre tokens de entrenamiento, composicion del dataset, RLHF o DPO, ni innovaciones de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en formato GGUF, apta para runtimes locales.
- Razonamiento y programacion orientados a agentes ("coding-agent"), segun las etiquetas del repositorio y la LoRA omp.
- Capacidades de agente y ejecucion de tareas multi-paso derivadas de la LoRA de harness ("harness-adapter").
- Comportamiento sin filtros de rechazo ("abliterated", "uncensored"), que reduce las negativas del modelo base.
- Multilingue: no confirmado; no hay lista de idiomas soportados.
- Tool calling / function calling: no documentado en la informacion disponible.
- Vision, audio, modo "thinking": no documentado; las etiquetas no lo mencionan.
- Eficiencia de inferencia propia de un MoE con ~3B parametros activos.

## Casos de uso

- Asistente de codigo autoalojado: desplegar el GGUF en llama.cpp u Ollama para autocompletado y generacion de parches en un IDE, aprovechando los ~3B parametros activos para velocidad interactiva en GPU de consumo.
- Agente de CI/CD para correccion de errores: integrar el modelo como agente multi-paso que lea logs de tests y proponga parches, apoyandose en la LoRA de agente de codigo ("omp" / harness).
- Entorno de investigacion sobre alineacion y seguridad: usar la variante "abliterated" para estudiar diferencias de comportamiento frente al modelo base en condiciones controladas.
- Cuaderno de pruebas sin censura para redaccion tecnica delicada (seguridad ofensiva, analisis de malware en laboratorio), donde el modelo base rechaza solicitudes legitimas.
- Entrenamiento y evaluacion de harness de agentes: el adaptador de harness incluido permite experimentar con interacciones multi-turno y eleccion de herramientas.
- Evaluacion comparativa de cuantizaciones GGUF: el repo ofrece pesos MoE de 35B en 16,1 GB, lo que permite medir perdida de calidad frente a cuantizaciones mayores en una misma GPU.
- Prototipos locales de asistente de terminal o CLI con contexto limitado; adecuado cuando no se quiere depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye puntuaciones de MMLU, HumanEval, GSM8K ni de evaluaciones propias de la cuantizacion GSQ/RCO o del proceso de abliteration.

## Requisitos de hardware

- VRAM estimada: el repo pesa 16,1 GB, por lo que una cuantizacion Q4–Q5 tarda ese orden de magnitud en memoria. Con 24 GB de VRAM (RTX 4090, 3090, A10) se ejecuta con holgura y algo de contexto adicional; con 16 GB (RTX 4080, 5070 Ti) puede requerir cuantizacion menor u offload parcial.
- GPU recomendadas: RTX 4090 / RTX 3090 (24 GB) para uso local confortable; A100 40/80 GB, H100 o L40S para despliegues multiusuario. En GPU de 12 GB (RTX 4070, 3060 12 GB) cabe con cuantizacion muy agresiva o descargando capas a CPU.
- Consumer GPU: si, cabe en RTX 4090, 3090 y 4080 con cuantizacion adecuada; en 12 GB esta al limite.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, kobold.cpp y servidores compatibles con GGUF (llama-server). vLLM y TGI requeririan convertir a safetensors y no se documentan para esta publicacion.
- Latencia y throughput: no disponibles. Al ser un MoE con ~3B activos, se espera un throughput alto para su tamano en GPU moderna, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| halfbit/Qwen4-35B-A3B-abliterated-omp-GSQ-RCO-GGUF (este) | 35B totales, ~3B activos | no disponible | Apache 2.0 | GGUF, acceso restringido (gated) |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF (modelo base del merge) | 35B totales, ~3B activos | no disponible | no disponible | GGUF |
| Qwen4-35B-A3B (modelo original) | 35B totales, ~3B activos | no disponible | no disponible en esta informacion | no disponible |
| wolfiesch/Qwen4-35B-A3B-omp-v3-lora | LoRA sobre Qwen4-35B-A3B | no disponible | no disponible | LoRA |

La comparativa se limita a los componentes del linaje porque no hay datos de terceros ni puntuaciones de benchmark en la informacion disponible.

## Limitaciones y advertencias

- Las tecnicas de abliteration reducen los rechazos pero pueden degradar la calidad en tareas sensitivas, aumentar la probabilidad de salidas inapropiadas o afectar la calibracion del modelo.
- Riesgo de alucinacion no medido; al no haber benchmarks, no es posible estimar su fiabilidad en matematicas, razonamiento o codigo.
- La fusion de LoRA y la posterior cuantizacion GGUF pueden introducir perdida de calidad respecto al modelo original; no hay evaluaciones documentadas.
- Contexto maximo e idiomas soportados sin documentar; conviene verifyar el limite real de contexto en el runtime antes de usarlo en produccion.
- Licencia Apache 2.0 en este repositorio, pero las licencias del modelo base y de la LoRA de origen no se detallan; conviene revisarlas antes de uso comercial.
- El acceso es restringido (gated): hay que aceptarlo y las condiciones pueden cambiar sin aviso.
- Es una publicacion comunitaria con 152 descargas y 5 likes en el momento de redactar; no hay mantenimiento garantizado ni soporte.
- Etiqueta "uncensored": puede generar contenido no apto para usuarios finales sin moderacion adicional.
- No hay informacion sobre soporte de tool calling, aunque las etiquetas sugieren uso como agente; debe probarse antes de confiar en llamadas a funciones.

## Enlaces

- Hugging Face: https://huggingface.co/halfbit/Qwen4-35B-A3B-abliterated-omp-GSQ-RCO-GGUF
- Modelo base (GGUF abliterated): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- LoRA omp: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-lora
- Articulo referenciado: https://arxiv.org/abs/2604.18556
- Articulo referenciado: https://arxiv.org/abs/2605.00649
