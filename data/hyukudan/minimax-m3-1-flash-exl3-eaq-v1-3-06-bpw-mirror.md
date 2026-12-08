# hyukudan/MiniMax-M3.1-Flash-EXL3-EAQ-v1-3.06-bpw-mirror

## Resumen

MiniMax-M3.1-Flash-EXL3-EAQ-v1-3.06-bpw-mirror es un espejo (mirror) byte a byte de la cuantizacion EXL3 de MiniMax-M3.1-Flash realizada por Mia-AiLab, publicada por el usuario hyukudan para garantizar la reproducibilidad de sus experimentos de motor de inferencia (strix-halo-engine-lab). No es un modelo nuevo ni un reentrenamiento: es una copia exacta de una revision fijada del repositorio upstream, con los mismos hashes LFS, destinada a servir como artefacto de referencia para benchmarks de kernels, planificacion y decodificacion especulativa.

El modelo subyacente, MiniMax-M3.1-Flash, es un modelo multimodal (vision-lenguaje) de MiniMax con 84.284.905.472 parametros totales (unos 84,3 mil millones) segun los safetensors, empaquetado con la arquitectura `minimax_m3_vl` y cuantizado a 3,06 bits por peso mediante ExLlamaV3 (version 1.6.1) con la receta EAQ v1. El repositorio ocupa 173,3 GB repartidos en 55 ficheros e incluye, ademas de los pesos cuantizados, el draft de decodificacion especulativa DSpark de MiniMax y versiones re-cuantizadas a 4 bits del mismo.

Su relevancia es practica: permite desplegar un modelo de ~84B en hardware de gama alta para consumidor (dos nodos Strix Halo en tensor parallel sobre USB4, segun el autor) manteniendo calidad de prefill y decode "exactos" en sus pruebas. La licencia es la MiniMax Community License, con terminos no comerciales por defecto y condiciones especificas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `minimax_m3_vl` (vision-lenguaje), con draft de decodificacion especulativa DSpark |
| Parametros totales | 84.284.905.472 (~84,3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 EAQ v1 a 3,06 bpw (exllamav3 1.6.1); draft DSpark re-cuantizado a EXL3 4-bit (packs `dspark-exl3-K4fc-sh` y `dspark-exl3-K4fc`) |
| Idiomas soportados | no disponible |
| Licencia | MiniMax Community License (terminos no comerciales; ver limitaciones) |
| Formato de pesos | safetensors (EXL3), con tokenizer.json, chat_template.jinja y codigo `custom_code` (configuration_minimax_m3_vl.py, image_processor.py) |

## Arquitectura y entrenamiento

El modelo base es MiniMax-M3.1-Flash, un transformer multimodal de ~84B parametros orientado a tareas de vision y lenguaje, segun se deduce del identificador de arquitectura `minimax_m3_vl`, la presencia de `image_processor.py` y el tag `minimax_m3_vl`. El repositorio incluye ademas `dspark/`, el draft de decodificacion especulativa de MiniMax (2,3 GB en safetensors), que el motor del autor carga con la opcion `--dspark-exl3` para acelerar la generacion.

Sobre el entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no hay informacion en la model card proporcionada: esta solo documenta el proceso de cuantizacion y empaquetado. La innovacion tecnica destacable de este repositorio no es el entrenamiento sino la compresion: cuantizacion EXL3 a 3,06 bpw con la metrica EAQ v1, que reduce el peso a 173,3 GB y permite ejecutar el modelo en dos nodos Strix Halo con tensor parallel sobre USB4 (TP2), manteniendo, segun el autor, prefill y decode exactos y superando una puerta de calidad de ocho pruebas de texto.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base MiniMax-M3.1-Flash.
- Procesamiento de vision e imagen: el repositorio incluye `image_processor.py` y la arquitectura es de tipo vision-lenguaje.
- Decodificacion especulativa mediante el draft DSpark incluido, que acelera la inferencia a costa de memoria adicional.
- Soporte de plantilla de chat (`chat_template.jinja`) y tokens especiales propios (`added_tokens.json`).
- Capacidades de tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Benchmarking de motores de inferencia: el proposito declarado del espejo es servir de artefacto reproducible para medir kernels, planificacion y decodificacion especulativa en strix-halo-engine-lab; cualquier equipo que compare motores puede fijar esta revision y obtener resultados comparables.
- Despliegue de un modelo de ~84B en hardware de gama alta para consumidor: con cuantizacion a 3,06 bpw y 173 GB de pesos, dos nodos Strix Halo en TP2 pueden alojarlo, lo que permite experimentar con un modelo de esta escala sin GPUs de datacenter.
- Investigacion sobre cuantizacion extrema: util para estudiar la perdida de calidad de EXL3 a 3,06 bpw frente a precisiones mayores usando la puerta de calidad de ocho pruebas del autor como referencia.
- Evaluacion de decodificacion especulativa: el draft DSpark y sus variantes a 4 bits permiten medir tasas de aceptacion y ganancia de velocidad en distintos empaquetados.
- Reproducibilidad de resultados publicados: al ser copia byte a byte con hashes verificados, sirve para replicar exactamente las mediciones de un paper o informe tecnico.
- Prototipado de asistentes multimodales en entornos de investigacion no comerciales, dado que la licencia permite uso no comercial sin autorizacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que el motor del autor supera una "puerta de calidad de ocho pruebas de texto" (eight-text quality gate) con prefill y decode exactos, sin cifras numericas.

## Requisitos de hardware

- VRAM/espacio estimado: los pesos ocupan 173,3 GB en EXL3 a 3,06 bpw; se necesita al menos esa cantidad de memoria agregada mas overhead de contexto y activaciones.
- Configuracion de referencia del autor: dos nodos Strix Halo con tensor parallel sobre USB4 (TP2), lo que sugiere que no cabe en una sola GPU de consumo.
- GPU de datacenter: una unica GPU con 192 GB o mas (p. ej. H100 NVL, H200, B200) o varias A100/H100 de 80 GB en tensor parallel serian opciones plausibles, aunque no estan confirmadas en la informacion disponible.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en una sola GPU consumer; requiere agregacion de memoria entre nodos o GPUs.
- Opciones de despliegue: el formato EXL3 exige ExLlamaV3 (exllamav3 1.6.1 o compatible); no es cargable directamente en llama.cpp, Ollama o vLLM sin conversion. El motor de referencia es strix-halo-engine-lab.
- Latencia y throughput: no disponibles; el autor afirma que la decodificacion especulativa con DSpark mantiene la misma aceptacion y velocidad entre los packs K4fc-sh y K4fc, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-M3.1-Flash (base) | ~84,3B | no disponible | BF16/FP16 original | MiniMax Community License | Hugging Face (MiniMaxAI) |
| Este mirror EXL3 3.06 bpw | ~84,3B | no disponible | EXL3 3,06 bpw | MiniMax Community License | Hugging Face (hyukudan) |
| Upstream EXL3 (Mia-AiLab) | ~84,3B | no disponible | EXL3 3,06 bpw | MiniMax Community License | Hugging Face (Mia-AiLab) |

No se dispone de datos de rendimiento para comparar con alternativas de otros fabricantes; la comparativa se limita a las tres variantes del mismo modelo.

## Limitaciones y advertencias

- Licencia no comercial por defecto: la MiniMax Community License solo concede uso no comercial. Cualquier uso comercial debe mostrar de forma destacada "Built with MiniMax M3.1-Flash" y, por encima de 20 millones de USD de ingresos anuales, requiere autorizacion escrita previa de MiniMax (api@minimax.io); en caso contrario basta un aviso unico. Revisar el apendice de usos prohibidos.
- Es un espejo, no un modelo nuevo: no aporta mejoras ni correcciones; cualquier bug o sesgo del modelo base se hereda intacto.
- Cuantizacion agresiva a 3,06 bpw: aunque el autor reporta calidad aceptable en su puerta de pruebas, es esperable cierta degradacion frente al modelo en BF16, especialmente en tareas de precision (matematicas, codigo).
- Requiere software especifico: el formato EXL3 no es portable a todos los motores; depende de ExLlamaV3 y del motor del autor para el draft DSpark.
- Idiomas soportados no documentados: no se puede garantizar calidad en castellano u otros idiomas distintos del ingles sin evaluacion propia.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplicar las precauciones habituales en produccion.
- Contexto maximo no disponible: planificar el despliegue sin asumir una ventana concreta hasta consultar la configuracion del modelo base.

## Enlaces

- Mirror en Hugging Face: https://huggingface.co/hyukudan/MiniMax-M3.1-Flash-EXL3-EAQ-v1-3.06-bpw-mirror
- Upstream EXL3 (Mia-AiLab): https://huggingface.co/Mia-AiLab/MiniMax-M3.1-Flash-EXL3-EAQ-v1-3.06-bpw
- Revision fijada upstream: https://huggingface.co/Mia-AiLab/MiniMax-M3.1-Flash-EXL3-EAQ-v1-3.06-bpw/tree/c33e7a6619f0f12ac99098e07ec5e56acb7eeda9
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash
- Revision del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash/tree/54e4e69dfc452b1e94a426c24a4fdeeaa8e3ad5e
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash/blob/54e4e69dfc452b1e94a426c24a4fdeeaa8e3ad5e/LICENSE
- Motor de referencia: https://github.com/hyukudan/strix-halo-engine-lab
- Seccion del motor sobre MiniMax: https://github.com/hyukudan/strix-halo-engine-lab#minimax-m31-flash
