# Betelgeuse-AI/Inkling-2-Mini-DSpark

## Resumen

Inkling-2-Mini DSpark es un modelo borrador (draft model) para decodificación especulativa, no un modelo de lenguaje autónomo. Lo publica Betelgeuse-AI como complemento del checkpoint objetivo `thinkingmachines/Inkling-2-Mini`, y su función es proponer tokens candidatos que el modelo objetivo verifica después, acelerando la generación. Se distribuye empaquetado para el motor propietario Betelgeuse v0.9.0 y se carga con `--spec-type draft-dspark`.

El borrador es una red densa de 3 capas derivada del mecanismo MTP (multi-token prediction) del modelo objetivo, con tablas Markov plegadas de rango 256 y `block_size` 8. El repositorio contiene un único fichero `mtp.safetensors` de 635.801.416 bytes en BF16 (unos 0,6 GB); las variantes INT4/INT8 no son ficheros distintos, sino configuraciones de cuantización aplicadas en tiempo de carga mediante variables de entorno `INK2_DRAFT_*`.

Su relevancia práctica es acotada pero concreta: en una RTX 3060 de 12 GiB (SM86) y con el motor Betelgeuse, la configuración validada W4A8 + KV INT4 + W1 en host ocupa 170,94 MiB de VRAM y alcanza 37,50 tok/s (42,19 tok/s con `gm=32`), frente a los 50,24 tok/s del decodificado ordinario sin borrador. Es decir, el borrador no supera al decodificado ordinario en ese entorno: aporta una tasa de aceptación del 44,7 % y reduce el coste del borrador, pero el beneficio neto depende de la carga y del resto de aceleradores del motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red densa de 3 capas (DSpark / MTP), con cabecera Markov de rango 256 y `block_size` 8; capas locales en índices [0, 2] |
| Parametros totales | no disponible (pesos BF16 de 635.801.416 bytes, ~0,6 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible para el borrador; el ejemplo de lanzamiento usa `-c 16896` en el motor |
| Tipos de cuantizacion | BF16, INT8 (W8A32), W8A8 (`__dp4a`), INT4 (W4A32), W4A8 (`__dp4a`), mixta (W8A8/W4A8) y mixta A32; KV de borrador en BF16, INT8 o INT4 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`mtp.safetensors`, BF16) |

## Arquitectura y entrenamiento

El borrador replica el módulo MTP del objetivo: tres capas densas con atención, componentes RNN y MLP, más una cabecera Markov. La tabla Markov plegada `D.fold` de forma [200058, 256] no se distribuye como fichero: se calcula en registro durante la carga a partir de `E.unembed` y `markov_head.hidden_out.*` del objetivo, sin asignación temporal en BF16, y se cuantiza de forma independiente con `INK2_DRAFT_MARKOV_DTYPE`. El peso `markov_head.markov_w1.weight` [201024, 256] puede residir en memoria host fijada (pinned, zero-copy) con `INK2_DRAFT_W1=host_bf16`, lo que libera 98,16 MiB de VRAM y ahorra unos 3,5 ms por petición de 128 tokens frente a la consulta en DRAM de GPU.

No hay información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el borrador se deriva del checkpoint Apache-2.0 `thinkingmachines/Inkling-2-Mini` y su referencia de implementación es el PR #69028 de vLLM (`vllm/models/inkling2/nvidia/dspark.py`). La innovación destacable es la cuantización en tiempo de carga con paridad exacta de tokens verificada (sha256) frente al decodificado ordinario y verificador bit-exacto del objetivo, junto con el soporte de KV INT4 con rotación Walsh-Hadamard activada por defecto (`INK2_DRAFT_KV_WHT=0` para desactivarla).

## Capacidades

- Generación de propuestas especulativas de 1 a 7 tokens codiciosos por ronda; el ancho validado por defecto es 3 (`--spec-draft-n-max 3`).
- Verificación por lotes (`INK2_DSPARK_VERIFY=batched`) en modo secuencial (`--draft-checkpoint` + `--serve`), que `bel-server` activa automáticamente.
- Cuantización selectiva por componente: atención, MLP, RNN y Markov con `INK2_DRAFT_ATT_DTYPE`, `INK2_DRAFT_MLP_DTYPE`, `INK2_DRAFT_RNN_DTYPE` e `INK2_DRAFT_MARKOV_DTYPE`.
- Ubicación configurable del peso W1: `auto`, `bf16`, `int8`, `int4`, `host`, `host_i8`, `host_i4`.
- Compatibilidad con oráculo de enrutamiento (`INK2_ORACLE=1`) y composición con caché latente MLA y decodificación dispersa CISA del objetivo.
- No soporta filtrado por confianza (debe desactivarse) ni convive con la especulación ngram-mod.
- Sin capacidades de tool calling, agentes, visión, audio ni modo thinking: es un componente de inferencia, no un modelo conversacional.

## Casos de uso

- Aceleración de decodificación en servidores Betelgeuse: cargar el borrador con `--spec-type draft-dspark` y ancho 3 para reducir rondas de verificación en el objetivo; adecuado cuando el motor ya soporta DSpark y se busca un borrador validado con paridad exacta.
- Despliegue en GPUs de gama media con VRAM limitada: la configuración W4A8 + KV INT4 + W1 en host ocupa 170,94 MiB, lo que permite reservar casi toda la memoria al modelo objetivo en tarjetas de 12 GiB como la RTX 3060.
- Servicios de generación de código interactiva: el pico de ~90 tok/s citado por el autor proviene de cargas de código repetitivas con aceleradores combinados; el borrador forma parte de esa pila junto con el oráculo de enrutamiento.
- Ajuste fino de latencia por petición: con `INK2_DRAFT_W1=host_bf16` se ahorran ~3,5 ms por petición de 128 tokens, relevante en endpoints con muchas peticiones cortas.
- Investigación sobre decodificación especulativa: sirve como referencia reproducible para medir aceptación (44,5-45,3 % en las variantes medidas) y coste del borrador en milisegundos por lote de 5 peticiones.
- Evaluación de cuantización en borradores: las variantes W8A32, W8A8, W4A32, W4A8 y mixtas permiten comparar precisión de aceptación y latencia sin descargar artefactos distintos.
- Integración en pipelines con caché MLA y CISA: al ser independiente de la caché latente y de la decodificación dispersa, se puede componer con esas optimizaciones del objetivo en despliegues de contexto largo.

## Benchmarks y rendimiento

Mediciones del autor en RTX 3060 12 GiB, SM86, CUDA 13.3, `bel-server -c 16896 -t 5 -kv i8r`, `INK2_DSPARK_VERIFY=batched`, Markov plegado, ancho 3, 5 cargas de trabajo de 128 tokens y `--vram-reserve-mib 0`. Aceptación = tokens aceptados / propuestos.

| Config | tok/s mediana | Comprometidos/ronda | Aceptación | Borrador ms (5 pet.) | VRAM pesos |
|---|---|---|---|---|---|
| ordinary (oráculo, sin borrador) | 50,24 | 1,00 | - | - | 0 MiB |
| bf16 (referencia por lotes) | 33,04 | 2,33 | 44,7 % | 1812,1 | 703,7 MiB |
| int8 (W8A32) | 36,00 | 2,35 | 45,3 % | 1662,6 | 374,3 MiB |
| w8a8 (`__dp4a`) | 37,16 | 2,35 | 45,3 % | 1241,7 | 374,3 MiB |
| int4 (W4A32) | 34,45 | 2,34 | 44,8 % | 2318,4 | 198,5 MiB |
| mixed | 36,34 | 2,33 | 44,5 % | 1125,5 | 283,1 MiB |
| w4a8 (`__dp4a`) | 37,33 | 2,33 | 44,5 % | 1031,2 | 198,5 MiB |
| w4a8 + kv4 + w1_host | 37,50 | 2,33 | 44,7 % | 1048,7 | 170,9 MiB |
| w4a8 + kv4 + w1_host + gm=32 | 42,19 | 2,33 | 44,7 % | 1052,4 | 170,9 MiB |

El autor aclara que el pico de ~90 tok/s a 16K corresponde a cargas de código repetitivas con aceleradores combinados (oráculo de enrutamiento + DSpark + ajuste de host); el rendimiento sostenido de DSpark aislado es el rango de 33-42 tok/s de la tabla. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM del borrador: 170,9 MiB en la configuración validada (W4A8 + KV INT4 + W1 en host); hasta 703,7 MiB en BF16.
- GPU de referencia: RTX 3060 12 GiB, arquitectura SM86, CUDA 13.3; el tag `sm86` sugiere kernels específicos para esa arquitectura.
- Cabe en GPU de consumo: sí, el borrador ocupa entre 0,17 y 0,7 GB; el requisito real lo marca el modelo objetivo Inkling-2-Mini.
- Despliegue: motor Betelgeuse v0.9.0 (`bel-server` / `bel-inkling2`) con compilación nativa en Linux; no hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI en esta versión.
- Latencia del borrador: 1031,2 ms por lote de 5 peticiones en W4A8 y 1812,1 ms en BF16; el coste de borrador más bajo medido es 1031,2 ms (w4a8).
- Throughput sostenido: 33-42 tok/s en la RTX 3060 de referencia; el objetivo sin borrador rinde 50,24 tok/s en la misma prueba.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Motor |
|---|---|---|---|---|---|
| Inkling-2-Mini DSpark (este) | Borrador DSpark/MTP, 3 capas densas | ~0,6 GB en BF16 | no disponible | Apache-2.0 | Betelgeuse v0.9.0 |
| Inkling-2-Mini (objetivo) | Modelo de lenguaje | no disponible | no disponible | Apache-2.0 | Betelgeuse / vLLM |
| Borrador ngram-mod | Especulación por ngramas | no aplica | no disponible | no disponible | Betelgeuse (incompatible con DSpark) |

No se dispone de datos de otros borradores comparables (EAGLE, Medusa u similares) en la información proporcionada, por lo que la comparación cuantitativa de rendimiento entre alternativas queda como no disponible.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el objetivo `thinkingmachines/Inkling-2-Mini` y el motor Betelgeuse v0.9.0; no funciona con vLLM, llama.cpp ni otras pilas de inferencia estándar.
- En la medición de referencia no supera al decodificado ordinario: 37,50-42,19 tok/s frente a 50,24 tok/s sin borrador, con aceptación del 44,7 %.
- Solo inglés (`en`); sin capacidades multilingües declaradas.
- El filtrado por confianza debe desactivarse y no puede convivir con la especulación ngram-mod.
- La cuantización es una configuración de ejecución, no un fichero: el motor no puede cargar un `mtp` INT4/INT8 preempaquetado, lo que complica la reproducibilidad entre entornos.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un borrador verificado por el objetivo, el riesgo se traslada al modelo objetivo.
- El pico de ~90 tok/s no es representativo del borrador aislado; usarlo como cifra de capacidad en producción sería engañoso.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el autor no publica benchmarks estándar ni evaluación de calidad del borrador.
- Compatibilidad limitada a SM86 y a la compilación nativa del motor en Linux; no se documentan otras arquitecturas de GPU.

## Enlaces

- Hugging Face: https://huggingface.co/Betelgeuse-AI/Inkling-2-Mini-DSpark
- Modelo objetivo: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- PR de referencia vLLM #69028 (`vllm/models/inkling2/nvidia/dspark.py`): no disponible como URL en la información proporcionada
- PR de referencia Strata #6520 (`baptisterajaut/Strata:feat/inkling2`): no disponible como URL en la información proporcionada
