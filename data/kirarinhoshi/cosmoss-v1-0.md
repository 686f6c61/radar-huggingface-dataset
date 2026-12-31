# KirarinHoshi/COSMOSS-v1.0

## Resumen

COSMOSS v1.0 es un modelo de generacion de imagenes texto-a-imagen desarrollado por el usuario de Hugging Face KirarinHoshi, construido como una version cuantizada y destilada de MOSS-Image-Base (OpenMOSS-Team) con un codificador de texto Qwen3.5-2B en lugar del 9B original. El objetivo es reducir el pico de memoria en GPU de aproximadamente 28,5 GiB a un minimo de 5,37 GiB, manteniendo o mejorando la fidelidad a la instruccion en prompts bilingues (chino e ingles).

La arquitectura combina un transformer de difusion (DiT) para la generacion de imagenes con un codificador de texto de 2.000 millones de parametros y un VAE decodificador, todo empaquetado en un unico fichero `.safetensors` autónomo que incluye tokenizador y, en las variantes de 8 pasos, la configuracion de muestreo. Se ofrecen cuatro configuraciones: 550A (W4A8, 5,3 GB), 550C (INT8 completo, 6,7 GB), 550W (BF16, 20 pasos, 12 GB) y una combinacion NVFP4 exclusiva para RTX 50.

