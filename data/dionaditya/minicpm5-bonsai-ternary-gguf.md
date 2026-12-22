# dionaditya/minicpm5-bonsai-ternary-gguf

## Resumen

`dionaditya/minicpm5-bonsai-ternary-gguf` es un checkpoint GGUF experimental del modelo MoE MiniCPM5-15B-A2.5B (desarrollado por OpenBMB) publicado por el usuario dionaditya. Se trata de un prototipo de ternarizacion post-entrenamiento (PTQ) al estilo "Bonsai": todos los pesos del transformer se cuantizan a formato ternario Q2_0 (2,25 bits por peso, bloques de 64 pesos con escala fp16 y codigos {-1, 0, +1}), con una rotacion Hadamard plegada (`R = H D / sqrt(2048)`, semilla 1337) y embeddings/lm_head en F16.

El propio autor advierte explicitamente de que **no es un modelo utilizable**: la ternarizacion pura sin QAT colapsa la calidad y produce perplejidad de 74.640 en `wiki.test` (frente a 8,801 del BF16 original), con generacion codiciosa que degenera en bucles de tokens. Su valor es documental y de investigacion: demuestra que la rotacion Hadamard plegada es exacta (+0,09 % de PPL frente a BF16) y cuantifica cuanto degrada la ternarizacion sin reentrenamiento.

