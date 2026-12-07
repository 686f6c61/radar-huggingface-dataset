# Gabt123/Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-NInfer-V3-3090

## Resumen

Qwen4-35B-A3B-abliterated-UD-Q4_K_XL en formato NInfer V3 es un artefacto de inferencia derivado de la familia Qwen4, concretamente de la variante MoE de 35B parámetros totales con 3B activos (A3B). El autor, Gabt123, no entrena ni cuantiza el modelo: importa el GGUF UD-Q4_K_XL ya cuantizado por Unsloth y posteriormente abliterado por SC117, y lo reempaqueta en el contenedor propietario `.ninfer` v3 para el motor NInfer-3090, una build de inferencia orientada a GPUs con arquitectura sm_70, sm_80, sm_86 y sm_89.

El modelo base es una abliteración: se han modificado 78 de los 912 tensores del checkpoint original para eliminar los comportamientos de rechazo, manteniendo la estructura y los tipos de la cuantización de partida. Es multimodal (texto más torre de visión), soporta decodificación especulativa mediante MTP y un drafter externo DFlash2, y está pensado para ejecutarse en tarjetas de 24 GB como la RTX 3090 mediante streaming de expertos desde memoria RAM fijada.

La relevancia de esta ficha es acotada: se trata de un artefacto de importación con 0 descargas y 0 likes en el momento de la consulta, verificado únicamente en una GPU sm_120 (RTX PRO 4500 Blackwell) mediante JIT de PTX, sin validación en hardware sm_86 real. No debe confundirse con un modelo oficial de Qwen ni con una publicación revisada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen4ExpForCausalLM (transformer MoE con mezcla de expertos enrutados, GDN, MTP y torre de visión) |
| Parámetros totales | 35B (aproximado por el nombre; no se detalla en la model card) |
| Parámetros activos | 3B (aproximado por el nombre; no se detalla en la model card) |
| Longitud de contexto | 16 384 tokens configurados en el ejemplo de servicio; no se especifica el máximo nativo |
| Tipos de cuantización | UD-Q4_K_XL (mezcla K-quant por capas: Q4_K, Q5_K, Q6_K); embedding IQ4_NL almacenado como Q8_0; cabecera de salida Q6_K; atención, GDN, expertos compartidos y drafter MTP en Q8_0; normas, routers, hyper-connections y conv taps en BF16/FP32 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | `.ninfer` v3 (contenedor propietario) más volumen `.ninfer.ngram` separado; entrada original en GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos, denominada `Qwen4ExpForCausalLM` en el manifiesto del artefacto. Incluye atención con caché INT8 obligatoria, capas GDN (probablemente una variante de atención lineal o gated), expertos compartidos, hyper-connections y un módulo MTP (multi-token prediction) para decodificación especulativa. La torre de visión proviene del `mmproj-BF16.gguf` de Unsloth, idéntico al del repositorio de SC117.

No hay información sobre el entrenamiento original: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO. La única intervención conocida sobre el checkpoint es la abliteración de SC117, que modifica 78 de 912 tensores mediante trasplante de tensores, y la cuantización UD-Q4_K_XL de Unsloth. El artefacto NInfer no recuantiza: los bancos de expertos enrutados se conservan como registros `ggml_rec_q4_k_q5_k`, `ggml_rec_q4_k_q6_k`, `ggml_rec_q5_k_q6_k` y `ggml_rec_q5_k_q5_k` exactamente como los escribió llama.cpp, con solo el contenedor cambiado. La conversión tardó 43 segundos en CPU para 1198 objetos.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de visión activable mediante `--vision`.
- Decodificación especulativa mediante MTP nativo y, opcionalmente, drafter externo DFlash2 (7 tokens de borrador por defecto).
- Comportamiento sin rechazos (abliterated): el modelo no aplica las negativas típicas de los modelos alineados.
- Soporte de contexto hasta 16 384 tokens en la configuración de servicio documentada; no se ha probado más allá.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso agéntico en la información disponible.

## Casos de uso

- Investigación sobre alineación y abliteración: el modelo permite estudiar cómo cambia el comportamiento al eliminar los rechazos en un MoE de 35B, comparando respuestas con el checkpoint original de Unsloth.
- Despliegue en estaciones con RTX 3090 de 24 GB: el motor NInfer-3090 con `--partial-ram-residency` permite servir el modelo manteniendo los expertos que no caben en VRAM en memoria fijada del host, lo que hace viable un MoE de 35B en hardware de consumo.
- Generación de texto bilingüe inglés-chino: útil para prototipos de traducción o asistentes en esos dos idiomas, con la salvedad de que no hay evaluación de calidad publicada.
- Experimentación con decodificación especulativa: el artefacto sirve para medir el impacto de MTP y DFlash2 en latencia sobre GPUs Blackwell mediante JIT de PTX.
- Pruebas de pipelines multimodales: con `--vision` activado se puede evaluar la torre de imagen en tareas de descripción o VQA, aunque el autor advierte que no la ejercitó.
- Validación de conversión GGUF a `.ninfer`: el artefacto incluye el log de conversión, el manifiesto schema-2 y los checksums, lo que lo convierte en un caso de referencia para verificar el conversor `qwen4_exp_gguf`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica de calidad. Tampoco se han medido velocidad, latencia ni perplejidad en hardware sm_86; las únicas cifras son de conversión (43 s en CPU) y de memoria (10 005 de 10 239 frames de expertos retenidos en VRAM con KV de 8 K y `--partial-ram-residency` en una tarjeta de 32 GB).

## Requisitos de hardware

- VRAM estimada: el artefacto pesa 26,2 GB y el volumen n-gram 11,7 GB; en una tarjeta de 24 GB los expertos no caben y el motor hace streaming desde RAM fijada.
- GPU recomendadas: RTX 3090 (24 GB, sm_86, objetivo nominal del motor), y por JIT de PTX cualquier sm_70/sm_80/sm_86/sm_89; verificado solo en sm_120 (RTX PRO 4500 Blackwell, 32 GB).
- Cabe en GPU de consumo: sí, en RTX 3090 con `--partial-ram-residency` y `ulimit -l unlimited`; requiere memoria del host fijada.
- Opciones de despliegue: exclusivamente `ninfer-serve` del repositorio NInfer-3090 en revisión `7cae5549d` o posterior. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- La caché KV debe ser INT8 (`--kv-dtype int8`); el loader rechaza cualquier otro tipo.
- DFlash2 añade unos 0,6 GB de VRAM y exige `--max-concurrency 1`; la torre de visión añade unos 0,3 GiB.
- Latencia y throughput: no medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (Qwen4-35B-A3B-abliterated NInfer V3) | 35B totales / 3B activos | 16 K configurado | Apache-2.0 | `.ninfer` v3 | 0 descargas, 0 likes |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF | modelo base directo |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF | cuantización original sin abliterar |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | drafter externo, no incluido en el artefacto |

No hay datos de rendimiento comparativo entre estas variantes en la información disponible.

## Limitaciones y advertencias

- Artefacto sin validación real en sm_86: solo se probó carga y generación en una GPU sm_120 mediante JIT de PTX; no se ha medido corrección a nivel SASS, velocidad, memoria ni planificación en una 3090.
- La visión no se ejercitó (`--vision` off) y no se probaron contextos superiores a 16 K, serving por lotes ni perplejidad.
- Es una abliteración: elimina los rechazos del modelo alineado, lo que puede producir contenido dañino, sesgado o inapropiado sin filtro. No hay evaluación de sesgos publicada.
- Riesgo de alucinación no cuantificado; no hay benchmarks que permitan estimarlo.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- Dependencia de un motor propietario y de una revisión concreta del repositorio; no es portable a stacks estándar como llama.cpp o vLLM.
- El volumen `.ninfer.ngram` (11,7 GB) debe mantenerse junto al artefacto; el motor lo busca por defecto al lado.
- Requiere memoria del host fijada (`ulimit -l unlimited` o `--ulimit memlock=-1` en Docker) para el caché de expertos.
- Licencia Apache-2.0 heredada, lo que permite uso comercial, pero el autor distribuye el artefacto "as is" sin garantía y recomienda validarlo en la propia tarjeta antes de confiar en él.
- 0 descargas y 0 likes: sin comunidad que haya reportado problemas o confirmado funcionamiento.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/Gabt123/Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-NInfer-V3-3090
- Modelo base (GGUF abliterado de SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Cuantización original de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor NInfer-3090: https://github.com/ashalliants/ninfer-3090
