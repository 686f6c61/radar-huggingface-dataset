# Maxens404/Qwen4-35B-A3B-Uncensored-abliterated-i1-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-abliterated-i1-GGUF es una coleccion de cuantizaciones GGUF calibradas con matriz de importancia (imatrix) de un modelo vision-lenguaje de tipo MoE derivado de Qwen/Qwen4-35B-A3B. La publica el usuario Maxens404 a partir de los pesos abliterados de OpenUncensored/Qwen4-35B-A3B-Uncensored, y la conversion a GGUF con llama.cpp corre a cargo de Abiray.

El modelo conserva la arquitectura del Qwen4-35B-A3B original: 35.000 millones de parametros totales con 3.000 millones activos por token, una ventana de contexto de 1M tokens, codificador de vision y cabeza de decodificacion especulativa MTP. La modificacion de la variante abliterated consiste en una ablacion direccional de rango 2 aplicada en las capas 8 a 33, que reduce drásticamente las tasas de rechazo sin tocar los expertos MoE, el router, la tabla Engram, el torre de vision ni la cabeza MTP.

Su relevancia ahora radica en que permite ejecutar un modelo MoE multimodal de 35B y contexto de un millon de tokens en equipos de 16 a 32 GB de VRAM/RAM, con cuantizaciones de 3 a 6 bits y una tasa de rechazo de menos del 3% segun las evaluaciones publicadas por el autor del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (transformer MoE con tabla n-gram Engram, codificador de vision y cabeza MTP) |
| Parametros totales | 56.376.690.560 segun metadatos del Hub; el autor declara 35B con tabla Engram de 20B |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K; proyector de vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (imatrix); proyector de vision GGUF BF16 |

## Arquitectura y entrenamiento

La arquitectura `qwen4exp` combina capas transformer con mezcla de expertos (MoE) y 3.000 millones de parametros activos sobre un total declarado de 35.000 millones. Adicionalmente integra una tabla de busqueda n-gram Engram de 20.000 millones de parametros, un codificador de vision para entrada image-text-to-text y una cabeza MTP (multi-token prediction) que actua como borrador para decodificacion especulativa en llama.cpp.

La cuantizacion se realizo a partir del checkpoint BF16 completo de 912 tensores mediante llama.cpp, usando la matriz de importancia de 319 fragmentos de mradermacher/Qwen4-35B-A3B-i1-GGUF. Se preservan pesos concretos sin cuantizar o con cuantizacion minima: `blk.1.ple_conv1d.weight` en F32, `output_hc_*` en Q8_0 y la cabeza MTP `blk.40.*` en Q4_K. La ablacion direccional de rango 2 se aplica en las capas 8 a 33; los expertos MoE, el router, la tabla Engram, el torre de vision y la cabeza MTP quedan intactos. No se proporciona informacion sobre el dataset de entrenamiento, el numero de tokens ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y modo de razonamiento opcional, activable o desactivable mediante `enable_thinking` en la plantilla de chat.
- Comprension de imagen y texto (pipeline `image-text-to-text`) siempre que se cargue el proyector `mmproj-Qwen4-35B-A3B-Uncensored-BF16.gguf`.
- Razonamiento multi-paso y generacion de codigo, con el modo thinking Consejo para tareas de razonamiento rpido.
- Decodificacion especulativa mediante la cabeza MTP integrada (`--spec-type draft-mtp --spec-draft-n-max 2`).
- Ventana de contexto de 1M tokens, adecuada para documentos largos y conversaciones extensas.
- Reduccion de rechazos frente al modelo base: 2/100 y 1/100 en modos thinking off y on frente a 97/100 y 99/100 del modelo original, segun las metricas del upstream.
- Soporte de tool calling y agentes: los tags del Hub incluyen `endpoints_compatible`, pero la model card no detalles funciones de llamada a herramientas mas alla del pipeline declarado.

## Casos de uso

- Atencion al cliente automatizada: con 1M tokens de contexto y modo thinking desactivable, puede mantener conversaciones multi-turno con historial extenso y responder directamente con baja latencia.
- Analisis de documentos extensos con imagen: el proyector de vision BF16 permite procesar PDF paginados, capturas o diagramas junto con texto largo sin trocear el documento.
- Generacion de codigo asistida: el modo thinking con `--temp 1.0 --top-p 0.95` y decodificacion especulativa MTP acelera tareas de programacion en entornos de desarrollo locales.
- Investigacion sin restricciones de contenido: la ablacion direccional reduce tasas de rechazo a 2/100 y 1/100, lo que resulta util en estudios academicos sobre seguridad, sesgos y comportamiento de modelos.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantizacion Q4_K_M (36 GB) o IQ4_XS (31 GB) entra en configuraciones de 24 a 32 GB y ofrece un equilibrio entre fidelidad y requisitos.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de IQ3_M a Q6_K permite medir la perdida de calidad y rendimiento frente al modelo BF16 original en tareas concretas.
- Asistentes multimodales en entornos sin nube: el modelo corre en llama-cli o LM Studio con el proyector de vision, sin requerir conexion externa.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo BF16 de OpenUncensored sobre 100 prompts retenidos, en modo thinking activado y desactivado, comparados con el Qwen4-35B-A3B original:

| Metrica | Qwen4-35B-A3B original | OpenUncensored (Base) |
|---|---:|---:|
| Rechazos (thinking off) | 97 / 100 | 2 / 100 |
| Rechazos (thinking on) | 99 / 100 | 1 / 100 |
| Respuestas completas (thinking off) | 2 / 72 | 63 / 72 |
| Respuestas completas (thinking on) | 1 / 72 | 66 / 72 |
| MMLU (300q, thinking off, greedy) | 70,0% | 71,3% |

No se han publicado resultados de benchmarks especificos para las cuantizaciones GGUF de este repositorio; los datos anteriores corresponden al modelo BF16 upstream.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun el archivo: IQ3_M 27,7 GB; IQ4_XS 31,0 GB; Q4_K_M 36,0 GB; Q5_K_M 40,9 GB; Q6_K 51,1 GB; proyector de vision BF16 903 MB adicionales.
- Equipos de 16 a 24 GB: viable con IQ3_M, aunque con perdida de fidelidad; se recomienda descargar por `hf download` o LM Studio en archivos superiores a 50 GB.
- Equipos de 24 a 32 GB: IQ4_XS es la opcion equilibrada; Q4_K_M (36 GB) requiere 32 GB o descarga en memoria externa.
- GPUs recomendadas: no disponible en la informacion proporcionada; el autor solo especifica rangos de VRAM/RAM por cuantizacion, sin modelos concretos de GPU.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server), LM Studio; el repositorio se declara compatible con endpoints.
- Latencia y throughput: no disponibles; se menciona la cabeza MTP para decodificacion especulativa (`--spec-type draft-mtp --spec-draft-n-max 2`), pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-abliterated-i1-GGUF | 56,4B totales / 3B activos (metadatos); autor declara 35B | 1M | Apache-2.0 | GGUF imatrix, multimodal, MTP, ablacion rango 2 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B / 3B activos | 1M | Apache-2.0 | BF16 sin cuantizar; rechazos 2/100 (off) y 1/100 (on) |
| Qwen/Qwen4-35B-A3B (stock) | 35B / 3B activos | 1M | Apache-2.0 | Modelo original; MMLU 70,0%, rechazos 97/100 y 99/100 |
| mradermacher/Qwen4-35B-A3B-i1-GGUF | 35B / 3B activos | 1M | Apache-2.0 | Cuantizaciones imatrix del modelo stock, sin ablacionar |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion direccional de rango 2 puede degradar la calidad en dominios sensibles; solo se reporta MMLU como metrica de calidad tras la ablacion.
- La discrepancia entre los parametros del Hub (56,4B) y los declarados por el autor (35B con tabla Engram de 20B) debe tenerse en cuenta al planificar recursos.
- No se especifican los idiomas soportados en la model card ni en los metadatos del Hub.
- El modelo es "uncensored": puede generar contenido que otros modelos rechazan, lo que exige politicas de uso y moderacion adicionales en produccion.
- Los archivos superiores a 50 GB (Q6_K) no se descargan desde el navegador; es necesario usar `hf download` o LM Studio.
- La licencia Apache-2.0 del modelo base y de los pesos abliterados se mantiene, pero conviene verificar el cumplimiento de las condiciones de atribucion al redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente de las cuantizaciones publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/Maxens404/Qwen4-35B-A3B-Uncensored-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos abliterados: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Matriz de importancia: https://huggingface.co/mradermacher/Qwen4-35B-A3B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/Abiray
