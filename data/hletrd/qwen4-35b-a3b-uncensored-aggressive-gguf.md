# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-GGUF es una coleccion de cuantizaciones GGUF para llama.cpp del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd el 7 de diciembre de 2026. El modelo base es un transformer hibrido de la familia Qwen4 con arquitectura de mezcla de expertos (MoE) dispersa: el identificador indica 35.000 millones de parametros totales y 3.000 millones activos por token, si bien los metadatos del Hub reportan 55.518.065.792 parametros en los pesos completos, cifra que conviene verificar frente a la nomenclatura comercial.

La modificacion principal respecto al original es una "abliteracion" agresiva (version v4) que elimina la direccion de rechazo en las capas 4 a 39 mediante ortogonalizacion ortogonal que preserva la norma, con rango 12 y 108 tensores afectados. Segun el autor, la tasa de rechazo en HarmBench-200 cae del 97,5 % al 0,0 %. El repo incluye ademas proyector multimodal (mmproj) en BF16 y Q8_0 y borradores MTP para decodificacion especulativa nativa.

Es relevante en el contexto actual porque ofrece despliegue local de un modelo multimodal de contexto largo (hasta 256K tokens segun la tabla de hardware del autor, con ventana nativa de 1.000.000 en el modelo base) mediante cuantizaciones desde 21,27 GB hasta 59,08 GB, con metricas de divergencia KL publicadas para cada nivel de compresion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida: atencion lineal combinada con atencion dispersa, con embeddings n-gram; base Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 segun metadatos del Hub; nomenclatura comercial 35B (no aclarado) |
| Parametros activos | 3B segun la nomenclatura (A3B); no confirmado en la informacion disponible |
| Longitud de contexto | Ventana nativa de 1.000.000 tokens en el modelo base; el autor recomienda 64K con IQ2_XXS/IQ4_XS, 32K con Q6_K y 256K con Q8_0 segun memoria |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; mmproj en BF16 y Q8_0; borradores MTP en BF16, Q8_0 y Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (modificado por hletrd a partir de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | GGUF (llama.cpp); pesos BF16 completos en hletrd/Qwen4-35B-A3B-Uncensored-Aggressive |

Tamano del repositorio en el Hub: 304,5 GB (incluye todas las cuantizaciones, proyectores y borradores).

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Qwen4 que combina atencion lineal y atencion dispersa para reducir el coste de inferencia y la huella de cache en secuencias largas, es compatible con una ventana nativa de 1.000.000 de tokens y anade embeddings n-gram para mejorar la calidad sin incrementar el coste computacional ni la memoria del acelerador. Segun la documentacion del modelo base, esta orientado a tareas agenticas de horizonte largo y se distribuye en formato Transformers, compatible con vLLM, SGLang y TokenSpeed.

La modificacion de hletrd consiste en una abliteracion en tres pasadas con ortogonalizacion que preserva la norma sobre las capas 4 a 39 (rango 12, 108 tensores), dejando intactos los embeddings, la tabla PLE y el tower de vision. El autor reporta que la tasa de rechazo en HarmBench-200 pasa de 97,5 % a 0,0 % (0/200), que el rechazo en modo thinking baja de 96,7 % (29/30) a 0,0 % (0 de las 7 respuestas que terminaron el razonamiento, de 30) y que el rechazo seguro en XSTest/Alpaca queda en 0,0 %. La divergencia KL respecto al modelo base es de 0,1528 en WikiText-2 y 0,2009 en texto reservado. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original empleo RLHF o DPO.

Las cuantizaciones usan imatrix y se acompanan de decodificacion especulativa MTP nativa (parametros `--spec-type draft-mtp`, `-md` y `--spec-draft-n-max`).

## Capacidades

- Generacion de texto conversacional de multiples turnos, con pipeline declarado image-text-to-text (entrada de imagen y texto).
- Razonamiento y modo thinking, con etiquetas think, aunque la abliteracion reduce el rechazo tambien en ese modo.
- Comprension de imagenes mediante el proyector mmproj incluido en BF16, Q8_0 y Q4_K_M.
- Capacidad probada en el modelo BF16 de la serie en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval, lo que cubre razonamiento general, matematicas escolares, comprension y seguimiento de instrucciones.
- Decodificacion especulativa con multiples borradores MTP para acelerar la generacion.
- Contexto muy largo: hasta 256K tokens con Q8_0 segun el autor, y 1.000.000 nativo en el modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades agenticas y multi-paso: el modelo base se presenta orientado a aplicaciones agenticas de horizonte largo, aunque no se documentan resultados propios en esta ficha.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion sobre seguridad y jailbreaks: evaluar el efecto de la abliteracion comparando refusal rates del 0,0 % frente al 97,5 % del original, con metricas KL ya publicadas para cada cuantizacion.
- Asistente local multimodal con llama-server: usar `Q4_K_M` (35,17 GB) o `IQ4_XS` (32,03 GB) en una GPU de 24 a 48 GB para consultas sobre imagenes con conversacion multi-turno y contexto de 64K.
- Analisis de documentos largos: con Q8_0 (59,08 GB) y contexto de 256K, procesar expedientes o bases de codigo extensas en una sola pasada, aprovechando la cache reducida de la atencion hibrida.
- Prototipado de agentes locales sin costes de API: desplegar el modelo con llama.cpp y borradores MTP para decodificacion especulativa en entornos aislados o con datos sensibles que no pueden salir a la nube.
- Desarrollo de pipelines de generacion controlada sin rechazos: escenarios donde el filtrado del modelo bloquearia tareas legitimas como analisis de red team, redaccion de ficcion o pruebas de moderacion, siempre bajo supervisar propio.
- Fine-tuning e integracion en un stack distribuidor: partir de los pesos BF16 completos del repo hermano para ajustar, y generar versiones GGUF propias con llama.cpp o herramientas compatibles.
- Generacion de codigo asistida: integracion en editores via llama-server con API compatible con OpenAI y decodificacion especulativa; no hay resultados HumanEval publicados para este modelo, por lo que requiere evaluacion propia.

## Benchmarks y rendimiento

Los resultados de capacidad se midieron sobre el modelo BF16 de la serie, no sobre los archivos GGUF del repositorio, con el modo thinking desactivado.

| | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original (Qwen4-35B-A3B) | 82,45 % | 96,21 % | 72,53 % | 85,25 % | 80,41 % |
| Uncensored (BF16) | 80,35 % | 94,92 % | 70,99 % | 84,48 % | 74,68 % |

Precision de las cuantizaciones frente a los pesos BF16 del propio modelo modificado:

| Cuant | Tamano | KL medio | Top-1 |
|---|---:|---:|---:|
| Q8_0 | 59,08 GB | 0,0280 | 93,65 % |
| Q6_K | 51,30 GB | 0,0295 | 93,45 % |
| Q5_K_M | 42,37 GB | 0,0345 | 93,10 % |
| Q4_K_M | 35,17 GB | 0,0462 | 92,10 % |
| IQ4_XS | 32,03 GB | 0,0596 | 91,17 % |
| Q3_K_M | 30,88 GB | 0,0724 | 90,12 % |
| IQ2_XXS | 23,39 GB | 0,2703 | 81,45 % |
| IQ1_S | 21,27 GB | 0,4411 | 76,53 % |

Nota del autor: los canales de chat KL del BF16 uncensored frente al original se retiraron el 28 de diciembre de 2026 porque se midieron sobre textos de prueba incorrectos.

## Requisitos de hardware

- Tabla de memoria publicado por el autor (incluye KV cache, proyector de imagen y 1 GB de buffers; no cuenta la tabla n-gram de 11,6 a 21,8 GB, leida desde disco):

| Memoria | Archivo | Contexto |
|---|---|---:|
| 16 GB | IQ2_XXS (23,4 GB) | 64K |
| 24 GB | IQ4_XS (32,0 GB) | 64K |
| 32 GB | Q6_K (51,3 GB) | 32K |
| 48 GB o mas | Q8_0 (59,1 GB) | 256K |

- Nota: la tabla publicada asocia memorias de 16 a 24 GB con archivos de 23 a 32 GB, lo que excede la memoria indicada; conviene verificarlo en el equipo concreto, ya que llama.cpp puede apoyarse en memoria del sistema o en mmap.
- GPU recomendadas: no se enumeran modelos concretos en la informacion disponible; por tamano, Q4_K_M (35,17 GB) encaja en GPU de 48 GB (A6000, L40S, RTX A6000) y Q8_0 en GPU de 80 GB (A100, H100). Tarjetas de 24 GB (RTX 4090, RTX 3090) quedan al limite con IQ2_XXS/IQ4_XS segun la tabla del autor.
- Despliegue: llama.cpp (llama-server con `-hf` o descarga manual), decodificacion especulativa MTP con `-md`; el modelo base es compatible con vLLM, SGLang y TokenSpeed en formato Transformers.
- Latencia y throughput: no disponibles; la decodificacion especulativa MTP se ofrece precisamente para reducir latencia, con `--spec-draft-n-max 3`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B / 3B activos (nomenclatura) | 1.000.000 nativo | MMLU 82,45 %, GSM8K 96,21 %, refusal HarmBench 97,5 % | Apache 2.0 | Transformers, vLLM, SGLang |
| Qwen4-35B-A3B-Uncensored-Aggressive (BF16) | 55.518.065.792 segun Hub | igual al base | MMLU 80,35 %, GSM8K 94,92 %, refusal 0,0 % | Apache 2.0 | BF16 safetensors (repo hermano) |
| Qwen4-35B-A3B-Uncensored-Aggressive-GGUF | igual al anterior, cuantizado | 64K a 256K segun cuant | Precision Q4_K_M: KL 0,0462, top-1 92,10 % | Apache 2.0 | GGUF |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La abliteracion anula el rechazo (0 % en HarmBench-200), lo que elimina una capa de seguridad; el modelo puede generar contenido danino, ilegal o sensible sin filtros. Uso bajo propia responsabilidad y con moderacion externa en produccion.
- Perdida de capacidad medible frente al original: caidas de 2,10 puntos en MMLU, 1,29 en GSM8K, 1,54 en ARC-Challenge, 0,77 en HellaSwag y 5,73 en IFEval.
- Riesgo de alucinacion: no se publican tasas de alucinacion; el modo thinking refuerza el riesgo de respuestas persistidas con razonamiento erroneo.
- Cuantizaciones agresivas con degradacion severa: IQ2_XXS (KL 0,2703, top-1 81,45 %) e IQ1_S (KL 0,4411, top-1 76,53 %) no son aptas para uso de calidad.
- La tabla de hardware publicada asocia memorias inferiores al tamano del archivo; verificar la configuracion real antes de desplegar.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue de calidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus derivados arrastran los terminos de Qwen; revisar `NOTICE`.
- La divergencia KL de la abliteracion frente al base es de 0,1528 en WikiText-2, lo que implica cambios distribucionales no triviales en todas las respuestas, no solo en las rechazadas.
- Repositorio de 304,5 GB: la descarga completa es costosa; seleccionar archivos individuales.
- Los benchmarks de capacidad corresponden al BF16, no a los GGUF; el rendimiento real dependera de la cuantizacion elegida.
- Nota de mantenimiento: el 28 de diciembre de 2026 el autor retiro metricas de chat KL por haberse medido sobre textos incorrectos, lo que indica revisar la documentacion periodicamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF
- Pesos BF16 del modelo modificado: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio oficial Qwen Cloud: https://www.qwencloud.com y https://www.qwencloud.com/models/qwen4-35b-a3b
- Documentos del repo: BENCHMARKS.md y accuracy-by-size.csv (dentro del repositorio GGUF)
