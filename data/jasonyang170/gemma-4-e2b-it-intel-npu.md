# JasonYANG170/Gemma-4-E2B-it-Intel-NPU

## Resumen

Gemma-4-E2B-it-Intel-NPU es un paquete de inferencia hibrida para CPU y NPU de Intel derivado de google/gemma-4-E2B-it, publicado por el usuario JasonYANG170. Incluye 562 matrices de proyeccion convertidas a FP16, pesos de host, representacion intermedia de OpenVINO (IR) y un punto de entrada en Python (`run.py`). No requiere descargar el modelo base por separado.

El repositorio esta orientado a ejecutar un modelo multimodal (imagen-texto, con soporte opcional de audio) en aceleradores NPU de Intel, repartiendo las multiplicaciones de matrices entre la NPU y la CPU. Es relevante porque muestra un flujo de despliegue alternativo a vLLM o llama.cpp para hardware Intel con NPU, mediante OpenVINO y grafos de proyeccion reutilizables.

El tamano del repositorio es de 10,3 GB y la licencia declarada es Apache 2.0. No consta informacion sobre parametros totales verificados, longitud de contexto ni idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Gemma 4 (redes de vision y lenguaje); detalles internos no disponibles |
| Parametros totales | no disponible (el recuento de parametros no ha sido verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (pesos y grafo IR en FP16); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, OpenVINO IR, shards mapeados por `npu.json` |
| Pipeline | image-text-to-text |
| Modelo base | google/gemma-4-E2B-it |
| Tamano del repositorio | 10,3 GB |
| Dispositivo objetivo | Intel NPU + CPU (hibrido) |

## Arquitectura y entrenamiento

El paquete se construye a partir de google/gemma-4-E2B-it y reorganiza el modelo en un formato de inferencia hibrida para Intel NPU y CPU. Las matrices de proyeccion (562 capas) se convierten a FP16 y se agrupan en grafos de OpenVINO IR que se reutilizan segun las dimensiones de entrada y salida; `npu.json` asigna los pesos a las matrices de proyeccion dentro de los shards.

La ejecucion reparte el computo: la NPU ejecuta las principales proyecciones y las multiplicaciones de las matrices de alimentacion directa (feed-forward) de las redes de vision y lenguaje, mientras que la CPU se encarga del preprocesamiento, los embeddings, el estado de atencion, la normalizacion y la salida al vocabulario. El procesamiento se realiza en bloques de 64 posiciones o en una unica posicion durante la generacion. La carga inicial compila y cachea el IR de OpenVINO para la NPU local. No se dispone de informacion sobre datos de entrenamiento, composicion del dataset ni metodos de alineacion (RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto a partir de imagenes (pipeline image-text-to-text): descripcion y analisis de imagenes mediante `run.py input.png --prompt "..."`.
- Entrada de audio opcional: se admite audio mono de 16 kHz mediante `--audio clip.wav`.
- Conversacion multimodal: el modelo base es una variante `-it` (instruida) y el pipeline declarado es conversacional.
- Inferencia hibrida NPU+CPU mediante OpenVINO IR.
- Capacidades de tool calling, agentes, razonamiento multi-paso, codigo o matematicas: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Descripcion automatica de imagenes en local: `run.py input.png --prompt "..."` permite generar descripciones sin depender de servicios en la nube, aprovechando la NPU de Intel para las proyecciones y la CPU para el resto.
- Procesamiento de audio en equipos Intel: la opcion `--audio clip.wav` (16 kHz, mono) habilita tareas de transcripcion o analisis de audio junto con texto o imagen en el mismo flujo.
- Prototipos de asistentes multimodal en portatiles o estaciones con NPU Intel: el paquete incluye pesos, IR y script de entrada, por lo que se puede desplegar sin descargar el modelo base ni configurar un stack de servidores GPU.
- Evaluacion de rendimiento de NPU: permite medir el reparto de carga entre NPU y CPU en bloques de 64 posiciones, util para decidir si compensa frente a inferencia solo en CPU.
- Integracion en aplicaciones de escritorio con OpenVINO: el IR y `npu.json` permiten a un desarrollador incorporar el modelo en un pipeline OpenVINO propio sobre Windows o Linux con drivers Intel actualizados.
- Investigacion sobre despliegue hibrido: muestra un patron de reutilizacion de grafos de proyeccion por dimensiones, aplicable a otros modelos para reducir el tamano de los artefactos compilados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica ademas que no se han realizado pruebas de inferencia extremo a extremo en el equipo local.

## Requisitos de hardware

- VRAM/VRAM dedicada: no disponible; el modelo usa NPU de Intel mas memoria del host.
- Repositorio de 10,3 GB: es necesario disponer de espacio en disco para los pesos FP16, los shards y el IR de OpenVINO.
- Memoria de host: la carga del modelo y los datos intermedios consumen memoria principal; el autor recomienda reservar espacio suficiente (sin cifra concreta).
- CPU y NPU: requiere drivers de NPU de Intel actualizados y Python de 64 bits en versiones 3.11 a 3.13.
- GPU: no es el objetivo del paquete; no se indica compatibilidad con GPUs NVIDIA ni AMD.
- Opciones de despliegue: `run.py` con OpenVINO sobre NPU y CPU; no se admite la carga con Transformers estandar para activar la NPU, y si la compilacion para NPU falla el script devuelve error sin cambiar a CPU para las proyecciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B-it-Intel-NPU (este paquete) | no disponible (recuento no verificado) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| google/gemma-4-E2B-it (modelo base) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face (referenciado como base) |
| Otros paquetes OpenVINO de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El autor no ha realizado pruebas de inferencia extremo a extremo en su equipo local; el comportamiento real del paquete no esta validado por el.
- Si la NPU no puede compilar el IR, `run.py` falla y no recurre automaticamente a la CPU para las proyecciones; no hay degradacion silenciosa.
- La carga con Transformers estandar no activa la NPU: es obligatorio ejecutar `run.py`.
- Requiere drivers de NPU de Intel y Python 64 bits 3.11 a 13; entornos sin esos requisitos no podran ejecutarlo.
- El consumo de memoria del host durante la carga y la inferencia puede ser elevado; no se indica una cifra minima.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial, pero la procedencia de los pesos deriva del modelo base de Google, cuyas condiciones pueden aplicar adicionalmente.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe evidencia publica de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JasonYANG170/Gemma-4-E2B-it-Intel-NPU
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
