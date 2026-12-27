# kingjones777/DaisyRose-27B-SuperRoc-GGUF

## Resumen

DaisyRose-27B-SuperRoc-GGUF es una cuantizacion en formato GGUF del modelo RadixArk/DaisyRose-27B, publicada por el usuario kingjones777. Se trata de una conversion a ROCmFP4, un formato de 4 bits disenado especificamente para GPUs AMD, que promedia 4.48 bits por peso y ocupa 15.3 GB en disco. El modelo esta orientado a su ejecucion en chips Strix Halo de AMD (Ryzen AI Max+ 395, gfx1151) mediante el motor de inferencia Super Roc, aunque existe una compilacion de vista previa para otras arquitecturas RDNA 3, RDNA 3.5 y RDNA 4.

El modelo hereda la arquitectura del check point base DaisyRose-27B, del que no se dispone de informacion detallada de arquitectura ni de datos de entrenamiento en la documentacion proporcionada. La ficha del repositorio incluye metricas de rendimiento medidas en un Ryzen AI Max+ 395 con 128 GB de memoria: 574.8 tok/s de procesamiento de prompt y 24.81 tok/s de generacion en contexto de 1K, con soporte de decodificacion especulativa mediante el bloque MTP integrado.

Su relevancia actual radica en que demuestra un flujo de cuantizacion de precision reducida especifico para hardware AMD, con soporte de contexto de 128K tokens y un motor propio (Super Roc) que compite con las soluciones basadas en llama.cpp para este tipo de SoC con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base RadixArk/DaisyRose-27B; incluye bloque MTP para decodificacion especulativa) |
| Parametros totales | 27B (segun denominacion del modelo base; recuento sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | 131072 tokens (cargado en la medicion del autor) |
| Tipos de cuantizacion | ROCmFP4 (4.25 bits/peso), Q6_K (6.56 bits/peso), Q8_0 (8.5 bits/peso), FP32 para capas recurrentes y normas; media de 4.48 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo DaisyRose-27B-MTP-Q4_0-ROCmFP4-FAST-imatrix.gguf, 15.31 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base RadixArk/DaisyRose-27B en la documentacion proporcionada. La model card menciona la existencia de capas recurrentes, capas de atencion y capas feed-forward, lo que sugiere una arquitectura hibrida, pero este extremo no puede confirmarse con los datos aportados. El modelo incorpora un bloque MTP (multi-token prediction) que se conserva en la cuantizacion para habilitar decodificacion especulativa con un drafter interno.

En cuanto al proceso de cuantizacion, el autor aplica ROCmFP4 (4.25 bits por peso con un unico factor de escala por cada 32 pesos) a las capas feed-forward, atencion, recurrentes y la cabecera de draft integrada; Q6_K a la cabeza de salida y a la capa de embedding de entrada; y Q8_0 junto con FP32 a capas recurrentes y normas. El archivo se genero con una matriz de importancia (imatrix). Los datos de entrenamiento del modelo base, el numero de tokens, la composicion del dataset y si hubo RLHF o DPO no estan disponibles.

## Capacidades

- Generacion de texto conversacional en ingles, orientado a casos de uso tecnicos.
- Razonamiento multi-paso con modo de pensamiento (thinking) activable por peticion mediante chat_template_kwargs.enable_thinking; por defecto se ejecuta con el modo de pensamiento desactivado.
- Soporte de tool calling / function calling, medido en 7/8 llamadas correctas en modo requerido y 7/8 en modo automatico.
- Decodificacion especulativa mediante el bloque MTP integrado.
- Ventana de contexto de hasta 131072 tokens.
- Cache de prompt en conversaciones multi-turno (6961 de 6986 tokens reutilizados en el segundo turno segun la medicion publicada).
- No se documentan capacidades de vision, audio ni otros modalidades.

## Casos de uso

- Atencion al cliente automatizada: la ventana de 131072 tokens permite mantener conversaciones multi-turno con historial extenso sin truncar, y el soporte de tool calling habilita consultas a sistemas internos de CRM o ticketing.
- Asistencia de programacion en entornos locales de desarrollo: el modelo alcanza 40.5 tok/s en generacion de codigo medido con dos prompts, lo que lo hace viable para autocompletado y explicacion de codigo en estaciones de trabajo con GPU AMD Strix Halo.
- Despliegue en estaciones de trabajo con memoria unificada: al ocupar 15.31 GB en ROCmFP4, cabe en el espacio de memoria compartida de un Ryzen AI Max+ 395 con 128 GB, lo que permite servir inferencia local sin GPU dedicada.
- Extraccion estructurada con llamadas a funciones: los resultados de tool calling (7/8 en modo requerido y automatico) lo situan como candidato para agentes que invocan APIs declaradas.
- Procesamiento de documentos tecnicos extensos: el contexto de 128K y la perplexidad medida de 5.31 sobre un documento tecnico en ingles de 11K tokens (frente a 5.24 del Q4_K_M estandar del mismo modelo) indican una degradacion minima frente al cuantizado convencional.
- Agentes con razonamiento iterativo: el modo de pensamiento configurable por peticion permite activar cadenas de razonamiento solo en las consultas que lo requieren, manteniendo baja latencia en el resto.
- Integracion con Lemonade: la model card documenta comandos para servir el modelo a traves de Lemonade con backend ROCm, lo que facilita su uso como endpoint compatible con OpenAI en aplicaciones locales.

## Benchmarks y rendimiento

La model card no presenta resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los datos disponibles son mediciones de inferencia y perplexidad.

| Metrica | Valor |
|---|---|
| Perplexidad (documento tecnico en ingles de 11K tokens, contexto 4096) | 5.31 (Q4_K_M estandar del mismo modelo: 5.24) |
| Tiempo de carga | 18 s |
| Prompt tok/s (p1k) | 574.8 |
| Prompt tok/s (p8k) | 607.1 |
| Generacion tok/s (p1k) | 24.81 |
| Generacion tok/s (p8k) | 48.15 |
| Generacion de codigo tok/s | 40.5 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheados / prompt) | 6961 / 6986 |
| Contexto cargado | 131072 tokens |
| Drafter | mtp |

