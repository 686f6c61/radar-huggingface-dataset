# GCSA-AiLab/cua-s1-4b-0.2-MLX-4bit

## Resumen

Cua-S1 4B 0.2 MLX 4-bit es una cuantizacion en 4 bits para Apple Silicon de Cua-S1 4B 0.2, un modelo vision-lenguaje especializado en computer use derivado de Qwen3.5-4B. El modelo original fue desarrollado por Cua (cua-ai) y esta version ha sido preparada por GCSA-AiLab, que fusiono el adaptador LoRA multimodal (rango 16) en el modelo base en BF16 y posteriormente lo convirtio a formato MLX con cuantizacion afin por grupos de 64. El resultado es un unico paquete listo para usar sin adaptador separado.

La tarea del modelo es seleccionar el siguiente control o accion de una lista de candidatos a partir de la tarea y una captura de pantalla. La aplicacion anfitriona numera los controles, ejecuta el clic y devuelve una captura actualizada para el siguiente paso. Esta orientado a agentes de automatizacion de interfaz grafica (GUI) y a pipelines de computer use, no a generacion de texto general.

Su relevancia actual radica en que empaqueta un modelo multimodal de 4B en unos 2,85 GiB de pesos MLX 4-bit, con el componente de vision en BF16, lo que permite ejecutar inferencia de vision-lenguaje en equipos Apple Silicon sin dependencias de servidor. La licencia Apache-2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5-4B: modelo de lenguaje de 32 capas y codificador de vision de 24 capas; LoRA multimodal fusionado de rango 16 |
| Parametros totales | 4B (modelo base Qwen3.5-4B); recuento no verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos en el modelo base; hasta 1.010.000 con YaRN. Cua no ha publicado un limite probado especifico |
| Tipos de cuantizacion | 4-bit MLX con cuantizacion afin en grupos de 64 para los pesos de lenguaje; componente de vision en BF16; 249 modulos cuantizados y 297 tensores de vision |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx`; tamano del repo 3,1 GB (descarga completa ~2,85 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal con un modelo de lenguaje de 32 capas y un codificador de vision de 24 capas. Cua entreno adaptadores LoRA separados para texto y para multimodal; el adaptador multimodal tiene rango 16. GCSA-AiLab fusiono ese adaptador multimodal en el modelo base en BF16, de modo que el modelo resultante ya incorpora la especializacion de computer use sin necesidad de cargar un adaptador adicional.

La conversion a MLX 4-bit aplica cuantizacion afin en grupos de 64 a los pesos de lenguaje, manteniendo el componente de vision en BF16. El proceso de verificacion reportado incluye una recarga en CPU con 249 modulos cuantizados y 297 tensores de vision, y comprobaciones SHA-256 de los shards y del adaptador originales. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Seleccion de la siguiente accion o control a partir de una tarea descrita en texto y una captura de pantalla, devolviendo el numero o identificador del control a pulsar.
- Comprension de imagen y texto (pipeline `image-text-to-text`), con entrada de tarea, captura y acciones candidatas.
- Razonamiento de un paso por iteracion dentro de un bucle de agente: la aplicacion ejecuta la accion y devuelve una nueva captura.
- Soporte de conversacion multi-turno en el sentido de que cada paso recibe el estado actualizado de la pantalla.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de tool calling, function calling, generacion de codigo, matematicas ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Automatizacion de tareas de escritorio: el modelo recibe la captura de pantalla y la lista de controles numerados, devuelve el indice del control a pulsar y la aplicacion anfitriona ejecuta el clic. Es adecuado porque su salida es una seleccion cerrada sobre candidatos, lo que reduce el espacio de acciones.
- Agentes de navegacion web: en un bucle donde el host extrae los elementos interactivos de la pagina, numera los candidatos y envia la captura, el modelo elige el siguiente elemento para completar un flujo (por ejemplo, cambiar la vista de un calendario de mes a semana).
- Pruebas de interfaz automatizadas: integrado en pipelines de QA que simulan interacciones de usuario sobre capturas reales, seleccionando controles para validar flujos de la aplicacion.
- Asistentes de accesibilidad: dado que el modelo elige controles a partir de una captura, puede apoyar a usuarios con dificultades motoras sugiriendo que elemento pulsar para completar una tarea descrita en lenguaje natural.
- Automatizacion de back-office sobre aplicaciones legacy sin API: el modelo permite operar interfaces graficas que no exponen endpoints programaticos, seleccionando controles paso a paso.
- Prototipado local en Apple Silicon: al estar en MLX 4-bit con vision en BF16 y ~2,85 GiB, permite desarrollar y depurar agentes de computer use en un Mac sin infraestructura de servidor.
- Orquestacion multi-paso con refresco de candidatos: la aplicacion puede reenumerar los controles tras cada cambio de interfaz y volver a consultar al modelo, manteniendo el bucle de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las comprobaciones reportadas se limitan a recarga en CPU, verificacion SHA-256 y una prueba cualitativa en CPU con los builds GGUF Q4_K_M, Q6_K y Q8_0 que identifico un rectangulo verde; estas pruebas no cubrieron inferencia en Apple Metal, benchmarks de computer use ni cambios de calidad tras la cuantizacion.

## Requisitos de hardware

- VRAM/espacio en disco: el repo ocupa 3,1 GB y la descarga completa es de ~2,85 GiB, con los pesos de lenguaje en 4-bit y el codificador de vision en BF16.
- Plataforma: orientado a Apple Silicon mediante la libreria MLX; el componente de vision permanece en BF16.
- GPU recomendadas: no se han publicado requisitos especificos. Por su tamano, esta pensado para equipos Apple Silicon con memoria unificada; no hay datos sobre GPUs NVIDIA.
- Inferencia en consumer GPU: no disponible para NVIDIA; en Apple Silicon el modelo cabe en equipos con al menos ~4 GB de memoria disponible, aunque no se ha verificado el rendimiento en Metal.
- Opciones de despliegue: `mlx-vlm` (con soporte de vision de Qwen3.5) para cargar el directorio que contiene `config.json`; tambien existen builds GGUF (Q4_K_M, Q6_K, Q8_0) en el archivo de GCSA-AiLab.
- Latencia y throughput: no disponibles; las comprobaciones realizadas fueron solo de recarga en CPU y no midieron velocidad de inferencia en Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Cua-S1 4B 0.2 MLX 4-bit (este) | 4B | 262.144 nativos (hasta 1.010.000 con YaRN) | MLX 4-bit, vision BF16 | Apache-2.0 | LoRA multimodal fusionado, especializado en computer use |
| cua-ai/cua-s1-4b-0.2 | 4B | No disponible | Original con adaptador LoRA separado | Apache-2.0 | Modelo fuente; requiere cargar el adaptador multimodal |
| Qwen/Qwen3.5-4B | 4B | 262.144 nativos (hasta 1.010.000 con YaRN) | Safetensors BF16 | Apache-2.0 | Modelo base generalista, sin especializacion en computer use |
| Builds GGUF Q4_K_M / Q6_K / Q8_0 de Cua-S1 | 4B | Igual que el base | GGUF | Apache-2.0 | Mismos pesos en formato llama.cpp; probados en CPU |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en seleccionar controles o acciones de un conjunto de candidatos; no es un modelo de proposito general para generacion de texto, codigo o matematicas.
- La salida depende de que la aplicacion anfitriona numere los controles y refresque los candidatos cuando cambia la interfaz; un mal etiquetado de candidatos degrada la seleccion.
- No se han publicado resultados de benchmarks de computer use ni comparativas de calidad tras la cuantizacion; el impacto del 4-bit en la precision no esta medido.
- Las pruebas de conversion se limitaron a recarga en CPU; no se ha verificado el rendimiento ni la estabilidad en inferencia Metal.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni comportamiento multilingue.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B y del adaptador original de Cua.
- El recuento de parametros no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- El componente de vision permanece en BF16, por lo que el ahorro de memoria de la cuantizacion 4-bit aplica solo a los pesos de lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-MLX-4bit
- Modelo original Cua-S1 4B 0.2: https://huggingface.co/cua-ai/cua-s1-4b-0.2
- Configuracion del adaptador multimodal: https://huggingface.co/cua-ai/cua-s1-4b-0.2/blob/main/multimodal/adapter_config.json
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Configuracion de Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/config.json
- Archivo GGUF/MLX de GCSA-AiLab: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive
- Registro de conversion y comprobaciones: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive/blob/main/docs/en.md#conversion-and-checks
- Ficheros originales MLX/4bit: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive/tree/5fcc9764334ef077c2c6599a1a04ab4146cabf94/MLX/4bit
- Provenance: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive/blob/5fcc9764334ef077c2c6599a1a04ab4146cabf94/provenance.json
- Licencia Apache-2.0: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-MLX-4bit/blob/main/LICENSE
