# MistVVK/Qwen4-35B-A3B-MIX1

## Resumen

Qwen4-35B-A3B-MIX1 es una familia de cuantizaciones mixtas de precisión del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario MistVVK. No es un modelo entrenado desde cero, sino un conjunto de pesos comprimidos mediante una técnica propia denominada MIX1 v1, basada en cuantización trellis con rotación Walsh-Hadamard (fwht128) y asignación de precisión por experto. El objetivo es ofrecer el modelo MoE de Qwen4 en tamaños que van de 10,40 a 26,96 GiB de cuerpo, manteniendo la calidad lo más cerca posible del profesor BF16.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 40 capas y 256 expertos enrutados por capa (10.240 expertos en total), más tablas PLE externas compartidas. El repositorio incluye cinco niveles de compresión (`mix-xl`, `mix-l`, `mix-m`, `mix-s`, `mix-xs`) y dos GGUF externos para las tablas PLE (Q8_0 e IQ4_NL). Está pensado para ejecutarse con la herramienta XeStrata del propio autor.

La relevancia actual reside en que demuestra que una asignación de bits por experto guiada por estadísticas reales de enrutamiento puede superar a las cuantizaciones GGUF convencionales en la misma franja de tamaño, especialmente en tareas de código, matemáticas y tool calling estructurado. La licencia Apache 2.0 y el soporte multilingüe (inglés, japonés, chino, coreano, francés) lo hacen apto para uso comercial, aunque con matices importantes sobre el formato propietario `.mix`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con tablas PLE externas |
| Parametros totales | 20.480.458.752 (según safetensors del repo); el nombre comercial indica 35B |
| Parametros activos | No disponible (el nombre A3B sugiere ~3B activos, no confirmado en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MIX1 v1 (trellis IQR-V4, u2–u6 mix.mad1, i8 rotado), GGUF Q8_0 e IQ4_NL para PLE |
| Idiomas soportados | Inglés, japonés, chino, coreano, francés |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mix` (contenedor RAD v2 propietario) y GGUF para las tablas PLE |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutados por capa, lo que suma 10.240 expertos. Incorpora componentes denominados Hyper-Connections, indexadores QSA y parámetros GDN de convolución y estado, según detalla la model card del autor de la cuantización. Las tablas PLE (probablemente embeddings posicionales o de prompt) se distribuyen como archivos GGUF externos compartidos entre todas las variantes.

El proceso de cuantización MIX1 v1 combina un contenedor RAD v2 con codificaciones trellis IQR-V4 que aplican una transformada de Walsh-Hadamard de 128 puntos (fwht128) y un Viterbi tail-biting sobre una función de bytes con ancho de estado L=12. La calibración usa GPTQ con act-order y Hessiana completa. Cada uno de los 10.240 expertos recibe una asignación independiente de anchos de bits (u2 a u6 o i8 rotado) resuelta contra estadísticas reales de enrutamiento de la Pasada 1 (pi, n_eff y energía por capa), priorizando `down_proj` sobre `gate_up`. Las geometrías sensibles (normas, routers, Hyper-Connections, indexadores QSA, parámetros GDN y proyecciones PLE de la capa 1) se mantienen en BF16/F32 sin pérdida.

## Capacidades

- Generación de texto en inglés, japonés, chino, coreano y francés.
- Razonamiento matemático (evaluado en el split `math_reason` con KL muy bajo en las variantes grandes).
- Generación de código (split `code` con KL de 0,0304 en `mix-xl`).
- Tool calling y salidas estructuradas (split `structured_tool`, aunque con KL notablemente más alto que el resto).
- Conversación multi-turno (split `en_chat`).
- Capacidades multilingües específicas para japonés (split `ja_multi`).
- No se documentan capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Despliegue en servidores con VRAM limitada: la variante `mix-xs` (10,40 GiB de cuerpo) permite ejecutar un MoE de 40 capas en GPUs de 24 GB combinándola con el PLE IQ4_NL (10,73 GiB), aunque requiere verificar el solapamiento en memoria.
- Generación de código en producción: `mix-xl` obtiene el mejor KL en el split `code` (0,0304) frente a UD-Q6_K (0,0423), por lo que es adecuada para asistentes de programación donde la fidelidad al profesor BF16 es crítica.
- Razonamiento matemático: `mix-xl` logra KL 0,0055 en `math_reason`, el más bajo de la comparativa, lo que la hace apta para tutoría o resolución de problemas paso a paso.
- Atención al cliente multilingüe: el soporte de inglés, japonés, chino, coreano y francés permite cubrir mercados asiáticos y europeos con un único modelo, usando `mix-l` como equilibrio entre tamaño (18,93 GiB) y calidad (KL 0,0862).
- Tool calling en pipelines de agentes: aunque el KL en `structured_tool` es el más alto de todos los splits (0,3244 en `mix-xl`), sigue siendo mejor que UD-Q6_K (0,3888), por lo que es utilizable en orquestación de herramientas con validación posterior.
- Investigación sobre cuantización: el repo incluye scripts de evaluación (`eval_compare.py` en `MistVVK/llm-weight-tools`) y métricas KL/PPL/Top-1 reproducibles, lo que lo convierte en un banco de pruebas para estudiar el impacto de la asignación de bits por experto.
- Experimentación con formatos propietarios: útil para equipos que quieran evaluar el contenedor RAD v2 y la herramienta XeStrata frente a llama.cpp u otros runners.

## Benchmarks y rendimiento

Evaluación contra el profesor BF16 (`teacher_ppl = 13.3394`) sobre 6.483 posiciones de next-token del split `eval` (12 documentos, 5 dominios), con KL en FP64 sobre vocabulario completo de 248.320 tokens.

| Modelo | Formato | Cuerpo (GiB) | KL ↓ | PPL | Top-1 ↑ | ja_multi KL | en_chat KL | code KL | math_reason KL | structured_tool KL |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| UD-Q6_K | GGUF | 27,18 | 0,07510 | 13,349 | 92,69% | 0,0394 | 0,0349 | 0,0423 | 0,0069 | 0,3888 |
| mix-xl | MIX1 | 26,96 | 0,06379 | 13,369 | 93,18% | 0,0296 | 0,0391 | 0,0304 | 0,0055 | 0,3244 |
| UD-Q4_K_XL | GGUF | 23,02 | 0,09785 | 13,337 | 90,78% | 0,0638 | 0,0554 | 0,0579 | 0,0110 | 0,4420 |
| UD-IQ4_XS | GGUF | 19,11 | 0,10814 | 13,174 | 89,63% | 0,0875 | 0,0607 | 0,0633 | 0,0161 | 0,4443 |
| mix-l | MIX1 | 18,93 | 0,08620 | 13,053 | 91,08% | 0,0550 | 0,0577 | 0,0547 | 0,0098 | 0,3619 |
| mix-m | MIX1 | 15,23 | 0,14307 | 13,359 | 88,45% | 0,1008 | 0,0938 | 0,0830 | 0,0215 | 0,5904 |
| UD-Q2_K_XL | GGUF | 15,05 | 0,18518 | 11,878 | 86,07% | 0,1768 | 0,1207 | 0,1042 | 0,0385 | 0,6451 |
| mix-s | MIX1 | 12,44 | 0,19855 | 13,204 | 84,99% | 0,1858 | 0,1847 | 0,1059 | 0,0387 | 0,5640 |
| UD-IQ2_XS | GGUF | 12,06 | 0,29863 | 11,027 | 81,72% | 0,3220 | 0,1719 | 0,1803 | 0,0600 | 0,9890 |
| mix-xs | MIX1 | 10,40 | 0,29592 | 13,501 | 81,14% | 0,2987 | 0,2755 | 0,1634 | 0,0736 | 0,7614 |

En todas las franjas de tamaño comparables, las variantes MIX1 obtienen menor KL y mayor Top-1 que las GGUF equivalentes de Unsloth. La ventaja es más marcada en `code` y `math_reason`; en `en_chat` la diferencia es menor y en algunos casos UD-Q6_K supera a mix-xl (0,0349 frente a 0,0391).

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la variante elegida. `mix-xs` (10,40 GiB) + PLE IQ4_NL (10,73 GiB) requiere aproximadamente 21 GiB más overhead de activaciones; `mix-xl` (26,96 GiB) + PLE Q8_0 (20,27 GiB) supera los 47 GiB solo en pesos.
- GPU recomendadas: A100 80 GB o H100 para las variantes `mix-xl` y `mix-l` con PLE Q8_0; RTX 4090 (24 GB) podría alojar `mix-xs` con PLE IQ4_NL, aunque el margen es muy ajustado.
- Cabe en GPU de consumo: solo las variantes más pequeñas con PLE IQ4_NL, y con riesgo de OOM por activaciones y caché KV.
- Opciones de despliegue: el autor indica que los archivos `.mix` están construidos para XeStrata (repositorio `MistVVK/XeStrata`). Las tablas PLE son GGUF estándar, pero el cuerpo `.mix` no es un GGUF convencional, por lo que no es directamente compatible con llama.cpp, Ollama, vLLM o TGI sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MIX1 (mix-xl) | 20,48B (repo) | No disponible | `.mix` + GGUF PLE | Apache 2.0 | Hugging Face, runner XeStrata |
| Qwen4-35B-A3B UD-Q6_K (Unsloth) | No disponible | No disponible | GGUF | Apache 2.0 (heredada) | Hugging Face, llama.cpp |
| Qwen4-35B-A3B UD-Q4_K_XL (Unsloth) | No disponible | No disponible | GGUF | Apache 2.0 (heredada) | Hugging Face, llama.cpp |
| Qwen4-35B-A3B UD-IQ2_XS (Unsloth) | No disponible | No disponible | GGUF | Apache 2.0 (heredada) | Hugging Face, llama.cpp |

La comparativa se limita a las cuantizaciones GGUF de Unsloth incluidas en los benchmarks del autor. No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El formato `.mix` es propietario y solo está soportado por XeStrata; no es compatible con el ecosistema GGUF estándar (llama.cpp, Ollama, vLLM, TGI) sin conversión.
- El KL en `structured_tool` es alto en todas las variantes (0,3244 en mix-xl, 0,7614 en mix-xs), lo que indica degradación notable en tool calling estructurado respecto al profesor BF16.
- En `en_chat`, mix-xl es ligeramente peor que UD-Q6_K (0,0391 frente a 0,0349), por lo que la ventaja no es uniforme en todos los dominios.
- El número de parámetros reportado (20,48B) no coincide con el nombre comercial (35B); conviene verificar con el modelo base antes de dimensionar infraestructura.
- La longitud de contexto no está documentada en la información disponible; no se puede garantizar el comportamiento en ventanas largas.
- El modelo base Qwen4-35B-A3B puede heredar sesgos de sus datos de entrenamiento; no se documentan mitigaciones específicas.
- Riesgo de alucinación inherente al modelo base, potencialmente amplificado en las variantes más comprimidas (`mix-s`, `mix-xs`), donde el Top-1 cae al 81–85%.
- El repositorio tiene 0 likes y 126 descargas, lo que sugiere poca validación comunitaria independiente de los resultados reportados por el autor.
- La licencia Apache 2.0 permite uso comercial, pero el uso del runner XeStrata y del formato RAD v2 debe revisarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MistVVK/Qwen4-35B-A3B-MIX1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runner XeStrata: https://github.com/MistVVK/XeStrata
- Herramientas de evaluación: `MistVVK/llm-weight-tools` (referenciado en la model card, sin URL directa en la información disponible)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
