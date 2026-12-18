# dad-vibes/Mistral-Medium-3.5-128B-EAGLE-rad

## Resumen

Mistral-Medium-3.5-128B-EAGLE-rad es un contenedor en formato `.rad` del cabezal de borrador (draft head) EAGLE de Mistral AI para el modelo Mistral Medium 3.5 128B, empaquetado por el usuario dad-vibes para el motor de inferencia Radiance y su fork para Windows Brilliance, orientado a GPU AMD RDNA4 mediante HIP. No es un modelo generativo autonomo: es una cabeza de decodificacion especulativa que propone tokens que el modelo principal verifica, de modo que afecta a la velocidad de generacion pero no a la salida final.

El artefacto contiene 2 capas mas la proyeccion `fc` (12288 x 24576) del release FP8 original de Mistral, convertidas a cuantizacion Q8_0 con la herramienta `rad-drafter` de Brilliance. El fichero ocupa 3.264.462.848 bytes (aproximadamente 3,3 GB) y se usa junto al contenedor del modelo principal `dad-vibes/Mistral-Medium-3.5-128B-Q4_K_M-rad`, compartiendo el embedding y la cabeza de salida del modelo base.

Su relevancia es acotada pero concreta: permite acelerar la inferencia de un modelo de 128B en configuraciones de cuatro GPU Radeon AI PRO R9700 con tensor parallel 4, con incrementos medidos de en torno al 35-40 % en tokens por segundo respecto a servir el modelo sin borrador. El estado es de vista previa, integrado en Brilliance 0.4.1 (publicado el 2026-12-07).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal EAGLE de decodificacion especulativa (2 capas + proyeccion `fc` de 12288 x 24576) sobre Mistral Medium 3.5 128B |
| Parametros totales | No disponible (el fichero pesa 3,3 GB en Q8_0; el modelo base es de 128B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | Q8_0 (convertido desde FP8, con unas 0,55 % de RMS por peso) |
| Idiomas soportados | No disponible |
| Licencia | Modified MIT (Mistral AI), con restriccion para empresas con ingresos mensuales consolidados globales superiores a 20 millones de dolares |
| Formato de pesos | `.rad` (contenedor de Radiance/Brilliance), 19 pesos con nomenclatura `blk.88` y `blk.89` |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado de forma independiente, sino una cabeza de borrador EAGLE extraida de `mistralai/Mistral-Medium-3.5-128B-EAGLE` (revision `d31694b0`), que consta de 2 capas mas una proyeccion `fc` de dimensiones 12288 x 24576 en FP8. La conversion a Q8_0 se realizo con la utilidad `rad-drafter` de Brilliance, con una desviacion maxima de aproximadamente 0,55 % RMS por peso respecto al original. El cabezal comparte el embedding y la cabeza de salida del modelo principal, por lo que su uso requiere el contenedor del modelo completo.

En decodificacion especulativa, el borrador propone varios tokens por paso (3 borradores por paso en el perfil recomendado) y el modelo principal verifica cada uno; el resultado es que la salida es identica byte a byte con y sin borrador, como se comprobo el 2026-12-06. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del cabezal EAGLE original.

## Capacidades

- Decodificacion especulativa para acelerar la generacion del modelo Mistral Medium 3.5 128B en el motor Radiance/Brilliance.
- Propuesta de hasta 3 tokens borrador por paso, con tasas de aceptacion medidas del 38-43 % y 2,15 tokens por paso en una build temprana.
- Integracion nativa en el perfil `mistral-medium-35-4card-b32` de Brilliance 0.4.1, que lo usa por defecto; se puede desactivar con `-Draft off`.
- Compatibilidad con el plugin `mistral3` de Brilliance y la opcion `draft-model:` para indicar la ruta del fichero.
- No ofrece generacion de texto, razonamiento, codigo, vision ni tool calling por si mismo: esas capacidades pertenecen al modelo principal.
- No se documentan capacidades multilingues ni modo de pensamiento propias del borrador.

## Casos de uso

- Aceleracion de inferencia en produccion sobre GPU AMD RDNA4: servir Mistral Medium 3.5 128B con el perfil `mistral-medium-35-4card-b32` de Brilliance y este borrador reduce el tiempo por token en torno a un 35-40 % respecto a servir sin el, manteniendo la salida identica.
- Despliegue en cuatro Radeon AI PRO R9700 con tensor parallel 4: el borrador anade unos 1,25 GiB de VRAM por tarjeta (26,05 GiB frente a 24,8 GiB sin el), una sobrecarga asumible en un nodo de 4 GPU con 32 GB por tarjeta.
- Servicio de generacion de historias o texto creativo de 256 tokens con decodificacion voraz: la speed card de Brilliance 0.4.1 reporta 27,5 tok/s con una peticion y 37 tok/s agregados con dos peticiones.
- Evaluacion comparativa A/B de motores de inferencia: permite medir la ganancia real de EAGLE en un hardware concreto sin cambiar el modelo ni la salida, util para decidir si merece la pena el coste de VRAM.
- Integracion en pipelines de generacion por lotes donde la latencia por token es el cuello de botella: al aumentar los tokens por paso, se reduce el numero de evaluaciones del modelo de 128B por secuencia generada.
- Pruebas de compatibilidad de cuantizaciones: el fichero permite validar la ruta de conversion FP8 a Q8_0 y el uso del borrador junto a contenedores Q4_K_M o Q4_K_S del modelo principal.
- Alternativa de descarga unica: para despliegues con ancho de banda limitado, el autor ofrece `dad-vibes/Mistral-Medium-3.5-128B-Q4_K_S-EAGLE-rad`, que integra modelo y borrador en un solo fichero.

## Benchmarks y rendimiento

| Escenario | Sin borrador | Con borrador | Notas |
|---|---|---|---|
| Generacion, 1 peticion, 256 tokens, greedy (speed card Brilliance 0.4.1) | No disponible | 27,5 tok/s | Q4_K_M + este borrador |
| Generacion, 2 peticiones (agregado, speed card) | No disponible | 37 tok/s | Q4_K_M + este borrador |
| A/B single stream, 3 borradores por paso, 4x Radeon AI PRO R9700, TP4 | 22,0-22,4 tok/s | 29,8-31,2 tok/s | Kernels finales de Brilliance 0.4.1, -20 % de potencia de placa, -50 mV |
| A/B build temprana | 21,2 tok/s | 26,1 tok/s | 2,15 tokens por paso, 38-43 % de borradores aceptados |
| VRAM por tarjeta (4x R9700, TP4) | Aprox. 24,8 GiB | Aprox. 26,05 GiB | Con Q4_K_M del modelo principal |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; el borrador no altera la calidad de la salida del modelo principal.

## Requisitos de hardware

- VRAM adicional estimada: aproximadamente 1,25 GiB por tarjeta en la configuracion medida de 4x Radeon AI PRO R9700 con tensor parallel 4 (26,05 GiB frente a 24,8 GiB).
- GPU soportadas: AMD RDNA4 con HIP, segun los tags `rocm` y `rdna4`; la validacion publicada se hizo en cuatro Radeon AI PRO R9700.
- GPU NVIDIA: no se documenta soporte en la informacion disponible; el artefacto esta orientado al fork Brilliance para Windows sobre AMD.
- Cabe en GPU de consumo: no disponible; el modelo principal de 128B en Q4_K_M no cabe en una unica GPU de consumo, y el borrador tampoco esta pensado para ese escenario.
- Opciones de despliegue: Brilliance 0.4.1 o superior (fork de Radiance para Windows), con el perfil `mistral-medium-35-4card-b32` o `mistral-medium-35-4card-b32-eagle`; requiere el contenedor del modelo principal `dad-vibes/Mistral-Medium-3.5-128B-Q4_K_M-rad`.
- Latencia y throughput: 27,5 tok/s con una peticion y 37 tok/s agregados con dos peticiones en la speed card; 29,8-31,2 tok/s frente a 22,0-22,4 sin borrador en el A/B de 4 GPU.
- Gestion de ficheros: `serve.ps1` de Brilliance ofrece descargar el fichero si falta y `-Fetch` lo obtiene junto al modelo; `-Draft <fichero>` sirve una copia en otra ruta y `-Draft off` desactiva el borrador.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| dad-vibes/Mistral-Medium-3.5-128B-EAGLE-rad | Borrador EAGLE en Q8_0 (.rad) | 3,3 GB | No disponible | Modified MIT | Hugging Face, 0 descargas | Requiere modelo principal y Brilliance 0.4.1 |
| mistralai/Mistral-Medium-3.5-128B-EAGLE | Borrador EAGLE original en FP8 | No disponible | No disponible | Modified MIT | Hugging Face (oficial) | Fuente del artefacto; formato no `.rad` |
| dad-vibes/Mistral-Medium-3.5-128B-Q4_K_S-EAGLE-rad | Modelo Q4_K_S + borrador integrado | No disponible | No disponible | Modified MIT | Hugging Face | Descarga unica, alternativa al par de ficheros |
| dad-vibes/Mistral-Medium-3.5-128B-Q4_K_M-rad | Modelo principal Q4_K_M (.rad) | No disponible | No disponible | Modified MIT | Hugging Face | Contenedor con el que se usa este borrador |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, salvo la referencia indirecta a que el borrador mejora entre un 35 y un 40 % el throughput del modelo principal en el hardware medido.

## Limitaciones y advertencias

- Estado de vista previa: el soporte de EAGLE en Brilliance llego en la version 0.4.1 (2026-12-07); no se garantiza compatibilidad con versiones anteriores ni con otros motores.
- Dependencia estricta del modelo principal: el borrador comparte embedding y cabeza de salida con Mistral Medium 3.5 128B y no funciona de forma autonoma.
- Restriccion de licencia: Modified MIT prohibe el uso a empresas con ingresos mensuales consolidados globales superiores a 20 millones de dolares; la atribucion a Mistral AI es obligatoria.
- Plataforma limitada: orientado a AMD RDNA4 con HIP en Windows mediante Brilliance; no se documenta soporte para NVIDIA, macOS ni Linux.
- Sin datos de idiomas ni de contexto: la model card no especifica idiomas soportados ni longitud de contexto, que dependen del modelo base.
- Riesgo de alucinacion: no aplica al borrador en si, ya que el modelo principal verifica cada token propuesto y la salida es identica con y sin el.
- Sobrecarga de VRAM: unos 1,25 GiB adicionales por tarjeta en la configuracion de 4 GPU, lo que puede impedir el despliegue en nodos con poca memoria libre.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema muy reducido y poca validacion externa independiente.
- Los numeros de rendimiento publicados provienen de una unica prompt de estilo relato y 256 tokens con decodificacion voraz; no son representativos de todas las cargas de trabajo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dad-vibes/Mistral-Medium-3.5-128B-EAGLE-rad
- Modelo base (borrador EAGLE oficial): https://huggingface.co/mistralai/Mistral-Medium-3.5-128B-EAGLE
- Modelo principal Mistral Medium 3.5 128B: https://huggingface.co/mistralai/Mistral-Medium-3.5-128B
- Contenedor del modelo principal Q4_K_M: https://huggingface.co/dad-vibes/Mistral-Medium-3.5-128B-Q4_K_M-rad
- Contenedor unico Q4_K_S con borrador integrado: https://huggingface.co/dad-vibes/Mistral-Medium-3.5-128B-Q4_K_S-EAGLE-rad
- Motor Brilliance (fork de Radiance para Windows): https://github.com/adamczhang/Brilliance
- Release Brilliance 0.4.1: https://github.com/adamczhang/Brilliance/releases/tag/v0.4.1
