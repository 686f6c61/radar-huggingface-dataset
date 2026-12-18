# GCSA-AiLab/cua-s1-4b-0.2-MLX-6bit

## Resumen

Cua-S1 4B 0.2 MLX 6bit es una distribucion cuantizada en MLX del modelo Cua-S1 4B 0.2, un modelo vision-lenguaje orientado a computer use desarrollado originalmente por cua-ai y adaptado por GCSA-AiLab. Su funcion es seleccionar el siguiente control o accion a partir de una tarea, una captura de pantalla y un conjunto de acciones candidatas numeradas por la aplicacion anfitriona.

El modelo parte de Qwen3.5-4B, con un modelo de lenguaje de 4B parametros y 32 capas mas un codificador de vision de 24 capas. Sobre esa base se entreno un adaptador LoRA multimodal de rango 16, que GCSA-AiLab ha fusionado en los pesos del modelo para que funcione sin adaptador separado. Esta variante concreta se distribuye en formato MLX con cuantizacion de 6 bits, pensada para ejecucion en Apple Silicon.

Es relevante porque permite automatizar tareas de interfaz grafica (GUI) con un modelo pequeno, ejecutable en hardware local, sin depender de un servicio en la nube. El contexto nativo de la base es de 262.144 tokens, ampliable hasta 1.010.000 con YaRN, aunque el autor no ha publicado un limite probado especifico para la tarea de computer use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-4B: modelo de lenguaje de 32 capas (4B) con codificador de vision de 24 capas; LoRA multimodal de rango 16 fusionado |
| Parametros totales | 4B (modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos en la base; hasta 1.010.000 con YaRN; limite sin probar para computer use |
| Tipos de cuantizacion | 6 bits (MLX); existen tambien variantes GGUF Q4_K_M, Q6_K y Q8_0 del proyecto Cua-S1 4B 0.2 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 1 archivo de pesos, ~3.830 GiB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Qwen3.5-4B: un transformer de lenguaje de 4B parametros con 32 capas acoplado a un codificador de vision de 24 capas. Cua-ai entreno adaptadores LoRA separados para texto y para multimodalidad sobre esa base; GCSA-AiLab fusiono el adaptador multimodal (rango 16) en los pesos, de modo que el modelo resultante no requiere cargar un adaptador externo. El componente de vision permanece en BF16.

La salida del modelo es una seleccion de control o accion a partir de la tarea, la captura de pantalla y las acciones candidatas. No hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Los shards originales y el adaptador superaron comprobaciones SHA-256. Las comprobaciones publicadas se limitaron a carga en CPU (las tres builds MLX recargan correctamente) y a una prueba en GGUF sobre CPU que identifico un rectangulo verde; no cubren inferencia con Apple Metal, benchmarks de computer use ni cambios de calidad tras la cuantizacion.

## Capacidades

- Seleccion de acciones y controles de interfaz grafica a partir de capturas de pantalla (computer use).
- Comprension de imagen y texto (pipeline image-text-to-text).
- Salida restringida a la eleccion de una accion o control de un conjunto candidato numerado.
- Razonamiento multimodal paso a paso: la aplicacion anfitriona ejecuta la accion y devuelve una nueva captura para el siguiente paso.
- Capacidades de lenguaje general heredadas de Qwen3.5-4B (generacion de texto, codigo, matematicas), aunque no estan documentadas especificamente para esta variante.
- Soporte multilingue: no disponible.
- Tool calling, function calling y modo thinking: no documentado para esta variante.

## Casos de uso

- Automatizacion de escritorio: el modelo recibe la tarea, la captura y los controles numerados, y devuelve el numero del control a pulsar; el anfitrion ejecuta el clic y envia una captura nueva. Adecuado por su tamano (4B) y su ejecucion local en Apple Silicon.
- Pruebas de regresion de interfaces: en pipelines de QA, el modelo identifica el control correcto en cada pantalla para validar flujos de usuario de forma automatizada.
- Asistentes de accesibilidad: guiar a un usuario a traves de una interfaz indicando el siguiente control a activar, con la aplicacion gestionando la interaccion.
- Rellenado de formularios: seleccionar campos y botones en secuencia sobre capturas, refrescando los candidatos cuando la interfaz cambia.
- Automatizacion de tareas repetitivas en aplicaciones de escritorio (cambio de vistas, navegacion entre menus): el modelo elige la accion correcta en cada paso con una latencia baja al ejecutarse en local.
- Investigacion en agentes GUI: servir como componente de seleccion de acciones dentro de un agente mayor que planifica y ejecuta, aprovechando el contexto largo de la base para mantener historial de pantallas.
- Prototipado offline: ejecutar computer use en equipos Mac sin conexion a servicios externos, gracias al formato MLX y a la licencia Apache-2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas comprobaciones documentadas son la carga correcta de las tres builds MLX en CPU y la identificacion de un rectangulo verde en las builds GGUF Q4_K_M, Q6_K y Q8_0 sobre CPU; no cubren Apple Metal ni benchmarks de computer use.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa ~3.830 GiB en disco para los pesos de 6 bits; el consumo en memoria depende del runtime y de la longitud de contexto. El codificador de vision permanece en BF16.
- GPU recomendadas: no hay datos especificos publicados; el formato MLX esta orientado a Apple Silicon (chips M-series).
- GPU consumer: disenado para ejecucion en Mac con Apple Silicon; no se documenta compatibilidad con GPU NVIDIA ni CUDA.
- Opciones de despliegue: runtime MLX con soporte de imagenes de Qwen3.5, conservando los archivos del processor; existen builds GGUF (Q4_K_M, Q6_K, Q8_0) del proyecto Cua-S1 4B 0.2 para otros runtimes.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cua-S1 4B 0.2 MLX 6bit (este) | 4B | 262.144 nativos (hasta 1.010.000 con YaRN) | Computer use multimodal | Apache-2.0 | Hugging Face, formato MLX 6 bits |
| Cua-S1 4B 0.2 (original) | 4B | igual que la base | Computer use multimodal | Apache-2.0 | Hugging Face, con adaptador LoRA separado |
| Qwen3.5-4B | 4B | 262.144 nativos (hasta 1.010.000 con YaRN) | Vision-lenguaje general | Apache-2.0 | Hugging Face |
| Cua-S1 4B 0.2 GGUF | 4B | igual que la base | Computer use multimodal | Apache-2.0 | Variantes Q4_K_M, Q6_K, Q8_0 |

## Limitaciones y advertencias

- El modelo esta especializado en seleccionar acciones de un conjunto candidato; no es un modelo de proposito general y su comportamiento fuera de computer use no esta documentado.
- No hay resultados publicados de benchmarks de computer use ni de calidad tras la cuantizacion a 6 bits.
- Las comprobaciones de inferencia con Apple Metal no se han realizado; solo se verifico la carga en CPU.
- Los candidatos deben refrescarse cada vez que cambia la interfaz; el modelo no gestiona por si mismo el clic ni la nueva captura.
- No hay informacion sobre sesgos, idiomas soportados ni tasas de alucinacion.
- Requiere un runtime MLX con soporte de imagenes de Qwen3.5 y conservar los archivos del processor.
- Licencia Apache-2.0: se permite uso comercial, pero deben conservarse los avisos de licencia, copyright y atribucion, y respetarse los terminos del software de runtime.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-MLX-6bit
- Modelo original: https://huggingface.co/cua-ai/cua-s1-4b-0.2
- Configuracion del adaptador original: https://huggingface.co/cua-ai/cua-s1-4b-0.2/blob/main/multimodal/adapter_config.json
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Configuracion de Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/config.json
- Repositorio GGUF/MLX archive: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive
- Guia original: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive/blob/5fcc9764334ef077c2c6599a1a04ab4146cabf94/README.md
- Repositorio Cua-S1: https://github.com/trycua/cua/tree/main/libs/cua-s1
- Licencia Apache-2.0: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-MLX-6bit/blob/main/LICENSE
