# BlairQ/qwen3.8_27b_idiotSavant_sm_86_dflash2

## Resumen

`BlairQ/qwen3.8_27b_idiotSavant_sm_86_dflash2` es un modelo borrador (drafter) de decodificación especulativa basado en DFlash2, afinado específicamente para el modelo objetivo `BlairQ/qwen3.8_27b_idiotSavant_sm_86`. No es un modelo autónomo de generación: su función es proponer bloques de tokens que el modelo objetivo verifica, acelerando la inferencia agéntica de código. Lo publica el usuario de Hugging Face BlairQ (organización idiotsavant-labs en GitHub).

La arquitectura es un transformer de 5 capas con difusión por bloques (block-diffusion), bloque de 8 tokens y un selector top-16 de candidatos para especulación en árbol. Se distribuye cuantizado en int4 W4A16 con `compressed-tensors` (grupo 128, RTN simétrico), con un tamaño de repo de 2,6 GB y unos 1,2 GB de pesos del drafter. Los parámetros totales no están verificados y no deben inferirse a partir del recuento de parámetros.

Su relevancia actual radica en que el modelo objetivo mantiene el residual stream en una base rotada (Hadamard por bloques aleatorizado) para evitar el recorte de activaciones int8, lo que rompe el supuesto de compartición de embedding y `lm_head` con un drafter estándar. Este drafter pliega la rotación inversa en su capa `fc` y requiere un vLLM modificado (`vllm-idiotsavant`) que des-rota en línea el embedding compartido y el `lm_head`. Con ese stack, en 2× RTX 3090 alcanza 238,1 tok/s en prosa, 217,5 tok/s en código con etiquetas think y 241-244 tok/s en código puro, con hasta 5,72 de longitud media de aceptación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas con block-diffusion DFlash2 (drafter de decodificación especulativa); bloque de 8 tokens, selector top-16 |
| Parámetros totales | No disponible (recuento de parámetros sin verificar; no se debe inferir el tamaño de los pesos) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int4 W4A16, simétrico, grupo 128 (RTN), formato `compressed-tensors`; el drafter ocupa unos 1,2 GB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`compressed-tensors` W4A16); librería `transformers` |

## Arquitectura y entrenamiento

El drafter parte de `incoai/Qwen3.8-27B-DFlash2` en BF16. Para que funcione con el objetivo rotado, la rotación inversa se pliega dentro de la capa `fc` (`W_c·Rᵀ` por cada bloque de 5120), de modo que `fc` lee 5 estados ocultos del objetivo (capas 5, 19, 33, 47 y 61) en la misma base que el objetivo. El embedding y el `lm_head` se comparten con el objetivo, pero el servidor los des-rota en línea: el embedding se almacena como `E·Rᵀ` y el `lm_head` como `W·diag(g_final)·Rᵀ`, alimentándose con `(h / g_final)·Rᵀ`. El drafter no se rota por completo porque sus `k_proj`/`v_proj` sirven dos flujos bajo normas distintas (`hidden_norm` e `input_layernorm`), y ningún peso rotado único puede plegar ambas.

El entrenamiento se hizo directamente desde la publicación de Inco, sin modelo intermedio. Se capturaron 840 peticiones reales de codificación agéntica (tareas de SWE-rebench con herramientas, excluyendo los repositorios del banco de evaluación), regeneradas por el objetivo servido (int4 × int8, rotado, especulación en árbol, perfil de muestreo de código). Las etiquetas son el top-16 por token del objetivo y las características son la salida de la `fc` servida. Se aplicó LoRA r=64 sobre las 7 lineales de las 5 capas, 1 época, lr 1e-4, batch 32, con pérdida 0,9·TV + 0,1·CE frente al top-16 y AUF (se detiene en la primera posición que sería rechazada). La convolución, la `fc`, las normas y el selector quedaron congelados; posteriormente se cuantizó a RTN W4A16 g128 de forma determinista. El 2026-10-03 se añadió una época más con la misma receta partiendo de la versión anterior.

## Capacidades

