# eschatialabs/Deixis-0.8B-GGUF

## Resumen

Deixis-0.8B es un modelo multimodal pequeno (752 millones de parametros) especializado en *GUI grounding*: recibe una captura de pantalla y una instruccion en lenguaje natural, y devuelve la coordenada de un clic, un cuadro delimitador (bounding box), una accion de arrastre o la respuesta `not_found` si el elemento no esta visible. Lo desarrolla Eschatia Labs y esta pensado para agentes de interfaz grafica y automatizacion de escritorio y web. Esta ficha cubre la publicacion GGUF, que son las conversiones a llama.cpp del modelo base `eschatialabs/Deixis-0.8B` (relacion `quantized`).

El interes de esta release esta en su perfil de despliegue: el modelo de texto ocupa entre 431 MB y 1,52 GB segun la cuantizacion, y el proyecto incluye un proyector de vision aparte (`mmproj`) que hay que cargar junto al modelo. Esto lo hace apto para ejecucion en local y en el borde (on-device, edge), sin GPU de datacenter. La model card documenta una evaluacion propia (DeixisBench) sobre un subconjunto fijo de 280 items con metricas de parseo, clic, IoU50 de caja, arrastre y rechazo de objetivos ausentes, ademas de comparar contra la linea base bf16 en Transformers.

La relevancia practica es doble. Por un lado, publica conversiones GGUF con criterio de descarte documentado (Q3_K_M y Q2_K se descartan por degradacion severa o total del parseo). Por otro, detalla un detalle de integracion no trivial: en Ollama, el orden de imagen y texto dentro del mismo mensaje degrada el rendimiento de forma drastica, por lo que recomienda enviar la imagen en un mensaje propio antes del prompt. El modelo cubre seis idiomas (ingles, turco, aleman, japones, coreano y chino simplificado) y se distribuye con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; requiere proyector de vision `mmproj` para llama.cpp) |
| Parametros totales | 752.393.024 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (publicadas y conservadas); Q3_K_M y Q2_K publicadas pero descartadas por el autor |
| Idiomas soportados | en, tr, de, ja, ko, zh (chino simplificado) |
| Licencia | Apache-2.0 (modelo de texto) |
| Formato de pesos | GGUF (llama.cpp), con fichero `mmproj-*.gguf` separado para la vision; el modelo base esta en safetensors |

## Arquitectura y entrenamiento

No se detalla en la informacion disponible ni la arquitectura interna (tipo de transformer, componentes de vision, mecanismo de atencion) ni la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO. Lo que si se documenta es la interfaz de salida: el modelo emite JSON estricto, bien con las claves `x` e `y` para un clic, bien con `not_found: true` cuando el objetivo no aparece en pantalla. La model card incluye el esquema JSON completo en el ejemplo de `llama-mtmd-cli`.

La innovacion tecnica destacable no esta en el entrenamiento sino en la ingenieria de cuantizacion y evaluacion. El autor publica una tabla de decision por cuantizacion con metricas medidas sobre un subconjunto fijo de 280 items de DeixisBench (100 de clic, 100 de caja, 40 de objetivo ausente y 40 de arrastre) y descarta explicitamente Q3_K_M (parseo 86,4 %, arrastre 0,0 %, rechazo de ausentes 0,0 %) y Q2_K (parseo 0,0 %). Ademas verifica que F16 en llama.cpp queda a menos de 1 punto de la linea base bf16 en Transformers en todas las metricas, lo que da confianza en la fidelidad de la conversion.

## Capacidades

- Localizacion de elementos de interfaz a partir de una captura de pantalla y una instruccion en lenguaje natural.
- Salida de coordenada de clic en JSON (`{"x": ..., "y": ...}`).
- Salida de cuadro delimitador (bounding box) para elementos de UI.
- Acciones de arrastre (drag) sobre la interfaz.
- Deteccion de objetivo ausente: devuelve `{"not_found": true}` en lugar de inventar una posicion.
- Capacidad multilingue en seis idiomas: ingles, turco, aleman, japones, coreano y chino simplificado.
- Integracion con llama.cpp via `llama-mtmd-cli` y `llama-server`, y con Ollama (modelos `mertkayacs/deixis-0.8b` y variante `:q4_k_m`).
- Compatibilidad con el endpoint OpenAI `/v1/chat/completions` cuando la parte `image_url` precede a la de texto.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, tool calling generico ni modo thinking.

