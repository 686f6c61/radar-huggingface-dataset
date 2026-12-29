# m4ck/Muse-Glimmer-1.5-30B-SoloSpec-Polish

## Resumen

Muse-Glimmer-1.5-30B-SoloSpec-Polish es un adaptador de tipo LoRA para decodificacion especulativa (drafter) sobre el modelo base meta-models/Muse-Glimmer-1.5-30B. Lo publica el usuario m4ck y continua el entrenamiento del adaptador SoloSpec de oneiron-dev, especializandolo en texto en polaco generado por el propio modelo. No es un modelo independiente: no incluye los pesos de Muse Glimmer, sino un adaptador que acelera la generacion cuando se combina con el modelo base.

Su relevancia radica en que mejora la velocidad de escritura sinalterar la calidad ni la distribucion de salida: con el adaptador activo Muse propone los siguientes tokens en una sola pasada y luego los verifica con el adaptador desactivado, de modo que el modelo base sigue decidiendo cada token. En las pruebas del autor sobre una RTX 5070 Ti con un empaquetado de 3,5 bits, se miden incrementos de entre el 7% y el 18% en tokens por segundo respecto al adaptador original, con respuestas identicas caracter por caracter en temperatura 0. El repositorio ocupa 0,8 GB e incluye pesos en GGUF y safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (drafter SoloSpec) sobre modelo base Meta Muse Glimmer 1.5 30B; el modelo base no se incluye |
| Parametros totales | No disponible (el alcance del recuento de parametros no esta verificado; no inferir tamano de pesos) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 (GGUF del drafter), FP32 (adaptador safetensors); el modelo base usado en las pruebas es un empaquetado de 3,5 bits |
| Idiomas soportados | pl, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), GGUF (Muse-Glimmer-1.5-30B-SoloSpec-F16.gguf) y ficheros .bin opcionales (pairs y head) |

## Arquitectura y entrenamiento

El adaptador se construye como un LoRA de rango 64 y alpha 128 aplicado a las matrices q/k/v/o del modelo base Muse Glimmer 1.5 30B, entrenado contra los pesos completos en BF16. Parte del adaptador SoloSpec original de oneiron-dev y se ajusta con unos 2.000 textos generados por Muse a temperatura 0 (mayoritariamente ensayos y analisis en polaco, con algo de ingles y codigo). Las instrucciones provienen de la parte en polaco del dataset Aya, la Wikipedia polaca, Dolly 15k, MBPP y plantillas propias. El entrenamiento consta de 865 pasos en cuatro ejecuciones sobre GPUs alquiladas, con la perdida del entrenador SoloSpec de NVIDIA (longitud aceptada esperada mas entropia cruzada hasta el primer borrador rechazado).

El mecanismo de SoloSpec predice un borrador antes de conocer el token inmediatamente anterior; cuando ese token se conoce, el motor puede reordenar los 32 mejores candidatos con dos ficheros opcionales: una tabla de pares (10,6 MB, frecuencias de sucesion extraidas de unos 2,2 millones de tokens de respuestas de Muse) y una cabeza de rango 128 (106,9 MB) inspirada en la idea LiteTree del articulo de SoloSpec (apendice A.2). Esta cabeza es una cadena de un borrador por posicion, no un arbol. Con el conjunto de 4.802 borradores registrados, la tasa de borradores aceptados pasa del 44,3% al 51,0% en el primer borrador y del 36,7% al 45,7% en los posteriores.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa en una sola pasada (one-pass SoloSpec) para el modelo base Muse Glimmer 1.5 30B.
- Generacion de borradores de 4 tokens que el modelo base verifica, lo que reduce el numero de pasos de decodificacion sin alterar la salida.
- Mejora especifica de la velocidad en texto en polaco (ensayos y analisis con citas) segun las mediciones del autor.
- Ligera mejora de velocidad en codigo y en articulos en ingles.
- Reordenacion opcional de candidatos en CPU con tabla de pares y cabeza entrenada, sin cambiar la distribucion de muestreo del modelo base.
- Soporte para reentrenamiento adicional a partir de adapter_model.safetensors en FP32.
- No aporta capacidades propias de generacion de texto, razonamiento, matematicas o codigo: todas las hereda del modelo base, que no se incluye.

