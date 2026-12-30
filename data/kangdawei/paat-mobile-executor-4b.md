# kangdawei/PAAT-Mobile-Executor-4B

## Resumen

PAAT-Mobile-Executor-4B es un agente GUI especializado en el dominio movil (simulador de telefono estilo Android, MobileGym), desarrollado por kangdawei como parte del proyecto PAAT ("Plan Apart, Act Together"). Se trata de un ajuste fino por supervisión (SFT) de Qwen/Qwen3.5-4B que actua como *executor*: recibe la tarea, la captura de pantalla, el historial de acciones y una linea de instruccion del planificador (supervisor), y devuelve un breve razonamiento y una unica llamada a herramienta (accion GUI). Tambien puede funcionar como agente de un solo modelo sin planificador.

El modelo resuelve el problema de ejecutar tareas interactivas en interfaces moviles simuladas con un presupuesto de 4B parametros, permitiendo combinarlo con planificadores pequenos (4B o 9B) destilados de un profesor grande (Qwen3.8-27B) para mejorar la tasa de exito sin aumentar el coste del ejecutor. En MobileGym (256 tareas de evaluacion, maximo 100 pasos) alcanza un 40,1 % de exito en solitario y hasta un 52,1 % emparejado con un planificador PAAT-9B.

Es relevante ahora porque demuestra que la destilacion selectiva del *planning* (no del ejecutor) es una via viable para construir agentes moviles pequenos y desplegables, y porque publica codigo, entornos y resultados completos. El modelo tiene 4.659.865.088 parametros y usa la arquitectura qwen3_5 con pipeline image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal, image-text-to-text) |
| Parametros totales | 4.659.865.088 (aproximadamente 4B) |
| Parametros activos | no disponible (no es MoE, segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | other (license_name: tbd, pendiente de anunciar) |
| Formato de pesos | safetensors (directorio estándar de Hugging Face con tokenizer, chat template y processor) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (revision 851bf6e8) y se somete a un ajuste fino supervisado sobre demostraciones generadas por Qwen3.8-27B en las plantillas de entrenamiento de MobileGym (configuracion del dataset `executor_sft-mobile_27b`, 5.000 episodios). El entrenamiento consta de 312 pasos, batch global de 32, tasa de aprendizaje de 5e-6 y 2 epocas. Tras el SFT el checkpoint se congela y se reutiliza como ejecutor de todos los sistemas PAAT del dominio movil y como baseline de un solo modelo de 4B.

La innovacion del enfoque PAAT no reside en el ejecutor, sino en el esquema de destilacion: se destila unicamente la planificacion de un profesor grande (Qwen3.8-27B) en un planificador pequeno, manteniendo congelado el ejecutor pequeno. El ejecutor recibe ademas una linea de instruccion del supervisor en cada paso, lo que le permite operar como componente subordinado de un sistema multi-modelo o como agente autonomo. La inferencia en evaluacion se realiza con decodificacion greedy servida mediante SGLang.

## Capacidades

- Generacion de texto breve de razonamiento ("thought") seguida de una unica llamada a herramienta (tool calling) que representa una accion GUI.
- Comprension multimodal de imagen y texto: procesa capturas de pantalla junto con la descripcion de la tarea y el historial de acciones.
- Ejecucion de tareas de multiples pasos en entornos moviles simulados (hasta 100 pasos por episodio en la evaluacion).
- Operacion como agente de un solo modelo sin planificador, o como ejecutor subordinado a un planificador supervisor (4B, 9B o 27B).
- Soporte de chat template y processor incluidos en el directorio del checkpoint.
- Capacidades multilingues: no disponibles segun la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas moviles en simulador: ejecutar secuencias de acciones (taps, scroll, entrada de texto) sobre MobileGym para evaluar o entrenar politicas de agentes GUI antes de trasladarlas a dispositivos reales.
- Componente ejecutor en arquitecturas multi-agente: integrar el modelo como *executor* bajo un planificador PAAT-4B o PAAT-9B para elevar la tasa de exito del 40,1 % al 47,9 % o 52,1 % respectivamente, manteniendo el coste de inferencia del ejecutor en 4B.
- Generacion de datos de comportamiento GUI: usar el modelo para producir trayectorias de acciones sobre plantillas de MobileGym que sirvan como datos de entrenamiento o evaluacion para otros agentes.
- Investigacion en destilacion de planificacion: servir como ejecutor congelado y controlado en experimentos que aíslan el efecto de la calidad del planificador sobre el rendimiento final.
- Evaluacion comparativa de agentes moviles: punto de referencia (40,1 % en solitario) para medir mejoras de planificadores o de metodos de ejecucion en las 256 tareas de MobileGym.
- Prototipado de asistentes de accion en pantalla: validar flujos de interaccion (busqueda, navegacion, formularios) en un entorno simulado antes de considerar despliegue en dispositivos reales.

## Benchmarks y rendimiento

Resultados en MobileGym (256 tareas), media de tres pasadas, maximo 100 pasos, exito = retorno >= 0,999:

| Sistema | Exito MobileGym (%) |
|---|---:|
| Este ejecutor en solitario | 40,1 |
| + planificador 4B, SFT | 44,9 |
| + planificador PAAT-4B | 47,9 |
| + planificador 9B, SFT | 49,2 |
| + planificador PAAT-9B | 52,1 |
| + planificador 27B (cota superior) | 56,0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4.659.865.088 parametros, en precision completa (16 bits) rondaria los 9,3 GB de pesos, y en cuantizacion de 8 bits aproximadamente 4,7 GB (estimacion orientativa, no documentada por el autor).
- GPU recomendadas: no disponibles en la documentacion; por tamano, el checkpoint en precision completa cabe en GPU de 16 GB o superiores y en A100/H100 con holgura.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM en precision completa; con cuantizacion, en tarjetas de 8-12 GB (estimacion orientativa).
- Opciones de despliegue: el autor indica SGLang a traves del arnes de evaluacion del repositorio; el formato safetensors y la libreria transformers permiten otros servidores, aunque no se documentan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento MobileGym | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PAAT-Mobile-Executor-4B (este) | 4,66B | no disponible | 40,1 % en solitario; hasta 52,1 % con planificador PAAT-9B | other (tbd) | Hugging Face, repo GitHub |
| Qwen3.5-4B (base) | 4B | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Planificador PAAT-4B / PAAT-9B | 4B / 9B | no disponible | 47,9 % / 52,1 % emparejados con este ejecutor | no disponible | repo GitHub |

No se dispone de datos de modelos comparables del mismo dominio movil (agentes GUI) en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en los benchmarks y entornos simulados descritos (MobileGym); el rendimiento fuera de ellos no esta caracterizado.
- Es un artefacto de investigacion: el agente puede ejecutar acciones irreversibles. No debe ejecutarse sin supervision sobre cuentas o datos reales.
- Licencia pendiente de anunciar (`tbd`), por lo que el uso comercial no esta autorizado de forma explicita en la informacion disponible.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto.
- Riesgo de alucinacion en las acciones GUI y en el razonamiento breve no evaluado de forma independiente en la informacion disponible.
- La decodificacion recomendada es greedy; no se documentan variantes de muestreo ni su efecto en el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kangdawei/PAAT-Mobile-Executor-4B
- Repositorio del proyecto PAAT (codigo, entornos y resultados): https://github.com/WeiKangda/paat
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
