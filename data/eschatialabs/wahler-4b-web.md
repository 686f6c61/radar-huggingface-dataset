# eschatialabs/Wahler-4B-web

## Resumen

Wahler-4B-web es una distribucion cuantizada en GGUF del modelo Wahler-4B, publicada por eschatialabs para su ejecucion en navegador mediante WebGPU y la libreria wllama 4.0.0. El modelo base es mertkayacs/Wahler-4B, un transformer denso de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) orientado a la toma de decisiones ("decision-model"), con licencia Apache 2.0 y soporte declarado unicamente para aleman.

La relevancia de esta publicacion no reside en el modelo en si, sino en el formato de despliegue: los pesos se han dividido en siete fragmentos GGUF con cuantizacion Q4_K_M que suman 2.708.805.024 bytes (unos 2,7 GB), acompanados de un manifiesto (`browser-manifest.json`), un fichero de calibracion y un conjunto de 62 identificadores de tokens de respuesta. El runtime del navegador (Emberwick) verifica los hashes SHA-256 de cada fragmento, los almacena en OPFS y aplica la calibracion incluida.

El modelo emplea la plantilla de chat de Qwen3.5, lo que sugiere una arquitectura derivada de la familia Qwen, aunque la model card no detalla la arquitectura interna ni los datos de entrenamiento. La publicacion incluye pruebas de paridad entre la version dividida y el GGUF nativo, asi como una prueba de ejecucion en GPU (ZeroGPU) sobre una NVIDIA RTX Pro 6000 Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5 segun la plantilla de chat embebida; no confirmado explicitamente) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF dividido en 7 fragmentos) |
| Idiomas soportados | aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (7 shards, 2.708.805.024 bytes en total) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mertkayacs/Wahler-4B mas alla de su naturaleza densa (4,2 mil millones de parametros) y de que el GGUF embebe la plantilla de chat de Qwen3.5, lo que apunta a una arquitectura de la familia Qwen. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el proceso de division y verificacion: los 426 tensores y los 39 campos de metadatos del GGUF dividido coinciden con el fichero sin dividir, y la calibracion se mantiene byte a byte, de modo que la degradacion del ECE (expected calibration error) atribuible a la division es de 0.0000, por debajo del umbral de reajuste de 0.02. Se incluye un fichero `export-report.json` con las revisiones de origen, hashes, recuentos de paridad y la prueba en ZeroGPU.

## Capacidades

- Toma de decisiones: el modelo esta etiquetado como "decision-model" y expone 62 tokens de respuesta mas un token marcador de decision en `symbols.json`, lo que indica un uso orientado a clasificacion o seleccion entre opciones predefinidas.
- Conversacion: la etiqueta "conversational" sugiere soporte de dialogos multi-turno mediante la plantilla de chat de Qwen3.5.
- Ejecucion en navegador: compatible con WebGPU a traves de wllama 4.0.0, con verificacion de integridad SHA-256 y almacenamiento en OPFS.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica que puede servirse mediante una API compatible con el formato de endpoints habitual.
- Idiomas: solo aleman declarado.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Asistentes de decision en el navegador: el modelo puede integrarse en una aplicacion web que plantee opciones al usuario y seleccione una respuesta entre los 62 tokens definidos en `symbols.json`, sin enviar datos a un servidor.
- Clasificacion de texto en aleman del lado del cliente: dado su caracter de decision-model, encaja en tareas de etiquetado o enrutamiento de consultas en aplicaciones web germanoparlantes.
- Despliegue sin infraestructura: al ejecutarse con WebGPU y almacenarse en OPFS, permite ofrecer inferencia local en equipos de usuario con al menos 8 GiB de memoria y 3,1 GiB de almacenamiento libre, eliminando costes de servidor.
- Prototipado rapido de flujos conversacionales: la plantilla de chat de Qwen3.5 y la etiqueta "conversational" permiten construir demos de dialogo multi-turno directamente en el navegador.
- Verificacion de integridad en entornos regulados: el manifiesto con hashes SHA-256 y la paridad de tensores y metadatos facilitan auditorias de los pesos cargados en el cliente.
- Integracion en pipelines con endpoints compatibles: la etiqueta "endpoints_compatible" permite servir el modelo desde un backend estandar para aplicaciones que no requieran ejecucion en navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de paridad e integridad del proceso de cuantizacion y division:

| Metrica | Valor |
|---|---|
| Acuerdo de argmax Q4_K_M frente a BF16 | 97,50 % sobre 40 decisiones reservadas |
| Brecha maxima de probabilidad nativa | 0,3419 |
| Integridad de la division | 426 tensores y 39 campos de metadatos coincidentes |
| Degradacion de ECE por la division | 0,0000 (umbral de reajuste: 0,02) |
| Prueba en GPU | Coincidencia con la accion `socialize` en NVIDIA RTX Pro 6000 Blackwell Server Edition |

## Requisitos de hardware

- Memoria de dispositivo minima (politica de admision): 8 GiB.
- Almacenamiento libre minimo: 3,1 GiB.
- Memoria viva estimada: 4,8 GiB (estimacion pendiente de medicion real en hardware de navegador).
- Tamano total de los pesos: 2,7 GB en siete fragmentos; el mayor de ellos ocupa 521.472.192 bytes.
- GPU: la prueba de ejecucion se realizo en una NVIDIA RTX Pro 6000 Blackwell Server Edition con soporte de offload; no se especifican modelos consumer compatibles, aunque el requisito de 8 GiB de memoria sugiere que tarjetas integradas o de gama media podrian no ser suficientes.
- Opciones de despliegue: wllama 4.0.0 con WebGPU en navegador (via Emberwick); el repositorio cuenta con prueba nativa en llama.cpp con GPU.
- Latencia y throughput: no disponibles; la model card indica que la velocidad WebGPU y el pico de memoria en navegador se reportan desde el runtime de Emberwick.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base que permitan una comparacion rigurosa con alternativas. A modo orientativo, se compara con modelos densos de tamano similar en formato GGUF:

| Modelo | Parametros | Contexto | Licencia | Despliegue en navegador |
|---|---|---|---|---|
| Wahler-4B-web | 4,2 B | no disponible | Apache 2.0 | Si (wllama + WebGPU) |
| Qwen2.5-3B-Instruct (GGUF) | 3,1 B | 32.768 tokens | Apache 2.0 | Posible via wllama |
| Llama-3.2-3B-Instruct (GGUF) | 3,2 B | 131.072 tokens | Llama 3.2 Community | Posible via wllama |
| Phi-3.5-mini-instruct (GGUF) | 3,8 B | 131.072 tokens | MIT | Posible via wllama |

Los datos de contexto y licencia de las alternativas provienen del conocimiento general de esos modelos; el rendimiento comparado no esta disponible.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de aleman; el rendimiento en castellano u otras lenguas no esta documentado.
- Ambito restringido: el caracter de decision-model y los 62 tokens de respuesta sugieren un uso acotado a seleccion entre opciones, no a generacion abierta.
- Contexto desconocido: no se especifica la longitud de contexto, lo que impide planificar conversaciones largas con garantias.
- Alucinacion y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinacion; al ser un modelo pequeno y especializado, el riesgo en generacion abierta es alto.
- Requisitos de admision: la politica exige 8 GiB de memoria y 3,1 GiB de almacenamiento, y la memoria viva estimada (4,8 GiB) es una estimacion pendiente de medicion real en navegador.
- Rendimiento en navegador no verificado: la prueba documentada es nativa en llama.cpp con GPU; la velocidad y el pico de memoria WebGPU quedan pendientes del runtime de Emberwick.
- Licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y verificar la licencia del modelo base mertkayacs/Wahler-4B, que no se detalla en la informacion disponible.
- Fecha de publicacion: el repositorio figura creado el 2026-11-26, fecha que conviene contrastar antes de adoptarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eschatialabs/Wahler-4B-web
- Modelo base: https://huggingface.co/mertkayacs/Wahler-4B
- Referencia del modelo base en los tags: eschatialabs/Wahler-4B (cuantizado)
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales.
