# kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-imatrix-GGUF

## Resumen

Repositorio de cuantizacion GGUF en formato ROCmFP4 del modelo Qwen3.8-Flash-Next, publicado por el usuario kingjones777. No se trata de un modelo entrenado desde cero, sino de una receta de cuantizacion especifica (STRIX_LEAN con calibracion por matriz de importancia, imatrix) aplicada sobre los pesos de una variante "uncensored" del modelo base Qwen/Qwen3.8-Flash-Next, con el objetivo de ejecutarlo en GPUs AMD integradas del chip Ryzen AI Max+ 395 (arquitectura gfx1151, Strix Halo).

La relevancia de este artefacto es de nicho pero muy concreta: permite cargar un modelo de gran tamano en un equipo con 128 GiB de memoria unificada usando tipos de tensor ROCmFP4 y la arquitectura `qwen4exp`, algo que el `llama.cpp` estandar no soporta. Requiere un fork especifico del runtime (ROCmFPX / Super Roc) y la aplicacion de parches antes de compilar.

El repositorio ocupa 212,8 GB y esta dividido en shards; la model card reporta mediciones de rendimiento en hardware Strix Halo, asi como una variante posterior con tensores hibridos (hcq8, ssmf32) que mejora la perplejidad un 3,4 % respecto a la version base del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (familia Qwen3.8-Flash-Next; incluye tensores SSM y cabezal de prediccion multi-token, segun la model card) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado y no debe inferirse del tamano de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como limite oficial; la model card muestra mediciones con prompts de hasta 26.849 tokens y un ejemplo de ejecucion con `--context 32768` |
| Tipos de cuantizacion | ROCmFP4 (tipos de tensor 100 y 101), Q8_0, F32; receta STRIX_LEAN con imatrix; variante hibrida con `hc_attn`/`hc_ffn` en Q8_0 y `hc` inject, `ssm_alpha`/`ssm_beta` en F32 |
| Idiomas soportados | no disponible |
| Licencia | `qwen-community-1.0` (etiqueta `license: other`) |
| Formato de pesos | GGUF (multishard, shards de hasta 40 GiB) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-Flash-Next, y sobre el se aplica una variante "uncensored" (orcarouter/Qwen3.8-Flash-Next-Uncensored) que despues se cuantiza. La model card menciona explicitamente la arquitectura `qwen4exp` y la presencia de tensores `ssm_alpha`/`ssm_beta`, lo que indica componentes de tipo state-space (SSM) junto con atencion, ademas de un cabezal de prediccion multi-token (MTP) que se usa para decodificacion especulativa con `--spec-type draft-mtp`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable de este repositorio no esta en el entrenamiento sino en la cuantizacion: una receta STRIX_LEAN calibrada con matriz de importancia (imatrix) que asigna mas bits a los tensores mas sensibles, mas una variante que injerta tensores concretos desde el fichero UD-Q4_K_XL de Unsloth (194 tensores `hc_attn`/`hc_ffn` down y up en Q8_0, y los tensores `hc` inject junto con `ssm_alpha`/`ssm_beta` en F32). El resultado son 266 tensores de tipo 101, 60 de tipo 100, 194 en Q8_0 y 252 en F32, frente a los 628 de tipo 101 de la version base.

## Capacidades

- Generacion de texto en un pipeline `text-generation`.
- Decodificacion especulativa mediante cabezal MTP (`--spec-type draft-mtp`, `--draft-tokens 3`); la model card reporta 1048 tokens aceptados de 1407 propuestos en seis prompts de codigo.
- Soporte de tool calling: la model card reporta 7/7 llamadas correctas con `tool_choice` en modo `required` y 6/7 en modo `auto`.
- Modo de razonamiento configurable mediante etiquetas think y el parametro `--reasoning-effort low`.
- Generacion de codigo: se reportan mediciones especificas de velocidad en generacion de codigo (65,8 tok/s de media).
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Inferencia local en equipos con Ryzen AI Max+ 395 (128 GiB de memoria unificada): es el escenario principal para el que se construye la receta, ya que el modelo se disena para caber y ejecutarse en la GPU integrada gfx1151 con tipos ROCmFP4.
- Asistente de programacion en local: con 65,8 tok/s de media en generacion de codigo y soporte de tool calling (7/7 en modo `required`), puede integrarse en flujos de autocompletado o revision de codigo sin salida a la nube.
- Automatizacion de agentes con llamadas a herramientas: el soporte de `tool_choice` y la decodificacion especulativa permiten cadenas de varios pasos con latencia reducida.
- Procesamiento de documentos largos: la model card mide prompts de hasta 26.849 tokens con procesamiento de prompt de 1753,9 tok/s, adecuado para resumen o extraccion sobre contextos extensos.
- Investigacion sobre cuantizacion de baja precision: el repositorio documenta de forma detallada la receta imatrix, los tipos de tensor resultantes y las comparativas de perplejidad, lo que lo convierte en material de referencia para estudiar FP4 en GPUs AMD.
- Evaluacion de modelos sin censura en entornos controlados: la variante uncensored permite estudiar el comportamiento del modelo base con menos rechazos, siempre dentro de un marco de investigacion.
- Servidor de inferencia local con `llama-server`: la model card proporciona la linea de compilacion del fork ROCmFPX y el comando de arranque con contexto de 32.768 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos disponibles son mediciones de rendimiento y calidad del propio autor en hardware Strix Halo:

| Medicion | Resultado |
|---|---|
| Procesamiento de prompt, 1.594 tokens | 1587,4 tok/s |
| Generacion tras ese prompt (hasta 256 tokens) | 64,1 tok/s |
| Procesamiento de prompt, 13.412 tokens | 1734,8 tok/s |
| Generacion tras ese prompt | 56,7 tok/s |
| Procesamiento de prompt, 26.849 tokens | 1753,9 tok/s |
| Generacion tras ese prompt | 58,0 tok/s |
| Generacion de codigo, 6 prompts, media (rango) | 65,8 tok/s (62,6-70,0) |
| Tokens draft aceptados | 1048/1407 |
| Tool calls correctas, `required` / `auto` | 7/7 / 6/7 |
| Perplejidad, corpus de 6K tokens (contexto 4096), shards hcq8-ssmf32 | 5,97374 |
| Perplejidad, misma prueba, ficheros imatrix STRIX_LEAN base | 6,18385 |

Mediciones adicionales citadas en la model card: 2.171 tok/s de procesamiento de prompt sobre un prompt de 8.192 tokens (release 0.22.8, benchmark del motor) y 86,5 tok/s de generacion en Lemonade (Super Roc 0.26.6, mediana de tres primeras peticiones sin cache de prompt), con ROCm 7.13. Con ROCm 10.2 el procesamiento de prompt cae aproximadamente un 8 % (1.909 frente a 2.062 tok/s).

## Requisitos de hardware

- VRAM/memoria: no disponible como cifra oficial. El repositorio ocupa 212,8 GB en disco y la model card indica que la ejecucion se ha medido en un Ryzen AI Max+ 395 con 128 GB de memoria unificada; en GPUs con menos memoria parte de las capas puede residir en memoria del sistema a menor velocidad.
- GPU objetivo: AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151, Strix Halo).
- Otras GPUs AMD en modo preview: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), mediante la release AMD Preview 1 de Super Roc. Sin velocidades publicadas.
- GPU NVIDIA: no disponible; los tipos de tensor ROCmFP4 requieren el fork ROCmFPX y no se menciona soporte CUDA.
- Despliegue: obligatorio el fork ROCmFPX (`kingjones30/ROCmFPX`, derivado de `charlie12345/ROCmFPX`) o Super Roc (`kingjones30/superroc`). El `llama.cpp` estandar no carga estos ficheros. Compilacion con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`.
- Parches obligatorios antes de compilar: `qwen4exp-qsa-checkpoint-fix.patch` siempre, y `qwen4exp-mtp-graph-fork.patch` si se quiere `--spec-type draft-mtp`.
- Latencia y throughput: ver la tabla de benchmarks. El procesamiento de prompt se situa entre 1.587 y 2.171 tok/s y la generacion entre 56,7 y 86,5 tok/s segun el escenario.
- Version de ROCm recomendada: 7.13 (con 10.2 el procesamiento de prompt baja alrededor de un 8 %).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este repositorio (Qwen3.8-Flash-Next-Uncensored ROCmFP4 STRIX_LEAN imatrix) | no disponible | no disponible (medido hasta 26.849 tokens) | GGUF ROCmFP4/Q8_0/F32 | qwen-community-1.0 | Requiere fork ROCmFPX; orientado a gfx1151 |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | qwen-community-1.0 | Modelo original sin cuantizar ni modificar |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | no disponible | Variante uncensored sobre la que se aplica la cuantizacion |
| Ficheros UD-Q4_K_XL de Unsloth (mencionados como origen de los tensores injertados) | no disponible | no disponible | GGUF Q4_K_XL | no disponible | Usados como fuente de los tensores Q8_0 y F32 |

No se dispone de datos de parametros, contexto ni benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- El modelo no carga en `llama.cpp` estandar: requiere compilar el fork ROCmFPX con soporte de `qwen4exp` y de los tipos ROCmFP4, y aplicar los parches indicados antes de `cmake`.
- El recuento de parametros no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- La variante "uncensored" reduce los rechazos del modelo base, lo que implica un mayor riesgo de generar contenido inapropiado o danino; debe usarse en contextos de investigacion controlados.
- Licencia `qwen-community-1.0` (etiqueta `license: other`): las condiciones de uso comercial deben revisarse en el texto de la licencia, no disponible en la informacion proporcionada.
- Los idiomas soportados no estan documentados.
- Los datos de rendimiento proceden de un unico entorno (Ryzen AI Max+ 395, 128 GB) y de mediciones del propio autor; no hay verificacion independiente.
- El rendimiento depende de la version de ROCm: con 10.2 el procesamiento de prompt cae aproximadamente un 8 % respecto a 7.13.
- En GPUs AMD distintas de gfx1151 el soporte es de tipo preview y no hay velocidades publicadas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad o tasas de alucinacion.
- El repositorio pesa 212,8 GB y esta dividido en shards de hasta 40 GiB, lo que exige espacio en disco y verificacion de integridad al descargar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-imatrix-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Fork de runtime ROCmFPX (kingjones30): https://github.com/kingjones30/ROCmFPX
- Fork original ROCmFPX (charlie12345): https://github.com/charlie12345/ROCmFPX
- Super Roc: https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reporte de resultados en otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Video de demostracion: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-imatrix-GGUF/resolve/main/media/qwen3.8-flash-next.mp4