Medidas sobre un Ryzen AI Max+ 395 con 128 GB y Super Roc 0.20.0 (release candidate), peticiones en serie, fecha 2026-11-23. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 15.31 GB para el archivo GGUF completo en ROCmFP4; el modelo ha sido probado con 128 GB de memoria unificada en un Ryzen AI Max+ 395.
- GPU recomendadas: Ryzen AI Max+ 395 (gfx1151, Strix Halo), el chip para el que Super Roc esta optimizado.
- Otras arquitecturas soportadas en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). No hay velocidades publicadas para estos chips.
- Si la GPU tiene menos memoria que el modelo, algunas capas pueden mantenerse en memoria del sistema a menor velocidad.
- Opciones de despliegue: Super Roc (motor propio, con soporte de decodificacion especulativa MTP), Lemonade con backend ROCm configurado a traves de llamacpp.rocm_bin.
- Latencia y throughput estimados: segun medicion del autor, 574.8 tok/s de prompt en contexto 1K, 24.81 tok/s de generacion en 1K y 48.15 tok/s en contexto 8K, con 18 s de tiempo de carga. No hay datos de latencia para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DaisyRose-27B-SuperRoc-GGUF | 27B (sin verificar) | 131072 tokens | ROCmFP4 / Q6_K / Q8_0 | Apache 2.0 | Hugging Face, con Super Roc y Lemonade |
| DaisyRose-27B (modelo base, check point estandar) | 27B (sin verificar) | No disponible | No aplica (pesos completos) | No disponible | Hugging Face, RadixArk |
| Cuantizacion Q4_K_M estandar del mismo modelo | 27B (sin verificar) | No disponible | Q4_K_M | Apache 2.0 | No disponible en la informacion proporcionada |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La etiqueta de cantidad de parametros procede de la denominacion del modelo base y no ha sido verificada por el autor del repositorio.
- Hugging Face no reconoce los tipos de tensor ROCmFP4, por lo que la etiqueta automatica del repositorio puede indicar un numero de bits distinto del real (4.48 bits/peso medidos en el propio archivo).
- Las velocidades publicadas corresponden exclusivamente a Strix Halo (Ryzen AI Max+ 395); no hay datos para RDNA 3, RDNA 3.5 ni RDNA 4, y estas arquitecturas solo se soportan en modo vista previa.
- La perplexidad medida (5.31) es ligeramente superior a la del cuantizado Q4_K_M estandar (5.24), lo que indica una perdida minima pero existente de calidad.
- Los resultados de tool calling (7/8) muestran un tasa de fallo del 12,5 % en la prueba realizada, lo que exige validacion y reintentos en entornos de produccion.
- No hay informacion sobre los idiomas soportados oficialmente; la medicion de perplexidad se realizo sobre un documento en ingles, por lo que el comportamiento en castellano no esta verificado.
- No se han documentado sesgos del modelo base ni evaluaciones de seguridad.
- El modo de pensamiento esta desactivado por defecto en el comando de ejemplo; las aplicaciones deben habilitarlo por peticion cuando necesiten razonamiento extendido.
- La licencia Apache 2.0 del repositorio aplica a la cuantizacion; no se informa de la licencia del modelo base RadixArk/DaisyRose-27B, cuya comprobacion es imprescindible antes de un uso comercial en produccion.
- El software Super Roc dependiente de este formato es un proyecto independiente; la estabilidad en produccion de versiones candidatas (0.20.0 RC) no esta garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/DaisyRose-27B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Motor Super Roc: https://github.com/kingjones30/superroc
- Compilacion de vista previa para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Incidencia para reportar resultados en otras GPU: https://github.com/kingjones30/superroc/issues/4
- Formatos ROCmFPX: https://github.com/charlie12345/ROCmFPX
