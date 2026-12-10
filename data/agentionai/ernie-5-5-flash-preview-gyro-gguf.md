# agentionai/ERNIE-5.5-Flash-Preview-Gyro-GGUF

## Resumen

ERNIE-5.5-Flash-Preview-Gyro-GGUF es una cuantizacion en formato GGUF del modelo ERNIE 5.5 Flash Preview de Baidu, publicada por AgentionAI bajo el nombre comercial de ERNIE Gyro-M. El modelo base es un transformer de tipo mixture-of-experts con 279.591.615.959 parametros totales (aproximadamente 280B) y 14B parametros activos por token, disenado para generacion de texto con una ventana de contexto de hasta 1 millon de tokens. Esta version empaqueta los pesos en un unico fichero de 74,62 GiB (80,1 GB de repositorio) pensado para ejecutarse en una sola maquina AMD Ryzen AI Max (Strix Halo) con 128 GB de memoria unificada.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de 280B en hardware de consumo profesional de gama alta sin necesidad de un cluster de GPUs, algo que habitualmente requiere multiples aceleradores. AgentionAI aplica su propio esquema de codificacion de los expertos enrutados (denominado "rotor code") para comprimir el modelo, y publica mediciones de fidelidad frente a los pesos originales de Baidu en MXFP4/BF16.

Se trata de un checkpoint Preview, es decir, un estado intermedio de post-entrenamiento segun la descripcion de Baidu, no una version final. El modelo es solo de texto, soporta ingles y chino, y se distribuye bajo licencia Apache-2.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) |
| Parametros totales | 279.591.615.959 (aprox. 280B) |
| Parametros activos | 14B por token |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | Un unico fichero GGUF propietario (Gyro-M) con tipos de tensor no soportados por llama.cpp upstream; tamano 74,62 GiB |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero unico `ERNIE-5.5-Flash-Preview-Gyro-M.gguf`) |

## Arquitectura y entrenamiento

El modelo base, baidu/ERNIE-5.5-Flash-Preview, es un transformer de tipo mixture-of-experts con 280B parametros totales y 14B activos por token, lo que reduce el coste computacional por token respecto a un modelo denso del mismo tamano. La ventana de contexto alcanza 1M tokens. Baidu describe este checkpoint como un estado intermedio de post-entrenamiento (Preview), por lo que las capacidades finales pueden diferir de una version definitiva.

La publicacion de AgentionAI no aporta detalles sobre el dataset de entrenamiento, el numero de tokens vistos ni el proceso de alineacion (RLHF/DPO) del modelo base; esa informacion corresponde a la model card de Baidu. La contribucion tecnica de esta ficha es la cuantizacion: los expertos enrutados se almacenan con un esquema de codificacion propio ("rotor code") que permite meter el modelo completo en un solo fichero de aproximadamente 80 GB, frente a los pesos nativos en MXFP4/BF16. El fichero resultante usa tipos de tensor que la version upstream de llama.cpp aun no puede cargar, y el autor indica que el soporte en otros motores de inferencia esta en progreso.

## Capacidades

- Generacion de texto en ingles y chino.
- Modo de razonamiento ("thinking") activado por defecto, con soporte para presupuesto de pensamiento (thinking budget) configurable.
- Razonamiento de multiples pasos y cadenas largas de pensamiento; el autor reporta 30 de 30 ejecuciones de razonamiento largo finalizadas sin bucles.
- Tool calling / function calling: el autor verifica llamadas reales a herramientas y respuesta a partir del resultado devuelto.
- Reutilizacion de prefijo (prefix reuse) en prompts largos, con streaming de salida.
- Manejo de prompts extensos: responde a un prompt de 6.700 tokens y recupera dos hechos plantados en un prompt de 238.000 tokens en contexto de 256K.
- Rechazo limpio de entradas no soportadas: imagenes y prompts que exceden la ventana de contexto.
- No soporta vision ni audio: es un modelo exclusivamente de texto.

## Casos de uso

