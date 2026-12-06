# barozp/Qwen4-31B-A3B-Pruned-Uncensored-GGUF

## Resumen

Qwen4-31B-A3B-Pruned-Uncensored-GGUF es una distribucion cuantizada en formato GGUF del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario barozp. El modelo original es un transformer de tipo mixture-of-experts (MoE) con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. Esta version concreta aplica dos transformaciones: poda de expertos (se conservan 218 de los 256 expertos enrutados por capa, un 14,8 % eliminado) y eliminacion de rechazos mediante la fusion de un adaptador LoRA de abliteration desarrollado por AtomicChat. El resultado es un modelo de 30.991.996.800 parametros (31B) con licencia Apache 2.0.

La relevancia de esta ficha radica en que combina tres tecnicas de modificacion de modelos open source en un unico artefacto: poda selectiva de expertos guiada por matrices de importancia, abliteration para eliminar comportamientos de rechazo y recuantizacion con imatrix para preservar la calidad tras las modificaciones. El modelo esta pensado exclusivamente para generacion de texto y se distribuye en niveles de cuantizacion muy agresivos (IQ2_XXS e IQ2_XS) que lo hacen desplegable en hardware de consumo, a costa de una perdida de calidad considerable.

El modelo se publico el 6 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes. Es relevante para investigadores interesados en tecnicas de poda de MoE, en la transferencia de adaptadores entre modelos podados y en el estudio de la eliminacion de salvaguardas, no tanto como modelo de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con capa MTP; deriva de Qwen4-35B-A3B |
| Parametros totales | 30.991.996.800 (31B) |
| Parametros activos | aproximadamente 3B (heredado del modelo base A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS; engram en IQ4_NL (por defecto) y Q2_0 (opcional) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); engram como `.gguf_file` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con 256 expertos enrutados por capa, de los cuales se activa un subconjunto por token (denominacion A3B indica aproximadamente 3 mil millones de parametros activos). Incluye una capa MTP (multi-token prediction) utilizada para decodificacion especulativa, y una tabla de embeddings denominada `per_layer_token_embd` que el autor empaqueta como fichero "engram" separado y que debe cargarse con el flag `--ple` de llama.cpp; sin ella el backbone no arranca.

El proceso de creacion de esta variante consta de cinco pasos documentados por el autor. Primero, poda de expertos: se conservan 218 de 256 expertos por capa segun puntuaciones derivadas de matrices de importancia, y el router se recorta en consecuencia (la lista de indices se publica en `keep_l218.json`). Segundo, se parte del adaptador de eliminacion de rechazos de AtomicChat (`Qwen4-35B-A3B-Uncensored-LoRA.gguf`), un LoRA de rango 1 con 122 sitios de aplicacion sobre proyecciones down que escriben en el flujo residual. Tercero, el adaptador se recorta para alinear sus tensores por experto con los 218 expertos conservados, paso critico porque un adaptador sin recortar aplicaria deltas de expertos incorrectos de forma silenciosa. Cuarto, la fusion se realiza a escala 1,8 en F32 sobre las 122 tensores afectados, partiendo del GGUF BF16 de Unsloth. Quinto, esos tensores se recuantizan con `llama-quantize` usando la imatrix de Unsloth recortada en el eje de expertos. El resto de tensores son byte a byte identicos al fichero estandar del mismo nivel.

