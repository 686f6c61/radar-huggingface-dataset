# GCSA-AiLab/cua-s1-4b-0.2-GGUF-Archive

## Resumen

Cua-S1 4B 0.2 GGUF Archive es una coleccion de cuantizaciones en formato GGUF del modelo Cua-S1 4B 0.2, un modelo vision-lenguaje especializado en computer use desarrollado originalmente por cua-ai y empaquetado por GCSA-AiLab. El modelo toma una tarea, una captura de pantalla y un conjunto de acciones candidatas, y devuelve el control o la accion que debe ejecutarse a continuacion en la interfaz. Se construye sobre Qwen3.5-4B (4.205.751.296 parametros), con un adaptador LoRA multimodal de rango 16 ya fusionado en los pesos en BF16, de modo que no requiere cargar un adaptador separado.

La relevancia de esta publicacion es practica: ofrece el modelo en cuatro precisiones GGUF (Q4_K_M, Q6_K, Q8_0 y BF16) junto con un proyector de vision compartido en F16, lo que permite ejecutar un modelo de computer use de 4B en hardware de consumo mediante llama.cpp. El repositorio archivo ocupa 19,8 GB en total porque agrupa todas las precisiones, aunque el autor recomienda descargar un unico archivo de modelo mas el proyector.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: modelo de lenguaje de 4B y 32 capas sobre Qwen3.5-4B, mas codificador de vision de 24 capas; LoRA multimodal fusionado de rango 16 |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos en el modelo base; hasta 1.010.000 con YaRN. Cua no ha publicado un limite probado especifico |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0, BF16 (GGUF); el proyector de vision se distribuye en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base Qwen3.5-4B) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer de 4B parametros con 32 capas en el componente de lenguaje, al que se anade un codificador de vision de 24 capas para procesar capturas de pantalla. Cua entreno por separado adaptadores LoRA de texto y multimodales; GCSA-AiLab fusiono el adaptador multimodal (rango 16) en el modelo base en BF16, por lo que el resultado es un unico conjunto de pesos listo para inferencia sin adaptador externo.

La tarea para la que se entreno es de seleccion de accion: la entrada combina la descripcion de la tarea, la captura de pantalla actual y una lista numerada de controles o acciones candidatas, y la salida es el indice del control a pulsar. La aplicacion anfitriona numera los controles, ejecuta el clic y devuelve una captura nueva, de modo que el modelo opera en un bucle de un paso por iteracion. No se dispone de datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Comprension de imagenes y texto: procesa capturas de pantalla junto con instrucciones en lenguaje natural (pipeline image-text-to-text).
- Seleccion de acciones de computer use: dado un conjunto de controles candidatos, devuelve el numero del control a ejecutar.
- Razonamiento de un paso por iteracion en bucle cerrado con el entorno, con refresco de candidatos cuando cambia la interfaz.
- Generacion de texto descriptivo sobre la interfaz mostrada en la captura.
- Capacidad conversacional (etiqueta conversational en el Hub).
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible).
- Soporte multimodal en llama.cpp mediante el proyector mmproj y builds con soporte de vision de Qwen3.5.
- No se documenta soporte de tool calling, agentes multi-paso autonomos, modo thinking ni audio en la informacion disponible.

## Casos de uso

- Automatizacion de escritorio y RPA: el modelo recibe la captura de la pantalla y la lista de controles de la aplicacion, y devuelve el indice del boton o campo a pulsar; el orquestador ejecuta la accion y repite el ciclo hasta completar la tarea.
- Agentes de navegacion web: dado un DOM o una lista de elementos candidatos y una captura, el modelo elige el enlace o boton siguiente, lo que permite construir agentes que operan sobre interfaces no estructuradas.
- Asistentes de accesibilidad: un usuario describe en lenguaje natural lo que quiere hacer y el modelo identifica el control correspondiente en la interfaz para guiar la interaccion.
- Pruebas de interfaz automatizadas: en pipelines de QA, el modelo puede verificar que un control esperado aparece en la captura y seleccionarlo, complementando selectores fragiles basados en DOM.
- Soporte remoto asistido: integrado en una herramienta de soporte, el modelo sugiere al operador el siguiente clic a partir de la pantalla compartida del usuario.
- Despliegue en equipos sin GPU dedicada: la cuantizacion Q4_K_M (2,553 GiB mas 0,626 GiB de proyector, 3,179 GiB en total) permite ejecutar el modelo en CPU con llama.cpp para prototipos y entornos de escritorio.
- Extraccion de informacion de interfaces: el modelo puede describir la pantalla y localizar elementos concretos en capturas para tareas de documentacion o auditoria de UI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas comprobaciones reportadas son cualitativas: en CPU, las builds GGUF Q4_K_M, Q6_K y Q8_0 identificaron un rectangulo verde en una imagen de prueba, y las tres builds MLX recargaron correctamente en CPU. Estas comprobaciones no miden precision en tareas de computer use ni la perdida de calidad por cuantizacion. Tampoco hay resultados de rechazos (refusals) publicados.

