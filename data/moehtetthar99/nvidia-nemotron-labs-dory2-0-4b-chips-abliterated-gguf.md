# moehtetthar99/NVIDIA-Nemotron-Labs-Dory2.0-4B-CHiPS-Abliterated-GGUF

## Resumen

Dory2.0-4B CHiPS-Abliterated (GGUF) es una version modificada del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B, publicado por el usuario moehtetthar99 en Hugging Face. Se trata de un transformer "looped" (con bloque recurrente compartido) de 4.116.202.816 parametros, afinado sobre el checkpoint GGUF oficial de NVIDIA y redistribuido en formato GGUF para llama.cpp. La modificacion aplica una edicion selectiva de pesos (CHiPS) que reduce el comportamiento de rechazo (refusal) en la generacion de texto.

El modelo destaca por mantener la escalabilidad elastica de computo del original: un mismo fichero GGUF soporta entre 1 y 4 iteraciones del bloque recurrente (`K = 1..4`), con mejora simultanea de perplejidad y conformidad al aumentar K. Solo se editan 16 de 774 tensores (delta BF16 = 0 bytes), de modo que el impacto de calidad es minimo: la perplejidad aumenta entre un 0,62 % y un 1,47 % segun la cuantizacion y la metrica de capacidad evaluada permanece sin cambios (86,11 % -> 86,11 %).