El autor advierte de un ruido de recuantizacion medido en un control sin LoRA (2,9 % de bytes distintos en `ffn_down_exps`, 2,8 % en `ffn_down_shexp`, 0,44 % en `ssm_out`), atribuible a diferencias entre la build de llama.cpp usada y la de Unsloth. No se documentan datos de entrenamiento adicionales, numero de tokens ni proceso de RLHF/DPO para esta variante.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el pipeline declarado (text-generation).
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B, aunque degradados por la poda y la cuantizacion a 2 bits.
- Soporte de decodificacion especulativa mediante la capa MTP incluida en el backbone (`--spec-type draft-mtp`), aunque el autor indica que no esta probada en estos ficheros.
- Comportamiento sin rechazos: el adaptador de abliteration elimina las negativas del modelo original ante peticiones que este rechazaria.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion sobre poda de MoE: el repositorio publica la lista de expertos conservados (`keep_l218.json`) y la metodologia completa, lo que permite reproducir el experimento y comparar el efecto de distintos ratios de poda sobre la calidad.
- Estudio de transferencia de adaptadores LoRA entre modelos podados: el paso de recorte del adaptador por experto es un caso practico documentado de como alinear tensores cuando el modelo destino tiene menos expertos que el origen.
- Evaluacion de abliteration: investigadores en seguridad pueden medir como cambia la tasa de rechazo y la calidad general al fusionar un LoRA de rango 1 a escala 1,8 sobre un modelo previamente podado.
- Despliegue en hardware muy limitado: los ficheros IQ2_XXS (10,41 GB de backbone) permiten ejecutar un MoE de 31B en GPUs de consumo con 12-16 GB de VRAM usando llama.cpp, a cambio de una calidad reducida.
- Experimentacion con decodificacion especulativa MTP: la capa MTP esta presente en el backbone y permite probar el flag `--spec-type draft-mtp`, aunque el autor no la haya validado.
- Pruebas de concepto de generacion de texto sin filtros en entornos controlados y aislados, con las salvaguardas externas que el despliegue requiera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de proceso (tamano de ficheros, hashes SHA-256, porcentaje de bytes distintos en el control de recuantizacion) y recuentos de rechazo cualitativos, sin cifras concretas ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada: el backbone IQ2_XXS ocupa 10,41 GB y el IQ2_XS 11,36 GB; sumando el engram IQ4_NL (11,52 GB) el conjunto ronda los 22 GB, y con el engram Q2_0 (5,77 GB) baja a unos 16-17 GB. Cabe senalar que el engram se carga con `--ple` y su coste de memoria se suma al del backbone.
- GPU recomendadas: RTX 4090 (24 GB) para la combinacion IQ2_XXS + engram IQ4_NL; RTX 4080/4070 Ti Super (16 GB) para IQ2_XXS + engram Q2_0; A100/H100 solo si se busca throughput alto con llama.cpp, no por necesidad de memoria.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con el engram Q2_0, y en 24 GB con el engram por defecto.
- Opciones de despliegue: llama.cpp (libreria declarada), con soporte de `--ple` para el engram y `--spec-type draft-mtp` para decodificacion especulativa. No se documenta compatibilidad con vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| barozp/Qwen4-31B-A3B-Pruned-Uncensored-GGUF | 31B (3B activos) | no disponible | Apache 2.0 | GGUF | Poda de 218/256 expertos + abliteration, cuantizado a IQ2 |
| barozp/Qwen4-31B-A3B-Pruned-GGUF | 31B (3B activos) | no disponible | Apache 2.0 | GGUF | Misma poda sin el LoRA de abliteration |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B (3B activos) | no disponible | no disponible | GGUF | Modelo completo sin poda con abliteration |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | no disponible | safetensors | Modelo base original con salvaguardas |

La comparativa se limita a variantes del mismo linaje porque la informacion proporcionada no incluye modelos de otras familias con los que contrastar. La diferencia clave frente al modelo base es la reduccion de 35B a 31B por poda y la eliminacion de rechazos; frente a la variante estandar sin abliteration, solo cambian los 122 tensores afectados por el LoRA.

## Limitaciones y advertencias

- El modelo responde a peticiones que el original rechaza, incluidas solicitudes de contenido danino, ilegal o peligroso. No incorpora filtro de seguridad propio; el autor advierte explicitamente de no desplegarlo donde terceros puedan acceder sin salvaguardas externas.
- La cuantizacion a IQ2_XXS e IQ2_XS es muy agresiva y degrada la calidad de forma significativa respecto al BF16; no es adecuada para tareas que requieran precision alta.
- La poda elimina el 14,8 % de los expertos por capa, lo que puede afectar de forma desigual a dominios especializados cubiertos por los expertos descartados.
- Existe ruido de recuantizacion documentado en los tensores tocados (hasta un 2,9 % de bytes distintos en `ffn_down_exps`), que se suma al efecto del LoRA.
- La decodificacion especulativa MTP no esta probada en estos ficheros.
- El engram debe cargarse obligatoriamente con `--ple`; sin el, el modelo no arranca. Los ficheros de engram usan la extension `.gguf_file` y no aparecen como quants en el Hub, lo que puede confundir a herramientas automaticas.
- Los metadatos del header GGUF (`general.name`, `size_label`, `quantized_by`) se heredan del fichero de Unsloth y describen el modelo sin podar; solo `expert_count` refleja el valor podado.
- No se documentan idiomas soportados ni longitud de contexto; conviene verificarlos contra la model card del modelo base antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero la eliminacion de salvaguardas puede entrar en conflicto con legislacion aplicable sobre contenido danino en la jurisdiccion de despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-Uncensored-GGUF
- Repositorio estandar sin abliteration: https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-GGUF
- Variante estandar 29B: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-GGUF
- Variante estandar 33B: https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-GGUF
- Variante uncensored 29B: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-Uncensored-GGUF
- Variante uncensored 33B: https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF BF16 de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Adaptador de abliteration de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
