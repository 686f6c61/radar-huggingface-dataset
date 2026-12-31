# dgjy/DeepSeek-V4-Flash-0731-ZeroDRAM

## Resumen

DeepSeek V4 Flash 0731 ZeroDRAM es una version reempaquetada y cuantizada del modelo MoE deepseek-ai/DeepSeek-V4-Flash-0731, preparada por el usuario dgjy para el runtime ZeroDRAM. El modelo original cuenta con 284.000 millones de pesos en una arquitectura de mezcla de expertos con 11.008 expertos, de los cuales solo 258 se activan por token, lo que permite ejecutarlo con un minimo de 3,3 GB de memoria RAM descargando los expertos relevantes desde disco SSD.

El problema que resuelve es la barrera de memoria: el archivo completo ocupa 114 GB (frente a 167 GB del original) y nunca necesita caber entero en RAM, solo los pesos compartidos y los expertos activados en cada paso. Segun la model card, esto permite inferencia en maquinas sin GPU dedicada, desde un MacBook Air M4 de 16 GB hasta maquinas virtuales con CPU Xeon o EPYC, a cambio de una latencia muy dependiente de la velocidad del disco (entre 0,23 y 4,2 segundos por token segun el limite de memoria configurado).

Es relevante para desarrolladores e investigadores que quieran evaluar modelos MoE de gran escala en hardware modesto, aunque con las advertencias importantes de que los pesos no son los originales (fueron recomprimidos) y de que solo funciona con el runtime ZeroDRAM 3.0 o superior, no con llama.cpp, Transformers u otros motores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 11.008 expertos, 258 activos por token |
| Parametros totales | 284.000 millones (284B) |
| Parametros activos | 258 de 11.008 expertos (aproximadamente el 3% del modelo por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Compresion propietaria de ZeroDRAM (formato .zdram); no se especifican niveles de cuantizacion estandar (GGUF, AWQ, etc.) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | .zdram (formato propietario de ZeroDRAM, 114 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con 284.000 millones de parametros totales y 11.008 expertos, de los que cada token activa 258 (aproximadamente un 3% del modelo) mas los pesos compartidos por todos los tokens. El reempaquetado ZeroDRAM redondea y recomprime los pesos del modelo original mediante su compresor propietario, reduciendo el archivo de 167 GB a 114 GB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo original. La model card indica que el archivo esta disenado para descargar los expertos bajo demanda desde el disco SSD: cada experto no residente en memoria implica una lectura de 10 MB. La divergencia medida respecto al original (en textos no usados para la compresion) es de 0,064; en chats, codigo, matematicas y cadenas de pensamiento la divergencia baja a 0,012-0,017, mientras que en idiomas distintos del ingles y conocimiento enciclopedico sube a 0,18.

## Capacidades

- Generacion de texto y conversacion en ingles y chino.
- Razonamiento con modo de pensamiento opcional (activado con `--think` o boton en la interfaz; hace referencia a etiquetas think).
- Codigo y matematicas, con divergencia baja respecto al original (0,012-0,017).
- Soporte de interfaz compatible con OpenAI mediante el subcomando `serve`, lo que permite integracion con herramientas que hablan ese protocolo.
- Inferencia sin GPU y con memoria limitada configurable mediante el parametro `--memory` (en MB), que afecta la velocidad pero no las respuestas.
- No se documentan capacidades de vision, audio, tool calling o agentes en la informacion proporcionada.

## Casos de uso

- Inferencia local en portatil sin GPU: ejecutar un MoE de 284B en un MacBook Air M4 de 16 GB con 8 GB de limite de memoria y 0,7-0,8 s por token, util para prototipado y pruebas de razonamiento en equipos personales.
- Evaluacion de modelos de gran escala en maquinas virtuales: con 24-100 GB de memoria y disco rapido se obtienen 0,23-0,75 s por token, adecuado para laboratorios con CPU Xeon/EPYC sin acelerador.
- Servicio compatible con OpenAI en entornos de bajos recursos: usar `zerodram serve deepseek-v4-flash` para exponer una API que hablen clientes existentes, aceptando la latencia segun el hardware.
- Tareas de codigo y matematicas: la compresion conserva las respuestas cercanas al original en estas areas (divergencia 0,012-0,017), lo que permite usarlo para generacion de codigo asistida en entornos aislados.
- Experimentos de razonamiento con modo think: activar `--think` para obtener cadenas de pensamiento en tareas complejas, con la paciencia necesaria segun el limite de memoria.
- Archivado y distribucion offline: un unico archivo de 114 GB con hash SHA-256 publicado, replicable en entornos sin acceso a la nube para pruebas reproducibles.
- Comparacion de comportamiento cuantizado: evaluar la perdida de calidad del reempaquetado (divergencia 0,064, MMLU 83,1% frente a 84,9% del original) para decidir si el ahorro de 53 GB compensa.

## Benchmarks y rendimiento

| Metrica | Original (167 GB) | Este archivo (114 GB) |
|---|---|---|
| Tamano | 167 GB | 114 GB |
| Divergencia respecto al original | 0 (referencia) | 0,064 |
| MMLU (498 preguntas, sin pensamiento) | 84,9% | 83,1% |

No se han publicado resultados de benchmarks de la ficha del modelo original en la informacion disponible; los datos anteriores provienen de la model card de este reempaquetado.

Rendimiento en inferencia (de la model card):

| Limite de memoria | Segundos por token | Maquina |
|---|---|---|
| 8 GB | 0,7-0,8 | MacBook Air M4, 16 GB, SSD interno |
| 4 GB | 4,2 | AMD EPYC, VM con disco lento (250 MB/s) |
| 8 GB | 3,6 | AMD EPYC, VM con disco lento |
| 24 GB | 0,75 | Intel Xeon, VM, prompts y tokens mezclados |
| 100 GB | 0,23 | Intel Xeon, VM, prompts y tokens mezclados |

## Requisitos de hardware

- Memoria minima: 3,3 GB de RAM siempre residente; el resto de expertos se leen del disco cuando se necesitan (10 MB por experto no residente).
- Sin GPU: la inferencia se hace en CPU o Apple Silicon; no se requiere tarjeta grafica.
- Almacenamiento: el archivo .zdram ocupa 114 GB y debe residir en un SSD rapido dentro de la maquina para obtener la velocidad indicada; con discos lentos (250 MB/s) la latencia sube a 3,6-4,2 s por token.
- Equipos de referencia del autor: MacBook Air M4 (16 GB), AMD EPYC en VM, Intel Xeon en VM.
- Opciones de despliegue: exclusivamente ZeroDRAM 3.0 o superior (aplicacion para Mac/Windows/Linux o binarios), con subcomandos `get`, `chat` y `serve` (interfaz compatible con OpenAI). No funciona con llama.cpp, Transformers, Ollama ni vLLM.
- Latencia y throughput estimados: de 0,23 a 4,2 segundos por token segun memoria y disco; no se publican valores de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad referenciada | Licencia | Runtime |
|---|---|---|---|---|---|
| DeepSeek V4 Flash 0731 ZeroDRAM (este) | 284B totales, 258 expertos activos | no disponible | MMLU 83,1% | MIT | Solo ZeroDRAM |
| DeepSeek V4 Flash 0731 original | 284B totales | no disponible | MMLU 84,9% | MIT | Transformers y otros motores compatibles |
| Qwen3 30B-A3B-Instruct-2507 ZeroDRAM | 30B totales, 3B activos | no disponible | no disponible | no disponible | Solo ZeroDRAM |

El autor recomienda Qwen3 30B-A3B-Instruct-2507-ZeroDRAM para respuestas rapidas en equipos pequenos, ya que su tamano y numero de expertos activos son sustancialmente menores. Para comparativas con otros MoE de gran escala (Mixtral, DeepSeek V3, Llama 4, etc.) no hay datos disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos no son los originales: fueron redondeados y recomprimidos, por lo que las respuestas difieren; la divergencia media es 0,064 y llega a 0,18 en idiomas no ingleses y conocimiento enciclopedico.
- El modelo no ha sido creado ni verificado por DeepSeek; no debe asumirse soporte oficial.
- Compatibilidad exclusiva con ZeroDRAM 3.0 o superior; no es posible cargarlo en llama.cpp, Transformers, Ollama, vLLM ni otras herramientas.
- Idiomas limitados a ingles y chino; el rendimiento degrada notablemente fuera del ingles.
- Latencia elevada dependiente del disco y del limite de memoria: hasta 4,2 s por token con 4 GB y disco lento, lo que lo hace poco apto para usuarios interactivos en hardware modesto.
- Riesgo de alucinacion aumentado en conocimiento enciclopedico respecto al original (divergencia 0,18).
- Sin datos disponibles sobre longitud de contexto, sesgos, seguridad o entrenamiento; no hay informacion sobre restricciones adicionales de uso comercial mas alla de la licencia MIT.
- El modelo esta disenado para ejecutarse con el modo de pensamiento desactivado por defecto; activarlo incrementa el tiempo de respuesta.

## Enlaces

- Repositorio del modelo: https://huggingface.co/dgjy/DeepSeek-V4-Flash-0731-ZeroDRAM
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Proyecto ZeroDRAM (GitHub): https://github.com/zerodram/zerodram
- Compresor ZeroDRAM: https://github.com/zerodram/zerodram/tree/main/large
- Resultados detallados: https://github.com/zerodram/zerodram/blob/main/docs/results.md#deepseek-v4-flash
- Aplicacion Mac: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-mac.zip
- Programa Windows: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-windows.zip
- Linux x86-64: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-x86_64.tar.gz
- Linux arm64: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-aarch64.tar.gz
- Qwen3 30B ZeroDRAM (alternativa recomendada por el autor): https://huggingface.co/zerodram/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM
