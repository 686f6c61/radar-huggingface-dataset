# moeinference/OLMoE-1B-7B-zmoe

## Resumen

OLMoE-1B-7B-zmoe es una cuantización pre-calibrada del modelo OLMoE-1B-7B-0125-Instruct de Allen AI, publicada por moeinference para el motor de inferencia ZeroMoE. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 16 capas, 64 expertos por capa y enrutamiento top-8, lo que da 7.000 millones de parámetros totales de los que solo 1.000 millones se activan por token. Esta versión no empaqueta un único tensor de 4 bits, sino que divide cada experto en dos ficheros de planos de bits alineados a 4 KB, ordenados por frecuencia de enrutamiento Zipf, de modo que un mismo directorio sirve para cuatro perfiles de ejecución con distinta precisión y colocación de memoria.

La propuesta resuelve el problema de desplegar un MoE de 7B en hardware de consumo (24 GB) sin renunciar a la calidad de 4 bits cuando se necesita. El perfil N reconstruye el valor exacto de 4 bits combinando el plano alto (2,50 bits/peso) residente en HBM con el plano bajo (2,00 bits/peso) en memoria unificada, y el motor usa decodificación especulativa auto-generada leyendo solo el plano alto, con una tasa de aceptación del 96,15 % en NVIDIA L4.

