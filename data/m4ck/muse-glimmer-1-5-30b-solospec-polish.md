# m4ck/Muse-Glimmer-1.5-30B-SoloSpec-Polish

## Resumen

Muse-Glimmer-1.5-30B-SoloSpec-Polish es un adaptador LoRA de decodificacion especulativa (drafter) para el modelo base Muse Glimmer 1.5 30B, publicado por el usuario m4ck. No es un modelo de lenguaje independiente: es un adaptador que permite al modelo base predecir sus propios siguientes tokens con el adaptador activado y verificarlos con el adaptador desactivado, de modo que el modelo base sigue decidiendo cada token. El adaptador modifica unicamente la velocidad de generacion, no la calidad del texto.

El adaptador parte del SoloSpec de oneiron-dev y se reentrena principalmente con texto en polaco generado por el propio Muse, con el objetivo de acelerar la generacion en ese idioma. El repositorio ocupa 0,8 GB e incluye un GGUF F16, el adaptador en FP32 para entrenamiento adicional y dos ficheros binarios opcionales (tabla de pares y cabeza entrenada) que solo lee el port de Basalt. El modelo base, Muse Glimmer 1.5 30B, es un modelo de 30.000 millones de parametros con licencia Apache 2.0 e idiomas polaco e ingles.

La relevancia actual del proyecto radica en que mejora la velocidad de decodificacion entre un 7 % y un 18 % segun el tipo de texto, con respuestas identicas caracter a caracter en modo greedy, y en que valida una implementacion de SoloSpec en un motor de inferencia real (Basalt) sobre una GPU consumer como la RTX 5070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (drafter SoloSpec) sobre el transformer Muse Glimmer 1.5 30B; rango 64, alpha 128, en las proyecciones q/k/v/o |
| Parametros totales | No disponible (el recuento de parametros del repo esta sin verificar; tamano del repo: 0,8 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Muse Glimmer 1.5 30B) |
| Tipos de cuantizacion | GGUF F16 (fichero `Muse-Glimmer-1.5-30B-SoloSpec-F16.gguf`); adaptador en FP32 (`adapter_model.safetensors`) |
| Idiomas soportados | Polaco (pl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador FP32), GGUF (F16), BIN (tabla de pares de 10,6 MB y cabeza de 106,9 MB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 aplicado sobre las matrices de atencion q, k, v y o del modelo base Muse Glimmer 1.5 30B, entrenado contra sus pesos completos en BF16. Utiliza el metodo SoloSpec de NVIDIA (prediccion de un borrador antes de conocer el token inmediatamente anterior, seguido de verificacion con el adaptador desactivado). El entrenamiento parte del adaptador SoloSpec original de oneiron-dev y se continua con aproximadamente 2.000 respuestas generadas por Muse a temperatura 0, mayoritariamente ensayos y analisis en polaco, con algo de ingles y codigo. Los prompts provienen de la parte polaca del dataset Aya, Wikipedia en polaco, Dolly 15k, MBPP y plantillas propias.

El entrenamiento se realizo en 865 pasos distribuidos en cuatro ejecuciones sobre GPUs alquiladas, trabajando sobre los borradores del propio adaptador y con el diseno de ventana que emplea el motor. La funcion de perdida sigue la del entrenador SoloSpec de NVIDIA: longitud esperada aceptada mas entropia cruzada hasta el primer borrador rechazado. Los dos ficheros opcionales se generaron a partir de unas 2.600 respuestas de Muse: la tabla de pares recoge frecuencias de sucesion de tokens en unos 2,2 millones de tokens, y la cabeza es una red de rango 128 cuyos vectores de token son proyecciones de los embeddings y pesos de salida de Muse, inspirada en LiteTree (apartado A.2 del paper de SoloSpec).

## Capacidades

- Aceleracion de la decodificacion autoregresiva del modelo base mediante borradores especulativos de 4 tokens.
- Reduccion del numero de pasos de verificacion: de 2,29 a 2,71 tokens por ventana en codigo y de 1,65 a 1,92 en ensayos en polaco.
- Reordenacion opcional de los 32 mejores candidatos del borrador en CPU mediante tabla de pares y cabeza entrenada, con mejora de la tasa de borradores aceptados del 44,3 % al 51,0 % en primeros borradores y del 36,7 % al 45,7 % en borradores posteriores.
- Preservacion exacta de la distribucion del modelo base: en modo greedy las respuestas son identicas caracter a caracter; en muestreo se mantiene la distribucion de Muse.
- Soporte de dos conversaciones simultaneas con `"max-running": 2` en Basalt.
- No aporta capacidades nuevas de generacion, razonamiento, codigo, matematicas, vision ni tool calling: todas las capacidades del sistema son las del modelo base Muse Glimmer 1.5 30B.

## Casos de uso

- Servicio de generacion de texto en polaco con latencia reducida: desplegar Muse Glimmer 1.5 30B con este adaptador en Basalt permite servir ensayos y analisis en polaco a 91,0 tok/s frente a 78,5 tok/s del adaptador original, con la misma salida.
- Generacion de codigo en produccion: el adaptador eleva el rendimiento a 126,4 tok/s en tareas de codigo con drafts de 4 tokens, adecuado para asistentes de programacion que necesitan baja latencia por token.
- Analisis documental con citas en polaco: con 139,4 tok/s y 3,04 tokens aceptados por ventana, es el escenario con mayor ganancia; util para resumen y extraccion sobre textos legales o academicos polacos.
- Redaccion de articulos en ingles: mejora del 7,0 % (de 81,6 a 87,3 tok/s), suficiente para tareas de redaccion o correccion en lotes.
- Evaluacion de decodificacion especulativa en investigacion: el repositorio incluye metricas detalladas de aceptacion de borradores y permite comparar configuraciones con y sin tabla de pares y cabeza.
- Integracion como sustituto directo del GGUF original: el fichero F16 mantiene el mismo diseno y nombres de tensores que el GGUF de oneiron-dev, por lo que puede colocarse en su lugar sin cambiar la configuracion del motor.
- Experimentos de muestreo a temperatura 0,9: el adaptador mantiene la distribucion de Muse y en pruebas dispersas llevo un ensayo de 83 a 90-94 tok/s y codigo de 101 a 105-110 tok/s.

## Benchmarks y rendimiento

Rendimiento en Basalt con el port propio de SoloSpec, pack de 3,5 bits de Muse, una RTX 5070 Ti, temperatura 0, hasta 1.300 tokens por respuesta y borradores de 4 tokens. "Antes" es el adaptador original de oneiron-dev con los mismos prompts.

| Texto | Antes | Despues | Cambio | Tokens por ventana |
|---|---:|---:|---:|---:|
| Codigo (8 prompts) | 107,1 tok/s | 126,4 tok/s | +18,0 % | 2,29 a 2,71 |
| Ensayos en polaco (8) | 78,5 tok/s | 91,0 tok/s | +15,9 % | 1,65 a 1,92 |
| Analisis en polaco con citas (10) | 121,8 tok/s | 139,4 tok/s | +14,4 % | 2,67 a 3,04 |
| Articulos en ingles (8) | 81,6 tok/s | 87,3 tok/s | +7,0 % | 1,72 a 1,84 |

Tasa de aceptacion de borradores sobre 4.802 borradores registrados:

| Metrica | Sin extra | Tabla de pares | Tabla de pares y cabeza |
|---|---:|---:|---:|
| Primer borrador aceptado | 44,3 % | 48,5 % | 51,0 % |
| Borradores posteriores aceptados | 36,7 % | 42,7 % | 45,7 % |

Con temperatura 0,9 en Basalt (borradores aleatorios tambien activos): un ensayo paso de 83 a 90-94 tok/s y codigo de 101 a 105-110 tok/s. Con temperatura 0, la tabla de pares sola acelero ensayos alrededor del 8 % y ralentizo codigo y JSON entre el 2 % y el 3 %. El autor advierte que los conjuntos son pequenos, se trata de ejecuciones unicas y que diferencias de un 1-2 % deben leerse como ruido; no se midio muestreo a temperaturas altas.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El adaptador pesa aproximadamente 0,8 GB en F16 o FP32, pero la VRAM total depende del modelo base Muse Glimmer 1.5 30B y del pack de cuantizacion empleado. El autor probo con un pack de 3,5 bits.
- GPU recomendadas: RTX 5070 Ti segun las mediciones publicadas; no se publican pruebas con A100, H100 u otras GPU.
- Cabe en GPU consumer: si, segun la prueba del autor con una RTX 5070 Ti y el pack de 3,5 bits de Muse.
- Opciones de despliegue: Basalt con el port de SoloSpec para Muse Glimmer (rama `patched`, commit 83e0892918), con `"solospec": 4` en `engine`. Existe una propuesta de soporte para llama.cpp en la PR ggml-org/llama.cpp#35316, pero el autor no probo el fichero en llama.cpp. vLLM, Ollama y TGI no aparecen como soportados.
- Latencia y throughput: entre 87,3 y 139,4 tok/s segun el tipo de texto, en las condiciones descritas (RTX 5070 Ti, 3,5 bits, temperatura 0, borradores de 4 tokens).
- Restriccion importante de despliegue: no fusionar el adaptador en el modelo ni cargarlo con `--lora` estandar; debe operar solo sobre las filas de borrador.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-SoloSpec-Polish | Adaptador LoRA drafter SoloSpec | No disponible | No disponible | Apache 2.0 | Hugging Face, 397 descargas |
| oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-GGUF | Adaptador LoRA drafter SoloSpec original | No disponible | No disponible | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | Modelo base (transformer) | 30.000 millones | No disponible | Apache 2.0 | Hugging Face |

Los datos de contexto y numero exacto de parametros de los adaptadores no estan disponibles en la informacion proporcionada. El modelo comparativo SoloSpec de oneiron-dev es el punto de partida y sobre el que se miden las ganancias de velocidad del 7-18 %.

## Limitaciones y advertencias

- No mejora la calidad del polaco ni de ningun otro idioma: solo modifica la velocidad de decodificacion.
- Requiere un motor con soporte de SoloSpec de una pasada para Muse Glimmer. El unico motor probado es el port propio de Basalt; llama.cpp tiene una PR abierta sin validar.
- No debe fusionarse el adaptador en el modelo ni cargarse con `--lora` estandar; debe aplicarse unicamente sobre las filas de borrador.
- Los resultados provienen de conjuntos pequenos y ejecuciones unicas; diferencias de un 1-2 % son ruido. No se midio el muestreo a temperaturas altas.
- La tabla de pares y la cabeza entrenada solo las lee el port de Basalt.
- Con temperatura 0, la tabla de pares ralentiza codigo y JSON entre un 2 % y un 3 %, pese a acelerar ensayos.
- Los ficheros `.bin` requieren CPU adicional; su ganancia depende del tipo de texto.
- El adaptador es un derivado no oficial y no cuenta con el respaldo de Meta, NVIDIA ni oneiron-dev.
- Los metadatos del GGUF F16 se copiaron del original y siguen nombrando el checkpoint INT4 como base.
- Riesgo de alucinacion y sesgos: los del modelo base Muse Glimmer 1.5 30B, no documentados en la informacion proporcionada.
- El uso comercial esta permitido por la licencia Apache 2.0, pero requiere mantener los avisos correspondientes de las dependencias (incluido `NOTICE` de oneiron-dev).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/m4ck/Muse-Glimmer-1.5-30B-SoloSpec-Polish
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Adaptador original de oneiron-dev: https://huggingface.co/oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-GGUF
- Perfil de oneiron-dev: https://huggingface.co/oneiron-dev
- Metodo NVIDIA SoloSpec: https://github.com/NVlabs/SoloSpec
- Commit del port de Basalt: https://github.com/dmilewski/basalt/commit/83e0892918e85b3bcc3adb327b936bee02f721f1
- PR de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35316
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset Dolly 15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
