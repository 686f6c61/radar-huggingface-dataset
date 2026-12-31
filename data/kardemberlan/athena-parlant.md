# KardEmberlan/athena-parlant

## Resumen

Athena-parlant es un repositorio de distribucion gestionado por KardEmberlan que aloja una copia byte a byte del archivo `qwen2.5-1.5b-instruct-q4_k_m.gguf` (1 117 MB) del modelo Qwen2.5-1.5B-Instruct de Alibaba Cloud. No se trata de un modelo entrenado o afinado por el autor del repositorio: la model card indica explicitamente que el archivo es una redistribucion del publicado oficialmente en `Qwen/Qwen2.5-1.5B-Instruct-GGUF`, con el mismo hash SHA-256 (`6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e`).

Su proposito es servir como fuente unica y verificable para la aplicacion ATHÉNA, una "guardiana personal" para Android creada por Alexandre Morosini (Pau, Francia). La aplicacion descarga el GGUF por HTTPS a peticion del usuario, verifica el SHA-256 y, si no coincide, rechaza y elimina el archivo. El modelo actua como componente opcional de dialogo y reformulacion; las decisiones y acciones sobre el dispositivo las toma un nucleo deterministico sin modelo.

El interes practico reside en el patron de cadena de suministro: un GGUF cuantizado Q4_K_M (1 117 MB) pensado para inferencia on-device en Android, con verificacion criptografica de integridad y licencia Apache 2.0 heredada de Qwen2.5. El modelo base tiene 1,5 mil millones de parametros y una ventana de contexto de 32 768 tokens (dato del modelo base, no de la model card de este repositorio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), segun el modelo base Qwen/Qwen2.5-1.5B-Instruct |
| Parametros totales | 1 540 millones aproximadamente (1,5B, modelo base) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32 768 tokens (modelo base Qwen2.5-1.5B-Instruct; no indicado en la model card del repositorio) |
| Tipos de cuantizacion | Q4_K_M (unico archivo distribuido en este repositorio, 1 117 MB) |
| Idiomas soportados | fr, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`qwen2.5-1.5b-instruct-q4_k_m.gguf`, SHA-256 `6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e`) |

## Arquitectura y entrenamiento

Este repositorio no entrena ni modifica el modelo. El artefacto es una copia literal del GGUF oficial de Qwen2.5-1.5B-Instruct cuantizado en Q4_K_M, por lo que hereda integramente la arquitectura y los datos de entrenamiento de Qwen2.5-1.5B-Instruct (Alibaba Cloud): transformer decoder-only con mecanismos de atencion estandar de Qwen2.5, ajuste instructivo sobre la base preentrenada y una ventana de contexto de 32 768 tokens. La model card de este repositorio no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO u otro tipo de alineamiento.

La unica aportacion tecnica propia del repositorio es de tipo distribucion, no de modelado: fijado del hash SHA-256 en el codigo de la aplicacion ATHÉNA, descarga exclusivamente por HTTPS y bajo peticion explicita del usuario, verificacion de integridad tras la descarga con rechazo y borrado automatico en caso de discrepancia, y almacenamiento local con funcionamiento sin conexion y borrado en un gesto. La cuantizacion Q4_K_M reduce el peso a 1 117 MB para hacer viable la inferencia en dispositivos moviles.

## Capacidades

- Generacion de texto y dialogo conversacional en frances e ingles, con el comportamiento instructivo heredado de Qwen2.5-1.5B-Instruct.
- Ajuste a instrucciones y conversaciones multi-turno dentro de la ventana de contexto del modelo base.
- Redaccion y reformulacion de respuestas ("parlant"): la model card describe el modelo como componente que reformula y dialoga, sin capacidad de decidir ni actuar sobre el dispositivo.
- Inferencia local sin conexion una vez descargado el GGUF.
- No se documentan en la model card del repositorio capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito; cualquier valoracion al respecto debe referirse a la documentacion del modelo base Qwen2.5-1.5B-Instruct.
- Idiomas confirmados por la model card: frances e ingles (tag `language: fr, en`).

## Casos de uso

