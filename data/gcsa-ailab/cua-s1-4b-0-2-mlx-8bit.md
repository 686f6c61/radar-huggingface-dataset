# GCSA-AiLab/cua-s1-4b-0.2-MLX-8bit

## Resumen

cua-s1-4b-0.2-MLX-8bit es una version cuantizada a 8 bits en formato MLX del modelo Cua-S1 4B 0.2, un modelo vision-lenguaje orientado a computer use desarrollado originalmente por cua-ai y redistribuido por GCSA-AiLab. El modelo resuelve una tarea muy concreta: dado un objetivo de tarea, una captura de pantalla actual y un conjunto de acciones o controles candidatos, selecciona cual es el siguiente control o accion a ejecutar. La aplicacion anfitriona numera los controles, realiza el clic y devuelve una captura nueva para el siguiente paso.

Se construye sobre Qwen3.5-4B, con un modelo de lenguaje de 4B parametros y 32 capas mas un codificador de vision de 24 capas, al que se le ha fusionado un adaptador LoRA multimodal de rango 16. Esta variante concreta aplica cuantizacion de 8 bits solo al componente de lenguaje, manteniendo el codificador de vision en BF16, y se distribuye en un unico archivo de pesos de aproximadamente 4,809 GiB.

Su relevancia radica en que ofrece un modelo pequeno y ejecutable en hardware Apple Silicon (via MLX) para agentes de automatizacion de interfaz grafica, sin necesidad de cargar un adaptador separado, y con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3.5-4B: 32 capas de lenguaje, 24 capas de vision) con LoRA multimodal fusionado de rango 16 |
| Parametros totales | 4B (modelo de lenguaje); parametros del codificador de vision no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos en el modelo base; hasta 1.010.000 con YaRN. Cua no publica un limite probado propio |
| Tipos de cuantizacion | 8 bits (MLX). Existen builds GGUF Q4_K_M, Q6_K y Q8_0 en el archivo de GCSA-AiLab |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), un unico archivo de pesos, ~4,809 GiB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer vision-lenguaje con 32 capas en el componente de lenguaje y un codificador de vision de 24 capas. Cua entrenó adaptadores LoRA separados para texto y para multimodal; GCSA-AiLab fusionó el adaptador multimodal (rango 16) directamente en el modelo base, de modo que la inferencia no requiere cargar un adaptador aparte. La cuantizacion a 8 bits se aplica al componente de lenguaje, mientras que el codificador de vision permanece en BF16.

La tarea de entrenamiento es de seleccion de accion: el modelo recibe la descripcion de la tarea, una captura de pantalla y una lista de acciones candidatas, y devuelve el indice del control o accion seleccionado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Seleccion de siguiente accion o control en interfaces graficas a partir de una captura de pantalla y una lista de candidatos.
- Comprension de imagen y texto (pipeline image-text-to-text) para interpretar el estado actual de la pantalla.
- Razonamiento de un solo paso orientado a computer use: el bucle multi-paso lo gestiona la aplicacion anfitriona, que refresca los candidatos tras cada clic.
- Capacidad conversacional segun los tags del repositorio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el modelo base Qwen3.5-4B es multilingue, pero no se documenta el soporte especifico tras el ajuste.
- Modo thinking, vision adicional o audio: no disponible mas alla del codificador de vision descrito.

## Casos de uso