El modelo base MiniCPM5-15B-A2.5B tiene 15.002.556.640 parametros totales (MoE con 2,5B activos segun el nombre) y el repo GGUF ocupa 4,7 GB. Carga en `llama.cpp` upstream con la arquitectura `minicpm5_moe` (commit `d317870`) sin kernels personalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; arquitectura GGUF `minicpm5_moe` |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2,5B (segun nombre del modelo base: MiniCPM5-15B-A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternario Q2_0 (2,25 bpw, bloques de 64 pesos, escala fp16 + codigos {-1,0,+1}); token_embd/lm_head en F16; normas en F32 |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (archivo `minicpm5-bonsai-ternary-Q2_0.gguf`, 4,4 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 15B parametros totales con 2,5B activos. Sobre el se aplica un pipeline de ternarizacion PTQ "Bonsai-style": rotacion Hadamard plegada (`R = H D / sqrt(2048)`, semilla 1337) seguida de cuantizacion ternaria Q2_0 de todos los pesos del transformer. La rotacion se verifica como exacta (PPL 8,809 frente a 8,801 del BF16 original, +0,09 %).

No hubo entrenamiento adicional: es PTQ puro. El autor documenta que la ternarizacion sin QAT colapsa la calidad (PPL 74.640 frente a 8,801 del BF16) y que se necesita QAT para obtener pesos utilizables. Existe un checkpoint QAT posterior (LoRA-QAT sobre trits ternarios congelados, 48 pasos, ~25k tokens en V100) que reduce la PPL de 76.944 a 13.225 en 4 chunks, todavia lejos del profesor BF16 (18,72 en esos chunks).

## Capacidades

- Generacion de texto: teoricamente heredada del modelo base MiniCPM5, pero en la practica **no funcional** en este checkpoint (la generacion codiciosa produce bucles de tokens sin sentido).
- Razonamiento, codigo, matematicas y capacidades multilingues: no evaluables en este checkpoint por el colapso de calidad.
- Tool calling y function calling: no disponible / no verificable en este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no disponible / no verificable en este checkpoint.
- Capacidad especial: es un artefacto de investigacion para estudiar ternarizacion y rotaciones Hadamard en MoEs; no es un modelo para produccion.

## Casos de uso

- Investigacion sobre cuantizacion ternaria: analizar el efecto de la rotacion Hadamard plegada en MoEs comparando PPL frente a BF16, Q4_K_M y Q2_0 plano.
- Reproduccion de resultados: validar las cifras de PPL publicadas (74.640 en `wiki.test`, ctx 512, 8 chunks, V100) y el comportamiento de la generacion codiciosa.
- Desarrollo de pipelines QAT: usar este checkpoint PTQ como linea base negativa para entrenar y evaluar checkpoints QAT (como el LoRA-QAT del mismo autor).
- Benchmarking de `llama.cpp`: probar la arquitectura `minicpm5_moe` (commit `d317870`) y medir latencia/memoria de un MoE ternario de 4,4 GiB.
- Estudio de degradacion por cuantizacion extrema: comparar Q2_0 plano (PPL 290.647) frente a la variante Bonsai (PPL 74.640) para cuantificar la ganancia de la rotacion.
- Docencia y divulgacion: ilustrar por que la ternarizacion sin QAT no es viable en modelos MoE de 15B.
- **No recomendado** para atencion al cliente, generacion de codigo, agentes ni ningun uso en produccion: el propio autor lo etiqueta como prototipo no utilizable.

## Benchmarks y rendimiento

Mediciones publicadas por el autor (V100, `wiki.test`, contexto 512, 8 chunks):

| Modelo | Tamano | PPL |
|---|---:|---:|
| BF16 original | 28,0 GiB | 8,801 |
| FP16 rotado (comprobacion del fold) | 27,9 GiB | 8,809 |
| Q4_K_M | 9,1 GiB | 8,833 |
| Ternario Q2_0 solo expertos | 6,1 GiB | 119,8 |
| **Ternario Q2_0 Bonsai (este archivo)** | 4,4 GiB | **74.640** |
| Q2_0 plano de llama.cpp | 4,2 GiB | 290.647 |

Seguimiento QAT (LoRA-QAT sobre trits congelados, 48 pasos, ~25k tokens, V100, 4 chunks): PPL de 76.944 a 13.225 (5,8x mejor que PTQ), frente a 18,72 del profesor BF16 en esos mismos chunks.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,4 GiB de pesos en Q2_0, mas overhead de contexto y buffers KV; cabe holgadamente en GPUs consumer de 8 GB.
- GPU recomendadas: cualquier GPU con >= 8 GB (RTX 3060/4060/4090); el autor midio en V100.
- Cabe en consumer GPU: si, en RTX 3060 8 GB o superiores.
- Opciones de despliegue: `llama.cpp` upstream (arquitectura `minicpm5_moe`, commit `d317870`); no requiere kernels personalizados. Compatible con endpoints (`endpoints_compatible` en tags).
- Latencia y throughput: no disponibles. La generacion codiciosa degenera en bucles de tokens, por lo que las metricas de velocidad no son representativas de un uso real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (`wiki.test`, 8 chunks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B BF16 (base) | 15B (2,5B activos) | no disponible | 8,801 | other | Hugging Face (openbmb) |
| MiniCPM5-15B-A2.5B Q4_K_M | 15B | no disponible | 8,833 | other | GGUF comunitario |
| Ternario Q2_0 Bonsai (este) | 15B | no disponible | 74.640 | other | este repo |
| Ternario Q2_0 plano llama.cpp | 15B | no disponible | 290.647 | other | GGUF comunitario |
| Checkpoint QAT del mismo autor | 15B | no disponible | 13.225 (4 chunks) | other | `dionaditya/minicpm5-bonsai-ternary` |

## Limitaciones y advertencias

- **No utilizable en produccion**: el autor lo declara explicitamente como prototipo etiquetado; la generacion codiciosa produce bucles de tokens sin sentido.
- Colapso de calidad severo: PPL 74.640 frente a 8,801 del BF16 (mas de 8.000x peor), consecuencia de la ternarizacion sin QAT.
- Sesgos conocidos: no disponibles (el checkpoint no es evaluable).
- Riesgo de alucinacion: extremo; la salida degenera en repeticiones.
- Restricciones de licencia: licencia `other` heredada del modelo base; revisar los terminos de `openbmb/MiniCPM5-15B-A2.5B` antes de cualquier uso comercial.
- Idiomas soportados: no disponibles.
- Longitud de contexto: no disponible en la informacion proporcionada.
- Requiere QAT para obtener pesos ternarios utilizables; el checkpoint QAT del mismo autor sigue lejos del profesor BF16.

## Enlaces

- Repositorio GGUF: https://huggingface.co/dionaditya/minicpm5-bonsai-ternary-gguf
- Checkpoint QAT: https://huggingface.co/dionaditya/minicpm5-bonsai-ternary
- Codigo y resultados completos: https://github.com/dionaditya/minicpm5-bonsai-ternary
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