## Casos de uso

- Agentes de automatizacion de escritorio: el modelo recibe la captura de pantalla y la instruccion ("pulsa Guardar") y devuelve la coordenada para que el agente ejecute el clic, con la ventaja de que el rechazo explicito de objetivos ausentes evita clics a ciegas.
- Automatizacion web y RPA: para flujos sobre paginas cuyo DOM no es accesible o es inestable, el grounding visual sustituye a los selectores CSS y tolera cambios de maquetacion.
- Pruebas de interfaz automatizadas: un pipeline de QA puede pedir al modelo que localice cada control de una pantalla y verificar que existe y donde esta, usando la metrica de caja para comprobar posiciones.
- Asistentes locales en el borde: con Q4_K_M (535 MB de modelo de texto) y un proyector de vision, cabe en equipos sin GPU dedicada y permite asistentes de accesibilidad que localizan elementos de pantalla para usuarios con dificultades motoras.
- Soporte multilingue de automatizacion: al cubrir turco, aleman, japones, coreano y chino simplificado, permite construir agentes de UI para mercados no anglosajones con un unico modelo pequeno.
- Extraccion de coordenadas para entrenamiento de agentes mayores: las salidas JSON de clic y caja sirven como etiquetado barato o como verificador de bajo coste dentro de un sistema multiagente.
- Despliegue en servidor ligero: con `llama-server` y el proyector F16, se puede exponer un endpoint HTTP local para un unico usuario o un equipo pequeno sin infraestructura de GPU de datacenter.

## Benchmarks y rendimiento

Resultados de DeixisBench (subconjunto fijo de 280 items: 100 clic, 100 caja, 40 objetivo ausente, 40 arrastre). Valores en porcentaje salvo el tamano de fichero.

| Cuantizacion | Tamano modelo texto | Parseo | Clic | Caja IoU50 | Arrastre | Ausentes rechazados | Falsos rechazos | Decision |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| F16 | 1,52 GB | 100,0 | 44,0 | 29,0 | 30,0 | 72,5 | 4,0 | Conservar |
| Q8_0 | 812 MB | 100,0 | 43,0 | 29,0 | 30,0 | 72,5 | 4,0 | Conservar |
| Q6_K | 630 MB | 100,0 | 45,0 | 26,0 | 30,0 | 75,0 | 4,0 | Conservar |
| Q5_K_M | 581 MB | 100,0 | 44,0 | 28,0 | 30,0 | 70,0 | 2,0 | Conservar |
| Q4_K_M | 535 MB | 100,0 | 42,0 | 34,0 | 27,5 | 62,5 | 0,0 | Conservar |
| IQ4_XS | 512 MB | 100,0 | 42,0 | 27,0 | 25,0 | 65,0 | 2,0 | Conservar |
| Q3_K_M | 472 MB | 86,4 | 36,0 | 25,0 | 0,0 | 0,0 | 0,0 | Descartar |
| Q2_K | 431 MB | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | Descartar |

Linea base bf16 en Transformers: parseo 100,0; clic 43,0; caja IoU50 28,0; arrastre 30,0; ausentes rechazados 72,5; falsos rechazos 3,0. El resultado F16 en llama.cpp queda a menos de 1 punto de bf16 en todas las metricas.

