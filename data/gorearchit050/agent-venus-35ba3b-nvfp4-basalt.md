# gorearchit050/Agent-Venus-35BA3B-NVFP4-Basalt

## Resumen

Agent-Venus-35BA3B-NVFP4-Basalt es un pack cuantizado en NVFP4 del modelo inclusionAI/Agent-Venus-35BA3B, desarrollado por Ant Group (inclusionAI) y convertido por el usuario gorearchit050 para el motor de inferencia Basalt. Se trata de un fine-tune orientado a computer-use y agentes GUI basado en Qwen4-35B-A3B, un modelo Mixture-of-Experts de 35.000 millones de parametros totales con 3.000 millones activos. El pack ocupa 45,4 GB frente a los 113,7 GB del checkpoint BF16 original, lo que reduce aproximadamente un 60 % el espacio en disco.

El modelo resuelve tareas de interaccion con entornos graficos: lectura de pantallas, generacion de clics y teclas, y ejecucion de tareas multi-paso en escritorios virtuales. Su relevancia actual radica en que el modelo base obtiene un 83,1 en OSWorld-Verified frente al 61,2 de Qwen4-35B-A3B sin fine-tune, una mejora de 21,9 puntos en tareas de uso de ordenador. El pack NVFP4 permite ejecutar el modelo en tarjetas de 16 GB de VRAM, segun el autor.

La ficha se basa en la model card del pack, la informacion de Hugging Face y los datos de evaluacion publicados por el creador del modelo base. Varios apartados quedan marcados como no disponibles porque la model card no proporciona esa informacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | 32.768 tokens (configuracion de despliegue indicada por el autor) |
| Tipos de cuantizacion | NVFP4 (pesos), tabla PLE en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (pack propietario del motor Basalt); el modelo original se distribuye en BF16 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Mixture-of-Experts de Qwen4-35B-A3B: 35.000 millones de parametros totales con 3.000 millones activos por token, lo que reduce el coste computacional por inferencia frente a un denso del mismo tamano. El fine-tune de inclusionAI, bautizado Agent-Venus-35BA3B, esta especializado en computer-use y en la generacion de acciones sobre interfaces graficas. La model card no detalla la composicion del dataset de fine-tuning, el numero de tokens de entrenamiento ni si se empleo RLHF o DPO.

La conversion a NVFP4 se realizo con el cuantizador de minimos cuadrados sobre CPU de Basalt, en modo streaming por tensores: cada shard se convierte, se verifica con SHA-256 y solo despues se elimina, con un pico de RAM de 1,36 GiB durante todo el proceso. El pack final pesa 45,4 GB, superior a los 34,4 GB del pack NVFP4 oficial de Qwen4, porque conserva la tabla PLE en Q8_0 del modelo original, que ocupa 21,8 GB. La fidelidad de la conversion se verifico de tres formas: estructural (ModelFile.verify() supera las 17 secciones y las formas y tipos de los tensores coinciden con el BF16 original), equivalencia en evaluaciones downstream (mismas prompts sobre el pack NVFP4 frente a las cifras BF16 publicadas por el creador y frente a patrones base de Qwen4 NVFP4) y sondas de comportamiento en texto, vision y tool calling ejecutadas en un portatil con 16 GB de VRAM.

## Capacidades

- Generacion de texto y razonamiento general, con retencion de capacidades medida por el creador en una suite de 20 benchmarks: 19 victorias y 1 empate frente a la base identica.
- Computer-use: control de escritorio mediante acciones sobre interfaz grafica, con resultados de 83,1 en OSWorld-Verified y 68,5 en OSWorld 2.1 (cifras BF16 del creador).
- Percepcion visual: lectura de imagenes verificada en vivo; el modelo lee correctamente una imagen sintetica en las sondas del autor del pack.
- Tool calling y function calling estructurado: se comprobo la emision de una llamada valida a la herramienta `open`.
- Modo de razonamiento configurable (thinking on/off, etiquetas think), activado por defecto segun la plantilla.
- Capacidades multilingues: no disponible.
- Otras capacidades especiales (audio, video, modo agente multi-paso documentado): no disponible.

## Casos de uso

- Automatizacion de tareas de escritorio: el modelo puede interpretar capturas de pantalla y emitir acciones de raton y teclado para completar flujos de trabajo en entornos Windows, Linux o macOS virtualizados, gracias a su fine-tune especifico en computer-use y a sus resultados en OSWorld.
- Agentes GUI para pruebas de aceptacion: integrado en un pipeline de CI, puede recorrer una aplicacion web o de escritorio, verificar que los elementos esperados estan presentes y registrar las acciones realizadas, sustituyendo scripts fragiles de selenio o Appium.
- Soporte remoto asistido: dado su tool calling estructurado y la lectura de imagenes, puede recibir una captura del usuario, identificar el estado de la interfaz y proponer o ejecutar la siguiente accion en un asistente de soporte tecnico.
- RPA ligero en portatiles de 16 GB: con el pack NVFP4 y el motor Basalt, el modelo cabe en una GPU consumer de 16 GB (VRAM medida de unos 15,3 GiB), lo que permite desplegar agentes GUI en estaciones de trabajo sin GPU de datacenter.
- Orquestacion de herramientas en agentes multi-paso: la emision de llamadas estructuradas validas permite encadenar acciones sobre APIs y ficheros locales en flujos de automatizacion de oficina.
- Evaluacion comparativa de motores de cuantizacion: el pack sirve como referencia para medir el impacto de NVFP4 frente a BF16 en tareas de percepcion visual y agentes, con los datos de ScreenSpot-v2 publicados en la model card.
- Prototipado de asistentes con vision en local: la lectura de imagenes verificada y la ventana de 32.768 tokens permiten construir demos de analisis de capturas y documentos escaneados sin salida a la nube.

## Benchmarks y rendimiento

Cifras publicadas por el creador del modelo base (BF16, no re-medidas en el pack NVFP4):

| Benchmark | Agent-Venus-35BA3B | Qwen4-35B-A3B base |
|---|---|---|
| OSWorld-Verified | 83,1 | 61,2 |
| OSWorld 2.1 | 68,5 | 60,1 |
| WeaveBench | 79,0 | 55,7 |

El creador informa ademas de una suite de retencion de capacidad general con 20 benchmarks (19 victorias y 1 empate frente a la base identica). No se publicaron cifras de ScreenSpot en la informacion BF16.

Cifras medidas sobre este pack NVFP4 en un portatil con RTX 5080 Max-Q de 16 GB y arnes local:

| Benchmark | Thinking | Resultado |
|---|---|---|
| ScreenSpot-v2 desktop (306 muestras, parse estricto) | off | 86,9 % (permisivo 89,9 %, 15 errores de parse) |
| ScreenSpot-v2 desktop (306 muestras, parse estricto) | on (por defecto en plantilla) | medicion en curso, no disponible |
| Sondas de texto, vision y tool call | off | superadas |

Lineas base medidas en la misma maquina y arnes: Qwen4-35B-A3B NVFP4 (Basalt) obtiene 88,6 % estricto con thinking off y prompt few-shot, y 73,9 % con thinking on; Holo4-27B IQ3_S en llama.cpp obtiene 93,1 % con thinking off y few-shot. La suite completa del pack convertido (alucinacion, tendencia a repeticiones, latencia) esta pendiente de publicacion.

## Requisitos de hardware

- VRAM medida para inferencia: aproximadamente 15,3 GiB ejecutando el pack en Basalt con contexto de 32.768 tokens y vision activada.
- Cabe en GPU consumer de 16 GB: el autor lo verifico en una RTX 5080 Max-Q de 16 GB. En tarjetas de 24 GB (RTX 3090, RTX 4090) o superiores hay margen adicional.
- GPU de datacenter recomendadas: no disponibles en la informacion; no se han publicado mediciones en A100, H100 ni L40S.
- Despliegue: motor Basalt mediante `PACK=Agent-Venus-35BA3B-NVFP4.basalt bash engines/gsalt/serve-qwen4.sh`, que expone una API compatible con OpenAI en 127.0.0.1:8080.
- Otros motores (vLLM, llama.cpp, Ollama, TGI): no disponibles para el formato NVFP4/Basalt.
- Latencia y throughput: no disponibles; la model card indica que la medicion de latencia esta pendiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks destacados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-NVFP4-Basalt (este pack) | 35B totales, 3B activos | 32.768 tokens | ScreenSpot-v2 86,9 % estricto (thinking off), pack NVFP4 | Apache-2.0 | Hugging Face, motor Basalt |
| inclusionAI/Agent-Venus-35BA3B (BF16) | 35B totales, 3B activos | no disponible | OSWorld-Verified 83,1, OSWorld 2.1 68,5, WeaveBench 79,0 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B base | 35B totales, 3B activos | no disponible | OSWorld-Verified 61,2; ScreenSpot-v2 88,6 % (NVFP4, thinking off) | no disponible | Hugging Face |
| Holo4-27B IQ3_S | 27B | no disponible | ScreenSpot-v2 93,1 % (thinking off, few-shot) | no disponible | llama.cpp |

La comparativa se limita a los datos presentes en la model card. No se dispone de parametros, contexto ni licencia de Holo4-27B ni de Qwen4 fuera de lo citado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. La model card no documenta analisis de sesgos.
- Riesgo de alucinacion: la suite de medicion de alucinacion del pack esta pendiente de publicacion; no hay cifras.
- Error de reconstruccion: no se registro el error por tensor (MSE o similitud coseno frente a BF16) durante la conversion; la evidencia de fidelidad son las diferencias en scores downstream. Los shards BF16 se eliminaron tras la verificacion, por lo que una comparacion en espacio de pesos exigiria volver a descargar el modelo original.
- Efecto del modo thinking: en las mediciones del autor, el modelo base baja de 88,6 % a 73,9 % en ScreenSpot-v2 al activar el razonamiento. El resultado del pack NVFP4 con thinking on estaba en curso al redactar la model card.
- Idiomas soportados: no disponibles. No se puede garantizar calidad fuera del idioma principal del fine-tune sin datos.
- Tamano del pack: 45,4 GB frente a los 34,4 GB del pack NVFP4 oficial de Qwen4, por conservar la tabla PLE en Q8_0 de 21,8 GB; implica mayor requisito de disco y de tiempo de carga.
- Ecosistema restringido: el formato Basalt y NVFP4 solo son utilizables con el motor Basalt; no hay instrucciones de conversion a GGUF u otros formatos en la informacion disponible.
- Madurez: el repositorio tiene 0 descargas y 0 likes y se creo el 30 de diciembre de 2026; no existen validaciones externas independientes del pack.
- Licencia Apache-2.0 heredada del modelo upstream; conviene verificar si el modelo base anade terminos adicionales.
- La longitud de contexto de 32.768 tokens corresponde a la configuracion de despliegue indicada, no a una especificacion oficial del modelo base.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/gorearchit050/Agent-Venus-35BA3B-NVFP4-Basalt
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
