# karwin7664/AX-Gemma-4-12B-it-FITQ

## Resumen

AX-Gemma-4-12B-it-FITQ es una distribucion de pesos GGUF cuantizados de forma nativa para el runtime AmpereXceed-Dense (`axd`), derivada directamente de `google/gemma-4-12B-it`, el modelo instructivo de 12B de la familia Gemma 4 de Google. Con 11.907.350.320 parametros en los metadatos del Hub y un repositorio de 14,2 GB, el modelo mantiene la arquitectura densa original de Gemma 4 mientras reduce el peso en disco a 5,73 GiB (FITQ_T4) o 7,12 GiB (FITQ_T5), lo que permite ejecutar el modelo completo en GPU de consumo con 12 GB de VRAM.

El paquete incluye ademas un drafter de decodificacion especulativa (DFlash, 5 capas, bloque 16, 358 MiB), tambien cuantizado en FITQ_T4, que se integra con el runtime para acelerar la generacion sin perdida de coherencia. El autor publica verificacion de integridad con `SHA256SUMS.txt` y resultados medidos en hardware real (V100 16GB) con hasta 277,06 tok/s en codigo y 74,32 tok/s en prosa en coreano.

Su relevancia actual es practica: demuestra un flujo de cuantizacion extremo (~4,13 bits por peso) acompanado de decodificacion especulativa que cabe en una sola GPU de consumo, algo relevante para despliegues locales y de bajo coste de un modelo de 12B con ventana de contexto declarada de 32 768 tokens en el ejemplo de arranque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de google/gemma-4-12B-it); cuantizacion nativa FITQ para el runtime amperexceed-dense |
| Parametros totales | 11.907.350.320 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32 768 tokens en el ejemplo de arranque del model card; longitud maxima oficial del modelo base no disponible |
| Tipos de cuantizacion | FITQ_T4 (~4,13 bpw, SQNR 21,59 dB) y FITQ_T5 (~5,13 bpw, SQNR 26,92 dB); drafter DFlash 5L B=16 en FITQ_T4 |
| Idiomas soportados | Verificado por el autor en ingles y coreano; lista oficial de idiomas del modelo base no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF cuantizado (FITQ) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 12B Instruct, un transformer denso de 11,9 mil millones de parametros. El autor declara una conversion directa desde los pesos oficiales de `google/gemma-4-12B-it` sin reentrenamiento ni destilacion, aplicando cuantizacion FITQ de dos niveles de precision (T4 y T5) con factor de bits por peso (~4,13 y ~5,13 bpw respectivamente) y calidad medida como SQNR (21,59 dB y 26,92 dB). No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO del modelo base, que son responsabilidad de Google.

La innovacion tecnica del paquete es la integracion de decodificacion especulativa mediante el drafter `z-lab/gemma4-12B-it-DFlash`, un modelo de 5 capas con bloque de 16 tokens, tambien cuantizado en FITQ_T4 y empaquetado en el repositorio. En las pruebas del autor sobre una V100 16GB se reportan factores de aceptacion E[tau] de 7,08 con codigo en ingles y de 1,90 con prosa en coreano, descritos como verificacion lossless. La cuantizacion nativa esta integrada al runtime `axd` con soporte CUDA, orientado a GPUs Ampere y superiores.

## Capacidades

- Generacion de texto e instrucciones en portugues mediante el runtime `axd` con CUDA.
- Generacion de codigo: el autor valida la suite `sparkDash EN Code` con 277,06 tok/s en V100.
- Decodificacion especulativa con un drafter DFlash incluido, configurable con `--drafter` y `--ctx`.
- Servidor HTTP local (`axd serve --port`) para exposicion de endpoints compatibles con el runtime.
- Generacion en ingles y coreano verificada en hardware real.
- Integridad criptografica verificable mediante `SHA256SUMS.txt`.
- Capacidades adicionales del modelo base (vision, audio, tool calling, agentes) no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de un LLM de 12B en GPU de consumo: con FITQ_T4 (5,73 GiB) y el drafter (358 MiB) el modelo cabe en una RTX 3060 de 12 GB o en una RTX 3090 de 24 GB, por lo que puede ejecutarse en estaciones de trabajo sin acelerador profesional. El autor declara fit de VRAM completa mas DFlash en ambos casos.
- Generacion de codigo asistida en local con baja latencia: con 277,06 tok/s en V100 16GB sobre la suite `sparkDash EN Code`, es adecuado para autocompletado y generacion de funciones en editores o pipelines internos sin salida a la nube.
- Servidor de inferencia en enclaves aislados: el arranque con `axd serve --ctx 32768 --port 8080` expone un endpoint HTTP con contexto de 32 768 tokens, apto para entornos sin conectividad externa y con requisitos de confidencialidad.
- Evaluacion de decodificacion especulativa en investigacion: el paquete incluye drafter y pesos en dos precisiones, permitiendo medir E[tau], throughput y perdida de calidad entre T4 y T5 en una misma GPU.
- Procesamiento de documentos largos en ingles: la ventana de 32 768 tokens habilita tareas de resumen, extraccion y pregunta-respuesta sobre contratos, articulos o informes completos en una sola pasada.
- Flujos en coreano para equipos hispanohablantes o internacionales: el autor verifica generacion coherente en prosa coreana (`sparkDash-KO Prose`, 74,32 tok/s), util para prototipos multilingues (adenido que la eficiencia especulativa en coreano es menor, E[tau]=1,90, por lo que el throughput cae respecto al ingles).
- Comparacion de cuantizaciones en produccion: la disponibilidad simultanea de T4 y T5 permite desplegar la variante de mayor fidelidad (SQNR 26,92 dB) o la mas compacta (SQNR 21,59 dB) segun presupuesto de VRAM y tolerancia a perdida.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son de throughput y aceptacion especulativa en hardware real (V100 16GB, best-of-3, temperatura 0.0):

