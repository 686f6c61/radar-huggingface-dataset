# mradermacher/qwen3-1.7b-lovecraft-i1-GGUF

## Resumen

qwen3-1.7b-lovecraft-i1-GGUF es una coleccion de cuantizaciones GGUF del modelo IzonIcty/qwen3-1.7b-lovecraft, un ajuste fino por LoRA sobre Qwen3-1.7B orientado a reproducir el estilo literario de H. P. Lovecraft. El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de versiones GGUF de modelos open source, y emplea el esquema de cuantizacion "i1" con ficheros imatrix para preservar mejor la calidad en tasas de bits bajas.

El modelo base subyacente es Qwen3-1.7B, un transformer denso de aproximadamente 1.720 millones de parametros. El ajuste fino se realizo mediante LoRA y QLoRA, y el resultado se distribuye bajo licencia Apache 2.0. Su proposito no es el razonamiento general ni el codigo, sino la generacion de prosa con un registro gotico y cosmicista muy marcado, en ingles.

La relevancia practica de esta ficha es doble: por un lado, demuestra el flujo tipico de adaptacion estilistica de un modelo pequeno mediante LoRA; por otro, el paquete de cuantizaciones (desde IQ1_S de 0,6 GB hasta Q6_K de 1,5 GB) permite ejecutar el modelo en hardware muy modesto, incluida CPU, lo que lo hace util para prototipos de escritura creativa y experimentacion local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B), ajuste fino por LoRA/QLoRA |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base se distribuye en safetensors segun el repo de origen |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 1.720 millones de parametros derivado de Qwen3-1.7B. Sobre esa base se aplico un ajuste fino supervisado con LoRA y QLoRA para imprimir un estilo literario concreto (lovecraft), segun los tags de la model card. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Las cuantizaciones de esta ficha usan el esquema "i1" de mradermacher con ficheros imatrix, que ponderan la cuantizacion segun la importancia de los tensores y suelen ofrecer mejor perplejidad que las cuantizaciones estaticas de tamano equivalente. El repositorio incluye ademas el propio fichero imatrix (0,1 GB) para que el usuario pueda generar sus propias cuantizaciones. Existe una version paralela con cuantizaciones estaticas (qwen3-1.7b-lovecraft-GGUF).

## Capacidades

- Generacion de texto en ingles con un registro estilistico gotico y cosmicista inspirado en Lovecraft.
- Conversacion multi-turno (tag "conversational" en el repositorio).
- Escritura creativa: relatos, descripciones atmosfericas, dialogos con tono arcaizante.
- Continuacion y reescritura de texto manteniendo el estilo aprendido.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que permite desplegarlo tras una API compatible con los formatos habituales.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles segun los metadatos del repositorio.

## Casos de uso

- Escritura creativa de terror cosmico: el modelo puede generar relatos y fragmentos descriptivos con el registro lovecraftiano, y su tamano reducido permite iterar rapidamente sobre prompts y semillas en local.
- Prototipado de asistentes narrativos: util para construir demos de generacion de ficcion interactiva donde el tono es el requisito principal y la latencia importa mas que la amplitud de conocimiento.
- Generacion de ambientacion para juegos de rol: descripciones de escenarios, objetos malditos y entidades con vocabulario arcaizante, ejecutandose en CPU o en una GPU de gama de entrada.
- Fine-tuning experimental en investigacion: sirve como caso de estudio reproducible de como un LoRA sobre un modelo de 1,7B conserva capacidades conversacionales basicas tras el ajuste estilistico.
- Experimentacion con cuantizaciones: la bateria de 24 variantes i1 permite comparar calidad y velocidad segun el presupuesto de memoria, por ejemplo para validar pipelines de llama.cpp con ficheros imatrix.
- Generacion de texto offline en dispositivos modestos: las variantes IQ2/IQ3 (0,7-1,0 GB) caben en equipos con poca RAM, lo que habilita demos de escritura asistida sin conexion.
- Pruebas de integracion de endpoints: gracias al tag endpoints_compatible, puede desplegarse tras un servidor de inferencia para validar flujos de API antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,6 GB (i1-IQ1_S) hasta 1,5 GB (i1-Q6_K) solo para los pesos; hay que sumar el espacio de contexto y el overhead del runtime.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM puede alojar las cuantizaciones Q4/Q5; una RTX 3060, RTX 4060 o superior ofrece margen de sobra para contexto largo.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU discreta moderna; las variantes IQ2-IQ3 tambien caben en iGPU y en CPU.
- Opciones de despliegue: llama.cpp y Ollama son las rutas naturales para GGUF; tambien es posible servir el modelo mediante runtimes compatibles con GGUF y exponerlo a traves de endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada; a modo orientativo, un modelo de 1,7B en Q4_K_M suele generar decenas de tokens por segundo en GPU de gama media, pero no hay mediciones publicadas para esta variante concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| qwen3-1.7b-lovecraft (i1-GGUF) | 1,72B | no disponible | Estilo lovecraftiano (LoRA) | Apache 2.0 | GGUF |
| Qwen3-1.7B (base) | 1,72B | no disponible | Modelo generalista | Apache 2.0 | safetensors, GGUF |
| qwen3-1.7b-lovecraft-GGUF (estatico) | 1,72B | no disponible | Mismo ajuste, cuantizacion estatica | Apache 2.0 | GGUF |

No se dispone de datos de rendimiento comparado (benchmarks) en la informacion proporcionada para establecer diferencias cuantitativas entre estas variantes.

## Limitaciones y advertencias

- El ajuste esta orientado a un unico estilo: fuera de la prosa lovecraftiana, la calidad y la utilidad general pueden degradarse respecto al Qwen3-1.7B original.
- Idioma limitado al ingles; no hay evidencia de soporte fiable en castellano.
- Riesgo de alucinacion inherente a un modelo de 1,7B, agravado por el sesgo estilistico hacia lo fantastico.
- No se documentan en la informacion disponible sesgos especificos, pero el corpus de entrenamiento del ajuste (no publicado) puede introducir sesgos de epoca y de genero literario.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-1.7B y del ajuste original de IzonIcty antes de desplegarlo en produccion.
- Las cuantizaciones IQ1 e IQ2 estan marcadas por el propio autor como de calidad muy baja ("for the desperate"); no son recomendables para produccion.
- No hay garantias de soporte de tool calling ni de comportamiento agentico; no debe asumirse por herencia del modelo base sin validacion empirica.
- El repositorio ocupa 21,6 GB por incluir todas las variantes; descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/qwen3-1.7b-lovecraft-i1-GGUF
- Modelo base del ajuste: https://huggingface.co/IzonIcty/qwen3-1.7b-lovecraft
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/qwen3-1.7b-lovecraft-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#qwen3-1.7b-lovecraft-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
