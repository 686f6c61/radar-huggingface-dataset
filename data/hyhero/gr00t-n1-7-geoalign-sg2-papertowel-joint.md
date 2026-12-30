# HYHero/GR00T-N1.7-GeoAlign-SG2-PaperTowel-Joint

## Resumen

GR00T-N1.7-GeoAlign-SG2-PaperTowel-Joint es un checkpoint de investigacion publicado por el usuario HYHero que adapta el modelo vision-language-action (VLA) nvidia/GR00T-N1.7-3B a una tarea robotica concreta: retirar el nucleo vacio de un rollo de papel de cocina e insertar un rollo nuevo en su soporte. El modelo combina una politica de accion con flujo de coincidencia (flow matching) condicionada por lenguaje con una rama de geometria congelada inicializada a partir de Depth Anything V2 Small y un backbone DINOv2-S/14.

La innovacion principal es la rama GeoAlign: en lugar de depender de un sensor de profundidad en tiempo de entrenamiento o inferencia, el modelo estima profundidad a partir de tres vistas RGB sincronizadas (cabezal izquierdo, muñeca izquierda y muñeca derecha) y proyecta esa informacion a tokens de contexto que se anaden al contexto vision-lenguaje de GR00T. La politica predice 24 acciones absolutas consecutivas de 8 ejes a 15 Hz.

El snapshot corresponde al paso 12.000 de un entrenamiento planificado de 35.000 actualizaciones, con pesos distribuidos en formato safetensors (23,6 GB en total). Es relevante como ejemplo de post-entrenamiento de dominio en robotica de manipulacion con licencia restrictiva heredada de NVIDIA, y como referencia para experimentos de integracion de senales geometricas en politicas VLA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Policy VLA con flow matching sobre GR00T N1.7, con rama de geometria congelada (DINOv2-S/14 etapa 6 + Depth Anything V2 Small post-entrenado) y cross-attention de 8 cabezas |
| Parametros totales | No disponible de forma explicita; el modelo base declarado es GR00T-N1.7-3B (3B parametros) y la rama de profundidad Depth Anything V2 Small |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en tokens; la politica usa 24 acciones consecutivas y ventanas seguras de 24 pasos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | other (enlace a la licencia de nvidia/GR00T-N1.7-3B) |
| Formato de pesos | safetensors particionados (frozen + learned), con estado de AdamW y processor; tambien resume.pt para la rama de profundidad |

## Arquitectura y entrenamiento

La politica GR00T N1.7 recibe tres vistas RGB sincronizadas, el estado actual de los 7 joints del brazo derecho y el gripper, y una instruccion de tarea. Sobre esa entrada un modelo de flow matching predice 24 acciones absolutas consecutivas de 8 ejes a 15 Hz. La rama de geometria usa una etapa 6 congelada de DINOv2-S/14 y una reconstruccion a partir de Depth Anything V2 Small post-entrenado sobre el archivo RobbyVLA RGB-profundidad fijado. Cada vista aporta una rejilla de 74 x 74 proyectada a 256 dimensiones; ocho consultas condicionadas por el estado aplican cross-attention de ocho cabezas sobre 16.428 posiciones espaciales entre vistas. El resultado son ocho tokens de contexto de 2.048 dimensiones que se concatenan al contexto vision-lenguaje de GR00T.

El entrenamiento se divide en dos fases. Primero, la rama geometrica (GEP) se entrena con supervision de profundidad SiLog, batch efectivo de 32 y ocho epocas completas (130.663 actualizaciones), alcanzando un SiLog de validacion de 0,1908363. Despues, la politica conjunta usa 404 episodios de entrenamiento de Core y 450 de Holder, reservando 45 y 50 episodios respectivamente. Cada actualizacion contiene 64 ventanas de cada tarea con 32 ventanas por microbatch. El pico de learning rate es 1e-4 con warmup de 1.750 actualizaciones y decaimiento coseno. Las fronteras de grabacion originales y las ventanas seguras de 24 pasos se conservan.

## Capacidades

- Generacion de acciones de manipulacion robotica de 8 ejes condicionadas por instruccion en lenguaje natural.
- Prediccion conjunta de 24 pasos de accion a 15 Hz para tareas de retirada e insercion.
- Estimacion interna de profundidad a partir de RGB sin necesidad de sensor de profundidad en entrenamiento ni inferencia.
- Razonamiento espacial multimodal sobre tres vistas sincronizadas (cabezal y dos muñecas).
- Aprendizaje conjunto (joint) de dos fases de tarea: retirada de nucleo (Core) e insercion de rollo (Holder).
- Soporte de dos idiomas en la condicion de lenguaje: ingles y coreano.
- No se declara soporte de tool calling, function calling ni capacidades de agente multi-paso en la informacion disponible.

