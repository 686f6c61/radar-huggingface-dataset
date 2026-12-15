# gastonmorixe/Qwen4-35B-A3B-Uncensored-Heretic-v3-MTPLX-Optimized-Speed-FP16

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v3-MTPLX-Optimized-Speed-FP16 es una cuantización mixta en FP16 nativo para Apple Silicon (M1/M2) del modelo OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3, a su vez derivado de Qwen/Qwen4-35B-A3B (Apache-2.0). Lo publica gastonmorixe y está empaquetado para el motor MTPLX, con soporte de decodificación especulativa mediante la cabeza MTP nativa y el borrador externo DFlash2.

El modelo es un MoE de 35B parámetros totales con aproximadamente 3B activos por token, orientado a tareas de imagen-texto-a-texto (pipeline `image-text-to-text`) y conversación. La receta de cuantización `qwen4-optimized-speed` combina pesos de expertos MoE en 4 bits (g32), pesos densos de atención y proyección en 8 bits (g64) y parámetros no cuantizados en FP16, sin ningún tensor BF16, para aprovechar el hardware FP16 de los Mac M1/M2.

Su relevancia radica en ofrecer una variante "uncensored/heretic" (sin las capas de rechazo habituales) ejecutable localmente en Macs con Apple Silicon, con decodificación especulativa que multiplica el throughput respecto a la decodificación autorregresiva (AR) y mantiene el tower de visión y la tabla n-gram para contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con cabeza MTP de 1 capa y tower de visión |
| Parametros totales | 35B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (según el sufijo A3B del nombre; no verificado) |
| Longitud de contexto | no disponible (se han medido prompts de hasta 46.127 tokens en sesión real) |
| Tipos de cuantizacion | Mixta: 4-bit (g32) expertos MoE, 8-bit (g64) pesos densos, FP16 nativo; sin BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16/U32/I64), más `mtp.safetensors` y tabla n-gram SSD-streamed |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de Qwen, con 35B parámetros totales y aproximadamente 3B activos. Esta variante añade una cabeza de predicción multi-token (MTP) de 1 capa en FP16 (`mtp.safetensors`, 553 MiB) que habilita decodificación especulativa nativa, y conserva el tower de visión de 333 tensores para el pipeline image-text-to-text. La receta de cuantización `qwen4-optimized-speed` aplica modo affine con dtype FP16: los 44/44 tensores densos modificados por la edición Heretic-v3 se conservan a 8 bits/g64 y verificados en `config.json` y cabeceras safetensors.

El pack completo ocupa 34,9 GiB, con una tabla n-gram de 11,9 GiB transmitida desde SSD. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base. La edición "Heretic" elimina las capas de rechazo del modelo original, y la variante es compatible tanto con MTP nativo como con el borrador de bloques externo DFlash2.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (se han observado prompts de hasta 46.127 tokens).
- Comprensión de imagen y texto (pipeline image-text-to-text) gracias al tower de visión preservado.
- Razonamiento y generación de código, verificado en sesiones agénticas de coding.
- Soporte de tool calling / function calling (se reporta `tool_ok=True` en los benchmarks; existe un modo estricto `MTPLX_TOOL_CALL_STRICT`).
- Razonamiento multi-paso y uso como agente en tareas de coding interactivo.
- Decodificación especulativa: MTP nativo (profundidad 3) y borrador externo DFlash2.
- Modo de razonamiento configurable (`--reasoning-mode off` en las pruebas).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Coding agéntico local en Mac: el modelo mantiene 62 turnos interactivos consecutivos con contextos de hasta 46.127 tokens y una mediana de 76,7 tok/s en M1 Ultra, lo que lo hace adecuado para asistentes de código que necesitan contexto de repositorio completo sin salir a la nube.
- Atención al cliente automatizada: la ventana de contexto larga y el soporte de tool calling permiten gestionar conversaciones multi-turno con historial extenso e integrar consultas a sistemas externos.
- Análisis de documentos con imagen: el tower de visión permite procesar capturas, diagramas o documentos escaneados junto con texto en un único pipeline image-text-to-text.
- Generación de código en pipelines de CI/CD: el tool calling verificado y el modo estricto de herramientas permiten integrarlo en flujos automatizados de revisión o generación de parches.
- Asistente de investigación sin filtros: la edición "uncensored/heretic" es útil para investigadores que necesitan evaluar respuestas sin capas de rechazo en dominios sensibles (con las advertencias legales y éticas correspondientes).
- Prototipado en Apple Silicon: la ausencia de tensores BF16 y el empaquetado FP16 nativo permiten ejecutar el modelo en Macs M1/M2 sin conversiones, con RSS de 11,86-13,17 GiB en M1 Ultra.
- Inferencia de baja latencia con decodificación especulativa: el MTP nativo y DFlash2 elevan el throughput de ~42 tok/s (AR) a ~79-81 tok/s en Battery A, adecuado para aplicaciones interactivas.

## Benchmarks y rendimiento

Datos medidos en Apple M1 Ultra 64 GB, macOS 26.7.3 (una ejecución por celda; SD entre lanzamientos de ~0,7% AR, ~4% DFlash2 y ~8% MTP):

| Celda | Runtime | Especulación | Battery A (tok/s) | Battery B (tok/s) | Coding (tok/s) | Long (tok/s) | Sensitive (tok/s) | Penalty (tok/s) | RSS (GiB) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| P4_heretic_fork_exp_ar | MTPLX-exp | AR (`--no-mtp`) | 42,16 | 41,08 | 41,45 | 40,73 | 41,06 | 42,15 | 11,86 |
| P4_heretic_fork_exp_mtp3_opt | MTPLX-exp (R05/R09/R10) | MTP depth 3 | 81,13 | 63,98 | 71,97 | 65,25 | 54,73 | 69,87 | 13,17 |
| P4_heretic_v3_dflash2 | MTPLX v3.0.1 | DFlash2 (`auto`) | 79,28 | 64,44 | 85,03 | 55,05 | 53,24 | 66,24 | 12,88 |

Comparativa frente a otros stacks:

| Stack | Battery A (tok/s) | Battery B (tok/s) | Coding (tok/s) | Long (tok/s) | Sensitive (tok/s) | RSS (GiB) |
|---|---:|---:|---:|---:|---:|---:|
| Heretic-v3 FP16 + MTPLX v3.0.1 DFlash2 | 79,28 | 64,44 | 85,03 | 55,05 | 53,24 | 12,88 |
| Heretic-v3 FP16 + MTPLX-exp MTP3 (opt) | 81,13 | 63,98 | 71,97 | 65,25 | 54,73 | 13,17 |
| `llama-server` Q4_K_M + Dec 7 MTP | N/A | 59,0 | 69,0 | 55,2 | 52,7 | 25,9 |
| Stock Youssofal Hadamard FP16 (C5) | 65,85 | 48,21 | 57,20 | 43,35 | 44,09 | 14,63 |

Sesión real de coding agéntico (M1 Ultra, 2 h 57 min, 62 turnos, 45.127 tokens generados, contextos de 65 a 46.127 tokens, mediana 23.152): decodificación mínima 56,6 tok/s, mediana 76,7 tok/s, media 78,1 tok/s y pico de 110,2 tok/s en un turno; 49 de 62 turnos con tool calling.

## Requisitos de hardware

- VRAM/RAM estimada: el pack ocupa 34,9 GiB en disco; el RSS medido en M1 Ultra es de 11,86-13,17 GiB durante inferencia, más la tabla n-gram de 11,9 GiB transmitida desde SSD.
- GPU recomendadas: Apple Silicon M1/M2 (diseñado específicamente para M1 y M2, que carecen de BF16 nativo); las pruebas se hicieron en M1 Ultra de 64 GB.
- Cabe en GPU de consumo: sí, en Macs con Apple Silicon y memoria unificada suficiente (M1 Ultra 64 GB verificado; no hay datos para M1/M2 base).
- Opciones de despliegue: `mtplx serve` (fork `gastonmorixe/MTPLX` con MTPLX-exp, o upstream `youssofal/MTPLX` v3.0.1 con DFlash2); no es compatible con vLLM, llama.cpp u Ollama por el formato específico MLX/MTPLX.
- Latencia y throughput: 42,16 tok/s en AR, 79,28 tok/s con DFlash2 y 81,13 tok/s con MTP depth 3 (Battery A, M1 Ultra); en sesión real, mediana 76,7 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (FP16 MTPLX) | 35B totales / ~3B activos | no disponible | 79-81 tok/s Battery A en M1 Ultra | Apache-2.0 | Hugging Face, requiere MTPLX |
| `llama-server` Q4_K_M + Dec 7 MTP | 35B / ~3B | no disponible | 59,0 tok/s Battery B; 69,0 Coding | Apache-2.0 (base) | llama.cpp |
| Stock Youssofal Hadamard FP16 | 35B / ~3B | no disponible | 65,85 tok/s Battery A | Apache-2.0 (base) | MTPLX upstream |
| Qwen/Qwen4-35B-A3B (original) | 35B / ~3B | no disponible | no disponible | Apache-2.0 | Hugging Face |

La ventaja de esta variante es el mayor throughput en Apple Silicon gracias a FP16 nativo y decodificación especulativa, con menor RSS que la versión Q4_K_M en llama.cpp.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser una edición "uncensored/heretic" se eliminan las capas de rechazo, lo que puede aumentar la probabilidad de respuestas inapropiadas o dañinas.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo LLM, puede generar contenido incorrecto, especialmente en contexto largo.
- Limitaciones de contexto o idioma: los idiomas soportados no están documentados; la longitud máxima de contexto no se especifica, aunque se han probado prompts de 46.127 tokens.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la edición "uncensored" puede incumplir políticas de uso aceptable de plataformas o proveedores; el usuario debe evaluar el cumplimiento legal en su jurisdicción.
- Caveats para producción: requiere el fork `gastonmorixe/MTPLX` para las optimizaciones R05/R09/R10 (el upstream v3.0.1 usa DFlash2); los benchmarks son de un único lanzamiento por celda con ruido entre lanzamientos de hasta 8% en MTP; el rendimiento está medido solo en M1 Ultra, no en M1/M2 base; la tabla n-gram de 11,9 GiB depende de SSD y puede afectar la latencia en discos lentos; el recuento de parámetros no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/gastonmorixe/Qwen4-35B-A3B-Uncensored-Heretic-v3-MTPLX-Optimized-Speed-FP16
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- MTPLX upstream: https://github.com/youssofal/MTPLX
- Fork MTPLX: https://github.com/gastonmorixe/MTPLX
