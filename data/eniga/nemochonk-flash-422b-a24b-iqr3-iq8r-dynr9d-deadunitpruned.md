# eniga/NemoChonk-Flash-422B-A24B-IQR3-IQ8R-DynR9D-DeadUnitPruned

## Resumen

NemoChonk Flash 422B-A24B (variante IQR3-IQ8R-DynR9D-DeadUnitPruned), publicado por el usuario eniga, es una recreación cuantizada del modelo de mezcla de expertos mistralai/NemoChonk-Flash-422B-A24B-Preview, pensada para servirse en dos GPU de 32 GB de VRAM y 128 GB de RAM con el motor Radiance. El fichero de pesos ocupa 150,10 GiB dentro de un contenedor `.rad` y aplica una cuantización mixta: expertos en 3 bits sobre formato IQR-V4 trellis y "trunk" (atención, expertos compartidos y cabeza de salida) en int8 tras una rotación Hadamard de 128 columnas.

La característica más diferencial es la poda de unidades muertas: el 16,8 % de las unidades de los expertos multiplicaban por cero exactamente, de modo que se eliminaron sin retirar ningún experto vivo, y cada experto conserva ahora su propia anchura. Esa anchura variable por experto impide cargar el fichero con Radiance 2.13.0 tal cual: exige compilar el PR 1713 del proyecto. El modelo base, su licencia y el contexto operativo (64k tokens configurados, aunque el autor solo probó hasta esa longitud) heredan del checkpoint original de Mistral; la ficha es relevante ahora porque muestra hasta dónde se puede comprimir un MoE de 422B parámetros totales y 24B activos para inferencia dual-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (derivada de mistralai/NemoChonk-Flash-422B-A24B-Preview), con capa MTP de borrador |
| Parametros totales | 422B (denominación del modelo base) |
| Parametros activos | 24B (denominación del modelo base) |
| Longitud de contexto | 65.536 tokens configurados en el ejemplo de despliegue; el autor no probó longitudes superiores |
| Tipos de cuantizacion | Expertos: 3-bit IQR-V4 trellis. Trunk: int8 tras rotación Hadamard 128. Cabeza de salida: int8. Expertos de la capa MTP: MXFP4. Cabeza de borrador: 2-bit |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (campo `license: other`) |
| Formato de pesos | Contenedor Radiance `.rad` (150,10 GiB), consultado con la librería `radiance` |

## Arquitectura y entrenamiento

El checkpoint es una conversión, no un reentrenamiento, del MoE mistralai/NemoChonk-Flash-422B-A24B-Preview. La ruta de conversión (método bautizado DynR9D por el autor) recalibra cada experto con sus propios activaciones de calibración; el 4 % de los expertos con muestras insuficientes se completó con las de su capa. El trunk (atención, expertos compartidos, embedding y torre de visión) se mantiene en int8 con los pesos de enrutador, normas y visión tal como se publicaron. La capa MTP conserva sus expertos en MXFP4 y añade una cabeza de borrador en 2 bits que solo afecta al mecanismo de decodificación especulativa adaptativa, no a los pesos principales.

La poda DeadUnitPruned elimina el 16,8 % de las unidades cuya multiplicación era exactamente cero; las anchuras resultantes se redondean hacia arriba a múltiplos de 512, con lo que se almacena el 85,3 % de las unidades originales. El repositorio incluye el JSON con la anchura de cada experto, la receta de conversión y un perfil de expertos más activos (`NemoChonk-Flash-422B-A24B-expert-profile.json`) para arrancar en GPU los más calientes.

## Capacidades

