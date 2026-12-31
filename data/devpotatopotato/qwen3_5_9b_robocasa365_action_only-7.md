# devpotatopotato/qwen3_5_9b_robocasa365_action_only-7

## Resumen

`qwen3_5_9b_robocasa365_action_only-7` es un ajuste fino mediante LoRA de Qwen3.5-9B orientado a la simulacion robotica RoboCasa365. Lo publica el usuario `devpotatopotato` en Hugging Face bajo licencia Apache 2.0 y esta disenado como politica de accion en un entorno simulado: el modelo genera llamadas a herramientas `observe()` y `action(...)`, mientras que un simulador externo aporta las observaciones de camara y ejecuta las acciones devolviendo los resultados.

El checkpoint corresponde a la epoca 16 (paso 1.280 de un total previsto de 2.560) y se distribuye con los pesos LoRA fusionados en el directorio raiz en formato BF16 Safetensors, ademas del adaptador original en FP32 en el subdirectorio `adapter/`. El modelo base es `Qwen/Qwen3.5-9B` y el pipeline declarado es `image-text-to-text`.

Su relevancia actual es acotada: se trata de un experimento de investigacion en simulacion con 0 descargas y 0 "likes", sin resultados de benchmarks publicados, y con la advertencia explicita del autor de que su rendimiento en robots fisicos no se ha establecido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) derivado de Qwen3.5-9B, con adaptacion LoRA (rango 16, alpha 32) |
| Parametros totales | No disponible de forma verificada. El recuento de parametros no ha sido verificado y no se infiere del nombre del repositorio |
| Parametros activos | No aplica (no se describe como MoE en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible. Los pesos publicados estan en BF16 Safetensors; el adaptador original en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, fusionados en la raiz) y adaptador PEFT en FP32 en `adapter/` |

Otros datos tecnicos: tamano del repositorio 38,4 GB; libreria `transformers` (exportado con Transformers 5.10.2); PEFT 0.19.1 para cargar el adaptador por separado; revision base `c202236235762e1c871ad0ccb60c8ee5ba337b9a`.

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un modelo multimodal de tipo vision-language de Qwen, y lo adapta mediante ajuste fino supervisado (SFT) con LoRA de rango 16 y alpha 32, manteniendo congelado el codificador de vision. El objetivo de entrenamiento es una politica de accion "action-only": el modelo emite llamadas a herramientas `observe()` y `action(...)` que un simulador debe resolver. No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

El proceso de entrenamiento esta documentado hasta cierto punto: se usa una receta determinista con reconstruccion del learning rate coseno y del orden de lotes a partir del numero de paso, requiere datos de "teacher" y una cache de replay fija (`replay-6144-max8192.zip`, de caracter privado), y se ejecuta con Python 3.12 en una receta de dos GPU. El estado de reanudacion (momentos AdamW, grupos de parametros, paso del optimizador) se publica en la revision `epoch-0016-resume`, destinada a continuar el entrenamiento y no a inferencia. El siguiente paso previsto es el 1.281 de 2.560.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes y texto (pipeline `image-text-to-text`).
- Emision de llamadas a herramientas estructuradas: `observe()` para solicitar observaciones de camara y `action(...)` para ejecutar acciones en el simulador.
- Comportamiento de politica de simulacion en un bucle de agente multi-paso, donde el simulador devuelve los resultados de cada llamada.
- Capacidad conversacional segun las etiquetas del repositorio (`conversational`).
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- Capacidades especiales adicionales (modo de razonamiento, vision detallada, audio, tool calling generico fuera del dominio RoboCasa365): no disponible en la informacion proporcionada.

## Casos de uso

- Politica de accion en simulacion RoboCasa365: el modelo recibe observaciones de camara del simulador y emite `observe()` y `action(...)` en cada paso del bucle de control; es el uso para el que fue entrenado explicitamente.
- Evaluacion de tecnicas de ajuste LoRA con codificador de vision congelado: el repositorio conserva el adaptador FP32 y la receta, lo que permite reproducir o comparar el efecto de rango 16 y alpha 32 en tareas de vision-language roboticas.
- Investigacion en reanudacion determinista de entrenamiento: la revision `epoch-0016-resume` incluye momentos AdamW, paso del optimizador y script de restauracion, util para estudiar reproducibilidad de SFT a gran escala.
- Generacion de datos sinteticos de trayectorias en simulador: al generar secuencias de `observe()`/`action(...)` contra un entorno simulado se pueden registrar episodios para analisis o para entrenamiento posterior.
- Integracion en pipelines de evaluacion de agentes con tool calling: sirve como caso de prueba de controladores que interpretan llamadas a herramientas y gestionan el ciclo observacion-accion.
- Prototipado de interfaces de control para entornos simulados: util para validar el formato de mensajes y el contrato de herramientas antes de portar la politica a otros entornos.
- Estudio comparativo de checkpoints intermedios: las etiquetas `epoch-0008` (paso 640) y `epoch-0016` (paso 1.280) permiten analizar la evolucion de la politica entre epocas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. No se debe inferir el tamano de pesos a partir del recuento de parametros no verificado. Como referencia operativa, el repositorio ocupa 38,4 GB en disco e incluye pesos BF16 fusionados, adaptador FP32 y estado de reanudacion.
- GPU recomendadas: no disponibles en la informacion proporcionada. La receta de entrenamiento mencionada utiliza dos GPU (la cache de entrenamiento original se referencia como `train/cache/h200`, lo que sugiere H200 para el entrenamiento, aunque no se confirma como requisito de inferencia).
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (5.10.2) con `AutoModelForImageTextToText` y `AutoProcessor`; carga del adaptador con PEFT 0.19.1. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen3_5_9b_robocasa365_action_only-7` | No disponible verificado | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `Qwen/Qwen3.5-9B` (base) | No disponible en la informacion | No disponible | No disponible | Apache 2.0 (segun el modelo base) | Hugging Face |
| Otros ajustes RoboCasa365 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El propio autor indica que el modelo esta destinado a investigacion en simulacion y que su rendimiento en robots fisicos no se ha establecido.
- El modelo no funciona de forma autonoma: requiere un simulador que aporte observaciones de camara y ejecute las acciones devueltas.
- No hay benchmarks publicados, por lo que no existe evidencia cuantitativa de calidad fuera de la tarea de simulacion.
- El checkpoint corresponde a un entrenamiento en curso (paso 1.280 de 2.560), no a un modelo final convergido.
- La reanudacion del entrenamiento exige datos de teacher y una cache de replay privada; sin ella, la continuacion no es reproducible y la regeneracion puede cambiar el checksum.
- El adaptador del directorio `adapter/` solo debe aplicarse al modelo base sin modificar y en la revision indicada (`c202236235762e1c871ad0ccb60c8ee5ba337b9a`).
- Debe usarse la misma revision para modelo y procesador; el export se genero con Transformers 5.10.2.
- La revision `epoch-0016-resume` contiene estado de entrenamiento (momentos del optimizador) y no esta pensada para inferencia; para inferencia deben usarse las etiquetas de epoca.
- La model card advierte de que el historial de entrenamiento puede contener pasos posteriores al ultimo checkpoint guardado.
- Sesgos conocidos: no disponible. Riesgo de alucinacion: no disponible de forma especifica, aunque es aplicable el riesgo general de los modelos generativos.
- Licencia Apache 2.0: permite uso comercial segun los terminos de dicha licencia, sin que ello implique garantias de idoneidad para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devpotatopotato/qwen3_5_9b_robocasa365_action_only-7
- Revision de reanudacion: https://huggingface.co/devpotatopotato/qwen3_5_9b_robocasa365_action_only-7/tree/epoch-0016-resume
- Checkpoint epoca 8: https://huggingface.co/devpotatopotato/qwen3_5_9b_robocasa365_action_only-7/tree/epoch-0008
- Checkpoint epoca 16: https://huggingface.co/devpotatopotato/qwen3_5_9b_robocasa365_action_only-7/tree/epoch-0016
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
