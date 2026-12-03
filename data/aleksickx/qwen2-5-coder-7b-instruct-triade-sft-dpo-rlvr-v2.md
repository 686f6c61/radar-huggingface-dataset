# aleksickx/Qwen2.5-Coder-7B-Instruct-Triade-SFT-DPO-RLVR-v2

## Resumen

El modelo `aleksickx/Qwen2.5-Coder-7B-Instruct-Triade-SFT-DPO-RLVR-v2` es un adaptador LoRA (delta) entrenado sobre `Qwen/Qwen2.5-Coder-7B-Instruct` mediante el protocolo TRIADE, un pipeline propio del autor que combina SFT, DPO y RLVR (aprendizaje por refuerzo con recompensa verificable). El objetivo declarado no es un asistente de código generalista, sino un especialista en la "notación operativa TRIADE": respuestas JSON estrictas del tipo `{"op": "substituer", "dst": …, "offset": …, "src": …}` para edición de código a nivel de máquina, con un decodificador fail-closed que rechaza cualquier operación fuera de la enumeración permitida.

El repositorio no contiene pesos completos del modelo base, sino únicamente el delta LoRA en formato GGUF (`adapter-rlvr-v2-lora.gguf`, 161.508.128 bytes, 392 tensores, f16) más un manifiesto de procedencia. El dato de "parámetros totales" reportado por la API de Hugging Face (40.370.176) corresponde al tamaño del adaptador, no al modelo completo de 7B, que debe descargarse por separado desde el repositorio del modelo base.

Es relevante como ejemplo de ingeniería de entrenamiento reproducible y auditable: el autor documenta hashes SHA-256, planes de ejecución congelados, métricas de pérdida por ronda y una evaluación que admite explícitamente objetivos no alcanzados. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-Coder-7B-Instruct) + adaptador LoRA QLoRA NF4 |
| Parametros totales | 7B en el modelo base; 40.370.176 en el adaptador (delta LoRA) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens en el ejemplo de despliegue documentado (el modelo base soporta hasta 32.768; no confirmado para el adaptador) |
| Tipos de cuantizacion | Adaptador en f16 (GGUF); el modelo base se sirve en Q6_K según la evaluación del autor |
| Idiomas soportados | francés, inglés (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA); safetensors para el modelo base |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA NF4 en fp16 sobre una GPU T4, con rango r=16, alpha=32, dropout 0,05 aplicado a las siete proyecciones, learning rate 1,5e-5 con schedule cosine, 3 épocas, batch 1×4 y pérdida calculada solo sobre la respuesta. La fase DPO utiliza 48 pares de preferencia generados a partir del conjunto de entrenamiento.

La fase RLVR ("la boucle au juge") emplea un juez que es el propio arnés de evaluación: se genera una respuesta, se juzga su conformidad con el esquema JSON y se recompensa la respuesta conforme, prefiriendo la más corta como ejemplo. Se documentan dos rondas (32/36 tareas ganadoras en cada una) más un "ciblage v109" sobre cuatro punteros concretos (02, 05, 07, 13) con K=8, dos pasadas de reparación y peso SFT duplicado. Se añaden 12 pares de contraejemplos con β=0,1 y lr 5,0e-05 (pérdida 0,694046 → 0,533315, margen medio 0,148166, 8/12 preferencias). Semilla RLVR 20261130, duración total 1558,5 s, memoria 8,21/14,56 GiB en T4. La innovación principal es el enmascaramiento de decodificación fail-closed (llguidance 1.9.1): toda operación fuera de la enumeración se rechaza en el momento de la decodificación, nunca se ejecuta.

## Capacidades

- Generación de operaciones de edición de código en JSON estricto (`substituer` con `dst`, `offset`, `src`).
- Edición de código a nivel de máquina con offsets de bytes y verificación de derivación exacta (MD5 del target: 64/64 en la evaluación del autor).
- Cumplimiento de esquema mediante decodificación restringida fail-closed: las violaciones de la enumeración se rechazan en decodificación.
- Reparación en una pasada de respuestas no conformes (mecanismo del bucle RLVR).
- Capacidades heredadas del modelo base Qwen2.5-Coder-7B-Instruct: generación de código, razonamiento sobre código, matemáticas básicas.
- Soporte multilingüe limitado a francés e inglés según la model card.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso más allá de la reparación en una pasada.

## Casos de uso

- Edición automatizada de código en pipelines de CI: el modelo emite operaciones JSON verificables (`substituer`, `offset`, `src`) que un cliente puede aplicar de forma determinista, con rechazo en decodificación de cualquier operación no enumerada, lo que reduce el riesgo de ejecución de comandos arbitrarios.
- Parcheo de ficheros con verificación criptográfica: la evaluación reporta MD5 del target correcto en 64/64 casos, lo que permite usar el modelo en flujos donde la derivación exacta del resultado es un requisito auditable.
- Enrutamiento de instrucciones de edición en asistentes de código: dado un prompt en francés o inglés, el modelo traduce la intención a la notación operativa TRIADE para que un motor posterior la ejecute.
- Investigación en RLVR reproducible: el repositorio documenta hashes, planes congelados y métricas por ronda, por lo que sirve como referencia para replicar recetas SFT+DPO+RLVR sobre modelos de 7B en hardware consumer (T4).
- Evaluación de decodificación restringida: útil como banco de pruebas de llguidance u otros motores de enmascaramiento, ya que el modelo está entrenado específicamente para operar bajo gramática cerrada.
- Formación y auditoría de pipelines de datos: el manifiesto de procedencia y los paquetes de pruebas (`preuves-campagne-*.zip`) permiten trazar cada peso hasta el run que lo produjo.

## Benchmarks y rendimiento

Datos de la batería v109 del autor (kit v102, modo B a nprobs 64, base Q6_K + LoRA v109, escala 2,0):

| Métrica | PRÉ (v105) | POST (v1067) | v107/v108 | v109 (este modelo) | Objetivo |
|---|---|---|---|---|---|
| ÉDITER verdes | 17/18 | 17/18 | 18/18 | 18/18 | ≥ 17/18 (cumplido) |
| Mediana de completación (tokens) | 43 | 42,5 | 42,0 | 41,5 | — |
| AJOUTER verdes | 14/18 | 14/18 | 14/18 | 14/18 | ≥ 15/18 (no cumplido) |
| Amortiguación CI B-EDIT | 480,6 | 539,8 | 426,7 | 426,6 | ≤ 150 (no cumplido) |
| FAMILLE idénticos sobre 128 | 64/128 | 64/128 | 64/128 | 64/128 | — |
| MD5 T (derivación exacta) | 64/64 | 64/64 | 64/64 | 64/64 | — |
| SHA-256 K | 0/64 | 0/64 | 0/64 | 0/64 | — |
| Canario (violación ordenada) | rechazado | rechazado | rechazado | rechazado en decodificación | rechazo |

El propio autor reconoce dos objetivos no alcanzados: CIB-ADD-STRUC (14/18 frente a 15/18) y CIB-EDIT-AMORTI (426,6 frente a ≤150, estructuralmente ~2,8× lejos porque el prompt de ~381 tokens es fijo y solo la completación de ~45 tokens es variable). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el adaptador LoRA ocupa ~161 MB en f16; el modelo base Qwen2.5-Coder-7B-Instruct en Q6_K requiere aproximadamente 6-7 GB de VRAM.
- GPU: el autor entrenó en una NVIDIA T4 (14,56 GiB, uso 8,21 GiB). Para inferencia cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100.
- Cabe en GPU consumer: sí, con cuantización Q6_K o inferior en tarjetas de 8 GB o más; en 8 GB conviene bajar a Q4_K_M.
- Despliegue: llama.cpp / llama-server es el camino documentado (`llama-server -m Qwen2.5-Coder-7B-Instruct-Q6_K.gguf --lora adapter-rlvr-v2-lora.gguf -c 8192 -ngl 99`). La escala debe fijarse en runtime (α 32 / r 16 = 2,0); el autor advierte explícitamente de no usar `--lora-scaled`. Para el enmascaramiento fail-closed se requiere llguidance 1.9.1 en el cliente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Triade v2) | 7B base + delta 40M | 8192 (config. documentada) | Notación operativa JSON para edición de código, decodificación fail-closed | Apache 2.0 | Hugging Face, 81 descargas |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7B | 32.768 | Asistente de código generalista | Apache 2.0 | Hugging Face, ampliamente usado |
| aleksickx/…-Triade-SFT-DPO-v1 | 7B base + delta | no disponible | Misma notación, sin fase RLVR | Apache 2.0 | Hugging Face (repo v1) |

Frente al modelo base, este adaptador sacrifica generalidad a cambio de conformidad estricta con el esquema TRIADE y rechazo en decodificación; frente a la v1, añade las rondas RLVR y mejora la mediana de completación (43 → 41,5 tokens) manteniendo 18/18 en ÉDITER. No se dispone de comparación con otros adaptadores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no incluye los pesos del modelo base: es imprescindible descargar `Qwen/Qwen2.5-Coder-7B-Instruct` por separado y aplicar el delta en runtime con la escala correcta (2,0). Usar `--lora-scaled` produce resultados incorrectos según el autor.
- Solo habla francés e inglés según la model card; no se documenta castellano ni otros idiomas.
- Dos objetivos de evaluación quedan explícitamente sin cumplir: CIB-ADD-STRUC (14/18 frente a 15/18) y CIB-EDIT-AMORTI (426,6 frente a ≤150). No debe presentarse como superador en esas métricas.
- El autor señala un solapamiento entre el corpus RLVR y las 36 tareas de evaluación: el ajuste aprende la notación, pero la evaluación mide ediciones, lo que puede inflar la percepción de calidad.
- SHA-256 K se mantiene en 0/64: el modelo no produce derivaciones SHA-256 correctas en la evaluación.
- El modelo está diseñado para operar bajo gramática cerrada; fuera de ese régimen su comportamiento no está caracterizado.
- Riesgo de alucinación en operaciones fuera de distribución no evaluado en la información disponible.
- Sesgos: no documentados en la model card; hereda los del modelo base Qwen2.5-Coder.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre la ejecución de las operaciones generadas recae en el cliente que las aplica; el enmascaramiento fail-closed mitiga pero no elimina el riesgo.
- Comunidad muy pequeña (81 descargas, 0 likes) y creado en noviembre de 2026: sin validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aleksickx/Qwen2.5-Coder-7B-Instruct-Triade-SFT-DPO-RLVR-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Ancestro v1: https://huggingface.co/aleksickx/Qwen2.5-Coder-7B-Instruct-Triade-SFT-DPO-v1
- Protocolo TRIADE (GitHub): https://github.com/alexisfrlopez-debug/triade
- Corpus TRIADE-CORPUS-v2.1 (DOI): https://doi.org/10.5281/zenodo.24479882
- Recetas de entrenamiento TRIADE-TRAIN v1.0.0 (DOI): https://doi.org/10.5281/zenodo.24495492
