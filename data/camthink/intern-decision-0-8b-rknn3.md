# CamThink/Intern-Decision-0.8B-RKNN3

## Resumen
Intern-Decision-0.8B-RKNN3 es una conversion al formato RKNN3 del modelo Intern-Decision-0.8B de InternLM, preparada por CamThink para su ejecucion sobre coprocesadores Rockchip RK1828 de 8 nucleos. El modelo original es un modelo de 0,8 mil millones de parametros orientado a la toma de decisiones y con capacidades multimodales, que en esta version se empaqueta con el LLM cuantizado en W4A16 y el codificador de vision en FP16.

La relevancia de esta ficha radica en que expone las cifras medidas en un dispositivo real, la AIBox NE3000 de CamThink (RK3572 + RK1828), donde el modelo convive con otro modelo mayor (Spark-X2.6-1.7B-65536). Con texto en una pregunta la latencia P50 es de 332 ms; con dos preguntas entre 689 y 747 ms; y con una entrada multimodal de imagen (bus.jpg, 177 KB, dos preguntas) entre 882 y 931 ms cuando se mantiene el codificador de vision activo. El consumo de DDR del RK1828 se situa en 621 MB en ese ultimo modo.

La ficha esta pensada para desarrolladores e investigadores que evaluan inferencia en el borde con aceleradores Rockchip. Conviene advertir que la informacion publicada es muy escasa: se trata de una conversion de pesos, no de un modelo nuevo, y no hay datos de entrenamiento, benchmarks academicos ni carta de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer multimodal; la ficha de la conversion no detalla la arquitectura interna) |
| Parametros totales | 0,8 B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LLM en W4A16 y codificador de vision en FP16 (formato de la conversion RKNN3) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN3 (compilado con rknn3-toolkit 1.2.0); el repo tambien aparece etiquetado con gguf |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo base Intern-Decision-0.8B: solo se indica que es un modelo multimodal de decision de 0,8 B y que la conversion separa un LLM cuantizado en W4A16 y un codificador de vision en FP16. No constan el numero de capas, el mecanismo de atencion, la composicion del dataset ni si hubo fases de RLHF o DPO.

En cuanto al proceso de la variante RKNN3, esta se genero con rknn3-toolkit 1.2.0 a partir de airockchip/rknn3-model-zoo y esta pensada para ejecutarse con neomind-rkllm-server >= v0.5.6, en modo decision y exponiendo el endpoint /v1/systemone. La innovacion practica no es algoritmica sino de despliegue: la conversion permite residente simultanea ("co-residence") de este modelo con un modelo de texto mayor en el mismo coprocesador RK1828, conservando el codificador de vision activo de forma opcional (--keep-vision on/off).

## Capacidades
- Toma de decisiones estructurada: el modelo esta orientado a tareas de decision, servidas por el endpoint /v1/systemone del servidor neomind-rkllm-server.
- Procesamiento multimodal: acepta imagenes junto al texto (se documenta el caso de bus.jpg con dos preguntas).
- Conversacion: la etiqueta conversational figura en los metadatos del repositorio.
- Generacion de texto: capacidad implicita en un LLM de 0,8 B, aunque no hay evaluaciones publicadas.
- Ejecucion en el borde: disenado para coprocesador Rockchip RK1828 de 8 nucleos, con consumo de memoria medido de 621 MB de DDR con vision activa.
- Soporte de tool calling, agentes, razonamiento multi-paso o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso
- Clasificacion y enrutado local de solicitudes: el modelo recibe una pregunta y devuelve una decision en decenas de milisegundos (332 ms P50 con una pregunta), lo que permite usarlo como primera etapa de un pipeline que decida a que modelo o servicio derivar cada consulta.
- Inspeccion visual en camaras o kioscos: con --keep-vision on, el modelo procesa una imagen pequena y dos preguntas en torno a 900 ms, adecuado para comprobaciones rapidas en dispositivos de campo con Rockchip RK1828.
- Asistente de voz o chat de baja latencia en dispositivos empotrados: las latencias de dos preguntas en texto (689-747 ms) encajan con interfaces conversacionales locales.
- Copiloto de decision en automatizacion industrial (NE3000 u equivalente): el modelo convive con un LLM mayor en el mismo RK1828, actuando como capa de decision rapida mientras el modelo grande maneja el texto largo.
- Deteccion de intencion o validacion previa antes de invocar sistemas externos: el endpoint /v1/systemone permite integrar la decision en un flujo HTTP estandar.
- Prototipado y evaluacion de inferencia multimodal en el borde: util para investigadores que comparan modos de vision activa frente a vision desactivada, con consumos medidos de 621 MB y 350 MB de DDR respectivamente.
- Integracion en productos con restricciones de licencia: al ser Apache 2.0, se puede redistribuir y modificar en productos comerciales sin obligaciones copyleft.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni metricas academicas). Si existen mediciones de latencia y memoria en la AIBox NE3000 de CamThink, junto con Spark-X2.6-1.7B-65536 en el mismo RK1828:

| Metrica | Valor |
|---|---|
| Texto, 1 pregunta, P50 | 332 ms |
| Texto, 2 preguntas | 689-747 ms |
| Multimodal bus.jpg (177 KB, 2 preguntas, --keep-vision on) | 882-931 ms |
| Multimodal bus.jpg (--keep-vision off) | 2855-3324 ms |
| DDR del RK1828 (--keep-vision on) | 621 MB (660 MB libres de 5120 MB) |
| DDR del RK1828 (--keep-vision off) | 350 MB (931 MB libres de 5120 MB) |
| Heap SRV del RK1828 | 0,26-0,32 MB |
| RAM del host (VmRSS, MADV_RANDOM) | 91-100 MB |

## Requisitos de hardware
- VRAM/DDR estimada: 621 MB de DDR del RK1828 con vision activa y 350 MB con vision desactivada, segun las mediciones del autor.
- Memoria del host: 91-100 MB de VmRSS con MADV_RANDOM.
- Acelerador objetivo: coprocesador Rockchip RK1828 de 8 nucleos; sistema de referencia CamThink AIBox NE3000 con RK3572 + RK1828.
- GPU convencionales (A100, H100, RTX 4090): no aplica ni esta soportado en esta conversion; el modelo base en safetensors podria ejecutarse en GPU, pero no hay datos publicados para esta variante.
- Opciones de despliegue: neomind-rkllm-server >= v0.5.6 con --mode decision y endpoint /v1/systemone; el repo tambien esta etiquetado como gguf, aunque no se documenta un flujo con llama.cpp ni Ollama.
- Latencia y throughput: latencias documentadas en la tabla anterior; throughput (tokens por segundo) no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Intern-Decision-0.8B-RKNN3 | 0,8 B | no disponible | Apache 2.0 | Hugging Face, formato RKNN3 | Conversion para RK1828 con latencias medidas |
| internlm/Intern-Decision-0.8B | 0,8 B | no disponible | Apache 2.0 | Hugging Face | Modelo base original; no hay datos comparativos publicados |
| Spark-X2.6-1.7B-65536 | 1,7 B | 65 536 (segun el nombre) | no disponible | presente en el mismo dispositivo | Convive con el modelo evaluado; sirve como referencia de carga en el RK1828 |
| Otros modelos de decision de 0,8 B | no disponible | no disponible | no disponible | no disponible | No hay informacion disponible para una comparativa cuantitativa |

No hay datos de rendimiento comparados (benchmarks) entre estos modelos; la comparativa es solo por parametros, contexto y disponibilidad.

## Limitaciones y advertencias
- La model card es muy escasa: no hay informacion sobre datos de entrenamiento, composicion del dataset, idiomas ni sesgos.
- La licencia Apache 2.0 se hereda del modelo base; conviene verificar la licencia de los pesos originales de InternLM antes de un uso comercial.
- El modelo es especifico para hardware Rockchip RK1828 y el servidor neomind-rkllm-server >= v0.5.6; no es portable directamente a GPU o a otros aceleradores sin reconvertir.
- La longitud de contexto no esta documentada, lo que impide planificar usos con entradas largas.
- La calidad de la cuantizacion W4A16 no esta evaluada; puede degradar el rendimiento frente al modelo base en tareas complejas.
- El modelo tiene 0,8 B de parametros, por lo que su capacidad de razonamiento, codigo y matematicas es limitada; no se recomienda para tareas que requieran conocimiento extenso o razonamiento multi-paso.
- Riesgo de alucinacion no evaluado; no hay datos publicados de evaluaciones de fiabilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y una unica fuente de mediciones (el propio autor), sin verificacion independiente.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/CamThink/Intern-Decision-0.8B-RKNN3
- Modelo base: https://huggingface.co/internlm/Intern-Decision-0.8B
- Repositorio de referencia de la toolchain: https://github.com/airockchip/rknn3-model-zoo (citado como airockchip/rknn3-model-zoo en la model card)
- Servidor de inferencia: neomind-rkllm-server >= v0.5.6 (no se proporciona URL en la informacion disponible)
- Enlace de busqueda web recibido: https://at.linkedin.com/posts/brittney-cavaliere-mph-65578762_one-of-my-favorite-experiences-at-connecticut-activity-7051275335056650240-Xili (contenido no relacionado con el modelo; se descarta)