## Requisitos de hardware

- VRAM o memoria estimada para inferencia (pesos mas proyector F16): Q4_K_M 3,179 GiB; Q6_K 3,852 GiB; Q8_0 4,801 GiB; BF16 8,472 GiB. La memoria real depende ademas de la longitud de contexto.
- Cabe en GPU de consumo: cualquiera con 6 GB o mas de VRAM para Q4_K_M y Q6_K; 8 GB o mas para Q8_0; 12 GB o mas para BF16. Ejemplos: RTX 3060 12 GB, RTX 4070, RTX 4090.
- GPU de datacenter: A100, H100 y similares ejecutan cualquier precision con holgura, aunque el modelo esta disenado para hardware modesto.
- Tambien funciona en CPU: las comprobaciones de conversion se realizaron en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-mtmd-cli con `--mmproj` y `--jinja`), y por la etiqueta endpoints_compatible, endpoints de inferencia compatibles. No se documentan recetas para vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. El modelo esta pensado para una seleccion de accion por iteracion, no para generaciones largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cua-S1 4B 0.2 (esta ficha, GGUF) | 4,2B | 262.144 nativos (1.010.000 con YaRN, no probado por Cua) | Computer use con vision | Apache-2.0 | GGUF en HF; tambien MLX |
| Cua-S1 4B 0.2 original (cua-ai) | 4,2B | Igual que el base | Computer use con vision | Apache-2.0 | Pesos y adaptador LoRA en HF |
| Qwen3.5-4B | 4B | 262.144 nativos | Vision-lenguaje general | Apache-2.0 | safetensors en HF |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en seleccionar un control de una lista de candidatos; no es un agente autonomo y depende de que la aplicacion anfitriona numere los controles, ejecute la accion y refresque la lista cuando cambie la interfaz.
- No hay benchmarks publicados de precision en computer use, por lo que el rendimiento real en produccion debe validarse con pruebas propias.
- No se ha medido la perdida de calidad introducida por las cuantizaciones Q4_K_M, Q6_K y Q8_0; las unicas pruebas realizadas son de identificacion de un rectangulo verde en CPU.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- Los idiomas soportados no estan documentados; la model card original esta en ingles y chino, pero no se especifica la cobertura linguistica del modelo.
- El limite de contexto probado especificamente para Cua no esta publicado; los 262.144 tokens corresponden al modelo base Qwen3.5-4B.
- El repositorio archivo agrupa todas las precisiones (19,8 GB); descargar el repositorio completo duplica innecesariamente el almacenamiento. Hay que descargar un unico archivo de modelo y el proyector F16 en el mismo directorio.
- Se requiere una build de llama.cpp con soporte de vision de Qwen3.5; las builds sin ese soporte no cargaran el modelo correctamente.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B y el original de cua-ai deben verificarse por separado para confirmar sus condiciones.

## Enlaces

- Repositorio GGUF Archive: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Archive
- Repositorio Q4_K_M: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q4_K_M
- Repositorio Q6_K: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q6_K
- Repositorio Q8_0: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q8_0
- Repositorio BF16: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-BF16
- Repositorio GGUF-MLX (con documentacion y provenance): https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX
- Modelo original Cua-S1 4B 0.2: https://huggingface.co/cua-ai/cua-s1-4b-0.2
- Configuracion del adaptador multimodal: https://huggingface.co/cua-ai/cua-s1-4b-0.2/blob/main/multimodal/adapter_config.json
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Configuracion de Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/config.json