- Asistente personal on-device en Android: integracion en la aplicacion ATHÉNA para el plano de conversacion y reformulacion, manteniendo el nucleo deterministico como capa de decision y accion. El reparto de responsabilidades reduce el riesgo de que un error de generacion se traduzca en una accion no deseada en el dispositivo.
- Descarga verificable para testers y usuarios: el repositorio sirve como fuente unica con hash fijado en el codigo de la aplicacion, de modo que el cliente puede validar integridad de extremo a extremo antes de aceptar el archivo.
- Uso sin conexion en dispositivos moviles: el tamano de 1 117 MB del GGUF Q4_K_M permite almacenar el modelo en el dispositivo y ejecutar dialogo local sin depender de la red.
- Prototipado de aplicaciones de asistencia personal en frances: util para desarrolladores que necesitan un modelo instructivo pequeno con soporte de frances e ingles en formato GGUF, sin montar un servidor de inferencia.
- Pruebas de cadena de suministro de modelos: el patron documento hash -> descarga HTTPS -> verificacion -> rechazo en disco se puede reutilizar como referencia para publicar modelos en aplicaciones cliente con integridad comprobable.
- Evaluacion de inferencia en hardware modesto: como base de pruebas de latencia y consumo en moviles con un modelo de 1,5B en Q4_K_M, antes de decidir si escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye mediciones propias ni cifras del modelo base; solo aporta el tamano del archivo (1 117 MB) y el hash SHA-256.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo pesa 1 117 MB en Q4_K_M; la ejecucion requiere aproximadamente esa cifra de memoria para los pesos mas la memoria de contexto y el overhead del motor de inferencia. No se publican cifras oficiales en la model card.
- Objetivo principal: dispositivos Android (ejecucion on-device), segun los tags `on-device` y `gguf`.
- GPU de escritorio: cualquier GPU consumer con al menos 2 GB de VRAM deberia poder alojar los pesos en Q4_K_M, aunque no se proporcionan numeros de latencia ni de tokens por segundo. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, con los pesos en Q4_K_M (1 117 MB) entra en tarjetas de gama baja con 2-4 GB de VRAM; no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF; no se mencionan vLLM, TGI, Ollama ni motores de servidor en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Rendimiento | Notas |
|---|---|---|---|---|---|---|
| Athena-parlant (Qwen2.5-1.5B-Instruct Q4_K_M) | 1,5B | 32 768 tokens (modelo base) | GGUF, Q4_K_M, 1 117 MB | Apache 2.0 | no disponible | Copia verificada del GGUF oficial; distribucion para ATHÉNA |
| Qwen/Qwen2.5-1.5B-Instruct-GGUF | 1,5B | 32 768 tokens | GGUF, varias cuantizaciones | Apache 2.0 | no disponible en esta informacion | Fuente oficial original; mismo hash para el archivo Q4_K_M |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32 768 tokens | Safetensors | Apache 2.0 | no disponible en esta informacion | Peso completo de referencia, no cuantizado |

No se dispone en la informacion proporcionada de resultados de benchmarks para comparar el rendimiento frente a modelos de la misma categoria como Llama 3.2 1B, Gemma 2 2B o Phi-3 Mini, por lo que la comparativa se limita a las tres variantes del propio Qwen2.5-1.5B-Instruct.

## Limitaciones y advertencias

- No es un modelo afinado ni modificado: cualquier sesgo, error o alucinacion proviene de Qwen2.5-1.5B-Instruct; el repositorio no documenta evaluaciones de calidad ni de sesgo.
- Riesgo de alucinacion propio de un modelo de 1,5B: no se han publicado mediciones de fidelidad ni de seguridad en la model card.
- Idiomas limitados a frances e ingles segun la model card; el rendimiento en castellano u otras lenguas no esta documentado por el autor del repositorio.
- Contexto: 32 768 tokens es un dato del modelo base, no confirmado en la documentacion de este repositorio.
- Licencia Apache 2.0: permite uso comercial con atribucion a Alibaba Cloud como autores del modelo Qwen2.5; la aplicacion ATHÉNA es una obra separada de Alexandre Morosini y no esta cubierta por esta licencia del modelo.
- La model card advierte de que el modelo es un componente opcional de dialogo y no debe usarse para decidir ni ejecutar acciones sobre el dispositivo.
- Si el hash del archivo descargado no coincide con el publicado, debe rechazarse el archivo y notificarse; no hay distribucion alternativa verificada desde este repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de uso ni de incidencias.
- El campo `pipeline` no esta disponible, por lo que no se puede confirmar la tarea declarada en el hub.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KardEmberlan/athena-parlant
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- GGUF oficial de referencia: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo, demos ni a la aplicacion ATHÉNA.