| Configuracion | Suite | Temp | Throughput (tok/s) | E[tau] / Notas |
|---|---|---:|---:|---|
| V100 16GB · FITQ_T4 + DFlash | sparkDash EN Code | 0.0 | 277,06 | E[tau]=7,08, lossless |
| V100 16GB · FITQ_T4 + DFlash | sparkDash-KO Prose | 0.0 | 74,32 | E[tau]=1,90, lossless |

No se han publicado resultados de benchmarks de calidad estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los valores de SQNR por cuantizacion (21,59 dB para T4 y 26,92 dB para T5) son la unica metrica de fidelidad numerica ofrecida.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,73 GiB de pesos en FITQ_T4 mas 358 MiB del drafter (el autor indica ~597 MiB de VRAM total para el drafter con overhead); 7,12 GiB de pesos en FITQ_T5. El ejemplo de arranque usa `--ctx 32768`, por lo que hay que anadir la memoria de la cache KV, no cuantificada en la informacion disponible.
- GPU recomendadas segun el autor: RTX 3060 12GB y RTX 3090 24GB, donde declara fit en VRAM completa con DFlash; V100 16GB esta verificada con resultados medidos.
- Caben en GPU de consumo: si, FITQ_T4 en RTX 3060 12GB/3090 24GB y FITQ_T5 en 3090 24GB (el autor lista ambos modelos como aptos para las dos tarjetas).
- Opciones de despliegue: runtime `axd` (AmpereXceed-Dense) con soporte CUDA y servidor HTTP; compatibilidad con otros runtimes GGUF (llama.cpp, Ollama, vLLM, TGI) no disponible en la informacion proporcionada, ya que la cuantizacion FITQ es especifica del runtime.
- Latencia y throughput: 277,06 tok/s en codigo en ingles y 74,32 tok/s en prosa coreana sobre V100 16GB con FITQ_T4 + DFlash, temperatura 0.0. No se reportan latencias de primer token ni cifras para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Gemma-4-12B-it-FITQ | 11,9B | 32 768 (ejemplo de arranque) | 277,06 tok/s (EN Code, V100 16GB, especulativo), SQNR 21,59/26,92 dB | gemma | Hugging Face, GGUF, runtime `axd` |
| google/gemma-4-12B-it | 11,9B (base) | Longitud oficial no disponible | Benchmarks de calidad no disponibles en la informacion | gemma | Hugging Face (pesos originales) |
| z-lab/gemma4-12B-it-DFlash | No disponible | No disponible | Drafter especulativo 5L B=16 | gemma (presumiblemente, no confirmada) | Hugging Face |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la informacion proporcionada, por lo que no se puede cuantificar la perdida de calidad frente al modelo base en tareas estandar.

## Limitaciones y advertencias

- La cuantizacion FITQ (~4,13 y ~5,13 bpw) degrada la fidelidad numerica respecto a los pesos BF16 originales: SQNR 21,59 dB en T4 implica una perdida notable que puede afectar a tareas sensibles al razonamiento exacto, matematicas y adherencia a instrucciones.
- Los datos de calidad se limitan a dos suites internas (`sparkDash EN Code` y `sparkDash-KO Prose`) con temperatura 0.0 y best-of-3; no hay evaluacion en MMLU, HumanEval ni GSM8K, ni pruebas con temperaturas altas.
- El fichero GGUF usa cuantizacion FITQ disenada para el runtime `axd`; su portabilidad a llama.cpp, Ollama o vLLM no esta confirmada y podria no funcionar fuera de `axd`.
- El drafter especulativo solo aporta ganancia con E[tau] alto: en coreano la aceptacion cae a 1,90 y el throughput baja de 277 a 74 tok/s, por lo que el beneficio es muy dependiente del idioma y del dominio.
- El modelo base no especifica la lista oficial de idiomas en el model card; la unica verificacion es en ingles y coreano. El espanol no ha sido validado en la informacion disponible.
- Riesgo de alucinacion inherente a un LLM de 12B y potencialmente agravado por la cuantizacion agresiva; no se han publicado mediciones de tasa de alucinacion.
- La licencia Gemma (gemma) impone condiciones de uso: requiere aceptar los terminos de Google y contiene restricciones especificas de uso comercial y de redistribucion que deben revisarse antes de produccion.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base en el repositorio.
- El repositorio tiene 0 likes y 1572 descargas; su validacion externa es reducida y la integridad depende de verificar `SHA256SUMS.txt`.
- El autor indica que las pruebas se hicieron en V100 y el README recomienda Ampere (RTX 3060/3090); el soporte en otras GPU no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/AX-Gemma-4-12B-it-FITQ
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Drafter especulativo: https://huggingface.co/z-lab/gemma4-12B-it-DFlash
- Runtime AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
