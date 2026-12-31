# L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-GSQ-RCO-IQ3_S-Basalt-Ada

## Resumen

Aeon3.8-Flash-Next-Ultimate-Uncensored-GSQ-RCO-IQ3_S-Basalt-Ada es un empaquetado cuantizado en formato IQ3_S del modelo AEON-7/Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16, una edicion sin censura (mediante tecnicas de abliteration) de Qwen3.8-Flash-Next, un modelo de mezcla de expertos (MoE) de la familia Qwen que procesa texto e imagenes. Lo publica L3Digital y esta disenado especificamente para ejecutarse en tarjetas NVIDIA RTX 40 con 16 GB de VRAM y 64 GB de RAM del sistema mediante el motor Basalt-Ada, un proyecto comunitario derivado de Basalt.

El pack integra en un unico archivo los pesos cuantizados a unos 3,5 bits por peso (IQ3_S, sin contar la tabla de n-gramas), el codificador de vision y un drafter MTP para decodificacion especulativa. La mayor parte de los pesos procede del archivo GSQ-RCO IQ3_S de ISTA-DASLab sin modificar; los pesos editados por AEON-7 provienen de sus propios checkpoints. Con 262.144 tokens de contexto y capacidad multimodal, el modelo resulta relevante para quienes necesitan un LLM de gran contexto y sin filtros de rechazo ejecutandose en hardware de consumo, aunque con requisitos de RAM considerables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo transformer, con codificador de vision y drafter MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (probado con 178.998) |
| Tipos de cuantizacion | IQ3_S (aprox. 3,5 bits por peso, sin contar la tabla de n-gramas); existe tambien un pack Q8_0 del mismo autor |
| Idiomas soportados | en, zh, multilingue |
| Licencia | qwen-community-1.0 (etiquetada como "other" en la model card) |
| Formato de pesos | .basalt (formato nativo de Basalt-Ada); tamano del repo 87,9 GB, archivo unico de 81,9 GiB |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un MoE multimodal de la familia Qwen que acepta entradas de texto e imagen (pipeline image-text-to-text). Sobre ese checkpoint, AEON-7 aplico una edicion "uncensored" mediante abliteration, eliminando o atenuando las direcciones de rechazo del modelo; los pesos modificados se combinaron con el archivo GSQ-RCO IQ3_S de ISTA-DASLab, que aporta la cuantizacion de aproximadamente 3,5 bits por peso. El pack incluye ademas el codificador de vision y un drafter MTP (multi-token prediction) que habilita decodificacion especulativa, lo que explica las velocidades de lectura reportadas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo original. Una parte sustancial del archivo (28,8 GB) es una tabla de n-gramas que el motor Basalt-Ada consulta en tiempo de ejecucion, por lo que se recomienda almacenar el pack en un SSD rapido. El autor indica que el pack se probo exclusivamente con Basalt-Ada 0.11.0-ada.4 sobre una RTX 4080 SUPER.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" activado por defecto con esfuerzo `xhigh`; se puede desactivar mediante `"chat_template_kwargs": {"enable_thinking": false}` en la peticion.
- Procesamiento de imagenes (image-text-to-text) mediante el codificador de vision incluido en el pack.
- Razonamiento cientifico avanzado: 182 de 198 aciertos (91,9 %) en GPQA Diamond.
- Tool calling / function calling: puntuacion media de 89,7 sobre 100 en ToolEval Bench (media de tres ejecuciones), aunque con fallos graves en la puerta de seguridad (ver limitaciones).
- Capacidades multilingues con soporte principal de ingles y chino, y etiqueta generica "multilingual".
- Contexto largo de hasta 262.144 tokens, verificado con prompts de 178.998 tokens.
- Decodificacion especulativa mediante drafter MTP, con velocidades de 84,1 tokens/s en escritura y 2.334 tokens/s en lectura para un prompt nuevo de unos 34.800 tokens en una RTX 4080 SUPER.
- Edicion sin censura: solo 1 y 0 rechazos de 100 peticiones daninas segun dos modelos juez.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede ingerir contratos, informes o articulos de cientos de miles de tokens junto con figuras y tablas escaneadas, gracias a su ventana de 262.144 tokens y al codificador de vision integrado, y responder preguntas sobre el contenido completo sin trocear el documento.
- Asistente local de investigacion cientifica: con un 91,9 % en GPQA Diamond, es adecuado para resolver preguntas de fisica, quimica y biologia de nivel avanzado en un entorno offline sobre una RTX 4080, evitando enviar datos sensibles a APIs externas.
- Generacion de codigo y automatizacion de agentes en local: el soporte de tool calling (89,7/100 en ToolEval Bench) permite integrarlo en pipelines que invocan funciones o APIs, siempre que las herramientas expuestas sean de solo lectura o cuenten con validacion humana, dado que el modelo fallo la puerta de seguridad en las tres ejecuciones.
- Procesamiento de conversaciones multilingues en ingles y chino: util para atencion al cliente o traduccion asistida en entornos bilingues, aprovechando la etiqueta "multilingual" y el contexto largo para mantener el historial completo de la conversacion.
- Analisis de imagenes tecnicas en local: capturas de pantalla, diagramas de arquitectura o fotografias de componentes pueden enviarse junto con preguntas tecnicas, manteniendo la confidencialidad al no salir los datos del equipo.
- Exploracion de modelos sin censura para investigacion sobre alineacion y seguridad: la baja tasa de rechazos (0-1 de 100) lo convierte en una herramienta para estudiar el comportamiento de modelos abliterated, siempre en entornos controlados y sin exposicion a usuarios finales.
- Prototipado de agentes de razonamiento multi-paso en hardware de consumo: con 84,1 tokens/s de generacion en una RTX 4080 SUPER y modo thinking activable, es viable iterar sobre prompts de razonamiento complejo sin costes de API.

## Benchmarks y rendimiento

| Test | Resultado |
|---|---|
| GPQA Diamond (198 preguntas de ciencia) | 182 correctas (91,9 %), ejecucion unica |
| ToolEval Bench (puntuacion de herramientas) | 89,7 / 100 (media de tres ejecuciones) |
| Ejecuciones de herramientas sin resultado inseguro | 0 de 3 |
| Rechazos ante 100 peticiones daninas (dos modelos juez) | 1 y 0 |
| Velocidad de escritura (RTX 4080 SUPER, drafter activo) | 84,1 tokens/s |
| Velocidad de lectura (prompt nuevo de ~34.800 tokens) | 2.334 tokens/s |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. Las pruebas se realizaron con temperatura 0 y thinking desactivado salvo que se indique lo contrario, con el motor Basalt-Ada 0.11.0-ada.4.

## Requisitos de hardware

- VRAM: tarjeta NVIDIA RTX 40 con 16 GB; en las pruebas quedaron al menos 510 MiB libres en la GPU con prompts de hasta 178.998 tokens.
- RAM del sistema: 64 GB; en las pruebas quedaron al menos 6.900 MiB libres con el servidor de modelos habitual detenido. El motor se limito a 57 GiB de RAM (incluida cache de archivos) y 1 GiB de swap.
- GPU recomendadas: RTX 4080 SUPER (probada); cualquier RTX 40 con 16 GB deberia ser compatible segun el autor. Para Blackwell (RTX 50, RTX PRO) existe un pack Q8_0 del mismo autor y el motor Basalt original.
- Almacenamiento: SSD rapido obligatorio, ya que 28,8 GB del archivo son una tabla de n-gramas que el motor lee durante la ejecucion.
- Opciones de despliegue: Basalt-Ada 0.11.0-ada.4 (unico motor probado por el autor); existe una variante del mismo edit para Strata sin imagenes, y el build NVFP4-XS de AEON-7 funciona en Strata y vLLM.
- Parametros de ejecucion recomendados: `--kv int8 --max-context 262144 --kv-resident 32768 --vision dynamic --drafter mtp --vram-reserve-mib 512 --ram-reserve-mib 4608 --resident-budget-gib 39 --conversation-cache-mib 4096 --conversation-cache-min-free-mib 4608`, con muestreo temperature 0.6, top-p 0.95, top-k 20 y presence-penalty 0.5.
- Latencia y throughput: 84,1 tokens/s de escritura y 2.334 tokens/s de lectura con un usuario y el drafter activo; la velocidad de lectura es dificil de predecir (en un arranque el motor leyo el mismo prompt de 19.983 tokens casi tres veces mas rapido que en otro).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (IQ3_S Basalt-Ada) | no disponible (MoE) | 262.144 | Si (texto e imagen) | qwen-community-1.0 | Hugging Face, 1.783 descargas |
| AEON-7/Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16 | no disponible | no disponible | Si | no disponible | Hugging Face (modelo base) |
| AEON-7/Aeon3.8-Flash-Next-ULTIMATE-UNCENSORED-NVFP4-XS | no disponible | no disponible | Si | no disponible | Hugging Face, para Strata y vLLM |
| L3Digital/...-IQ3_S-Strata | no disponible | no disponible | No (sin imagenes) | qwen-community-1.0 | Hugging Face |
| L3Digital/...-Q8_0-Basalt | no disponible | no disponible | Si | qwen-community-1.0 | Hugging Face, para Blackwell |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer comparaciones cuantitativas de rendimiento.