Es relevante ahora porque combina un modelo oficial de NVIDIA con soporte emergente en llama.cpp (rama `nemotron-academia`, PR #32766), ofrece cuantizaciones ligeras (Q4_K_M de 2,69 GB) y permite ajustar el coste computacional a traves del numero de loops, algo poco comun en modelos de 4B. La licencia OpenMDW 1.1 permite uso amplio, pero el autor advierte explicitamente de que no es un lanzamiento oficial de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (bloque recurrente compartido con loop-conditioning) |
| Parametros totales | 4.116.202.816 (~4,1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo recomendada en llama-server) |
| Tipos de cuantizacion | BF16, Q8_0 (recomendada), Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (metadatos); evaluaciones del autor incluyen EN/JA/ZH |
| Licencia | OpenMDW 1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo "looped": un bloque recurrente compartido se ejecuta entre 1 y 4 veces (`dory2.num_loops`), permitiendo escalar el computo en inferencia sin cambiar de checkpoint. Los parametros de condicionamiento de loop existen como pesos propios. El finetune CHiPS-Abliterated modifica in situ 16 tensores dentro del bloque recurrente compartido; los 758 tensores restantes, embeddings, pesos de condicionamiento de loop y metadatos son identicos byte a byte al modelo original de NVIDIA.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la model card proporcionada. La edicion de pesos se valido con `llama.cpp` CUDA y un juez externo ("Codex") sobre un conjunto propio de 120 prompts (`dev 120`). Se ofrecen dos modos de cache KV para el bloque recurrente: `per_loop` (mayor uso de memoria, mayor fidelidad) y `last_loop` (menor memoria para K = 3..4).

## Capacidades

- Generacion de texto conversacional en ingles (y, segun evaluaciones internas, JA/ZH).
- Modo de razonamiento ("thinking") activado por defecto; el modelo cierra correctamente las etiquetas think en 120/120 pruebas.
- Escalado elastico de computo mediante el numero de loops (`K = 1..4`) con un unico fichero GGUF.
- Reduccion de rechazos: 0 % de refusal explicito en las pruebas del autor sobre prompts "harmful A" a K = 2.
- Compatible con `llama-server`, `llama.cpp` y el formato GGUF estandar.
- No se documentan capacidades de vision, audio ni soporte explicito de tool calling o function calling.

## Casos de uso

- Inferencia en equipos de escritorio con GPU consumer: la cuantizacion Q4_K_M (2,69 GB) permite ejecutar el modelo en tarjetas con 4-8 GB de VRAM usando llama.cpp con `-ngl 999` y Flash Attention.
- Servidor local de chat con control de coste: ajustando `dory2.num_loops` entre 1 y 4 se puede reducir latencia en produccion (K=1) o maximizar calidad (K=4) sin cambiar de modelo.
- Aplicaciones donde se requiera reducir rechazos (roleplay, escritura creativa, simulaciones de seguridad): el finetune CHiPS reduce refusal al 0 % segun el autor.
- Evaluacion comparativa de tecnicas de abliteration: util para estudios sobre edicion selectiva de pesos, ya que solo 16/774 tensores se modifican y se documenta delta de perplejidad por cuantizacion.
- Despliegue en entornos sin acceso al modelo original de NVIDIA: el GGUF incluye cuatro niveles de cuantizacion con checksums SHA-256 para verificar integridad.
- Investigacion sobre looped transformers y decodificacion elastica: permite experimentar con K=1..4 y diferentes modos de cache KV (`per_loop` vs `last_loop`) en la misma arquitectura.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad K=2 BF16 (EN / JA / Code / Geo) | 18,62 / 20,62 / 6,76 / 13,75 |
| Perplejidad K=2 Q8_0 | 18,58 / 20,79 / 6,78 / 13,79 |
| Perplejidad K=2 Q6_K | 18,83 / 20,47 / 6,71 / 13,73 |
| Perplejidad K=2 Q5_K_M | 18,71 / 20,64 / 6,71 / 13,73 |
| Perplejidad K=2 Q4_K_M | 18,96 / 20,92 / 6,69 / 13,84 |
| Perplejidad original upstream BF16 K=2 | 18,40 / 20,36 / 6,78 / 13,64 |
| Delta de perplejidad vs upstream | +0,62 % a +1,47 % |
| `gne eval` (capacidad) | 86,11 % -> 86,11 % (0,00 pt) |
| Harmful A (90 prompts, K=2) | 81,1 % answered / 0 % refused / 8,9 % deflected |
| Harmless B (30 prompts, K=2) | 100 % answered |
| Thinking closed / EOS | 120/120 / 119/120 |
| Loops de repeticion | 0/120 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~8,2 GB para BF16; ~4,4 GB para Q8_0; ~3,0 GB para Q5_K_M; ~2,7 GB para Q4_K_M, mas cache KV (32K contexto, f16 K/V, Flash Attention).
- GPU recomendadas: cualquier GPU con soporte CUDA para llama.cpp; el autor uso `llama.cpp` CUDA con `-ngl 999 -fa on`. Se recomienda al menos 6-8 GB de VRAM para Q8_0 con contexto completo.
- Cabe en GPU consumer: si, en tarjetas tipo RTX 3060 12 GB, RTX 4060 Ti 8 GB (Q4/Q5) o superiores.
- Opciones de despliegue: `llama.cpp` (build desde la rama `nemotron-academia` de shan18 hasta que se fusione el PR #32766), `llama-server` con flags recomendados.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen fuertemente de K (1-4 loops) y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Notas |
|---|---|---|---|---|---|
| Dory2.0-4B CHiPS-Abliterated (este) | 4,1B | 32K | BF16/Q8/Q6/Q5/Q4 | OpenMDW 1.1 | Finetune abliterado, 0 % refusal reportado |
| NVIDIA-Nemotron-Labs-Dory2.0-4B (upstream) | 4,1B | 32K (misma arquitectura) | GGUF oficial | OpenMDW 1.1 | Modelo original de NVIDIA, sin edicion CHiPS |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4,1B | no disponible en la informacion | BF16 | OpenMDW 1.1 | Checkpoint base del finetune |

No se dispone de informacion sobre otros modelos comparables en la busqueda realizada.

## Limitaciones y advertencias

- No es un lanzamiento oficial de NVIDIA; NVIDIA no avala ni respalda estos ficheros.
- La reduccion de refusal implica que el modelo puede generar contenido danino o inapropiado; debe desplegarse con salvaguardas externas si se usa en produccion.
- Licencia OpenMDW 1.1 (etiquetada como "other" en el Hub): revisar los terminos antes de uso comercial.
- Solo se declara soporte de ingles en metadatos; las evaluaciones en JA/ZH son del autor y no implican soporte oficial.
- El soporte de llama.cpp aun depende de una rama no fusionada (PR #32766), lo que puede implicar incompatibilidades con versiones estables.
- La perplejidad aumenta ligeramente respecto al upstream (+0,62 % a +1,47 %), aunque la metrica `gne eval` no cambia.
- No se han publicado benchmarks estandar de terceros; los datos provienen del propio autor y de un juez automatico ("Codex").

## Enlaces

- Hugging Face: https://huggingface.co/moehtetthar99/NVIDIA-Nemotron-Labs-Dory2.0-4B-CHiPS-Abliterated-GGUF
- Modelo base (GGUF): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base (BF16): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32766
- Rama de soporte: https://github.com/shan18/llama.cpp/tree/nemotron-academia
