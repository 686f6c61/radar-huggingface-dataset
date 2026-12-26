# executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-Strata

## Resumen
Qwen4-35B-A3B-JA-SelfCleanV2-u65-Strata es una adaptación al japonés, en formato nativo `.strata` (strata_v1.2), del modelo MoE `strata-engine/Qwen4-35B-A3B-Strata`, a su vez derivado de `Qwen/Qwen4-35B-A3B`. Lo publica el usuario de Hugging Face `executionakata` y su objetivo es conservar íntegra la geometría y los pesos cuantizados del contenedor original (`±0 B` de variación de tamaño) mientras se sustituye únicamente la Sección 1 (S1) por un LoRA japonés propio 100% Apache-2.0 (`Self Clean v2`, `scale=0.65`) junto con una `lm_head.weight` condicional japonesa de la versión v0.6.0 con 53.510 filas puestas a cero, lo que elimina el «leak» de chino simplificado y hangul en la salida.

Se distribuye en tres packs de cuantización nativa `.strata` (`Ultra` 28,08 GB / 6,21 bpw, `Balanced-v3` 24,87 GB y `Compact-v3` 15,26 GB) y dos perfiles (`Coding` y `Novel`), con un total de seis configuraciones dentro de un repositorio de 136,4 GB. Resulta relevante porque demuestra que se puede aplicar un ajuste japonés preciso sin degradar la cuantización v3 QAT del modelo base: el pack `Balanced-v3 + u65` alcanza menor perplejidad que la referencia `UD-Q8_K_XL` pese a ocupar menos espacio, con 104,5 tok/s medidos en una RTX 4070 Ti SUPER de 16 GB de un solo GPU.

El soporte se limita a japonés e inglés, y el uso en producción exige copiar del repositorio upstream el tokenizador y las tablas PLE, además de aplicar ajustes de muestreo concretos (`top_k=20`).

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), según los sufijos `35B-A3B` (35B totales, 3B activos) |
| Parámetros totales | 35B (según nomenclatura del modelo base) |
| Parámetros activos | 3B (según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `.strata` nativo: `Ultra` (6,21 bpw), `Balanced-v3` (v3 QAT, 24,87 GB), `Compact-v3` (v3 QAT, 15,26 GB); recodificación estocástica `S8_K` (escala efectiva mediana 0,6489/0,6500); PLE en `Q8_0` / `BF16` / `Q4` según el companion usado |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` v1.2 (contenedor de 6 secciones S0–S5); con conversión oficial a GGUF mediante `qwen4_strata_to_gguf.py` + `qwen4_strata_pack_fix.py --q4s` |
| Relación con el modelo base | cuantizado / adaptación nativa del pack `strata_v1.2` |
| Tamaño del repositorio | 136,4 GB (6 configuraciones) |

## Arquitectura y entrenamiento
El modelo parte de `strata-engine/Qwen4-35B-A3B-Strata`, un contenedor `.strata` v1.2 de seis secciones (S0–S5) con expertos enrutados en la sección S4 y un esquema de cuantización QAT v3 denominado `v3_antiloop_langdrift_wsp_qat`, que incorpora mecanismos anti-bucle y contra el desvío de idioma. La adaptación japonesa no sobrescribe los pesos QAT upstream: los fusiona por adición sobre la transformación inversa `FWHT-128` y los recodifica con el esquema determinista estocástico `S8_K`, motivo por el que el tamaño del contenedor no cambia (`±0 B`). Las secciones S0, S2, S3, S4 (expertos enrutados) y S5 son byte a byte idénticas al original, con verificación SHA-256 de las seis secciones.

El ajuste añade un LoRA japonés propio (`Self Clean v2`, `scale=0.65`, licencia Apache 2.0) aplicado únicamente a S1 y una `lm_head.weight` condicional de la versión v0.6.0 con 53.510 filas forzadas a cero, distinta para los perfiles `Coding` y `Novel`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni métodos de alineación como RLHF o DPO del modelo base. En ejecución se recomienda acompañar el pack con las tablas PLE del repositorio upstream o, para evitar bucles de razonamiento, con el archivo de n-gramas `Qwen4-35B-A3B-ngram-BF16.gguf` de ISTA-DASLab.

## Capacidades
- Generación de texto en japonés e inglés, con tags `japanese`, `coding` y `creative-writing`.
- Codificación: el perfil `Coding` obtiene la perplejidad más baja en el subconjunto `code` (1,845).
- Escritura creativa y novela larga: el perfil `Novel` está optimizado para narrativa en japonés.
- Reducción de fugas de idioma: el perfil v0.6.0 elimina caracteres no JIS y hangul en las etiquetas think y en el texto (medido `non_jis=0 / hangul=0 / en_slip=0`) y corrige vocabulario chino en la salida del cuerpo.
- Razonamiento tipo agente: el benchmark incluye un subconjunto `agent`; no se especifica si existe soporte de tool calling explícito.
- Soporte de modo pensamiento (thinking) con parámetros de muestreo recomendados.
- Resumen de documentos largos: validado con una acta de 6.241 tokens resumida en 21,5 s.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso
- Generación de código y asistencia de programación en proyectos con equipo japonés: el perfil `Coding` mantiene la perplejidad en código en 1,845, por debajo de `UD-Q8_K_XL` (1,874), con un contenedor de 24,87 GB apto para GPU de 24 GB.
- Escritura creativa y novelas largas en japonés: el perfil `Novel` alcanza 104,5 tok/s en una RTX 4070 Ti SUPER de 16 GB, 1,85× el stock (56,5 tok/s), lo que permite generar capítulos de forma interactiva en local.
- Resumen de actas y documentos corporativos en japonés: se ha probado con un documento de 6.241 tokens resumido en 21,5 s (66,1 tok/s de pared) respondiendo correctamente a condiciones de detalle.
- Agentes de razonamiento en japonés: el subconjunto `agent` baja de 32,543 de perplejidad (stock) a 23,298 con el ajuste, y el modelo incorpora entrenamiento QAT anti-bucle y anti-desvío de idioma.
- Despliegue en estaciones de trabajo con 12–16 GB de VRAM: `Compact-v3` ocupa 15,26 GB y arranca en 15–16 s en un único GPU, adecuado para herramientas internas de traducción o redacción asistida.
- Entornos sensibles al idioma donde la salida no debe mezclar caracteres chinos ni hangul: la `lm_head` condicional con 53.510 filas a cero reduce el riesgo de contaminación léxica en aplicaciones de cara al cliente japonés.
- Evaluación e investigación de cuantización MoE: la publicación ofrece mediciones de perplejidad y de divergencia KL frente a GGUF Q8/Q4 en 5.994 posiciones, útil para estudiar métodos de fusión de LoRA sobre pesos QAT.

## Benchmarks y rendimiento
Medidos con `Balanced-v3` sobre Strata `0.1.94` con PLE `Q8_0`, en 5.994 posiciones:

| Modelo | `all` PPL ↓ | `ja_novel` ↓ | `code` ↓ | `english` ↓ | `agent` ↓ | KL vs `UD-Q8_K_XL + u65` ↓ | Top-1 ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Balanced-v3.strata` Stock (referencia) | 8,227 | 36,502 | 1,947 | 5,291 | 32,543 | 0,0636 (vs Unsloth Stock) | 91,02% |
| **`Balanced-v3.strata + u65 Coding` (este repo)** | **7,296** | **28,815** | **1,845** | **5,153** | **23,298** | **0,04511** (ja 0,0319; code 0,0104) | **92,49%** |
| `UD-Q8_K_XL + u65 Coding` (37,75 GiB) | 7,503 | 29,104 | 1,874 | 5,240 | 25,992 | 0,00000 | 100,00% |
| `UD-Q4_K_XL + u65 Coding` (23,02 GiB) | 7,557 | 29,456 | 1,893 | 5,259 | 26,405 | 0,03852 | 92,71% |
| `GSQ-RCO Q4_K_S + u65 Coding` (19,49 GiB) | 7,503 | 29,623 | 1,864 | 5,263 | 25,352 | 0,05374 | 91,52% |

No se han publicado resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son perplejidad y KL sobre un conjunto interno.

## Requisitos de hardware
- VRAM según pack: `Compact-v3` 15,26 GB (GPU de 12–16 GB); `Balanced-v3` 24,87 GB (GPU de 24 GB); `Ultra` 28,08 GB (GPU de 32 GB). Hay que sumar el companion PLE (`Q8_0`, `BF16` o `Q4`).
- GPU recomendadas por pack: 12–16 GB para `Compact-v3` (RTX 4070 Ti SUPER validado), 24 GB para `Balanced-v3` (RTX 3090 / 4090), 32 GB o más para `Ultra`.
- Cabe en GPU consumer: sí, con `Compact-v3` en tarjetas de 16 GB como la RTX 4070 Ti SUPER.
- Despliegue: Strata `0.1.94` con conversión oficial a GGUF (`qwen4_strata_to_gguf.py` y `qwen4_strata_pack_fix.py --q4s`); no se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Restricción multi-GPU: con `.strata` Q4S `S_K`, `--expert-cache-device1 auto` no está soportado y se detiene, por lo que hay que ejecutar con un único GPU (`CUDA_VISIBLE_DEVICES=0`).
- Rendimiento medido: arranque en 15–16 s; `Novel` 104,5 tok/s; con prefijo largo de 6,2K tokens, 66,1 tok/s de pared.
- Muestreo obligatorio: `top_k=20` (o `min_p >= 0.01`) y valores recomendados `temperature=1.0, top_p=0.95, top_k=20, min_p=0.0, presence_penalty=0.0, repeat_penalty=1.0`.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | `all` PPL (5.994 pos.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Este repo (`Balanced-v3 + u65 Coding`)** | 35B totales / 3B activos | no disponible | 7,296 | Apache 2.0 | `.strata` nativo |
| `strata-engine/Qwen4-35B-A3B-Strata` Stock (Balanced-v3) | 35B / 3B | no disponible | 8,227 | Apache 2.0 (según repositorio upstream) | `.strata` nativo |
| `UD-Q8_K_XL + u65 Coding` (Unsloth GGUF) | 35B / 3B | no disponible | 7,503 | Apache 2.0 | GGUF, 37,75 GiB |
| `GSQ-RCO Q4_K_S + u65 Coding` | 35B / 3B | no disponible | 7,503 | Apache 2.0 | GGUF, 19,49 GiB |

No hay datos disponibles de otros modelos comparables de la categoría MoE 35B/3B fuera de la familia Qwen4 y sus derivados de cuantización.

## Limitaciones y advertencias
- Riesgo de bucles de razonamiento: el propio autor recomienda usar el companion `Qwen4-35B-A3B-ngram-BF16.gguf` de ISTA-DASLab o tablas PLE cuantizadas para mitigarlo.
- Sin muestreo configurado (`top_k=20` o equivalente) el modelo puede degradarse; los valores recomendados son los indicados en la sección de hardware.
- Soporte limitado a japonés e inglés; el resto de idiomas no está garantizado even con los controles anti-leak.
- Contexto máximo no documentado, lo que impide planificar aplicaciones con ventanas de contexto largas sin pruebas propias.
- Multi-GPU no soportado en la ruta `.strata` Q4S con caché de expertos en dispositivo 1; fuerza despliegues de uno a tres GPU según el pack.
- `lm_head` con 53.510 filas puestas a cero: es una modificación agresiva que puede penalizar la generación fuera del dominio japonés o de vocabulario poco frecuente; conviene evaluar con el perfil adecuado (`Coding` vs `Novel`).
- El repositorio no incluye tokenizador ni tablas PLE; sin los companions del upstream el modelo no arranca.
- No se documentan sesgos específicos, pero al ser una adaptación de un modelo MoE multilingüe cuantizado, los sesgos heredados del modelo base no están auditados en la información disponible.
- El proyecto se actualiza en iteraciones frecuentes (v0.6.0) con perfiles y repositorios paralelos (`SC117`, `CHiPS-Abliterated`, `GSQ-RCO`), por lo que la trazabilidad de artefactos puede complicarse en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-Strata
- Modelo base upstream: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante sin censura SC117 `.strata`: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-Strata
- Variante GGUF estándar: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF
- Variante SC117 GGUF: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF
- Variante CHiPS-Abliterated GGUF: https://huggingface.co/executionakata/Qwen4-35B-A3B-CHiPS-JA-SelfCleanV2-u65-GGUF
- Variante ligera GSQ-RCO: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Variante ligera GSQ-RCO sin censura: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Kit de herramientas (cabeza individual, sondas `.npz`, scripts): https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
