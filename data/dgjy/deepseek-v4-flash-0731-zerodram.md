# dgjy/DeepSeek-V4-Flash-0731-ZeroDRAM

## Resumen

DeepSeek V4 Flash ZeroDRAM es una version cuantizada y reempaquetada del modelo MoE deepseek-ai/DeepSeek-V4-Flash-0731, publicada por el usuario dgjy y preparada especificamente para el runtime ZeroDRAM. El archivo contiene 284.000 millones de parametros en un unico fichero de 114,1 GB (frente a los 167 GB del original) y esta disenado para ejecutarse en equipos sin GPU dedicada: segun el autor, necesita solo 3,3 GB de memoria residente y lee del disco SSD los expertos que cada token requiere (258 de los 11.008 experts).

La relevancia reside en el mecanismo de offload a SSD: cada token activa aproximadamente el 3 % del modelo, de modo que la memoria necesaria no depende del tamano total del fichero y la velocidad depende del disco y del limite de memoria configurado. Es un artefacto de investigacion/experimentacion practica para maquinas con poca RAM, no un sustituto del modelo original: los pesos estan redondeados y ajustados de nuevo por el compresor de ZeroDRAM, lo que introduce divergencia respecto al original (0,064 de divergencia media, con mayor perdida en idiomas distintos del ingles y conocimiento enciclopedico).

El modelo base DeepSeek-V4-Flash-0731 es un MoE con 11.008 expertos y ventana de contexto no detallada en la informacion disponible; esta variante solo soporta ingles y chino, tiene licencia MIT y funciona exclusivamente con ZeroDRAM 3.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Transformer con mezcla de expertos); 11.008 expertos, 258 activos por token |
| Parametros totales | 284.000 millones (pesos descomprimidos); fichero empaquetado de 114,1 GB |
| Parametros activos | 258 de 11.008 expertos por token (aprox. 3 % del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion propietaria del compresor ZeroDRAM (formato .zdram); no soporta GGUF ni safetensors |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | .zdram (unico fichero de 114 GB, SHA-256: 1bc80f5fd0492c5201f528b19c51c129c66f63e767b4fbc195a08f79705a5321) |

## Arquitectura y entrenamiento

El modelo es una derivacion cuantizada (base_model_relation: quantized) de deepseek-ai/DeepSeek-V4-Flash-0731, un modelo de mezcla de expertos con 284.000 millones de parametros y 11.008 experts, de los que 258 se activan por token. No se ha realizado entrenamiento nuevo: los pesos originales fueron redondeados y ajustados de nuevo en una sola pasada por el compresor de ZeroDRAM (directorio `large` del repositorio) para reducir el fichero de 167 GB a 114 GB. La informacion disponible no detalla numero de tokens de entrenamiento, composicion del dataset ni si el modelo base uso RLHF, DPO u otras tecnicas de alineacion.

La innovacion tecnica de esta variante no esta en la arquitectura del modelo sino en el sistema de ejecucion: ZeroDRAM mantiene en memoria un nucleo compartido de 3,3 GB (pesos comunes a todos los tokens) y solicita bajo demanda los expertos del SSD cuando un token los necesita. Cada experto no residente en memoria implica una lectura de disco de aproximadamente 10 MB, por lo que el rendimiento escala con la velocidad del dispositivo de almacenamiento y con el parametro `--memory` (limite de memoria en MB para todo el proceso), que afecta a la velocidad pero, segun el autor, no a la respuesta. El modelo soporta un modo de razonamiento opt-in activable con `--think` o mediante boton en la interfaz de chat.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento: dispone de modo de pensamiento opt-in (`--think`), desactivado por defecto para responder de inmediato.
- Programacion y matematicas: el autor reporta que la divergencia respecto al original es menor en chats, codigo, matematicas y razonamiento (0,012 a 0,017).
- Integracion tipo OpenAI: el subcomando `serve` expone una pagina de chat y una interfaz estilo OpenAI para otros programas.
- Ejecucion en CPU sin GPU con offload de expertos a SSD.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Experimentacion con modelos de gran escala en portatiles: un MacBook Air M4 con 16 GB de RAM puede ejecutar el modelo con un limite de 8 GB a 0,7-0,8 s/token, lo que lo hace adecuado para pruebas exploratorias de razonamiento y generacion en equipos sin GPU dedicada.
- Evaluacion comparativa de tecnicas de compresion: el fichero incluye una tabla de divergencia y MMLU (83,1 % frente a 84,9 % del original), por lo que sirve como material para medir el impacto de la cuantizacion en distintas tareas.
- Chat local por linea de comandos o via navegador: los subcomandos `chat` y `serve --open` permiten usar el modelo como asistente conversacional privado con una interfaz estilo OpenAI para clientes externos.
- Investigacion sobre offload a disco: el modelo es un banco de pruebas para estudiar la relacion entre ancho de banda de SSD, limite de memoria y latencia, con datos publicados para distintos limites (4 GB, 8 GB, 24 GB y 100 GB).
- Generacion de codigo y problemas matematicos en entornos aislados: dado que la degradacion en codigo y matematicas es la menor (0,012-0,017), puede usarse en tareas offline de generacion de scripts sin conexion.
- Pruebas de razonamiento con el modo `--think`: el modo de pensamiento permite evaluar capacidades de razonamiento paso a paso en maquinas con poca memoria, asumiendo latencias mayores.

## Benchmarks y rendimiento

El autor publica dos tipos de medicion en la model card: divergencia de probabilidades respecto al original y aciertos en 498 preguntas de MMLU sin modo de pensamiento.

| Modelo | Tamano | Divergencia | MMLU (498 preguntas) |
|---|---|---|---|
| Original (DeepSeek-V4-Flash-0731) | 167 GB | 0 | 84,9 % |
| Este fichero | 114 GB | 0,064 | 83,1 % |

Desglose por tipo de tarea (divergencia): 0,012 a 0,017 en chats, programacion, matematicas y razonamiento; 0,18 en idiomas distintos del ingles y en conocimiento enciclopedico.

Rendimiento en tiempo por token segun el limite de memoria y la maquina:

| Limite | Segundos por token | Maquina |
|---|---|---|
| 8 GB | 0,7-0,8 | MacBook Air M4, 16 GB, SSD interno |
| 4 GB | 4,2 | AMD EPYC, maquina virtual, disco lento (250 MB/s) |
| 8 GB | 3,6 | AMD EPYC, maquina virtual, disco lento |
| 24 GB | 0,75 | Intel Xeon, maquina virtual, prompts y tokens sueltos mezclados |
| 100 GB | 0,23 | Intel Xeon, maquina virtual, prompts y tokens sueltos mezclados |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria minima: 3,3 GB residentes siempre; el resto de expertos se leen del SSD cuando un token los necesita (aprox. 10 MB por experto no residente).
- VRAM: no requiere GPU; funciona en CPU.
- GPU recomendadas: no aplica; el runtime ZeroDRAM esta orientado a CPU con SSD. No se menciona aceleracion por GPU en la documentacion disponible.
- Equipos probados por el autor: MacBook Air M4 (16 GB, SSD interno), maquinas virtuales con AMD EPYC y con Intel Xeon.
- Almacenamiento: es imprescindible un SSD rapido dentro del equipo; con disco de 250 MB/s la latencia sube a 4,2 s/token con 4 GB de limite.
- Opciones de despliegue: exclusivamente ZeroDRAM 3.0 o superior (CLI `zerodram get/chat/serve`, app para Mac con descarga automatica). No funciona con llama.cpp, Ollama, vLLM, TGI ni Transformers.
- Latencia observada: de 0,23 s/token (100 GB de limite en Xeon) a 4,2 s/token (4 GB en EPYC con disco lento).
- Throughput: no disponible de forma explicita; se deduce de los segundos por token publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash-0731 (original) | 284.000 M (MoE, 11.008 expertos) | no disponible | MMLU 84,9 % en 498 preguntas | MIT | Hugging Face |
| Este fichero (ZeroDRAM) | 284.000 M empaquetados en 114 GB | no disponible | MMLU 83,1 %; divergencia 0,064 | MIT | Hugging Face + ZeroDRAM |
| Qwen3 30B A3B Instruct 2507 ZeroDRAM | 30.000 M (MoE, 3.000 M activos) | no disponible | no disponible | no disponible | Hugging Face, mismo runtime |

El autor recomienda Qwen3 30B A3B Instruct 2507 ZeroDRAM cuando se prioriza velocidad en un ordenador pequeno; no se aportan datos numericos de comparacion para ese modelo en la informacion disponible. No se identifican otros modelos comparables en la misma categoria (MoE de gran escala con offload a SSD) en la informacion proporcionada.

## Limitaciones y advertencias

- No son los pesos originales: el redondeo y reajuste del compresor cambia las respuestas; la divergencia media es 0,064 y alcanza 0,18 en conocimiento enciclopedico e idiomas distintos del ingles.
- Exclusividad de runtime: solo funciona con ZeroDRAM 3.0 o superior; no es compatible con llama.cpp, Transformers, Ollama ni otros frameworks.
- Velocidad dependiente del disco: con 4 GB de limite y disco de 250 MB/s la latencia es de 4,2 s/token, lo que invalida usos interactivos en configuraciones debiles.
- Idiomas: solo ingles y chino; el castellano no figura entre los idiomas soportados y la perdida de calidad en idiomas distintos del ingles es la mayor reportada.
- Riesgo de alucinacion: no se documenta una evaluacion de alucinacion especifica; el descenso de 1,8 puntos en MMLU y la mayor divergencia en conocimiento enciclopedico sugieren cautela en tareas de hechos.
- Contexto: la longitud maxima de contexto no esta publicada; no debe asumirse la del modelo original sin verificacion.
- Uso comercial: la licencia MIT permite uso comercial, pero el artefacto no esta fabricado ni verificado por DeepSeek y las mediciones provienen unicamente del autor.
- Sin datos de seguridad ni alineacion: no se informa de filtros, evaluaciones de sesgo ni moderacion en esta variante.
- Un unico fichero de 114 GB: es necesario espacio en disco y verificacion de integridad con el SHA-256 indicado.

## Enlaces

- Hugging Face: https://huggingface.co/dgjy/DeepSeek-V4-Flash-0731-ZeroDRAM
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Repositorio ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM
- Resultados detallados: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/blob/main/docs/results.md#deepseek-v4-flash
- Compresor de ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/tree/main/large
- App para Mac: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/releases/latest/download/ZeroDRAM-mac.zip
- Alternativa recomendada para equipos pequenos: https://huggingface.co/dgjy/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM
