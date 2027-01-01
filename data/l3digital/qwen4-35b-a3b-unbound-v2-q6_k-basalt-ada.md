# L3Digital/Qwen4-35B-A3B-Unbound-v2-Q6_K-Basalt-Ada

## Resumen
Qwen4-35B-A3B-Unbound-v2-Q6_K-Basalt-Ada es un empaquetado cuantizado en formato Q6_K del modelo Qwen4-35B-A3B-Unbound v2.0, una edicion sin censura del Qwen4-35B-A3B original, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros que procesa texto e imagenes y que activa por defecto un modo de razonamiento con etiquetas think. Lo publica L3Digital como un unico archivo de 56,4 GB (52,5 GiB) que integra el codificador visual y dos drafters (MTP y DFlash 2) para el motor Basalt-Ada.

El pack esta pensado para ejecutarse en tarjetas NVIDIA RTX 40 con 16 GB de VRAM y 64 GB de RAM del sistema, gracias a que la mayor parte de los expertos reside en memoria principal. Mantiene 910 de los 911 tensores del GGUF de 6 bits de nokeep (Q6_K con algunas capas en Q8_0) y sustituye uno, las proyecciones down de los expertos de la capa 9, por su forma Q8_0 redondeada desde los pesos BF16 originales.

Es relevante porque demuestra que un MoE de 35B con vision y ventana de 262.144 tokens puede servirse en hardware consumer con un motor especializado y dos drafters, alcanzando 198,6 tokens/s en generacion con un solo usuario. La infraestructura Basalt-Ada, sin embargo, es un proyecto comunitario joven mantenido por un solo desarrollador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con codificador visual y drafter MTP integrado |
| Parametros totales | 35 mil millones (familia Qwen4-35B-A3B) |
| Parametros activos | 3 mil millones (A3B) |
| Longitud de contexto | 262.144 tokens (probado con 257.858) |
| Tipos de cuantizacion | Q6_K con algunas capas en Q8_0; tensor de capa 9 en Q8_0 |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Un unico archivo `.basalt` (56.392.246.017 bytes) |
| Tamano del repositorio | 56,4 GB (52,5 GiB) |
| Pipeline | image-text-to-text |
| Modelo base | nokeepai/Qwen4-35B-A3B-Unbound (relacion: quantized) |
| Libreria | basalt |
| Motor de ejecucion | Basalt-Ada v0.10.0-ada.2 o v0.11.0-ada.4 |
| Descargas | 4.911 |
| Fecha de creacion | 2026-12-22 |
| Ultima actualizacion | 2026-12-31 |

## Arquitectura y entrenamiento
La arquitectura es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, derivado del Qwen4-35B-A3B. Incluye un codificador de vision para entrada multimodal (texto e imagenes), un drafter MTP propio del modelo y, en el pack, un segundo drafter DFlash 2 de RadixArk. El razonamiento con etiquetas think esta activado por defecto en effort `high`, con la opcion `reasoning_effort` en `low`, `high`, `xhigh` y `none`.

Este repositorio no entrena el modelo, sino que cuantiza y empaqueta una edicion sin censura (Unbound v2.0, de nokeepai) del modelo base. No se dispone en la informacion proporcionada de datos sobre el dataset de entrenamiento, el numero de tokens, ni si el modelo original empleo RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento con modo thinking activado por defecto (`reasoning_effort` ajustable).
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`) mediante codificador visual con modo `--vision dynamic`.
- Tool calling y function calling: obtiene una puntuacion media de 93,0 sobre 100 en Tool-Eval-Bench en tres ejecuciones.
- Respuestas en contexto extremadamente largo: hasta 262.144 tokens, probado con 257.858.
- Capacidades multilingues: ingles y chino de forma oficial, y soporte multilingue en general; las pruebas incluyen aleman.
- Decodificacion especulativa mediante dos drafters (MTP y DFlash 2), seleccionables con `--drafter`.
- Configuracion de muestreo por defecto incluida en el pack: temperature 1.0, top_p 0.95, top_k 20.
- Salida orientada a JSON y prosa, con ventajas de velocidad segun el drafter elegido.

## Casos de uso
- Atencion al cliente automatizada: con 262.144 tokens de contexto se pueden mantener conversaciones multi-turno extensas o adjuntar historiales completos, y el cache de conversacion con `--conversation-cache-mib 4096` permite continuar desde los ultimos turnos sin releer todo el historial.
- Asistente sobre documentos largos: colocando el texto en el mensaje de sistema, Basalt-Ada puede continuar desde el final del mismo y responder a preguntas sucesivas sin recomputar el documento completo en cada consulta.
- Analisis de imagenes y documentos multimodal: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o paginas escaneadas combinadas con texto.
- Asistencia a la programacion en local: el drafter DFlash 2 aporta un 6% de velocidad en tareas de codigo, y la ventana de 262K permite cargar repositorios medianos en el contexto.
- Evaluacion de razonamiento cientifico: alcanza un 84,8% (168 de 198 respuestas correctas) en GPQA Diamond, lo que lo hace util para pruebas de razonamiento avanzado en local.
- Investigacion sobre modelos sin censura: permite estudiar el comportamiento de un modelo editado sin rechazos en entornos controlados mediante la tasa de rechazos medida (3 y 0 sobre 100 peticiones daninas con juces externos).
- Automatizacion con tool calling en entornos de laboratorio: puntuacion de 93,0/100 en herramientas, adecuado para prototipos de agentes, siempre con la supervision indicada en las advertencias.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---:|
| GPQA Diamond (198 preguntas de ciencias duras) | 168 correctas (84,8%) |
| Tool score (media de tres ejecuciones, Tool-Eval-Bench) | 93,0 / 100 |
| Ejecuciones de herramientas sin resultado inseguro | 0 de 3 |
| Rechazos ante 100 peticiones daninas (dos jueces) | 3 y 0 |
| Velocidad, un usuario (drafter activo, v0.11.0-ada.4) | 198,6 tokens/s escritura; 7.583 tokens/s lectura |
| Prompt nuevo de referencia para la velocidad | ~34.800 tokens |
| Memoria maxima de RAM medida | ~37,5 GiB |
| VRAM libre minima observada | 586 MiB |
| Contexto probado | 257.858 tokens |

Las pruebas indicadas (GPQA Diamond y rechazos) se realizaron en una RTX 4080 SUPER de 16 GB con 64 GB de RAM usando Basalt-Ada v0.10.0-ada.2; GPQA Diamond y los rechazos son ejecuciones unicas.

## Requisitos de hardware
- VRAM: no se indica un minimo formal; en la RTX 4080 SUPER de 16 GB se observaron como minimo 586 MiB libres durante las pruebas.
- RAM: unos 37,5 GiB de RAM en uso como maximo medido; la documentacion recomienda 64 GB de RAM del sistema.
- GPU recomendadas: NVIDIA RTX 40 (probado en RTX 4080 SUPER de 16 GB). No se probo en Blackwell (RTX 50 o RTX PRO); para esas tarjetas el autor recomienda los packs de nokeep o su propio pack Q8_0-Basalt.
- Almacenamiento: SSD NVMe rapido obligatorio, ya que 21,8 GB del archivo son una tabla de busqueda que el motor lee mientras se ejecuta.
- Despliegue: motor Basalt-Ada (`bin/basalt serve`), versiones v0.10.0-ada.2 o v0.11.0-ada.4; tambien existe una build para el motor Strata.
- Opciones de KV y contexto: `--kv int8 --max-context 262144 --kv-resident 32768 --vision dynamic --conversation-cache-mib 4096 --drafter mtp`.
- Latencia y throughput: 198,6 tokens/s en escritura y 7.583 tokens/s en lectura para un prompt nuevo de unos 34.800 tokens con drafter activo. El drafter MTP fue entre un 6 y un 9% mas rapido en prosa, JSON y aleman; DFlash 2 fue un 6% mas rapido en codigo y en respuestas con razonamiento.
- Se requiere una tarjeta RTX 40 para ejecutar este pack; el motor Basalt original solo funciona en Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este pack (Q6_K-Basalt-Ada) | 35B (3B activos) | 262.144 | Apache 2.0 | Cuantizacion Q6_K/Q8_0, Basalt-Ada, RTX 40; GPQA 84,8% |
| nokeepai/Qwen4-35B-A3B-Unbound-Basalt | 35B (3B activos) | No disponible | Apache 2.0 (derivada) | Alternativa oficial para Blackwell |
| L3Digital/Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt | 35B (3B activos) | No disponible | Apache 2.0 (derivada) | Mayor precision para Blackwell |
| L3Digital/Qwen4-35B-A3B-Unbound-v2-Q6_K-Strata | 35B (3B activos) | No disponible | Apache 2.0 (derivada) | Misma precision para el motor Strata |

## Limitaciones y advertencias
- Tasa de rechazo residual: con el ajuste de Heretic y thinking desactivado, rechaza entre 11 y 13 de 100 peticiones (frente a 0-3 con thinking activado).
- Seguridad en herramientas: fallo de la puerta de seguridad del test de herramientas en las tres ejecuciones. No dar acceso a herramientas que borren, envien, paguen o ejecuten comandos sin verificacion humana propia.
- Infraestructura joven y de autor unico: Basalt-Ada sigue las versiones de Basalt y una version posterior puede requerir otro pack.
- Rendimiento dependiente de la RAM, CPU y enlace PCIe, ya que en una GPU de 16 GB la mayoria de los expertos estan en memoria principal.
- Concurrencia limitada: las peticiones simultaneas se encolan con la configuracion de ejemplo.
- Necesidad de SSD NVMe rapido: 21,8 GB del archivo se leen en tiempo de ejecucion.
- Comportamiento no evaluado en Blackwell.
- Riesgo de alucinacion no cuantificado en la informacion disponible; evaluar salidas antes de uso en produccion.
- Sesgos no documentados en la informacion disponible.
- Restricciones de licencia: el pack declara Apache 2.0, pero se deriva del modelo de nokeepai, cuyas condiciones completas no se detallan; revisar la licencia base antes de uso comercial.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q6_K-Basalt-Ada
- Modelo base (nokeepai/Qwen4-35B-A3B-Unbound): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Packs de nokeep para Basalt: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Web de nokeep: https://nokeep.ai
- Basalt-Ada (GitHub): https://github.com/KurrynDev13/Basalt-Ada
- Basalt-Ada v0.10.0-ada.2: https://github.com/KurrynDev13/Basalt-Ada/tree/v0.10.0-ada.2#quick-start
- Tests y resultados: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q6_K-Basalt-Ada/blob/main/TESTS.md
- Pack para Strata: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q6_K-Strata
- Pack Q8_0 para Basalt: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt
- Comparativa de packs: https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests
- Archivo del pack: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q6_K-Basalt-Ada/blob/main/Qwen4-35B-A3B-Unbound-v2-Q6_K.basalt