## Casos de uso

- Automatizacion de reposicion de consumibles en cocinas industriales: la politica puede ejecutar la secuencia completa de retirar el nucleo vacio e insertar un rollo nuevo a partir de una instruccion en lenguaje natural, con 24 acciones consecutivas predichas a 15 Hz.
- Investigacion en manipulacion bimanual: el uso de tres vistas sincronizadas (cabezal y dos muñecas) permite estudiar coordinacion entre ambas manos en tareas de precision como la insercion de un rollo en su soporte.
- Integracion de percepcion geometrica sin sensor de profundidad: la rama GeoAlign estima profundidad desde RGB, lo que reduce el coste de sensores en entornos donde solo hay camaras y no camaras RGB-D.
- Benchmark de post-entrenamiento de dominio: el snapshot sirve como referencia reproducible (con recetas, logs y metricas Held-out) para evaluar tecnicas de adaptacion de VLA a tareas especificas.
- Generacion de datos sinteticos y evaluacion offline: las ventanas seguras de 24 pasos y las metricas de flow loss por fase permiten un protocolo de validacion offline antes de llevar la politica a un robot fisico.
- Estudio de generalizacion entre tareas: el entrenamiento conjunto sobre Core y Holder con dificultades distintas facilita analisis de transferencia entre subfases de una misma tarea larga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta unicamente metricas offline de loss de flow por fase en validacion (paso 12.000):

| Metrica offline (paso 12.000) | Valor |
|---|---:|
| Flow loss - Core removal | 0,021717 |
| Flow loss - Roll insertion | 0,028200 |
| Media con pesos iguales | 0,024958 |
| SiLog de validacion (rama geometrica) | 0,1908363 |

Estas mediciones son de validacion offline; el exito fisico de la tarea no se habia evaluado en el momento del snapshot.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 23,6 GB y el modelo base declarado es GR00T-N1.7-3B, por lo que se espera un requisito de al menos decenas de GB en fp16 sin cuantizacion.
- GPU recomendadas: no disponibles. No se fornecen datos sobre GPUs concretas en la model card.
- Cabe en consumer GPU: no disponible; no se confirma compatibilidad con GPUs de consumo.
- Opciones de despliegue: no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI. El snapshot usa un formato safetensors con processor y estado de optimizador, orientado a entrenamiento y evaluacion con la pila de investigacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-N1.7-GeoAlign-SG2-PaperTowel-Joint (HYHero) | Base GR00T-N1.7-3B + rama Depth Anything V2 Small | No disponible (24 acciones, ventanas de 24 pasos) | Flow loss 0,024958 en validacion offline; sin exito fisico evaluado | other (licencia de NVIDIA GR00T) | Hugging Face, snapshot de investigacion |
| nvidia/GR00T-N1.7-3B | 3B | No disponible | No disponible en la informacion | NVIDIA (licencia GR00T) | Hugging Face |
| depth-anything/Depth-Anything-V2-Small-hf | No disponible | No disponible | No disponible en la informacion | No disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigacion: es un snapshot del paso 12.000 de un entrenamiento planificado de 35.000 actualizaciones; no se ha evaluado el exito fisico de la tarea.
- Los pesos del paso 12.000 son a la vez el ultimo y el mejor checkpoint disponible; no se retuvieron pesos intermedios por fase.
- Las metricas reportadas son offline (flow loss); no deben interpretarse como tasas de exito reales en robot.
- Restriccion de acceso a datos: las demostraciones crudas de robot requieren autorizacion separada; no son publicas.
- Licencia "other" heredada de nvidia/GR00T-N1.7-3B: es imprescindible revisar los terminos de uso comercial antes de cualquier despliegue en produccion.
- Sesgos conocidos: no se reportan, pero el entrenamiento procede de un dataset especifico de dos tareas (Core y Holder) y no se garantiza generalizacion a otras tareas de manipulacion.
- Riesgo de alucinacion: no disponible; no se reporta evaluacion de robustez del modelo a entradas fuera de distribucion.
- Contexto en tokens: no disponible; la ventana operativa es de acciones (24 pasos) y no de texto.
- Idiomas: solo en y ko; no se garantiza comportamiento en castellano u otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/HYHero/GR00T-N1.7-GeoAlign-SG2-PaperTowel-Joint
- Licencia referenciada (nvidia/GR00T-N1.7-3B): https://huggingface.co/nvidia/GR00T-N1.7-3B/blob/2fc962b973bccdd5d8ce4f67cc63b264d6886495/LICENSE
- Modelo base GR00T-N1.7-3B: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Modelo base Depth Anything V2 Small: https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf
