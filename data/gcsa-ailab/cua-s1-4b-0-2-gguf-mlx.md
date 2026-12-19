# GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX

## Resumen

Cua-S1 4B 0.2 es un modelo vision-language especializado en computer use: dado un objetivo, una captura de pantalla y un conjunto de acciones candidatas, selecciona el siguiente control o accion a ejecutar. Lo desarrolla cua-ai sobre la base Qwen3.5-4B, y GCSA-AiLab publica en este repositorio una version con el adaptador LoRA multimodal ya fusionado en la base, lista para usar sin adaptadores separados.

La arquitectura combina un modelo de lenguaje de 4B parametros y 32 capas con un codificador de vision de 24 capas, y el LoRA fusionado tiene rango 16. El contexto nativo del modelo base es de 262.144 tokens, extensible hasta 1.010.000 con YaRN. El repositorio es un archivo publico que agrupa conversiones GGUF y MLX (Q4_K_M, Q6_K, Q8_0, BF16, MLX 4/6/8 bits) y el modelo Transformers BF16, con licencia Apache-2.0.

Su relevancia actual radica en que ofrece una alternativa pequena (4B) y de licencia permisiva para agentes de automatizacion de interfaz grafica, con cuantizaciones listas para ejecucion local en GPU de consumo y en Apple Silicon via MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-4B: LLM de 4B y 32 capas + codificador de vision de 24 capas) con LoRA multimodal fusionado (rango 16) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.010.000 con YaRN (limite no verificado por Cua) |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q6_K, Q8_0, BF16; MLX: 4bit, 6bit, 8bit; Transformers BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers BF16), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal con un modelo de lenguaje de 4.000 millones de parametros y 32 capas y un codificador de vision de 24 capas. Sobre esa base, cua-ai entreno dos adaptadores LoRA separados, uno de texto y otro multimodal; GCSA-AiLab fusiono el adaptador multimodal (rango 16) en el modelo base, de modo que la inferencia no requiere cargar adaptadores adicionales. La entrada es una tarea, una captura de pantalla y una lista de acciones candidatas, y la salida es el control o accion seleccionado.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La innovacion principal es el enfoque de seleccion de acciones discretas sobre candidatos, que reduce el espacio de salida frente a la generacion libre de coordenadas o texto de control. Para el uso con imagenes en GGUF, el repositorio indica que debe mantenerse el fichero `mmproj` en F16 del mismo repositorio.

## Capacidades

- Seleccion del siguiente control o accion a partir de una tarea, una captura de pantalla y un conjunto de acciones candidatas.
- Razonamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Ejecucion de tareas multi-paso: la aplicacion ejecuta la accion elegida y devuelve una pantalla actualizada para el siguiente paso.
- Conversacion multi-turno (tag `conversational`).
- Capacidad de generacion de texto heredada del modelo base Qwen3.5-4B.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido.

## Casos de uso

- Automatizacion de escritorio y navegador: un agente recibe el objetivo del usuario, captura la pantalla y pasa al modelo la lista de controles detectados; el modelo elige el siguiente y el orquestador lo ejecuta, repitiendo el bucle hasta completar la tarea. Es adecuado por su entrenamiento especifico en seleccion de acciones sobre interfaz.
- Testing de regresion de UI: integrar el modelo en un pipeline que, tras cada despliegue, navega por flujos criticos de la aplicacion eligiendo controles a partir de capturas, y marca desviaciones respecto al comportamiento esperado.
- Asistentes de accesibilidad: dado un objetivo expresado en lenguaje natural y la pantalla actual, el modelo selecciona el control relevante para usuarios con dificultades motoras, reduciendo la interaccion manual.
- RPA ligera en local: con la cuantizacion Q4_K_M o MLX 4bit, desplegar automatizacion de tareas repetitivas en equipos sin GPU dedicada o en portatiles Apple Silicon, evitando enviar capturas de pantalla a servicios externos.
- Extraccion de datos de formularios y paneles: el modelo puede elegir campos y botones en pantallas conocidas para rellenar o consultar informacion dentro de un flujo supervisado.
- Prototipado de agentes computer use en investigacion: al ser un modelo de 4B con licencia Apache-2.0 y contexto de 262.144 tokens, sirve como banco de pruebas economico para evaluar estrategias de seleccion de acciones y bucles multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,5-3 GB en Q4_K_M, 4-5 GB en Q6_K, 5-6 GB en Q8_0 y 8-9 GB en BF16, sumando el codificador de vision en F16 (`mmproj`); son estimaciones a partir del tamano de pesos, no cifras publicadas.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para cuantizaciones Q4_K_M/Q6_K; RTX 3060, RTX 4060, RTX 4090 o superiores; A100/H100 para despliegues en servidor con BF16 y lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB con cuantizacion Q4_K_M o Q6_K; en Apple Silicon mediante las versiones MLX 4/6/8 bits.
- Opciones de despliegue: llama.cpp y Ollama para GGUF (recordando el `mmproj` F16 para imagenes), MLX para Apple Silicon, Transformers para el BF16, y servidores compatibles con endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cua-S1 4B 0.2 (este) | 4,2B | 262.144 (1.010.000 con YaRN) | Computer use multimodal | Apache-2.0 | HF: Transformers, GGUF, MLX |
| Qwen3.5-4B (base) | 4B | 262.144 | LLM multimodal general | no disponible en la informacion | HF |
| Otros modelos computer use de ~4B | no disponible | no disponible | Computer use | no disponible | no disponible |

La comparativa con alternativas especificas de computer use no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es el modelo base Qwen3.5-4B, del que este modelo hereda arquitectura, contexto y capacidades generales, anadiendo el ajuste LoRA multimodal para seleccion de acciones.

## Limitaciones y advertencias

- El modelo esta disenado para elegir entre acciones candidatas; no se documenta su comportamiento generando coordenadas o texto de control libre.
- No hay benchmarks publicados que permitan estimar su tasa de acierto en tareas reales de interfaz.
- El limite de contexto efectivo con el adaptador Cua no ha sido verificado por el autor original; el dato de 262.144/1.010.000 corresponde al modelo base.
- Los idiomas soportados no estan documentados.
- Riesgo de alucinacion en la seleccion de controles ante capturas ambiguas o interfaces no vistas durante el entrenamiento; conviene validar cada accion en produccion.
- En GGUF con imagenes es obligatorio usar el `mmproj` F16 del mismo repositorio; mezclar ficheros de distintas conversiones puede degradar la vision.
- El repositorio agrupa varias conversiones (41,1 GB en total); descargar solo la version necesaria.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-4B y del modelo original cua-ai/cua-s1-4b-0.2.
- Es un archivo publico mantenido por un tercero (GCSA-AiLab); la procedencia de la fusion y conversion se documenta en `provenance.json`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX
- Modelo original: https://huggingface.co/cua-ai/cua-s1-4b-0.2
- Configuracion del adaptador original: https://huggingface.co/cua-ai/cua-s1-4b-0.2/blob/main/multimodal/adapter_config.json
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Config del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/config.json
- Proyecto Cua-S1: https://github.com/trycua/cua/tree/main/libs/cua-s1
- Version Transformers BF16: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-Transformers-BF16
- Versiones MLX: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-MLX-4bit · https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-MLX-6bit · https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-MLX-8bit
- Versiones GGUF: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q4_K_M · https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q6_K · https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q8_0 · https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-BF16
- Guias: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive/blob/main/docs/en.md
- Registro de conversion: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive/blob/main/provenance.json
- Licencia: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive/blob/main/LICENSE
