# ahrazzle/silimistral-24b-v2

## Resumen

`ahrazzle/silimistral-24b-v2` es una cuantizacion agresiva del modelo `mistralai/Devstral-Small-2-24B-Instruct-2512`, un transformer denso de 24B orientado a generacion de texto e instrucciones. El autor, ahrazzle, lo empaqueta en un unico archivo binario propietario `.slqw v5` de 6,9560 GiB (7.468.934.848 bytes) con el objetivo de ejecutarlo en un entorno de 8 GiB de VRAM y 31 GiB de RAM de host.

La propuesta es llevar un modelo de clase 24B a GPU de gama de consumo mediante codificacion por reticulos (lattices) E8 y D4 con tasas de 4,125 y 2,125 bits por peso respectivamente, mas un embedding en MXFP8. Se eliminan los 222 tensores de vision y proyector multimodal, por lo que el resultado es estrictamente texto. La licencia heredada es Apache 2.0.

Es relevante porque explora un punto de compresion poco habitual (por debajo de 3 bpw efectivos en la mayoria de proyecciones) para modelos de 24B, aunque el propio autor advierte de que el comportamiento real en 8 GiB, la velocidad y la precision end-to-end no estan verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 40 capas, GQA con SwiGLU, hidden 5120, vocab 131072 |
| Parametros totales | 24B (modelo base de clase 24B; no se detalla el recuento exacto del archivo) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 16384 tokens (no verificado en Stage-2) |
| Tipos de cuantizacion | SLQW v5: `E8_H64` 4,125 bpw, `D4_SHIFT256_H64` 2,125 bpw, `D4_4D4STAR_H64` 1,5625 bpw, `MXFP8_G32` 8,25 bpw, `FP32_RAW` exacto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.slqw` v5 (archivo binario unico propietario, 6,9560 GiB); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 40 capas con atencion de consultas agrupadas (GQA) y capas MLP SwiGLU, con dimension oculta de 5120 y vocabulario de 131072 tokens. Esta cuantizacion no reentrena pesos: parte del commit `d9ff3a2e073c5593f4d4fef4513eb067e862839f` de `Devstral-Small-2-24B-Instruct-2512` y repaqueta los tensores en un unico archivo `.slqw v5`.

La innovacion tecnica es el esquema de codificacion por reticulos: las proyecciones de atencion usan `E8_H64` (33 bytes por 64 pesos, 4,125 bpw), las proyecciones MLP usan `D4_SHIFT256_H64` (17 bytes por 64 pesos, 2,125 bpw), el embedding usa `MXFP8_G32` (un escalar compartido por cada 32 valores) y 361 tensores pequenos (layer norms y similares) se conservan en `FP32_RAW`. Se empaquetan 643 tensores y se descartan 222 correspondientes a vision y proyector multimodal. La verificacion se limita a comprobaciones en CPU de cabecera, CRC-32, SHA-256 y SQNR de descompresion zero-shot: minimo de 9,5871 dB, media solo-cuantizada de 19,7176 dB y exactitud FP32 de 99,0000 dB. No se documenta entrenamiento adicional ni ajuste fino.

## Capacidades

- Generacion de texto e instrucciones en un solo turno o multi-turno, heredada del modelo base Devstral.
- Razonamiento y resolucion de tareas de codigo, dado el origen Devstral del modelo base.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para esta cuantizacion.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles; no se especifican idiomas.
- Vision, audio o multimodal: no soportado; los 222 tensores de vision y proyector fueron eliminados.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en local con GPU de 8 GiB: ejecutar un modelo de clase 24B en una RTX 3060/4060/3070 con 8 GiB permite asistencia de programacion offline, siempre que el runtime `.slqw` este disponible y se acepte la perdida de precision.
- Prototipado de agentes de codigo en portatil: con 16384 tokens de contexto (no verificado) se pueden mantener conversaciones tecnicas multi-turno con historial de archivos y parches, aunque la precision real esta sin medir.
- Evaluacion de esquemas de cuantizacion por reticulos: util como referencia reproducible para investigadores que comparan E8/D4 frente a GGUF Q4/Q3 o AWQ en modelos de 24B.
- Despliegue en entornos con VRAM limitada y RAM de host amplia (31 GiB): escenarios de servidor con GPU pequena y memoria de sistema suficiente para offload de KV-cache o pesos.
- Generacion de documentacion tecnica y resumenes de codigo: tareas de texto donde la perdida de precision de 9,5871 dB de SQNR minimo puede ser tolerable si se valida la salida.
- Educacion y experimentacion: permite estudiar el compromiso entre bits por peso (2,125-4,125 bpw) y calidad de descompresion en un modelo de 24B sin necesidad de hardware de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la perplejidad, la precision end-to-end, la velocidad y el comportamiento real en 8 GiB de GPU quedan sin verificar. Los unicos datos objetivos son las metricas de descompresion:

| Metrica | Valor |
|---|---|
| SQNR minimo (todos los codecs) | 9,5871 dB (suelo calibrado >= 8,0 dB) |
| SQNR medio solo-cuantizado | 19,7176 dB (suelo >= 14,00 dB) |
| SQNR minimo FP32_RAW | 99,0000 dB (suelo >= 60,0 dB) |
| Tensores no escalares comprobados | 4 |

## Requisitos de hardware

- VRAM objetivo: 8 GiB (diseno del autor); RAM de host objetivo: 31 GiB.
- Archivo de pesos: 6,9560 GiB en un unico `.slqw v5`.
- GPU recomendadas: no especificadas; el autor menciona hardware Ampere de 8 GiB como objetivo de evaluacion pendiente (Stage-3).
- Cabe en GPU de consumo: si, en teoria, en cualquier GPU con 8 GiB o mas (RTX 3060 Ti, 3070, 4060, 4060 Ti 8 GB), pero el ajuste real no esta verificado.
- Opciones de despliegue: runtime propio `custom-cuda` que entienda el formato `.slqw v5`; no compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput: no registrados; el autor declara que la telemetria NVML no estaba disponible y que las mediciones de energia no son reclamables.
- Modo KV: `nvfp4` a 16384 tokens (no verificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| silimistral-24b-v2 (este) | 24B (base) | 16384 (no verificado) | `.slqw v5`, 2,125-4,125 bpw | Apache 2.0 | Hugging Face, runtime propietario |
| Devstral-Small-2-24B-Instruct-2512 | 24B | no disponible en esta ficha | safetensors FP/BF16 | Apache 2.0 | Hugging Face, ecosistema estandar |
| Mistral Small 3.x 24B (referencia de clase) | 24B | no disponible en esta ficha | safetensors, GGUF, AWQ | Apache 2.0 | Amplia disponibilidad |
| Modelos 24B cuantizados a 4 bpw en GGUF | 24B | depende del runtime | Q4_K_M (~4,5 bpw) | segun base | llama.cpp, Ollama, vLLM |

La comparativa cuantitativa de rendimiento no esta disponible: el autor no publica benchmarks frente al modelo base ni frente a cuantizaciones GGUF equivalentes.

## Limitaciones y advertencias

- Precision degradada: SQNR minimo de 9,5871 dB en descompresion zero-shot; la calidad real de generacion no ha sido medida.
- Sin verificacion end-to-end: perplejidad, precision en tareas, velocidad y ajuste real en 8 GiB estan pendientes de evaluacion Stage-3.
- Formato propietario: requiere un runtime CUDA personalizado (`custom-cuda`) que entienda `.slqw v5`; no hay soporte en vLLM, llama.cpp, Ollama ni TGI.
- Sin vision ni audio: los 222 tensores de vision y proyector fueron eliminados; solo texto.
- Contexto no verificado: 16384 tokens declarados pero no comprobados en Stage-2.
- Idiomas no especificados: no hay lista de idiomas soportados.
- Riesgo de alucinacion: inherente al modelo base y potencialmente agravado por la cuantizacion agresiva; no hay evaluacion de fidelidad.
- Telemetria de energia ausente: no se pueden hacer afirmaciones de eficiencia energetica.
- Licencia Apache 2.0 heredada: permite uso comercial, pero el archivo incluye `NOTICE_UPSTREAM_LICENSE.txt` que debe conservarse.
- Repositorio de bajo uso: 158 descargas y 0 likes en el momento de la consulta; sin comunidad que valide el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/silimistral-24b-v2
- Modelo base: https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