- Automatizacion de tareas de escritorio: un agente recibe una captura, numera los controles y consulta al modelo que indice pulsar; el anfitrion ejecuta el clic y repite el ciclo hasta completar la tarea. El modelo es adecuado por su tamano reducido y su entrenamiento especifico en seleccion de acciones.
- Testing de interfaces de usuario: integrar el modelo en un pipeline de pruebas que navegue menus y formularios leyendo capturas, validando que los flujos de la aplicacion funcionan tras cada cambio.
- Asistentes de accesibilidad: traducir instrucciones en lenguaje natural a acciones concretas sobre la interfaz para usuarios con dificultades motoras, con el anfitrion controlando la ejecucion.
- RPA ligera en macOS: al distribuirse en MLX, puede ejecutarse localmente en equipos Apple Silicon para automatizar tareas repetitivas sin enviar capturas a la nube.
- Guiado interactivo paso a paso: mostrar al usuario que boton pulsar en una aplicacion compleja, dado un objetivo descrito en texto y el estado actual de la pantalla.
- Agentes de navegador o aplicaciones internas: usar el modelo como selector de accion dentro de un bucle de agente mas amplio, donde otro componente planifica y este modelo resuelve el paso visual inmediato.
- Evaluacion de politicas de interfaz: analizar capturas de forma masiva para comprobar que controles estan disponibles y si corresponden al estado esperado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas comprobaciones documentadas son de caracter tecnico: los builds GGUF Q4_K_M, Q6_K y Q8_0 identificaron un rectangulo verde en CPU, y los tres builds MLX se recargaron correctamente en CPU. Estas comprobaciones no cubrieron inferencia en Apple Metal, benchmarks de computer use ni cambios de calidad tras la cuantizacion.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa unos 4,809 GiB en disco; el uso de memoria depende del runtime y de la longitud de contexto, y no se publica una cifra concreta.
- GPU recomendadas: al ser una build MLX, el entorno previsto es Apple Silicon (Metal). No se documentan requisitos para GPU NVIDIA.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente para ~5 GiB de pesos mas el contexto; no se especifica el modelo minimo de chip.
- Opciones de despliegue: runtime MLX con soporte de imagenes de Qwen3.5, conservando los archivos del procesador. Existen builds GGUF alternativos (Q4_K_M, Q6_K, Q8_0) para llama.cpp en el archivo de GCSA-AiLab.
- Latencia y throughput: no disponibles. Las pruebas realizadas solo verificaron carga en CPU, no inferencia en Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cua-s1-4b-0.2-MLX-8bit | 4B (lenguaje) | 262.144 nativos / 1.010.000 con YaRN (base) | Computer use, seleccion de accion | Apache-2.0 | MLX 8 bits; GGUF en archivo |
| cua-ai/cua-s1-4b-0.2 | 4B (lenguaje) | Igual que el base | Computer use, con adaptador separado | No disponible en la informacion | Pesos originales y adaptador |
| Qwen/Qwen3.5-4B | 4B (lenguaje) | 262.144 nativos / 1.010.000 con YaRN | Vision-lenguaje general | No disponible en la informacion | Pesos base |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo selecciona entre acciones candidatas; no ejecuta clics ni planifica tareas de varios pasos por si mismo. El bucle y el refresco de candidatos recaen en la aplicacion anfitriona.
- Los candidatos deben regenerarse cada vez que cambia la interfaz; si no se actualizan, la seleccion puede ser incorrecta.
- No hay resultados publicados de rechazo (refusals) ni de benchmarks de computer use, por lo que el rendimiento real en produccion no esta validado.
- La cuantizacion a 8 bits no ha sido evaluada en cuanto a cambios de calidad; el codificador de vision permanece en BF16 y requiere un runtime con soporte de imagenes de Qwen3.5 y los archivos del procesador.
- Las pruebas documentadas se limitaron a carga en CPU; no se verifico inferencia en Apple Metal.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado; al tratarse de seleccion entre opciones numeradas, el riesgo principal es elegir un indice incorrecto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben conservarse los avisos de licencia, copyright y atribucion al redistribuir, y respetarse los terminos del software de runtime.
- El numero de descargas (59) y likes (0) indica una adopcion muy limitada; conviene validar el modelo en el caso de uso concreto antes de llevarlo a produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-MLX-8bit
- Modelo original: https://huggingface.co/cua-ai/cua-s1-4b-0.2
- Configuracion del adaptador original: https://huggingface.co/cua-ai/cua-s1-4b-0.2/blob/main/multimodal/adapter_config.json
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Configuracion de Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/config.json
- Archivo GGUF/MLX de GCSA-AiLab: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive/blob/main/docs/en.md
- Guia original: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive/blob/5fcc9764334ef077c2c6599a1a04ab4146cabf94/README.md
- Repositorio Cua-S1: https://github.com/trycua/cua/tree/main/libs/cua-s1
- Licencia Apache-2.0: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-MLX-8bit/blob/main/LICENSE