Resultados adicionales via Ollama (mismo subconjunto de 280 items, imagen en mensaje separado): Q8_0 clic 45,0; caja 29,0; arrastre 30,0; ausentes rechazados 72,5. Q4_K_M clic 44,0; caja 32,0; arrastre 27,5; ausentes rechazados 62,5. Quedan a menos de 2 puntos de las filas equivalentes de llama.cpp.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo de texto va de 431 MB (Q2_K, descartado) a 1,52 GB (F16); las cuantizaciones recomendadas van de 512 MB (IQ4_XS) a 812 MB (Q8_0). A esto hay que sumar el proyector de vision `mmproj`, que en F16 es la variante puntuada; el Q8_0 es mas pequeno pero no se evaluo por separado.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cualquier GPU consumer con 4 GB o mas de VRAM deberia alojar las cuantizaciones Q4_K_M o Q8_0 junto con el proyector.
- Cabe en GPU consumer: si, dado el tamano de las cuantizaciones conservadas. No se detallan modelos concretos de GPU en la model card.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` y `llama-server`), Ollama (`mertkayacs/deixis-0.8b`, variante `:q4_k_m`) y endpoint compatible con OpenAI `/v1/chat/completions`.
- Latencia y throughput: no disponibles. La model card solo documenta precision, no velocidad.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La model card no incluye comparaciones con otros modelos de GUI grounding; solo compara las distintas cuantizaciones entre si y contra la linea base bf16 del propio modelo. Por tanto, la comparativa con alternativas de la misma categoria queda como no disponible.

## Limitaciones y advertencias

- Precision limitada en tareas de grounding: incluso en F16, el clic acierta en el 44,0 % de los items y la caja supera IoU50 en el 29,0 %. No es un modelo de alta precision; conviene usarlo con verificacion posterior o en flujos tolerantes a error.
- Tasa de falsos rechazos del 4,0 % en F16 y Q8_0: el modelo declara `not_found` en elementos que si estan presentes. En Q4_K_M baja a 0,0 % pero el rechazo de ausentes cae al 62,5 %.
- Cuantizaciones descartadas: Q3_K_M y Q2_K no son utilizables (parseo roto o arrastre y rechazo a cero). No deben desplegarse.
- Sensibilidad al orden de imagen y texto: en Ollama, si la imagen y el texto van en el mismo mensaje, el rendimiento cae drasticamente (1 de 40 items de clic frente a 19 de 40 con imagen primero). Hay que enviar la imagen en un mensaje propio antes del prompt. En el endpoint OpenAI, la parte `image_url` debe preceder a la de texto.
- Dependencia del proyector de vision: cada cuantizacion necesita su fichero `mmproj-*.gguf`. Omitirlo inutiliza la capacidad visual.
- Alcance funcional estrecho: el modelo esta entrenado para localizar elementos y emitir JSON de clic, caja, arrastre o `not_found`. No se documentan capacidades de conversacion general, codigo o razonamiento.
- Idiomas: solo se garantizan los seis declarados (en, tr, de, ja, ko, zh). No hay datos de rendimiento por idioma.
- Licencia: el modelo de texto es Apache-2.0, lo que permite uso comercial. No se detalla en la informacion disponible la licencia del proyector de vision ni posibles restricciones adicionales.
- Riesgo de alucinacion de coordenadas: aunque el modelo puede responder `not_found`, cuando localiza mal devuelve una coordenada valida en formato pero incorrecta en semantica; el parseo al 100 % no garantiza correccion.
- Sin datos de sesgos, contexto maximo ni latencia: no disponibles en la model card.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/eschatialabs/Deixis-0.8B-GGUF
- Modelo base: https://huggingface.co/eschatialabs/Deixis-0.8B
- Sitio del proyecto: https://deixisai.com
- Codigo: https://github.com/EschatiaLabs/Deixis
- Dataset de benchmark (DeixisBench): https://huggingface.co/datasets/eschatialabs/DeixisBench
- Coleccion de modelos: https://huggingface.co/collections/eschatialabs/deixis-6b179a00cb06ec3bde1181fc
- Modelo en Ollama: `mertkayacs/deixis-0.8b` (y `mertkayacs/deixis-0.8b:q4_k_m`)