## Casos de uso

- Despliegue de Muse Glimmer 1.5 30B en produccion con requisitos de latencia estrictos: el adaptador aumenta entre un 14% y un 18% los tokens por segundo en polaco y codigo sobre el adaptador original, manteniendo respuestas identicas en decodificacion greedy.
- Generacion de contenido editorial en polaco: con ensayos y analisis como caso principal de entrenamiento, es adecuado para pipelines de redaccion asistida en ese idioma con el modelo base.
- Asistencia a la programacion en polaco e ingles: en las pruebas de codigo el rendimiento paso de 107,1 a 126,4 tokens/s, lo que reduce el tiempo de respuesta en herramientas interactivas de autocompletado asistido.
- Motores de inferencia locales en una sola GPU de consumo: el autor valida el funcionamiento en una RTX 5070 Ti con un empaquetado de 3,5 bits de Muse, lo que permite acelerar la generacion en estaciones de trabajo.
- Investigacion sobre decodificacion especulativa: el repositorio sirve como punto de partida para reproducir o extender SoloSpec con el port propio del autor (Basalt) y con la propuesta de soporte a llama.cpp.
- Reentrenamiento y adaptacion a otros dominios: los pesos FP32 del adaptador permiten continuar el ajuste LoRA sobre textos adicionales en el mismo esquema del autor.
- Servicio conversacional con dos peticiones simultaneas: el port de Basalt admite "max-running": 2 junto a la opcion de SoloSpec.

## Benchmarks y rendimiento

Mediciones de velocidad en Basalt con el port propio de SoloSpec, empaquetado de 3,5 bits de Muse, una RTX 5070 Ti, temperatura 0, hasta 1.300 tokens por respuesta y borradores de 4 tokens. "Antes" corresponde al adaptador original de oneiron-dev sobre las mismas instrucciones. Las respuestas fueron identicas caracter por caracter con ambos adaptadores.

| Texto | Antes (tok/s) | Despues (tok/s) | Cambio | Tokens por ventana |
|---|---:|---:|---:|---:|
| Codigo (8) | 107,1 | 126,4 | +18,0% | 2,29 -> 2,71 |
| Ensayos en polaco (8) | 78,5 | 91,0 | +15,9% | 1,65 -> 1,92 |
| Analisis en polaco con citas (10) | 121,8 | 139,4 | +14,4% | 2,67 -> 3,04 |
| Articulos en ingles (8) | 81,6 | 87,3 | +7,0% | 1,72 -> 1,84 |

Los propios autores advierten de que las muestras son pequeñas y de una sola ejecucion, por lo que diferencias de uno o dos puntos porcentuales deben leerse como ruido. No se midieron muestreos a temperaturas altas.

Rendimiento de la reordenacion opcional con 4.802 borradores registrados:

| Metrica | Sin reordenacion | Tabla de pares | Tabla de pares y cabeza |
|---|---:|---:|---:|
| Primer borrador aceptado | 44,3% | 48,5% | 51,0% |
| Borradores posteriores aceptados | 36,7% | 42,7% | 45,7% |