- Generación de propuestas de tokens en bloques de 8 para decodificación especulativa en árbol (top-16 candidatos por token).
- Aceleración de inferencia de código agéntico con herramientas, perfil de muestreo de código y etiquetas think en el objetivo.
- Reducción del coste por paso en el servidor: las 10 proyecciones `kernel_projection` del drafter (`[1280, 5120]` en fp16) se cuantizan a Marlin W8A16 al cargar (+97 µs/paso, −65 MB de VRAM por tarjeta) y la `_grouped_conv` usa un kernel fusionado bit-exacto `sk105_dflash_conv` (de 16,83 a 1,76 µs).
- No es un modelo conversacional ni de razonamiento autónomo: no genera respuestas finales por sí mismo.
- Soporte multilingüe: no disponible.

## Casos de uso

- Servir código agéntico con herramientas en producción sobre GPUs de gama de consumo: con el stack `vllm-idiotsavant` y el objetivo `idiotSavant` en 2× RTX 3090, el drafter permite ~217,5 tok/s en código con etiquetas think y hasta 5,72 de longitud media de aceptación, lo que reduce la latencia percibida en flujos de agente con múltiples llamadas a herramientas.
- Acelerar tareas tipo SWE-rebench (resolución de incidencias sobre repositorios con herramientas): el drafter se entrenó exactamente sobre peticiones de ese tipo, excluyendo los repositorios del banco de evaluación, por lo que su tasa de aceptación es representativa en ese dominio.
- Inferencia de bajo coste en estaciones de trabajo con dos RTX 3090: el drafter añade solo ~1,2 GB de pesos al objetivo y, con la cuantización Marlin W8A16 de las proyecciones `kernel_projection`, ahorra 65 MB de VRAM por tarjeta con un coste de 97 µs por paso.
- Experimentación en decodificación especulativa: el repositorio permite sustituir el drafter base de DFlash2 por uno reentrenado sobre las salidas reales del objetivo servido, sirviendo como plantilla para re-ajustar drafters a otros objetivos rotados.
- Evaluación comparativa de pipelines de especulación en árbol: útil para investigadores que quieran reproducir la metodología de captura (840 peticiones, etiquetas top-16, AUF) y medir aceptación con la métrica de banco servido de 40 peticiones.
- Integración en entornos vLLM personalizados: para equipos que ya mantengan un fork de vLLM, el drafter sirve como pieza de referencia de cómo des-rotar `embedding` y `lm_head` en línea a partir de los parámetros `genesis_rotacion` del `config.json` del objetivo.

## Benchmarks y rendimiento

| Métrica | Inco DFlash2 rotado (antes de entrenar) | Este modelo |
|---|---|---|
| Longitud de aceptación greedy (offline, 3 % de peticiones reservadas, 8133 anclas) | 5,70 | 6,13 (+7,6 %) |

| Banco servido (codificación agéntica, especulación en árbol, perfil de código) | Anterior | Actual |
|---|---|---|
| 40 peticiones, 4 arranques de servidor | 5,57 | 5,62 (+0,9 %) |
| Primeras 20 peticiones, 3 arranques de servidor | 6,05 | 6,12 (+1,1 %, por delante en los 3) |

| Primera versión (2026-09-25, 3 réplicas) | Tokens aceptados por paso | Tok/s de decodificación |
|---|---|---|
| Réplica 1 | 5,65 | 218 |
| Réplica 2 | 5,69 | 218 |
| Réplica 3 | 5,54 | 212 |
| Media | ~5,63 | ~216 |

