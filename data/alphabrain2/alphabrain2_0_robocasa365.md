# AlphaBrain2/AlphaBrain2_0_RoboCasa365

## Resumen

AlphaBrain2.0 (RoboCasa365) es un modelo de vision-lenguaje-accion (VLA) para robotica encarnada desarrollado por AI² Robotics XLab, publicado bajo el identificador `AlphaBrain2/AlphaBrain2_0_RoboCasa365`. Resuelve el problema de controlar un robot manipulador a partir de observaciones visuales multicamara y una instruccion de tarea, generando secuencias de acciones de horizonte largo. Es relevante porque se distribuye como pesos abiertos en BF16 (10,2 GB de repositorio) con resultados publicados sobre el benchmark RoboCasa365 de 50 tareas.

El modelo se evalua en el split `pretrain` de RoboCasa365 `v1.0.1` con 30 ensayos por tarea y media de 5 semillas, alcanzando un 64,67 % global. La arquitectura concreta, el numero de parametros y los datos de entrenamiento no se detallan en la informacion disponible; la model card solo especifica el protocolo de inferencia (camaras, historial visual, escalas de entrada y pasos de denoising) y el formato de exportacion.

La ficha se basa exclusivamente en la model card y en los metadatos de Hugging Face; cualquier dato no presente se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo VLA; formato de exportacion `alphabrain-v2`, `weights.bf16.v1`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (historial visual `sparse12` con pasos relativos `[-6, -4, -2, 0]` e `include_initial_frame: true`) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible (no se listan idiomas; las instrucciones de tarea se asumen en ingles por el benchmark) |
| Licencia | other |
| Formato de pesos | safetensors (BF16, 1.000 tensores) |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible la arquitectura interna del modelo (tipo de backbone visual, codificador de lenguaje, politica de difusion o transformer de acciones), ni el numero de parametros. Los metadatos indican un export `alphabrain-v2` con pesos `weights.bf16.v1` de 1.000 tensores y un checkpoint `step_00080000`, lo que sugiere un entrenamiento por pasos de optimizacion, pero no se especifica el presupuesto de entrenamiento ni la composicion del dataset.

El protocolo de inferencia descrito en la model card incluye tres camaras (`left`, `right`, `wrist`), historial visual disperso `sparse12` con frame inicial incluido y pasos relativos `[-6, -4, -2, 0]`, entrada visual multi-escala con resolucion base 256 y aristas emparejadas `[256, 384]` con remuestreo bicubico. La generacion de acciones usa un horizonte de 50 pasos, ejecucion de 15 pasos y 10 pasos de denoising, lo que apunta a una politica generativa por difusion o flow matching con re-planificacion periodica. Tambien se incluyen parametros de normalizacion especificos (`data_engine_normalization.v1`, `robocasa_pretrain`) necesarios para la inferencia.

## Capacidades

- Control robotico de manipulacion a partir de instrucciones en lenguaje natural y observaciones visuales de tres camaras.
- Generacion de secuencias de accion de horizonte largo (50 pasos) con ejecucion parcial (15 pasos) y re-planificacion.
- Razonamiento viso-motor multi-paso mediante denoising iterativo (10 pasos).
- Generalizacion a tareas compuestas no vistas del benchmark RoboCasa365 (47,96 % en Composite-Unseen).
- Procesamiento de historial visual temporal con muestreo disperso (`sparse12`).
- Entrada visual multi-escala (256 y 384) con remuestreo bicubico.
- No se documenta soporte de tool calling, function calling, agentes textuales, vision general fuera del entorno robotico ni capacidades multilingues.

## Casos de uso

- Manipulacion domestica en simulacion: el modelo ejecuta tareas del benchmark RoboCasa365 (50 tareas) en entornos de cocina simulados, con un 64,67 % de exito global y un 82,48 % en tareas atomicas vistas, lo que lo hace adecuado para evaluar politicas antes de transferir a hardware real.
- Re-planificacion en bucle cerrado: con horizonte de 50 acciones y ejecucion de 15 pasos, el modelo permite reaccionar a cambios del entorno cada 15 pasos, util en tareas donde los objetos se desplazan o la percepcion es ruidosa.
- Investigacion en aprendizaje por imitacion: los pesos BF16 y los parametros de normalizacion permiten reproducir la evaluacion del split `pretrain` y servir como linea base para comparar nuevas politicas VLA.
- Generacion de datos sinteticos de demostracion: las trayectorias generadas por el modelo en RoboCasa365 pueden usarse para aumentar datasets de entrenamiento de politicas mas pequenas.
- Evaluacion de robustez visual: el uso de tres camaras y entrada multi-escala permite estudiar el impacto de la resolucion y de la oclusion en el exito de la tarea.
- Prototipado de pipelines de robotica encarnada: la integracion con el codigo de inferencia publicado en GitHub facilita montar un entorno de evaluacion reproducible con checksums SHA256 para verificar la integridad de los pesos.
- Benchmarking comparativo de VLA: sirve como referencia para medir la brecha entre tareas vistas y compuestas no vistas (82,48 % frente a 47,96 %).

## Benchmarks y rendimiento

Resultados publicados en RoboCasa365 `v1.0.1`, `split=pretrain`, 30 ensayos por tarea, media de 5 semillas:

| Categoria | Tareas | Tasa de exito |
|---|---|---|
| Overall | 50 | 64,67 % |
| Atomic-Seen | 18 | 82,48 % |
| Composite-Seen | 16 | 61,33 % |
| Composite-Unseen | 16 | 47,96 % |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 10,2 GB en BF16, por lo que se requiere al menos ese orden de magnitud de memoria para cargar los pesos, mas el coste de las tres camaras y del historial visual.
- GPU recomendadas: no disponible; por el formato BF16 y el tamano, se espera una GPU de datacenter (A100, H100) o una consumer de gama alta con suficiente VRAM, pero no se confirma en la documentacion.
- Cabe en consumer GPU: no confirmado.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, TGI, llama.cpp, Ollama); la unica via publicada es el codigo de inferencia del repositorio de GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlphaBrain2.0 (RoboCasa365) | no disponible | no disponible | 64,67 % overall en RoboCasa365 `split=pretrain` | other | Pesos abiertos en Hugging Face |
| Alternativas VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de robustez fuera de RoboCasa365.
- Riesgo de alucinacion no evaluado en el ambito textual; en robotica se traduce en acciones fisicamente invalidas o no seguras, no medidas en la model card.
- El rendimiento cae de forma marcada en tareas compuestas no vistas (47,96 %) frente a atomicas vistas (82,48 %), lo que limita su uso en entornos con distribucion distinta a la de entrenamiento.
- La licencia es `other`: no se especifican condiciones de uso comercial, por lo que debe revisarse el texto legal antes de cualquier despliegue productivo.
- No se detallan idiomas soportados ni el formato de las instrucciones de tarea.
- El modelo esta orientado a simulacion (RoboCasa365); no hay evidencia publicada de transferencia a robot real.
- El checkpoint corresponde a `step_00080000`; no se indica si es el mejor checkpoint ni su evolucion durante el entrenamiento.
- La ausencia de parametros, arquitectura y datos de entrenamiento impide estimar costes de fine-tuning o requisitos de memoria con precision.

## Enlaces

- Hugging Face: https://huggingface.co/AlphaBrain2/AlphaBrain2_0_RoboCasa365
- Codigo de inferencia: https://github.com/AlphaBrainGroup/AlphaBrain2_0_RoboCasa365
