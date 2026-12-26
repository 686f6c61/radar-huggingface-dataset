# Atlas3D/Omnitron-Alpha-Critic-4B

## Resumen

Omnitron-Alpha-Critic-4B es un adaptador LoRA publicado por Atlas3D sobre el modelo base Qwen/Qwen3.5-4B, diseñado como un crítico binario de riesgo de bugs en una sola token: puntúa una solución candidata calculando la diferencia de logits entre los tokens "YES" (id 13602) y "NO" (id 8725). El adaptador ocupa unos 61 MB (30.474.240 parámetros entrenables, r=16, lora_alpha=32, 200 proyecciones lineales) y se fusiona directamente en el modelo base mediante PyTorch, transformers y safetensors, sin dependencia de PEFT.

Su relevancia es fundamentalmente metodológica. Atlas3D lo publica y mantiene en abierto como artefacto reproducible de resultado negativo: su actualización de falsificación ciega posterior al lanzamiento documenta que el adaptador no supera de forma consistente al Qwen/Qwen3.5-4B preentrenado en la generación BF16, en generadores Qwen3.5 más grandes ni en 17 de 18 particiones disjuntas de prompt. La propia model card advierte explícitamente de que no debe usarse para verificación entre generadores ni para enrutado en producción.

El contexto citado procede íntegramente de la model card y la información de Hugging Face; los datos no cubiertos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen/Qwen3.5-4B (r=16, lora_alpha=32, 200 proyecciones lineales) |
| Parametros totales | 30.474.240 parámetros entrenables (adaptador; base Qwen3.5-4B aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la info del adaptador; el script de inferencia limita a 1280 tokens y recorta prompts a 1800 caracteres y soluciones a 2600 |
| Tipos de cuantizacion | Entrenado sobre salidas Q4_K_M; cuantizaciones del adaptador no verificadas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, 60.993.080 bytes) + adapter_config.json |

## Arquitectura y entrenamiento

El adaptador es un LoRA estándar (r=16, alpha=32) aplicado a 200 proyecciones lineales del modelo base (down_proj, gate_proj, in_proj_qkv, in_proj_z, k_proj, o_proj, out_proj, q_proj, up_proj, v_proj). El uso previsto es de clasificación binaria de un solo token: la puntuación de riesgo se obtiene como logit("YES") − logit("NO"). El repo incluye load_critic.py, un cargador sin PEFT que fusiona el LoRA en FP32 y lo vuelve a convertir al dtype del modelo base (BF16 por defecto).

El entrenamiento se realizó únicamente sobre 645 completions generadas en Q4_K_M por Qwen3.5-4B a partir de HumanEval, MBPP-Sanitized y MATH-500, con etiquetas binarias passa/no pasa y sin código de tests ocultos en los prompts. El repositorio incorpora evidencia de falsificación ciega (prompt omission, truncado a los últimos 64 tokens, transferencia BF16/entre escalas, particiones disjuntas de prompt) y un archivo SHA256SUMS.txt. Los pesos no cambiaron entre commits; la información sobre innovaciones como decodificación especulativa o attention linear no está disponible.

## Capacidades

- Clasificación binaria de riesgo de bug en una solución candidata de código o matemáticas (salida YES/NO por logit).
- Verificación de respuestas generadas por el propio Qwen3.5-4B (diseño original, pero su generalización está falsificada según la evidencia del autor).
- Reproducción de experimentos de falsificación: omisión de prompt, truncado de cola, transferencia entre genes y particiones disjuntas.
- Integración directa con Qwen/Qwen3.5-4B en BF16 sin PEFT.
- No hay soporte documentado de tool calling, agentes, visión, audio, thinking mode ni capacidades multilingües más allá del inglés.

## Casos de uso

- Investigación de criticidad reproducible: usar el adaptador como banco de pruebas para estudiar cuándo un LoRA crítico de una token realmente aporta señal frente al modelo base; adecuado porque incluye evidencia de falsificación y script de carga sin dependencias.
- Auditoría de resultados negativos: replicar las comprobaciones de prompt omission y truncado para validar el procedimiento experimental en nuevos dominios; el repositorio contiene los datos de referencia.
- Docencia sobre ingeniería de evaluación: demostrar el impacto de intervenciones ciegas en un AUROC macro (0,8133 → 0,8106 al omitir el prompt) con un caso real y ligero (61 MB).
- Desarrollo de pipelines de verificación: punto de partida para experimentos propios de critic routing en entornos controlados, con la advertencia de no desplegarlo en producción sin validación adicional.
- Estudio de eficiencia energética: comparar la telemetría NVML de GPU documentada en la evidencia con mediciones propias de sistema completo (limitación declarada: solo se midió energía de la placa GPU, per arXiv:2312.02741).
- Reproducibilidad en CI: verificar la integridad de pesos y scripts con SHA256SUMS.txt antes de reentrenar o comparar con nuevas variantes.

