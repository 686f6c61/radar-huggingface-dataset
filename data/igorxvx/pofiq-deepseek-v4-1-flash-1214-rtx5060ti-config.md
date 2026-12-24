# igorxvx/pofiq-DeepSeek-V4.1-Flash-1214-RTX5060Ti-Config

## Resumen
`pofiq-DeepSeek-V4.1-Flash-1214-RTX5060Ti-Config` es un paquete de configuracion y despliegue para Windows publicado por igorxvx (pofiq.com) que permite ejecutar una version cuantizada de DeepSeek V4.1 Flash 1214 en local sobre una unica GPU de 16 GB (RTX 5060 Ti) con un Ryzen 7 7700 y 64 GB de RAM. El problema que resuelve es el de la inferencia local de un modelo de gran tamano en hardware de consumo: el autor combina una cuantizacion UD-IQ2_XXS de Unsloth con un diseño de pesos especifico del motor Xolotl, un mapa de prioridades (`plus.bin`) y tres overlays MXFP4 de expertos.

No es un modelo con pesos propios en el repositorio (el repo ocupa 2,1 GB), sino un bundle operativo: ejecutable de Windows, servidor Python compatible con la API de OpenAI en `http://127.0.0.1:8150/v1` bajo el nombre `deepseek-v4.1-flash-1214`, tokenizador, perfil de configuracion y notas de medicion. La primera ejecucion descarga 368,38 GB de pesos desde repositorios upstream de Hugging Face. Segun el autor, se observaron hasta 9 tokens/s en generacion a contexto corto, con una ventana configurada de 524.288 tokens, aunque la validacion end-to-end completa estaba pendiente en el momento de la publicacion.

Es relevante ahora porque documenta una tecnica de cuantizacion selectiva guiada por trazas de codigo (restauracion a MXFP4 de 102 pares capa/experto) y porque expone cifras concretas de rendimiento y uso de VRAM (en torno a 14,7 GB) en una configuracion de un solo consumidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (el bundle apunta a DeepSeek V4.1 Flash 1214 con layout de pesos especifico de Xolotl) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens configurados (ventana no verificada end-to-end) |
| Tipos de cuantizacion | Base UD-IQ2_XXS (Unsloth GGUF) en cinco partes; overlays MXFP4 para 102 pares capa/experto; datos FP8 externos (engram) de las partes 47 y 48 de DeepSeek; FP4 KV cache en el perfil |
| Idiomas soportados | Ingles (`en` en los metadatos del repo) |
| Licencia | MIT |
| Formato de pesos | GGUF parciales de Unsloth (UD-IQ2_XXS en cinco partes), sexta parte de 1 MiB solo de metadatos, .x41s con los pesos de mayor precision, `plus.bin` (mapa de prioridades, 15.360 pares), FP8 engram externo |
| Tamano del repo | 2,1 GB (bundle); descarga inicial de pesos 368,38 GB |
| Requisitos minimos | Windows x64, Python 3.12 en PATH, driver NVIDIA con CUDA 13, runtime VC++ x64, al menos 390 GB libres en SSD, 36 GiB de RAM |

## Arquitectura y entrenamiento
La informacion proporcionada no detalla la arquitectura interna del modelo base (tipo de transformer, numero de capas o dimensiones) ni los datos de entrenamiento, tokens vistos, composicion del dataset o si hubo RLHF/DPO. Lo que sí se describe es la arquitectura del bundle: el autor parte de la cuantizacion UD-IQ2_XXS de Unsloth y usa el motor Xolotl (con un parche de Windows aplicado sobre el commit `129e13f`) con un layout de pesos especifico que combina cinco partes GGUF, una parte de metadatos de 1 MiB y datos FP8 engram externos de DeepSeek. El aviso del README es explicito: este layout no debe cargarse con un runner GGUF estandar.

La aportacion tecnica destacable es la cuantizacion selectiva guiada por trazas. El autor selecciono 96 pares capa/experto por reduccion de error por byte adicional, usando 27 posiciones muestreadas de una traza de parches SQL/Python y otras 9 para comprobacion; el error normalizado de reconstruccion feed-forward cayo un 17,44% en el segmento de seleccion y un 9,40% en la cola. Ademas identifico un experto raro (capa 39, experto 188) que se activo una sola vez en 192 posiciones pero con efecto grande, y anadio cinco expertos de la misma capa (IDs 382, 229, 7, 313 y 4) que reducian el error residual agregado en tareas de cola, precios y alcance. El launch script dimensiona el arena en arranque si hay al menos 36 GiB de RAM, restando 3.000 MiB para Windows y 13.824 MiB para otras asignaciones, y fija un margen de VRAM inicial de 768 MiB para apuntar a 400 MiB tras el arranque. El perfil incluye route bias 0,75, file bias 0,45, FP4 KV y prompt batch de 4096.

## Capacidades
- Generacion de texto y codigo en contexto largo, con ventana configurada de 524.288 tokens (no verificada a longitud completa).
- Paso de pruebas de programacion: 9/10 en una muestra de 10 problemas de HumanEval+ con temperatura 0 en tres de las cuatro configuraciones de routing.
- Tool calling: en modo experimental se comprobaron 10 llamadas esperadas en cuatro lotes.
- Inferencia local en Windows mediante servidor compatible con la API de OpenAI en `http://127.0.0.1:8150/v1` con clave temporal impresa en consola.
- Soporte de roles dentro de un flujo de dos modelos: DeepSeek 1214 como arquitectura y revision, y Qwen4-35B-A3B (UD-Q6_K_XL, Basalt) como implementacion, con ventanas de 524.288 y 1.048.576 tokens respectivamente.
- Capacidades de razonamiento extendido, vision, audio o thinking mode: no disponibles en la informacion proporcionada.

## Casos de uso
- Revision de arquitectura en proyectos de codigo: el autor documenta explicitamente un flujo donde DeepSeek 1214 actua como revisor de arquitectura frente a un segundo modelo de 35B que escribe la implementacion, aprovechando la ventana de 524.288 tokens para analizar ficheros y diffs completos.
- Generacion asistida de parches SQL y Python con cuantizacion afinada para codigo: los overlays MXFP4 se seleccionaron sobre una traza real de parches SQL/Python, por lo que el modelo deberia degradarse menos en ese dominio que con la cuantizacion IQ2 generica.
- Inferencia local en puesto de trabajo sin cloud: el bundle arranca en Windows sobre una RTX 5060 Ti de 16 GB con picos de VRAM de unos 14,7 GB, util para entornos con requisitos de soberania del dato o sin acceso a API externa.
- Evaluacion de tecnicas de cuantizacion selectiva: el repositorio incluye `benchmarks.json`, `profile.json` y el listado exacto de expertos, lo que permite reproducir el estudio de sensibilidad de pares capa/experto sobre tareas propias.
- Pruebas de agentes con llamada a herramientas: con soporte de tool calling (10/10 en las comprobaciones experimentales) puede integrarse en un cliente OpenAI-compatible local en `127.0.0.1:8150` para automatizar procesos internos.
- Experimentacion con impacto de routing en calidad: las cuatro combinaciones de route bias y file bias permiten medir el compromiso velocidad/calidad (de 2,55 a 11,20 tok/s segun ajuste) en tareas HumanEval+ antes de fijar una configuracion de produccion.

## Benchmarks y rendimiento
Muestra de 10 problemas de HumanEval+, semilla 1214, un intento por tarea, temperatura 0, mismo conjunto de pesos protegidos, contexto corto:

| Route bias / file bias | Aprobados | Decode tok/s | Tiempo total | VRAM pico (MiB) |
|---|---:|---:|---:|---:|
| 0 / 0 | 9/10 | 2,55 | 51m 44s | 14.758 |
| 0,25 / 0,15 | 9/10 | 4,65 | 33m 08s | 14.572 |
| 0,50 / 0,30 | 8/10 | 9,65 | 56m 47s | 14.756 |
| 0,75 / 0,45 | 9/10 | 11,20 | 31m 59s | 14.694 |

Todas las configuraciones fallaron en HumanEval/22 (790 de 956 casos locales superados). La configuracion equilibrada tambien fallo la tarea 163 durante ejecucion WASM. El autor advierte que estas cifras son una comparacion corta y no un benchmark completo ni una prueba a 524K. Aparte, se mencionan hasta 9 tok/s en generacion no verificados a contexto completo, y hasta 95 tok/s para el modelo auxiliar Qwen4-35B-A3B en la misma maquina.