Es relevante ahora porque demuestra una vía práctica de cuantización progresiva para MoE con throughput superior a mlx-lm 4-bit y llama.cpp Q4_K_M en Apple M5, manteniendo licencia Apache-2.0 y compatibilidad con la API de OpenAI mediante el servidor integrado de ZeroMoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (16 capas, 64 expertos por capa, enrutamiento top-8) |
| Parametros totales | 7.000 millones (modelo base OLMoE-1B-7B) |
| Parametros activos | 1.000 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Bit-plane 2+2 (perfiles L, N, M, S); 4,50 bits/peso en L y N, 3,00 en M, 2,50 en S |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.zmoe` (ficheros `experts_hi.bin` y `experts_lo.bin` con planos de bits alineados a 4 KB) |

## Arquitectura y entrenamiento

El modelo base OLMoE-1B-7B-0125-Instruct es un transformer decoder-only con mezcla de expertos: 16 capas, cada una con 64 expertos y enrutamiento top-8, lo que activa 1B de los 7B parámetros por token. La versión publicada aquí no reentrena el modelo, sino que aplica una cuantización post-entrenamiento en formato de planos de bits progresivos. Cada experto se descompone en un plano alto (`experts_hi.bin`) a 2,50 bits/peso que contiene los 2 bits superiores más metadatos de escala y cero por grupo de 64, y un plano bajo (`experts_lo.bin`) a 2,00 bits/peso con los 2 bits de refinamiento inferiores. Los expertos se ordenan por frecuencia de enrutamiento Zipf calculada offline antes de la división.

La innovación técnica clave es la decodificación especulativa auto-generada sobre el plano alto: durante el borrador se leen solo los pesos `Hi-2.5b` residentes, sin tráfico PCIe y sin descartar expertos enrutados, y en la verificación el kernel reconstruye `(q_hi << 2) | q_lo` para igualar la perplejidad del perfil 4-bit completo. El diseño se apoya en trabajos previos: Any-Precision LLM (Park et al., ICML 2024), D2MoE (Wang et al., MobiCom 2025), BitNest (arXiv:2610.02800), Eliseev & Mazur (arXiv:2312.17238) y MC-MoE (ICLR 2025). No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO en esta publicación.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a instrucciones, heredados del modelo base Instruct.
- Generación de código, evaluada en el benchmark HumanEval por el autor.
- Cuantización progresiva en tiempo de carga: el mismo directorio `.zmoe` sirve para los perfiles L, N, M y S sin re-descarga.
- Decodificación especulativa auto-generada con el plano alto como modelo borrador.
- Servidor HTTP compatible con la API `/v1` de OpenAI mediante `zmoe run olmoe --serve --port 8000`.
- Soporte de tool calling, agentes o modos de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en portátil de 24 GB: con el perfil M (3,00 bits/peso, 25 % de expertos Zipf en 4 bits y el resto en 2,5 bits) el modelo cabe en memoria unificada de un Apple M5 y ofrece 183,53 tok/s, adecuado para asistentes locales de código y chat.
- Servicio de inferencia en GPU de gama media: en una NVIDIA L4 de 24 GB, el perfil N con especulación sobre el plano alto alcanza 136,64 tok/s con paridad greedy 128/128 frente a 4 bits de 1 token, útil para APIs internas de generación.
- Generación de código en pipelines de CI/CD: el modelo base está evaluado en HumanEval y el motor expone un endpoint compatible con OpenAI, lo que permite integrarlo en herramientas de revisión o autocompletado sin cambiar el cliente.
- Evaluación de técnicas de cuantización: investigadores pueden comparar los cuatro perfiles sobre el mismo checkpoint y medir el impacto en perplejidad WikiText-2 (11,7901 en L frente a 16,7065 en M) sin recalibrar.
- Prototipado de asistentes conversacionales con presupuesto de VRAM ajustado: el perfil S (2,50 bits/peso, solo `experts_hi.bin`) reduce la huella para entornos con menos de 24 GB, a costa de calidad.
- Despliegue en clústeres heterogéneos: al separar plano alto en HBM y plano bajo en memoria unificada, el perfil N permite usar GPU con VRAM limitada manteniendo la calidad exacta de 4 bits.
- Investigación en decodificación especulativa para MoE: la tasa de aceptación del 96,15 % y el `tpv=4,70` documentados sirven como referencia para comparar estrategias de borrador.

## Benchmarks y rendimiento

Perplejidad en WikiText-2 (`wikitext-2-raw-v1` test, `seq_len=1024`, 102.300 tokens, chunks no solapados con teacher forcing):

| Perfil | Precisión y colocación | Bits/peso MoE | PPL WikiText-2 |
|---|---|---:|---:|
| L | 100 % 4-bit (`Hi + Lo` fusionados en HBM/memoria unificada) | 4,50 | 11,7901 |
| N | 2+2 anidado exacto 4-bit (`Hi-2.5b` en HBM + `Lo-2.0b` en UVA) | 4,50 | 11,7916 |
| M | 25 % expertos Zipf en 4-bit + 75 % cola en `Hi-2.5b` | 3,00 | 16,7065 |
| S | 100 % `Hi-2.5b` (solo `experts_hi.bin`) | 2,50 | no disponible (tier compacto) |

Throughput en HumanEval (decodificación greedy, `temperature=0`, `max_new_tokens=128`):

| Hardware | Motor / perfil | tok/s |
|---|---|---:|
| Apple M5 24 GB | ZeroMoE perfil M | 183,53 |
| Apple M5 24 GB | ZeroMoE perfil L | 99,23 |
| Apple M5 24 GB | mlx-lm 4-bit | 96,73 |
| Apple M5 24 GB | llama.cpp Q4_K_M | 85,97 |
| NVIDIA L4 24 GB | ZeroMoE perfil N con especulación `BitPlane-Hi` | 136,64 |

En NVIDIA L4 el perfil N registra 96,15 % de aceptación de borrador, `tpv=4,70` y paridad greedy 128/128 frente a 4 bits de 1 token. Los resultados brutos están en `benchmarks/v100/` del repositorio del motor.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3,9 GB; el perfil S (2,50 bits/peso) es el más ligero, el perfil M (3,00 bits/peso) intermedio y los perfiles L y N (4,50 bits/peso) los más exigentes en memoria rápida.
- GPU recomendadas: NVIDIA L4 24 GB validada por el autor; Apple M5 con 24 GB de memoria unificada validada.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB como la L4 o en equipos Apple con 24 GB de memoria unificada. Para GPUs de 16 GB o menos no hay datos publicados.
- Opciones de despliegue: motor ZeroMoE (`pip install zeromoe`, comando `zmoe run olmoe`), con perfiles L, N, M y S y servidor HTTP compatible con `/v1` (`--serve --port 8000`). También se compara con mlx-lm 4-bit y llama.cpp Q4_K_M, pero el formato `.zmoe` requiere el motor ZeroMoE.
- Latencia y throughput: 183,53 tok/s (M5, perfil M), 99,23 tok/s (M5, perfil L), 136,64 tok/s (L4, perfil N). No se publican latencias de primer token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OLMoE-1B-7B-zmoe | 7B totales / 1B activos | no disponible | Bit-plane 2+2 (2,50–4,50 bits/peso) | Apache-2.0 | Hugging Face, motor ZeroMoE |
| allenai/OLMoE-1B-7B-0125-Instruct (base) | 7B totales / 1B activos | no disponible | BF16 original | Apache-2.0 | Hugging Face |
| OLMoE-1B-7B en mlx-lm 4-bit | 7B totales / 1B activos | no disponible | 4-bit | Apache-2.0 | Hugging Face, mlx-lm |
| OLMoE-1B-7B en llama.cpp Q4_K_M | 7B totales / 1B activos | no disponible | 4-bit Q4_K_M | Apache-2.0 | Hugging Face, llama.cpp |

En throughput sobre Apple M5, ZeroMoE perfil M (183,53 tok/s) supera a mlx-lm 4-bit (96,73 tok/s) y a llama.cpp Q4_K_M (85,97 tok/s) según los datos del autor. No se dispone de comparación de benchmarks de calidad (MMLU, GSM8K) frente a estos motores en la información proporcionada.

## Limitaciones y advertencias

- La perplejidad se degrada notablemente en el perfil M (16,7065 frente a 11,7901 en L): usar M o S solo cuando el presupuesto de memoria lo exija.
- El perfil S no publica valor de perplejidad, solo se describe como "tier compacto"; no hay garantía cuantificada de calidad.
- El formato `.zmoe` requiere el motor ZeroMoE; no es directamente cargable en vLLM, TGI, llama.cpp u Ollama.
- No se especifican los idiomas soportados ni la longitud de contexto en la información disponible.
- El modelo base puede presentar sesgos y alucinaciones propios de un modelo Instruct de 7B; la cuantización agresiva puede amplificarlos.
- El repositorio no registra descargas ni likes y fue creado en diciembre de 2026; la madurez y el soporte del ecosistema ZeroMoE son limitados.
- Los benchmarks de throughput proceden del propio autor; conviene replicarlos antes de usarlos en decisiones de producción.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de las licencias de las técnicas citadas (Any-Precision LLM, D2MoE, BitNest, MC-MoE) si se reimplementa el formato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moeinference/OLMoE-1B-7B-zmoe
- Modelo base: https://huggingface.co/allenai/OLMoE-1B-7B-0125-Instruct
- Repositorio del motor ZeroMoE: https://github.com/moeinference/zeromoe
- Benchmarks del motor: https://github.com/moeinference/zeromoe/tree/main/benchmarks/v100
- Paper BitNest: arXiv:2610.02800
- Paper Eliseev & Mazur: arXiv:2312.17238
