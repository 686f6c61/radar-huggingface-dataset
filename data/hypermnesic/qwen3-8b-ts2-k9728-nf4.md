# hypermnesic/Qwen3-8B-TS2-K9728-NF4

## Resumen

Qwen3-8B-TS2-K9728-NF4 es una variante podada y cuantizada del modelo Qwen/Qwen3-8B, desarrollada por el usuario hypermnesic. Combina una poda estructurada de anchura guiada por uso (denominada TS2) sobre las capas MLP con una cuantizacion de 4 bits NF4 con doble cuantizacion y tipo de computo bfloat16. El resultado es un checkpoint de aproximadamente 5,5 GB en formato safetensors y libreria transformers, pensado para despliegue local en GPUs consumer con 8 GB de VRAM.

El objetivo de esta variante no es superar la calidad del modelo base, sino encajar en umbrales de memoria ajustados: al eliminar un 20,8 % de las unidades MLP antes de cuantizar a 4 bits, se libera espacio para la cache KV y para pasajes recuperados en pipelines RAG sin tener que bajar a cuantizacion de 3 bits. Ademas, la anchura resultante se alinea a un multiplo de 128 (9.728 unidades de las 12.288 originales en 36 capas) para evitar kernels GEMM de 4 bits lentos.

La relevancia practica del modelo radica en esa combinacion de tecnicas para hardware restringido. La model card advierte de que el checkpoint base no esta afinado para dialogo, y no se han publicado mediciones propias de calidad (NLL) ni de VRAM para esta exportacion concreta, solo las de los experimentos de referencia que motivaron la alineacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-8B; MLP podado por anchura (TS2) y cuantizado a 4 bits NF4 con doble cuantizacion |
| Parametros totales | No disponible (recuento sin verificar; tamanos de repo 5,5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits NF4 con doble cuantizacion (bitsandbytes), computo en bfloat16 |
| Idiomas soportados | Frances (fr) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales de la model card: 20,8 % de unidades MLP eliminadas (9.728 de 12.288 conservadas en 36 capas), K alineada a multiplo de 128, cuantizacion exponencial exponente 2 por defecto de bitsandbytes (`bnb_4bit_quant_type="nf4"`, `bnb_4bit_compute_dtype=bfloat16`), y 48 secuencias de validacion frente a 72 de calibracion en las mediciones de referencia en RTX 5080.

## Arquitectura y entrenamiento

El modelo hereda el transformer Qwen3-8B como base y aplica una poda estructurada de anchura en las capas MLP: se retiran 2.560 unidades por capa (un 20,8 %) repartidas en las 36 capas, dejando 9.728 unidades. La seleccion de unidades se guia por uso (usage-guided, segun el autor) y la anchura final se alinea a 128 para que los kernels de GEMM en 4 bits funcionen sin caer a implementaciones fallback mas lentas. No hay informacion sobre el conjunto de calibracion para la poda, cuantas secuencias se usaron, ni si se aplico algun reentrenamiento posterior a la poda.

Tras la poda, los pesos se cuantizan a 4 bits NF4 con doble cuantizacion de bitsandbytes y computo en bfloat16. No se describe ninguna fase adicional de optimizacion (RLHF, DPO o similar) ni cambios en el mecanismo de atencion, en la rope, en la longitud de contexto o en el tokenizador respecto al modelo base Qwen3-8B. La model card indica explicitamente que el checkpoint base no esta afinado para dialogo, de modo que el modelo puede necesitar mensajes con formato de instructivo o ajuste posterior para conversacion.

Las mediciones de referencia que el autor ofrece (no re-medidas para esta exportacion) son: NF4 directo sobre Qwen3-8B reserva 6,08 GB con NLL 3,0957 y KL 0,1273; una sonda previa sin alinear con K=9.830 reservaba 5,54 GB con NLL 3,1384 y KL 0,2939.

## Capacidades

- Generacion de texto autoregresiva en ingles y frances (idiomas declarados en los metadatos).
- Capacidades heredadas del modelo base Qwen3-8B; no estan detalladas en la informacion disponible (no se documentan tool calling, modo razonamiento ni multi-step reasoning en la model card).
- La cuantizacion NF4 con doble cuantizacion permite inferencia en 4 bits (tipicamente usada para generacion).
- El autor indica que el base no esta afinado para dialogo; la generacion conversacional depende del prompting o de ajuste posterior.
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- RAG local en GPU de 8 GB: el proposito declarado del modelo es liberar VRAM para la cache KV y para pasajes recuperados, manteniendo la cuantizacion en 4 bits; se usaria como generador de respuestas en un pipeline de recuperacion en local.unico eslabon es la generacion final.
- Servidor de generacion en tarjeta consumer de gama media (por ejemplo, una RTX 5080, sobre la que se hicieron las mediciones): el encaje de 5,5-6 GB deja margen para batching y cache KV en despliegue local.
- Pruebas y evaluacion de la propia poda: investigadores que quieran reproducir la alinea de K a multiplo de 128 y el impacto en NLL/KL frente a NF4 directo.
- Asistencia de generacion en frances e ingles fuera de entornos con GPU de centro de datos, por ejemplo portatiles con GPU dedicada.
- Traduccion o generacion de texto entre frances e ingles en local, dentro de los idiomas declarados.
- Prototipado de aplicaciones con transformers y bitsandbytes, aunque el modelo no este afinado para dialogo y requiera formateo de prompts.
- Uso como punto de partida para ajuste fino de bajo rango (LoRA) sobre el checkpoint cuantizado o des-cuantizado, no documentado por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye NLL y KL de mediciones de referencia en RTX 5080 (ver seccion de arquitectura), no medidas para la exportacion concreta de este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta reserva de 6,08 GB para NF4 directo sobre Qwen3-8B y 5,54 GB para una sonda con K=9.830; este checkpoint (K=9.728) no fue re-medido. El tamano del repo es de 5,5 GB.
- GPU recomendadas: RTX 5080 (usada en las mediciones de referencia), tarjetas con 8 GB de VRAM como Unidades de prueba; no se documentan A100/H100.
- Cabe en GPU consumer: si, el aviso lo situa como exportacion para umbrales de 6,2 a 6,8 GB libres en una GPU de 8 GB.
- Opciones de despliegue: transformers con bitsandbytes (libreria declarada) y text-generation-inference segun los tags; no se documenta soporte GGUF/no hay archivos GGUF en la informacion disponible.
- Latencia y throughput: no disponibles; el autor solo menciona evitar kernels GEMM 4-bit lentos mediante la alinea de K a 128.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-TS2-K9728-NF4 (este) | Recuento no verificado; 20,8 % MLP podado y 4-bit NF4 | No disponible | NLL/KL no propias; referencia de 3,0957 y 0,1273 para NF4 directo | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-8B (base) | 8B nominales segun nombre del repositorio | No disponible en esta ficha | No disponible en la informacion | Apache-2.0 | Repositorio publico de Qwen |
| NF4 directo sobre Qwen3-8B (mencionado en la model card) | 8B nominales | No disponible | NLL 3,0957 y KL 0,1273 en RTX 5080 (6,08 GB) | Apache-2.0 | No es un repositorio de esta ficha |

No hay otros modelos comparables (p.ej. otras variantes podadas de Qwen3-8B) documentados en la informacion proporcionada.

## Limitaciones y advertencias

- El base checkpoint no esta afinado para dialogo; falta de instructivo y el tono conversacional dependen del formateo de entrada.
- La poda del 20,8 % de las unidades MLP introduce una degradacion de calidad no cuantificada para esta exportacion concreta.
- La alinea de K a 128 es un compromiso de memoria y velocidad frente a la calidad; el autor no da NLL para este checkpoint.
- La cuantizacion a 4 bits introduce error adicional (la model card reporta KL 0,127 para NF4 directo, pero no para la version podada).
- Sesgos conocidos: no se documentan en la informacion; heredan los del modelo base, que tampoco estan detallados aquí.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas limitados a frances e ingles.
- La licencia Apache-2.0 permite uso comercial con atribucion y aviso de cambios; los pesos estan modificados, y la model card pide referenciar la procedencia.
- El repositorio tiene 0 descargas y 0 likes, sin verificacion ni mediciones propias; el recuento de parametros no esta verificado y no debe inferirse el peso ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/hypermnesic/Qwen3-8B-TS2-K9728-NF4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Mas informacion del autor: https://hypermnesic.ai