## Requisitos de hardware
- VRAM: se observa un pico de entre 14.572 y 14.758 MiB en las cuatro configuraciones medidas sobre una GPU de 16 GB (RTX 5060 Ti). El launcher fija un margen inicial de 768 MiB para apuntar a 400 MiB tras el arranque.
- RAM: minimo 36 GiB para que el launcher dimensione el arena automaticamente; la configuracion del autor usa 64 GB. El calculo resta 3.000 MiB para Windows y 13.824 MiB para otras asignaciones, redondeando a la baja en multiplos de 256 MiB.
- Almacenamiento: al menos 390 GB libres en SSD; la primera ejecucion descarga 368,38 GB de pesos.
- GPU recomendadas: RTX 5060 Ti de 16 GB (configuracion validada por el autor). En la informacion proporcionada no hay datos para A100, H100 ni otras GPU.
- Software: Windows x64, Python 3.12 en PATH, driver NVIDIA con soporte CUDA 13, runtime Microsoft VC++ x64. Motor Xolotl (commit `129e13f`) con parche de Windows incluido en el ZIP.
- Despliegue: no usar runners GGUF estandar; usar `START.cmd` del paquete ZIP de 2,06 GB (`--check` para comprobar dependencias, `--verify` para rehashear ficheros). El servidor expone API compatible con OpenAI.
- Throughput medido en contexto corto: entre 2,55 y 11,20 tok/s segun ajuste de routing; el autor cita hasta 9 tok/s en generacion. El procesamiento de prompt y el cambio de modelo anaden tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pofiq-DeepSeek-V4.1-Flash-1214-RTX5060Ti-Config | no disponible | 524.288 tokens (configurado) | 9/10 HumanEval+ (muestra de 10), hasta 11,20 tok/s | MIT (bundle) | Bundle Windows en Hugging Face, 2,1 GB |
| Qwen4-35B-A3B UD-Q6_K_XL (Basalt) | 35B totales, A3B (activos no desglosados) | 1.048.576 tokens | hasta 95 tok/s | no disponible | Usado en el mismo flujo como modelo de implementacion |
| DeepSeek-V4.1-Flash-1214 (partes 47 y 48, FP8) | no disponible | no disponible | no disponible | no disponible | Repo `deepseek-ai/DeepSeek-V4.1-Flash-1214` |
| Unsloth DeepSeek-V4.1-Flash-1214-GGUF UD-IQ2_XXS | no disponible | no disponible | no disponible | no disponible | Repo `unsloth/DeepSeek-V4.1-Flash-1214-GGUF` |

No se dispone de datos de benchmarks comparativos de estos modelos en la informacion proporcionada.

## Limitaciones y advertencias
- Validacion incompleta: el propio autor indica que la prueba end-to-end de generacion de la distribucion estaba pendiente y que las velocidades no se verificaron a contexto completo. El contexto maximo estable de 524.288 tokens no se ha comprobado.
- Layout propietario: los pesos estan en un formato especifico de Xolotl; cargarlos con un runner GGUF estandar no funciona.
- Riesgo de alucinacion: no hay datos especificos, pero se trata de una cuantizacion IQ2 (_XXS) con overlays parciales, por lo que la fidelidad numerica frente al modelo original es limitada.
- Sesgo de dominio: la seleccion de expertos se hizo a partir de trazas de codigo (SQL, Python, cola, precios, alcance); fuera de ese dominio, la precision adicional puede no aportar y la degradacion cuantitativa es la de la cuantizacion base.
- El routing cambia la salida del modelo: el autor lo advierte expresamente. Route bias 0,75 y file bias 0,45 son un compromiso velocidad/calidad; con 0,50/0,30 se perdio una tarea en la muestra (8/10 frente a 9/10).
- Idiomas: solo se declara ingles.
- Falla conocida: HumanEval/22 falla en las cuatro configuraciones; 790 de 956 casos locales pasados.
- Requiere cerrar otros modelos GPU antes de lanzarlo y disponer de al menos 390 GB de SSD libre; la descarga inicial es de 368,38 GB.
- El repositorio no incluye los pesos completos (2,1 GB), solo el bundle, el ejecutable, el tokenizador, el perfil, `plus.bin` y los tres overlays MXFP4.
- No se especifica la licencia de los pesos upstream: la MIT del bundle no necesariamente cubre los pesos de DeepSeek o Unsloth.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/igorxvx/pofiq-DeepSeek-V4.1-Flash-1214-RTX5060Ti-Config
- Bundle Windows (ZIP, 2,06 GB): https://huggingface.co/igorxvx/pofiq-DeepSeek-V4.1-Flash-1214-RTX5060Ti-Config/resolve/main/POFIQ-1214-Windows.zip
- Sitio del autor: https://pofiq.com
- GGUF de Unsloth usados como base: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF/tree/d84dcdef7b153330554f89c54070152486b12b8f/UD-IQ2_XXS
- Pesos upstream de DeepSeek (partes 47 y 48): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/1589ebaad349c28fa53ee02584ff0b48c1728522
- Motor Xolotl (commit 129e13f): https://github.com/Indras-Mirror/Xolotl/tree/129e13fb366abbcda449af389bc97dc042016372
- Dataset HumanEval+: https://huggingface.co/datasets/evalplus/humanevalplus
- Ficheros de referencia citados en la model card: `./SHA256SUMS.txt`, `./benchmarks.json`, `./profile.json`