- Generación de texto y razonamiento en cadena larga: las pruebas de velocidad miden inferencia con el modelo «todavía razonando» al alcanzar el límite de salida.
- Codificación: el autor reporta 155 de 164 en HumanEval+ (pass@1, decodificación greedy).
- Recuperación de contexto largo: 3 de 3 en needle-in-a-haystack a 43.000 tokens.
- Decodificación especulativa adaptativa mediante la capa MTP y la cabeza de borrador en 2 bits incluida.
- Visión: el modelo base incluye torre de visión, pero el autor indica que la entrada de imagen no se probó.
- Capacidades multilingües: no disponible.
- Tool calling, agentes y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Servicio de razonamiento y generación en dos GPU de 32 GB: el fichero está dimensionado para 2x AMD R9700 con 128 GB de RAM y un pool de host de 96 GiB, y logra 41,7 tokens/s combinados en decodificación, lo que permite atender cuatro secuencias simultáneas con 64k de contexto en hardware de gama profesional, no de datacenter.
- Generación de código asistida: HumanEval+ al mismo nivel que la referencia (155/164) permite usar el modelo en copilotos de programación con decodificación greedy y verificación de borradores especulativos.
- Recuperación sobre documentos extensos: los 65.536 tokens configurados y el resultado 3/3 en needle-in-a-haystack a 43.000 tokens lo hacen apto para búsqueda de respuestas en contratos, informes o bases de código extensas con KV cache en fp8.
- Despliegue de alto rendimiento en clúster pequeño: el perfil de expertos activos coloca los más calientes en GPU y el resto en RAM (placement `expert_tiered`), lo que permite servir un MoE de 422B con 110 GiB de RAM libre en lugar de exigir un nodo multi-A100.
- Evaluación y auditoría de cuantización: el autor publica la métrica KL frente a la referencia y el código de conversión, de modo que un equipo puede medir el coste de calidad de su propia cuantización con la misma metodología (391 documentos, 172.974 posiciones).
- Inferencia experimental con Radiance: es un banco de pruebas real para el desarrollo del motor (anchuras por experto, `tp-wire: exact`, `draft-verify: traversal`), útil para quien contribuya o valide el susodicho soporte.
- Documentación de límites de compresión: sirve como caso de estudio reproducible de qué porcentaje de unidades puede podarse (16,8 %) y a qué coste en KL (0,0191 sobre el suelo de ruido) en un MoE.

## Benchmarks y rendimiento

Calidad frente a la referencia (pesos originales en bf16), medido en 2x R9700 con Radiance 2.13.0 + cambio propio:

| Metrica | Este fichero | Referencia vs. sí misma |
|---|---|---|
| KL a la referencia, KV cache bf16 | 0,0452 | 0,0261 |
| KL sobre el suelo de ruido | 0,0191 | — |
| Mismo token top-1 | 94,5 % | 96,5 % |
| KL sobre el suelo, KV cache fp8 | 0,0204 | — |
| HumanEval+ (pass@1, greedy) | 155 de 164 | 155 |
| Needle in a haystack, 43.000 tokens | 3 de 3 | — |
| Texto de enciclopedia (caso más débil) | 0,041 sobre el suelo; top-1 92,0 % | top-1 96,8 % |

Conjunto de prueba: 391 documentos y 172.974 posiciones; sin los 90 documentos que comparten pasaje con el texto de calibración, la KL sobre el suelo es 0,0209.

Rendimiento (BetterBench, 64k de contexto, KV cache fp8, borradores adaptativos de hasta 4 tokens, 20 pasadas por categoría, cero peticiones fallidas):

| Metrica | Valor |
|---|---|
| Decodificación combinada (mediana ponderada) | 41,7 tokens/s |
| Time to first token (p50) | 814 ms |
| 1 petición: total / por petición | 34,9 tok/s / 38,2 tok/s |
| 2 peticiones: total / por petición | 39,1 tok/s / 21,8 tok/s |
| 4 peticiones: total / por petición | 39,0 tok/s / 10,8 tok/s |
| Prefill, prompt de 1.540 tokens | 1,6 s (950 tok/s) |
| Prefill, prompt de 11.943 tokens | 9,2 s (1.300 tok/s) |
| Prefill, prompt de 47.624 tokens | 35,3 s (1.349 tok/s) |
| 3 tokens de borrador fijos, sin cabeza ni perfil | 38,1 tokens/s |

## Requisitos de hardware

- VRAM: el ejemplo probado asigna `gpu-memory-mib: 31232` por GPU en `tp: 2`, es decir, 2x 32 GB.
- RAM de sistema: alrededor de 110 GiB libres según el autor; un pool de 104 GiB agotó la memoria de una máquina de 128 GB. El pool de host configurado es de 98.304 MiB.
- GPU de referencia: 2x AMD R9700 (32 GB). No se reportan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: 32 GB por tarjeta es el mínimo en el reparto tp2 probado; no cabe en tarjetas de 24 GB ni en una sola de 32 GB según la configuración documentada.
- Despliegue: motor Radiance (se recomienda compilar con el PR 1713, no fusionado a fecha del repo). vLLM, llama.cpp, Ollama y TGI no son compatibles: el formato `.rad` y las anchuras variables por experto los excluyen.
- Colocación recomendada: `placement: expert_tiered`, torre de visión y embeddings en RAM, KV cache en fp8, `max-model-len: 65536`, `max-num-seqs: 4`, `max-num-batched-tokens: 4096`, `num-speculative-tokens: 4`.
- Latencia y throughput: ver tabla anterior (41,7 tok/s combinados, TFTP p50 de 814 ms).

## Comparativa con modelos similares

| Modelo | Parametros (total/activos) | Contexto | Formato | Licencia | Comentarios |
|---|---|---|---|---|---|
| Este fichero | 422B / 24B (modelo base) | 65.536 configurado; sin pruebas por encima | `.rad`, 3-bit expertos + int8 trunk | Mistral 5 Ecosystem Open-Weight License | Poda de 16,8 % de unidades, anchura variable por experto, requiere PR 1713 |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B | no disponible en esta ficha | no disponible (pesos originales, expertos MXFP4 en MTP) | Mistral 5 Ecosystem Open-Weight License | Referencia de calidad: KL sobre el suelo 0,0191 del convertido; su propio suelo de ruido es 0,0261 |
| Otras cuantizaciones 3-bit del mismo base | 422B / 24B | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight License | No se dispone de datos de comparación en la información proporcionada |
| Alternativas de distinto tamaño | no disponible | no disponible | no disponible | no disponible | No hay datos proporcionados para comparar con otros MoE |

## Limitaciones y advertencias

- No es una cuantización casi sin pérdida: elige un token top distinto unos 2 puntos más a menudo que la referencia frente a sí misma (94,5 % contra 96,5 % de coincidencia).
- Peor comportamiento en texto de enciclopedia: 0,041 de KL sobre el suelo y 92,0 % de coincidencia top-1.
- Stock Radiance no puede cargar el fichero, incluido 2.13.0: cada experto tiene su propia anchura y las versiones oficiales aceptan una sola anchura por capa. Hasta que se fusione el PR 1713 es obligatorio compilar desde el pull request.
- Entrada de imagen y contextos superiores a 64k no fueron probados por el autor.
- Las pruebas de velocidad miden solo velocidad: la mayoría terminaron al alcanzar el límite de salida con el modelo aún razonando.
- Licencia: es la Mistral 5 Ecosystem Open-Weight License. Los negocios de Model-as-a-Service y las empresas con más de 1.000 millones de USD de ingresos en 12 meses necesitan una licencia separada de Mistral.
- Riesgo de alucinación y sesgos: no se publican evaluaciones de sesgo ni de toxicidad en la información disponible.
- Idiomas soportados no declarados; no asumir un multilingüismo equivalente al del checkpoint original sin validarlo.
- La poda, aunque preserva todos los expertos y unidades vivas, redondea a múltiplos de 512 y almacena el 85,3 % de las unidades: puede haber efectos acumulativos en dominios especializados no cubiertos por el conjunto de calibración.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia externa de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eniga/NemoChonk-Flash-422B-A24B-IQR3-IQ8R-DynR9D-DeadUnitPruned
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Pull request necesario para cargar el fichero (radiance): https://codeberg.org/StillDeadcode/radiance/pulls/1713