Rendimiento declarado del stack actualizado (`vllm-idiotsavant` `c50b4aa23f`, 2× RTX 3090, `spec=7`, `vivo=1`): 238,1 tok/s en prosa (2k), 217,5 tok/s en código con etiquetas think (2k), 241-244 tok/s en código puro y hasta 5,72 de longitud media de aceptación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM del drafter: ~1,2 GB de pesos en int4 W4A16; la cuantización Marlin W8A16 de las proyecciones `kernel_projection` ahorra 65 MB por tarjeta respecto a fp16.
- Configuración de referencia del autor: 2× RTX 3090 (sm86), con el objetivo en int4 × int8 rotado y especulación en árbol (`spec=7`, `vivo=1`).
- GPU recomendadas: RTX 3090 (el modelo está etiquetado para `rtx-3090` y `sm86`); otras GPUs Ampere o superiores con soporte de Marlin W8A16 deberían ser compatibles, aunque el autor no publica mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en RTX 3090, como pieza adicional del objetivo (es un drafter, no un modelo independiente).
- Opciones de despliegue: únicamente `idiotsavant-labs/vllm-idiotsavant`, un fork de vLLM que des-rota en línea el embedding y el `lm_head` compartidos a partir del `config.json` del objetivo. No hay soporte conocido para llama.cpp, Ollama ni TGI. La model card incluye un `docker-compose.qwen38-27b-sm86.yml` para despliegue en contenedor.
- Latencia y throughput: ~216 tok/s de decodificación en el banco servido de 40 peticiones (primera versión); 238,1 tok/s en prosa (2k), 217,5 tok/s en código con etiquetas think (2k) y 241-244 tok/s en código puro con el stack actualizado. Coste por paso añadido por la cuantización Marlin: +97 µs/paso; la convolución fusionada reduce de 16,83 a 1,76 µs.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `incoai/Qwen3.8-27B-DFlash2` | Drafter DFlash2 base (BF16) | No disponible | No disponible | 5,70 de aceptación greedy offline (rotado) | No disponible en la información | Hugging Face |
| `BlairQ/qwen3.8_27b_idiotSavant_sm_86_dflash2` | Drafter DFlash2 afinado, int4 W4A16 | ~1,2 GB de pesos; parámetros totales no disponibles | No disponible | 6,13 de aceptación greedy offline; 5,62-5,72 servido | Apache 2.0 | Hugging Face (157 descargas, 1 like) |
| `BlairQ/qwen3.8_27b_idiotSavant_sm_86` | Modelo objetivo (int4 × int8 rotado) | No disponible | No disponible | N/A (es el objetivo) | No disponible en la información | Hugging Face |

## Limitaciones y advertencias

- No es un modelo independiente: no genera respuestas finales y no puede usarse con `transformers` estándar pese a que la librería declarada sea `transformers`; la model card marca `inference: false`.
- Dependencia fuerte de un vLLM modificado: sin `vllm-idiotsavant` que des-rote en línea el embedding y el `lm_head`, las salidas serán incorrectas.
- Solo está entrenado y validado para el objetivo `qwen3.8_27b_idiotSavant_sm_86`; usarlo con otro objetivo invalida tanto el plegado de la rotación como la distribución de aceptación.
- El rendimiento reportado proviene de bancos pequeños (40 peticiones, 3-4 réplicas, 2× RTX 3090) y de una métrica offline de 3 % de peticiones reservadas; no hay benchmarks estándar publicados.
- Para cambios pequeños, la métrica offline no predice el rendimiento servido: el autor documenta que la longitud greedy offline no se movió (6,08 frente a 6,09) mientras la aceptación servida sí mejoró.
- Los parámetros totales no están verificados; no se debe inferir tamaño de pesos ni VRAM a partir del recuento de parámetros.
- Idiomas soportados no disponibles: no hay evidencia publicada de comportamiento fuera de inglés y código.
- Licencia Apache 2.0 favorable para uso comercial, pero el stack de servicio depende de un fork de vLLM mantenido por terceros, con las implicaciones de mantenimiento que ello conlleva.
- Riesgo de alucinación: no aplica en el sentido habitual, ya que el drafter solo propone y el objetivo verifica; la consecuencia de sus errores es un descenso de la tasa de aceptación, no una salida incorrecta.
- No se han documentado sesgos conocidos ni restricciones específicas de contexto o idioma en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlairQ/qwen3.8_27b_idiotSavant_sm_86_dflash2
- Modelo objetivo: https://huggingface.co/BlairQ/qwen3.8_27b_idiotSavant_sm_86
- Modelo base: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Repositorio del stack de servicio: https://github.com/idiotsavant-labs/vllm-idiotsavant
- Guía de inicio rápido: https://github.com/idiotsavant-labs/vllm-idiotsavant#quick-start
- Compose de despliegue: https://github.com/idiotsavant-labs/vllm-idiotsavant/blob/main/docker/idiotsavant/docker-compose.qwen38-27b-sm86.yml
