# AmaLS367/MiniMax-H3-Text-Encoder-AmaFloat

## Resumen

MiniMax-H3-Text-Encoder-AmaFloat es una version comprimida sin perdida del codificador de texto de MiniMax H3, un modelo de 32.000 millones de parametros basado en la arquitectura Qwen3-VL. Lo publica el usuario AmaLS367 en Hugging Face dentro del ecosistema AmaFloat, un formato de compresion personalizado orientado a ComfyUI que reduce el peso de los pesos de 51,5 GB en BF16 a 35,6 GB en disco.

El modelo resuelve un problema practico de despliegue: el codificador de texto original no cabe en la VRAM de GPU de consumo, mientras que con AmaFloat cada capa se restaura a sus valores BF16 exactos en la GPU justo antes de ejecutarse, de modo que el codificador completo no necesita residir en memoria de video. Segun el autor, con el MiniMax H3 podado y un LoRA turbo, una RTX 3050 de 4 GB con 16 GB de RAM puede generar un clip de cinco segundos en unos 11 minutos, incluido este codificador.

Es relevante ahora porque permite ejecutar localmente en equipos modestos un codificador de 32B dentro de flujos de ComfyUI, algo inviable con el BF16 estandar. No obstante, la licencia MiniMax H3 Community License excluye expresamente la Union Europea, el Reino Unido, Corea del Sur y Estados Unidos, tanto para los pesos como para las salidas generadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (codificador de texto de MiniMax H3) |
| Parametros totales | 32.000 millones (32B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Compresion sin perdida AmaFloat (formato `.amaf.safetensors`); los pesos se restauran a BF16 exacto por capa |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (licencia "other") |
| Formato de pesos | safetensors comprimido AmaFloat (`qwen3vl_32b_minimax_h3_bf16.amaf.safetensors`) |

## Arquitectura y entrenamiento

El modelo es el codificador de texto de MiniMax H3, cuya arquitectura procede de Qwen3-VL en su variante de 32B (Qwen3-VL-32B-Instruct). Se trata de un transformer multimodal de 32.000 millones de parametros en precision BF16, con un peso original de 51,5 GB en decimal. Los pesos originales pertenecen a MiniMax; el archivo en formato ComfyUI lo publica Comfy-Org y esta version comprimida la produce AmaLS367.

La innovacion principal no esta en el entrenamiento, que es el del MiniMax H3 original y del que no se proporcionan datos en la informacion disponible, sino en el formato de compresion AmaFloat. Cada capa se descomprime y se restaura a sus valores BF16 exactos en la GPU inmediatamente antes de su ejecucion, lo que permite que el codificador no tenga que caber en VRAM. El autor verifica que el archivo fuente coincide con el SHA-256 publicado por Comfy-Org, que cada tensor se lee de vuelta del archivo empaquetado y se compara con el original, y que el cargador produce la misma salida que el cargador propio de ComfyUI bit a bit en un modelo de prueba pequeno de la misma arquitectura. No se especifican datos de entrenamiento, numero de tokens ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Codificacion de texto para generacion de video dentro de MiniMax H3 en ComfyUI.
- Procesamiento multimodal en la arquitectura subyacente Qwen3-VL (capacidades exactas del codificador en este empaquetado no disponibles).
- Carga con el nodo "AmaFloat Load Compressed CLIP" con tipo `minimax`, en lugar del cargador estandar de CLIP.
- Restauracion exacta a BF16 por capa, con precision numerica identica al BF16 original (diferencias entre GPUs del orden de 5e-7 relativo por la aritmetica de las tarjetas).
- Ejecucion en equipos con poca VRAM: pico medido de 1861 MiB en una RTX 3050 Laptop de 4 GB.
- Lectura de pesos desde SSD por prompt cuando no caben en RAM (requiere Linux).
- Compatibilidad declarada con `amafloat-torch` 0.4.1 o superior (la version 0.4.0 no puede cargar el archivo).

## Casos de uso

- Generacion de video local en portatiles modestos: segun el autor, combinando este codificador con el MiniMax H3 podado y un LoRA turbo, una RTX 3050 de 4 GB con 16 GB de RAM genera un clip de 5 segundos en unos 11 minutos.
- Flujos de trabajo en ComfyUI: sustituir el nodo "Load CLIP" por "AmaFloat Load Compressed CLIP" con tipo `minimax` permite integrar el codificador de 32B en grafos existentes de MiniMax H3 sin cambiar de pipeline.
- Prototipado con presupuesto de disco reducido: 35,6 GB frente a 51,5 GB permite almacenar el codificador en equipos con menos espacio de almacenamiento.
- Inferencia con modelos grandes en GPU con VRAM limitada: al restaurarse las capas bajo demanda, el codificador funciona incluso cuando el conjunto completo no cabe en VRAM (pico de 1861 MiB medido).
- Entornos de investigacion con requisitos de fidelidad numerica: la restauracion BF16 exacta y la verificacion bit a bit frente al cargador de ComfyUI resultan utiles para comparar resultados sin penalizacion de cuantizacion.
- Despliegue en servidores Linux con NVMe: cuando los pesos no caben en RAM, la lectura desde SSD por prompt es viable para cargas de trabajo por lotes modestas (12,7 s por prompt en el equipo de prueba).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas mediciones proporcionadas son de rendimiento en inferencia:

| Medicion | RTX 3050 Laptop 4 GB, 16 GB RAM |
|---|---|
| Un prompt, pesos leidos desde SSD NVMe | 12,7 s |
| Pico de VRAM del codificador | 1861 MiB |
| Diferencia numerica entre T4 y RTX 3050 con mismo prompt | ~5e-7 relativo |

## Requisitos de hardware

- VRAM: pico medido de 1861 MiB en el codificador; el diseno restaura capas bajo demanda, por lo que no exige cargar los 51,5 GB en VRAM.
- RAM: 16 GB medidos en el equipo de prueba; si los pesos no caben en RAM libre, se leen desde SSD para cada prompt (requiere Linux).
- Almacenamiento: 35,6 GB en decimal para el archivo comprimido.
- GPU recomendadas: no hay lista oficial de GPU recomendadas; el autor documenta funcionamiento en RTX 3050 Laptop 4 GB y en T4.
- GPU de consumo: si, cabe en GPU de consumo como la RTX 3050 de 4 GB.
- Opciones de despliegue: ComfyUI con nodos AmaFloat y `amafloat-torch` >= 0.4.1; el cargador estandar de ComfyUI no puede leer este archivo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 12,7 s por prompt con lectura de pesos desde NVMe en la RTX 3050; no se publican cifras de throughput para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Text-Encoder-AmaFloat | 32B | no disponible | AmaFloat safetensors (35,6 GB) | MiniMax H3 Community License | Solo via AmaFloat/ComfyUI; excluida UE, RU, Corea del Sur y EE. UU. |
| Codificador de texto MiniMax H3 original (Comfy-Org/MiniMaxAI) | 32B | no disponible | BF16 safetensors (51,5 GB) | MiniMax H3 Community License | Cargador estandar de ComfyUI; mismas restricciones territoriales |
| Qwen3-VL-32B-Instruct | 32B | no disponible | no disponible | no disponible | Upstream de la arquitectura; disponible en Hugging Face |

No se disponen de datos de benchmarks que permitan comparar rendimiento entre estas alternativas.

## Limitaciones y advertencias

- Restriccion territorial de licencia: la MiniMax H3 Community License excluye la Union Europea, el Reino Unido, Corea del Sur y Estados Unidos, tanto para los pesos como para las salidas generadas por el modelo.
- Uso comercial: los productos y servicios con mas de 20 millones de dolares de ingresos anuales requieren permiso escrito de MiniMax.
- Restricciones de uso adicionales: aplican las restricciones de la seccion V y del Exhibit A (Acceptable Use Policy) a cualquier persona que reciba los archivos.
- No es una release oficial de MiniMax; los pesos originales son de MiniMax, el archivo ComfyUI de Comfy-Org y la compresion de AmaLS367.
- Dependencia de version: requiere `amafloat-torch` 0.4.1 o superior; la 0.4.0 no puede cargar el archivo.
- Compatibilidad: solo funciona con el cargador AmaFloat para ComfyUI; el cargador estandar de CLIP no lo lee.
- Rendimiento: la lectura de pesos desde SSD por prompt requiere Linux y penaliza la latencia (12,7 s por prompt en el equipo de prueba).
- Riesgo de alucinacion y sesgos: no hay informacion especifica sobre sesgos ni alucinacion del codificador en la documentacion proporcionada.
- Idiomas y contexto: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmaLS367/MiniMax-H3-Text-Encoder-AmaFloat
- Archivo de pesos: https://huggingface.co/AmaLS367/MiniMax-H3-Text-Encoder-AmaFloat/resolve/main/qwen3vl_32b_minimax_h3_bf16.amaf.safetensors
- Repositorio AmaFloat: https://github.com/AmaLS367/AmaFloat
- Nodos ComfyUI de AmaFloat: https://github.com/AmaLS367/AmaFloat/blob/master/comfyui/README.md
- Guia de modelos grandes en portatil: https://github.com/AmaLS367/AmaFloat/blob/master/docs/big-models-laptop.md
- Version podada de MiniMax H3: https://huggingface.co/AmaLS367/MiniMax-H3-Pruned-AmaFloat
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Archivo ComfyUI de MiniMax H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- Qwen3-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Imagen del proyecto: https://huggingface.co/AmaLS367/MiniMax-H3-AmaFloat/resolve/main/assets/amafloat-avatar.webp