## Benchmarks y rendimiento

Según la evidencia de falsificación publicada por el autor (no son benchmarks clásicos de MMLU/HumanEval, sino resultados de AUROC macro en evaluaciones ciegas):

| Prueba | Adaptador | Base Qwen/Qwen3.5-4B (matched) | Notas |
|---|---|---|---|
| Prompt omission | 0,8106 AUROC macro | 0,8133 AUROC macro | Degradación de −0,0027; el prompt no aporta señal |
| Truncado a últimos 64 tokens | 0,7593 AUROC macro | No disponible | Retiene rendimiento sin contexto completo |
| A3 (BF16, same-prompt) | 0,3889 vs 0,6333 | 0,6400 vs 0,6400 | El adaptador no supera al base |
| A4 (generadores Qwen3.5 9B/27B/35B-A3B) | 0/6 slices significativos, p=0,134 | PPV más alto del base (31,46% vs 28,89%) | Sin ventaja consistente |
| A5 (particiones disjuntas de prompt) | Falla en 17/18 | — | Generalización falsificada |

## Requisitos de hardware

- VRAM estimada: ~8 GB para los pesos BF16 de Qwen/Qwen3.5-4B más activaciones y KV; el adaptador añade ~61 MB. Inferencia en CPU y cuantizaciones no verificadas.
- GPU recomendadas: cualquier GPU con ~8–10 GB o más (el script usa cuda:0 y bfloat16 por defecto); modelos como A100, H100 o RTX 4090 son sobredimensionados para esta tarea.
- Consumer GPU: cabe en GPUs de 8–10 GB como RTX 3060 12GB o RTX 3070/4060 Ti (estimación a partir del tamaño de los pesos base en BF16).
- Despliegue: carga directa con PyTorch + transformers + safetensors mediante load_critic.py (sin PEFT). No hay integración documentada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; solo se menciona que la fusión bajo el wrapper token-0 produce 0% de reutilización de prefijo KV+DeltaNet con generador congelado.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|---|
| Omnitron-Alpha-Critic-4B | LoRA crítico binario (1 token) | 30,4 M entrenables | No disponible | Inferior o igual al base en evidencia publicada (A3 0,3889 vs 0,6333) | Apache-2.0 | Experimento negativo reproducible |
| Qwen/Qwen3.5-4B | Modelo base denso | ~4B | No disponible | Base de referencia; superior en A3 y A4 | Apache-2.0 | Producción viable |
| Verificadores/traductores de recompensa tipo critic LoRA de código | LoRA domain-specific | Variable | Variable | No disponible | No disponible | No disponible |

No se dispone de datos públicos comparativos de otros críticos LoRA comparables en la información proporcionada. La única alternativa evaluada por el autor es el propio Qwen/Qwen3.5-4B, frente al que el adaptador no obtiene ventaja.

## Limitaciones y advertencias

- La model card prohíbe explícitamente su uso para verificación entre generadores y para enrutado en producción.
- La evidencia de falsificación muestra que el adaptador no supera al Qwen/Qwen3.5-4B preentrenado en BF16 (A3), en generadores mayores (A4) ni en 17/18 particiones disjuntas de prompt (A5).
- `certifies_zero_unknowns: false`: no garantiza conocimiento completo del dominio.
- Entrenado solo sobre 645 completions propias en Q4_K_M de HumanEval, MBPP-Sanitized y MATH-500; la distribución y volumetría son muy limitadas, lo que explica la falta de generalización.
- No probado en dominios no Python/matemáticos, familias no Qwen3.5, backbones verificadores mayores (27B), inyección adversarial en comentarios/prompts ni test suites con etiquetas ruidosas.
- Limitación de idioma: solo inglés, y en un dominio técnico restringido.
- La licencia Apache-2.0 permite uso comercial del componente, pero la evidencia de rendimiento desaconseja cualquier uso productivo.
- load_critic.py no fija un commit SHA del modelo base Qwen/Qwen3.5-4B, lo que compromete la reproducibilidad exacta.
- La energía reportada corresponde solo a telemetría NVML de placa GPU (arXiv:2312.02741), sin medición completa de sistema (CPU, DRAM, PSU).

## Enlaces

- [Hugging Face: Atlas3D/Omnitron-Alpha-Critic-4B](https://huggingface.co/Atlas3D/Omnitron-Alpha-Critic-4B)
- [Revisión inicial (a6fcabf6)](https://huggingface.co/Atlas3D/Omnitron-Alpha-Critic-4B/tree/a6fcabf6e361399188fdc12bb2d48d79e5623c94)
- Modelo base: Qwen/Qwen3.5-4B (referenciado en la model card; no se proporciona URL directa en la información)
- Paper citado: arXiv:2312.02741 (referenciado para la medición energética)