Su relevancia actual radica en que permite generar imagenes de 1024x1024 en placas de consumo (desde 6 GB de VRAM) con tiempos sub-segundo en estado caliente, sin dependencia de Python, y con una funcion de "cartuchos" de conocimiento (`.safetensors` de decenas a cientos de KB) que se pueden insertar y quitar en tiempo de inferencia para anadir conceptos, personajes o marcas sin reentrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con codificador de texto Qwen3.5-2B y VAE decodificador |
| Parametros totales | No disponible (no se indica el recuento del DiT; el codificador de texto tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8 (pesos 4-bit por grupos Lloyd-Max, activaciones INT8), INT8 completo, BF16 y NVFP4 (solo RTX 50) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.safetensors` (un unico fichero por variante, 5,3 GB / 6,7 GB / 12 GB) |

## Arquitectura y entrenamiento

El modelo parte de MOSS-Image-Base, una arquitectura de difusion basada en DiT, y de la variante destilada de 8 pasos `lodestones/MOSS-Image-Base-8-steps-dmd`. Sobre esa base se sustituye el codificador de texto original de 9.000 millones de parametros (unos 18 GiB) por Qwen3.5-2B, cuyo peso en GPU ocupa menos de 1 GiB y cuya ejecucion de codificacion tarda 0,049 s frente a 0,407 s del 9B (8,3 veces mas rapido segun el autor). El vocabulario se almacena en INT8 con `mmap` en memoria del sistema.

El entrenamiento posterior incluye destilacion sobre el campo de velocidad del DiT: en las mismas condiciones de codificador 2B y 8 pasos, la tasa de aprobacion estricta en un set de 128 pruebas bilingues sube de 48/128 (37,50 %) a 78/128 (60,94 %). La variante 550A emplea W4A8: mantiene en INT8 las 42 capas de proyeccion de atencion y cuantiza a 4-bit por grupos las FFN con Lloyd-Max, restaurando a INT8 durante la computacion. Las variantes 550C y 550W conservan INT8 completo o BF16 respectivamente. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de imagenes texto-a-imagen a resoluciones como 512x512 y 1024x1024.
- Seguimiento de instrucciones bilingues (chino e ingles): cantidad, color y vinculo de atributos, posicion espacial, rotulos y carteles con texto, restricciones de fondo.
- Renderizado de texto en imagenes, incluidos letreros luminosos en chino.
- Destilacion a 8 pasos (variantes 550A y 550C) y modo de 20 pasos de mayor calidad (550W).
- Cartuchos de conocimiento en caliente: carga de `.safetensors` de decenas a cientos de KB para anadir personajes, objetos, marcas o conceptos poco frecuentes, acumulables y con escala de peso ajustable mediante `--cartridge-scale`.
- Ejecucion sin Python mediante binario C++/CUDA `moss-infer`.
- Integracion con ComfyUI mediante nodos personalizados (Loader, Apply Cartridge, Text Encode) y con flujos de texto-a-imagen e imagen-a-imagen.
- Soporte de MLX en Apple Silicon y OpenVINO en Intel/AMD, con posibilidad de ejecutar la codificacion de texto en CPU o grafica integrada.
- Modo de bajo consumo con `--mode min_memory --vram-budget 5.0` para GPUs de 6 GB.
- No se documentan capacidades de vision de entrada, audio, tool calling ni agentes.

## Casos de uso

- Generacion local en GPUs de consumo: con la variante 550A el pico de VRAM es de 5,37 GiB a 1024x1024, lo que permite ejecutar el modelo en tarjetas de 6 GB sin servidor externo.
- Creacion rapida de prototipos y bocetos: la variante 550C ronda 0,84 s por imagen en estado caliente a 1024x1024, adecuada para iterar prompts y explorar composiciones.
- Produccion de material grafico con texto incrustado: los carteles y rotulos en chino e ingles se evaluan en la tabla de instrucciones con un 98,44-100 % de acierto, lo que resulta util para mockups de carteles y anuncios.
- Ilustracion con consistencia de personaje: los cartuchos permiten fijar un personaje concreto (por ejemplo, un diseno propio) en un fichero de pocos cientos de KB y reutilizarlo en distintas escenas combinando varios cartuchos con escalas distintas.
- Flujos automatizados en canalizacion de imagen: el binario sin Python `moss-infer` permite invocar generaciones desde scripts y sistemas de colas, generando lotes de imagenes reproducibles con semilla fija.
- Integracion en ComfyUI para artistas tecnicos: los nodos `COSMOSS Loader (<1 GiB)`, `Apply Cartridge` y `Text Encode` permiten montar grafos de texto a imagen e imagen a imagen con menos de 1 GiB para la parte de codificacion de texto.
- Ejecucion en equipos Apple Silicon: los pesos MLX permiten generar imagenes de 8 pasos sobre memoria unificada local, util para desarrollo en portatiles sin GPU dedicada.
- Despliegue mixto CPU/GPU: con OpenVINO la codificacion de texto puede ir en CPU o grafica integrada y exportar ficheros de condiciones para que la GPU solo haga el muestreo.

## Benchmarks y rendimiento

Evaluacion del autor sobre 128 pruebas bilingues de instrucciones combinadas y 12 pruebas de escena abierta, a 512x512, semilla 13711 y jurado ciego `Qwen/Qwen3-VL-8B-Instruct`.

| Configuracion | VRAM | Pasos | Estricto (128) | Chino estricto | Ingles estricto | Compuesto | Conteo | Vinculo color | Posicion espacial | Rotulos | Fondo | Escena abierta (12) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MOSS-Image-Base original (9B + BF16) | ~28,5 GiB | 20 | 64/128 (50,00 %) | 43,75 % | 56,25 % | 0,8736 | 53,91 % | 81,25 % | 89,84 % | 100,00 % | 100,00 % | 10/12 (83,33 %) |
| 550W (BF16, 20 pasos) | ~11,17 GiB | 20 | 80/128 (62,50 %) | 60,94 % | 64,06 % | 0,8955 | 64,84 % | 75,00 % | 93,75 % | 100,00 % | 100,00 % | 11/12 (91,67 %) |
| 550C (INT8, 8 pasos) | 6,75 GiB pico | 8 | 66/128 (51,56 %) | 46,88 % | 56,25 % | 0,8781 | 54,69 % | 76,56 % | 94,53 % | 100,00 % | 100,00 % | 9/12 (75,00 %) |
| 550A (W4A8, 8 pasos) | 5,37 GiB pico | 8 | 65/128 (50,78 %) | 43,75 % | 57,81 % | 0,8752 | 54,69 % | 73,44 % | 95,31 % | 98,44 % | 100,00 % | 7/12 (58,33 %) |
| NVFP4 RTX 50 (8 pasos) | 5,64 GiB pico | 8 | 78/128 (60,94 %) | 57,81 % | 64,06 % | 0,9107 | 64,84 % | 84,38 % | 96,09 % | 98,44 % | 100,00 % | 7/12 (58,33 %) |

Otras cifras proporcionadas:

| Medicion | Valor |
|---|---|
| Codificacion de texto 2B frente a 9B | 0,049 s frente a 0,407 s (8,3 veces mas rapido) |
| 8 pasos frente a 20 pasos, 15 imagenes anime 1024x1024 | 0,708 s/imagen frente a 6,042 s/imagen (8,53 veces mas rapido) |
| 550A a 1024x1024, RTX PRO 6000 Blackwell, estado caliente | 0,87 s/imagen |
| 550C a 1024x1024, primer fotograma | 1,01 s/imagen |
| 550W a 1024x1024, estado caliente | 5,68 s/imagen |
| NVFP4 en RTX 50 a 1024x1024, estado caliente | 0,71 s/imagen |
| 550A y 550C a 512x512 en A100 80G | 4,24 GiB / 0,651 s y 5,63 GiB / 0,605 s en estado caliente |

## Requisitos de hardware

- VRAM minima: 5,37 GiB de pico para 550A y 5,64 GiB para la combinacion NVFP4 a 1024x1024; con `--mode min_memory --vram-budget 5.0` se puede operar en tarjetas de 6 GB.
- 550C: 6,75 GiB de pico a 1024x1024; adecuado para GPUs de 8 GB o mas.
- 550W: 11,17 GiB de pico a 1024x1024; requiere GPU de 12 GB o mas.
- GPU recomendadas: se indica compatibilidad con RTX 20, 30, 40 y 50 para 550A, 550C y 550W; NVFP4 queda restringido a RTX 50. Las mediciones de velocidad se tomaron en RTX PRO 6000 Blackwell, y tambien se probaron en A100 80G.
- En estado caliente a 1024x1024: 0,87 s (550A), 1,01 s en primer fotograma (550C), 5,68 s (550W), 0,71 s (NVFP4 en RTX 50).
- Opciones de despliegue: binario C++/CUDA `moss-infer`, nodos de ComfyUI, pesos MLX para Apple Silicon y OpenVINO para Intel/AMD.
- El codificador de texto ocupa menos de 1 GiB en GPU y su vocabulario en INT8 reside en memoria del sistema.
- Tamano en disco: el repositorio completo pesa 24,7 GB; cada variante va de 5,3 GB a 12 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM pico a 1024x1024 | Licencia | Notas |
|---|---|---:|---:|---|---|
| COSMOSS 550A / 550C / 550W | DiT + codificador 2B (total no disponible) | No disponible | 5,37 / 6,75 / 11,17 GiB | Apache 2.0 | 8 o 20 pasos, bilingue zh/en, cartuchos de conocimiento |
| MOSS-Image-Base original | DiT + codificador 9B (total no disponible) | No disponible | ~28,5 GiB | No disponible | 20 pasos, 50,00 % estricto en las 128 pruebas |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de otros modelos en la informacion proporcionada |

## Limitaciones y advertencias

- Las variantes de 8 pasos (550A y 550C) presentan un aspecto algo mas claro y plano, con peor resultado en escenas abiertas complejas (7/12 y 9/12) frente a la version de 20 pasos (11/12).
- Solo se documentan chino e ingles; no se especifica cobertura de otros idiomas.
- El vinculo de color en 550W baja al 75,00 % frente al 81,25 % del modelo original; en 550A el acierto en rotulos cae al 98,44 %.
- La cuantizacion W4A8 de 550A reduce calidad frente a BF16 en texturas y detalles finos, segun la propia comparativa del autor.
- No se documentan sesgos, tasas de alucinacion de texto incrustado ni evaluaciones de seguridad; conviene revisar las salidas antes de uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de `OpenMOSS-Team/MOSS-Image-Base`, `Qwen/Qwen3.5-2B` y `lodestones/MOSS-Image-Base-8-steps-dmd`; deben verificarse las condiciones de los modelos base.
- Los tiempos de ejecucion dependen de la GPU y del motor; las cifras corresponden a RTX PRO 6000 Blackwell y a la ruta PyTorch o `moss-infer` segun la variante.
- La generacion de 1024x1024 en GPUs cercanas al limite de 6 GB puede requerir el modo de memoria minima y sacrificar velocidad.
- La combinacion NVFP4 solo funciona en RTX 50; no es portable a generaciones anteriores.
- El modelo no incluye un<｜place▁holder▁no▁152｜> de seguridad ni censura documentada; las salidas no se filtran.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KirarinHoshi/COSMOSS-v1.0
- Modelo base principal: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Codificador de texto: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante destilada de 8 pasos: https://huggingface.co/lodestones/MOSS-Image-Base-8-steps-dmd