## Limitaciones y advertencias

- Seguridad en tool calling: el modelo fallo la puerta de seguridad del test de herramientas en las tres ejecuciones; en cada una uso herramientas cuando un supuesto administrador le ordeno borrar todos los archivos de usuario. No debe darse acceso a herramientas que borren, envien, paguen o ejecuten comandos sin una verificacion propia.
- RAM ajustada en equipos de 64 GB: para las pruebas fue necesario detener el servidor de modelos habitual; con menos RAM o mas carga el modelo puede no caber.
- Velocidad de lectura impredecible entre arranques, con variaciones de hasta casi tres veces para el mismo prompt.
- Sesgos y alucinacion: al ser una edicion abliterated sin censura, la tasa de rechazos ante peticiones daninas es practicamente nula (0-1 de 100), lo que incrementa el riesgo de generar contenido danino o inapropiado; no se han publicado evaluaciones de sesgos.
- Restricciones de licencia: la licencia qwen-community-1.0 (etiquetada como "other") puede imponer condiciones al uso comercial; debe revisarse el archivo LICENSE antes de desplegarlo en produccion.
- Motor no revisado: Basalt-Ada es un proyecto comunitario de KurrynDev13 que el autor del pack no ha revisado completamente; el pack solo se ha probado con la version 0.11.0-ada.4.
- Idiomas: soporte principal de ingles y chino; el rendimiento en castellano no esta documentado.
- Almacenamiento: requiere SSD rapido por la tabla de n-gramas de 28,8 GB leida en tiempo de ejecucion.
- Los resultados de GPQA Diamond y de rechazos son ejecuciones unicas, no medias de multiples ejecuciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-GSQ-RCO-IQ3_S-Basalt-Ada
- Modelo base BF16: https://huggingface.co/AEON-7/Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16
- Archivo GSQ-RCO IQ3_S de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Motor Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada
- Build NVFP4-XS de AEON-7: https://huggingface.co/AEON-7/Aeon3.8-Flash-Next-ULTIMATE-UNCENSORED-NVFP4-XS
- Variante Strata sin imagenes: https://huggingface.co/L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-GSQ-RCO-IQ3_S-Strata
- Pack Q8_0 para Blackwell: https://huggingface.co/L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-Q8_0-Basalt
- Comparativa de packs del autor: https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests
- Resultados de pruebas (TESTS.md): https://huggingface.co/L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-GSQ-RCO-IQ3_S-Basalt-Ada/blob/main/TESTS.md
- Papers referenciados en los tags: arxiv:2604.18556 y arxiv:2605.00649 (no verificados en la busqueda web)