- Razonamiento largo en una sola maquina: con 1M de contexto y modo thinking, el modelo puede abordar analisis de documentos extensos, auditorias de codigo o investigacion multi-paso en un unico equipo Strix Halo de 128 GB, sin infraestructura de cluster.
- Procesamiento de documentos muy largos: informes, expedientes o bases de codigo de cientos de miles de tokens caben en la ventana; el autor verifica recuperacion de hechos en prompts de 238.000 tokens, util para busqueda y sintesis sobre corpus extensos.
- Agentes con tool calling: al soportar function calling verificado, puede integrarse en flujos de agente que consulten APIs, bases de datos o herramientas internas y respondan a partir del resultado.
- Asistencia tecnica bilingue ingles-chino: adecuado para soporte o documentacion en entornos con ambos idiomas, aunque sin cobertura de castellano.
- Desarrollo y revision de codigo en local: el contexto largo permite cargar repositorios completos o grandes diffs; la reutilizacion de prefijo acelera iteraciones sobre el mismo contexto.
- Despliegue on-premise con requisitos de privacidad: al ejecutarse en un unico equipo sin GPU de datacenter, encaja en escenarios donde los datos no pueden salir de la organizacion.
- Prototipado e investigacion de modelos MoE a gran escala: util para estudiar comportamiento de un 280B/14B activo en hardware de consumo profesional, con mediciones de fidelidad publicadas frente al original.

## Benchmarks y rendimiento

El autor no publica benchmarks de tareas para este fichero; solo mediciones de fidelidad frente a los pesos originales de Baidu en texto de test de wikitext-2 (16 ventanas de 2048 tokens, puntuadas sobre la segunda mitad de cada ventana):

| Metrica (Gyro-M, 80,1 GB) | Valor |
|---|---|
| Divergencia KL media | 0,53 |
| Divergencia KL mediana | 0,094 |
| Mismo token top que el original | 78,3% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria: aproximadamente 80 GB de memoria GPU a contexto corto, unos 90 GB a 128K y unos 101 GB a 256K de contexto.
- Hardware objetivo: AMD Ryzen AI Max (Strix Halo) con 128 GB de memoria unificada. Las maquinas de 64 GB y 96 GB son insuficientes segun el autor.
- GPU de datacenter: no se documenta soporte en A100, H100 ni RTX 4090; el fichero esta pensado y probado para Strix Halo.
- Cabe en GPU de consumo: si, en el sentido de memoria unificada de un equipo Strix Halo de 128 GB; no en GPUs discretas de consumo convencionales por el tamano del fichero.
- Motores de despliegue: llama.cpp upstream aun no puede cargar los tipos de tensor del fichero; el soporte en otros motores esta en progreso segun el autor. No se mencionan vLLM, TGI, Ollama ni llama.cpp como opciones operativas en el momento de la publicacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-Gyro-GGUF (esta ficha) | 280B / 14B | 1M | Apache-2.0 | GGUF unico, ~80 GB, solo Strix Halo probado |
| baidu/ERNIE-5.5-Flash-Preview (original) | 280B / 14B | 1M | Apache-2.0 | Pesos nativos MXFP4/BF16 en Hugging Face |
| Otros MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint Preview: es un estado intermedio de post-entrenamiento de Baidu; el comportamiento puede cambiar en la version final.
- Solo texto: rechaza imagenes y no procesa audio.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- Fidelidad imperfecta: la cuantizacion mantiene el mismo token top que el original solo en el 78,3% de los casos, con divergencia KL media de 0,53; puede degradar tareas sensibles a la precision.
- Compatibilidad de runtime restringida: los tipos de tensor no son cargables por llama.cpp upstream y el soporte en otros motores esta en progreso, lo que limita el despliegue en produccion hoy.
- Hardware muy especifico: requiere un equipo AMD Strix Halo de 128 GB; no se documenta funcionamiento en GPUs de datacenter ni en configuraciones de menor memoria.
- Consumo de memoria elevado con contexto largo: hasta aproximadamente 101 GB a 256K tokens, cerca del limite de la plataforma.
- No se han publicado benchmarks de tareas ni evaluaciones de sesgo o alucinacion; no hay datos para valorar riesgos de sesgo en produccion.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Baidu y las limitaciones propias de un checkpoint Preview.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/agentionai/ERNIE-5.5-Flash-Preview-Gyro-GGUF
- Modelo base en Hugging Face: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Web de AgentionAI: https://www.agention.ai/
- Patrocinio en GitHub: https://github.com/sponsors/agentionai
- Perfil en X del autor: https://x.com/laurent_zw
- Buy Me a Coffee: https://buymeacoffee.com/agentionai