En Basalt sobre una RTX 5070 Ti a temperatura 0,9, un ensayo paso de 83 a 90-94 tok/s y codigo de 101 a 105-110 tok/s en unas pocas respuestas. A temperatura 0, la tabla de pares sola acelero los ensayos cerca de un 8% pero hizo el codigo y JSON un 2-3% mas lentos. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; el adaptador no altera la calidad del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el adaptador no contiene el modelo base, por lo que el consumo depende del empaquetado de Muse Glimmer 1.5 30B que se utilice (el autor probo uno de 3,5 bits).
- GPU validada: una RTX 5070 Ti con el empaquetado de 3,5 bits, alcanzando entre 87 y 139 tokens/s segun el tipo de texto.
- El repositorio ocupa 0,8 GB; los ficheros opcionales suman 10,6 MB (tabla de pares) y 106,9 MB (cabeza).
- Motor de inferencia: requiere un motor con soporte de SoloSpec en una sola pasada para Muse Glimmer; el autor solo probo el port propio en Basalt (commit 83e0892918 y etiqueta patched-2026-12-27-0025). El soporte en llama.cpp esta propuesto en ggml-org/llama.cpp#35316, pero no probado con este fichero.
- Configuracion: colocar el GGUF (y los dos .bin opcionales) junto al paquete del modelo y ajustar "solospec": 4 en engine; admite una conversacion o dos a la vez con "max-running": 2.
- Latencia y throughput: segun la tabla de benchmarks del autor; no se han publicado mediciones a temperaturas de muestreo altas ni en otros equipos.

## Comparativa con modelos similares

| Aspecto | Muse-Glimmer-1.5-30B-SoloSpec-Polish | Adaptador SoloSpec de oneiron-dev | Modelo base Muse Glimmer 1.5 30B |
|---|---|---|---|
| Tipo | Adaptador LoRA drafter | Adaptador LoRA drafter | Modelo completo |
| Parametros | No disponible | No disponible | No disponible en la informacion proporcionada |
| Contexto | No disponible | No disponible | No disponible |
| Rendimiento | +7% a +18% de velocidad sobre el original | Referencia de comparacion | Sin decodificacion especulativa |
| Idiomas | pl, en | No disponible | No disponible |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Disponibilidad | Hugging Face (m4ck) | Hugging Face (oneiron-dev) | Hugging Face (meta-models) |

No hay en la informacion disponible otros adaptadores SoloSpec comparables para este modelo ni datos de benchmarks que permitan comparar con alternativas de otros proveedores.

## Limitaciones y advertencias

- Solo cambia la velocidad, no la calidad: el autor indica explicitamente que no mejora el polaco de Muse.
- No incluye el modelo base; sin Muse Glimmer 1.5 30B no funciona y consume el espacio que ocupe ese modelo.
- Requiere un motor compatible con SoloSpec en una sola pasada; solo se ha probado en el port de Basalt del autor y el soporte en llama.cpp no esta verificado.
- No se debe fusionar el adaptador en el modelo ni cargarlo con un --lora convencional: debe actuar solo sobre las filas de borrador.
- Los metadatos del GGUF se copiaron del original y siguen nombrando el checkpoint INT4 como base.
- Los ficheros .bin opcionales solo los lee el port de Basalt del autor.
- Las mediciones son con conjuntos pequeños y ejecuciones unicas; las diferencias de un 1-2% son ruido. No se midio muestreo a temperatura alta.
- La tabla de pares empeoro la velocidad en codigo y JSON un 2-3% a temperatura 0.
- Es un derivado no oficial y no esta respaldado por oneiron-dev, NVIDIA ni Meta.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada; heredados del modelo base.
- Los datasets de instrucciones empleados incluyen Dolly 15k (CC BY-SA 3.0) y Wikipedia polaca (CC BY-SA), aunque el repositorio no incluye instrucciones ni respuestas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/m4ck/Muse-Glimmer-1.5-30B-SoloSpec-Polish
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Adaptador original de oneiron-dev: https://huggingface.co/oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-GGUF
- Perfil de oneiron-dev: https://huggingface.co/oneiron-dev
- NVIDIA SoloSpec: https://github.com/NVlabs/SoloSpec
- Port de SoloSpec en Basalt (commit): https://github.com/dmilewski/basalt/commit/83e0892918e85b3bcc3adb327b936bee02f721f1
- Etiqueta de Basalt con soporte SoloSpec: https://github.com/dmilewski/basalt/tree/patched-2026-12-27-0025
- Propuesta de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35316
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset Dolly 15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
