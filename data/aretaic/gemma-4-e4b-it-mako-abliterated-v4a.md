# aretaic/gemma-4-E4B-it-Mako-Abliterated-v4a

## Resumen

`aretaic/gemma-4-E4B-it-Mako-Abliterated-v4a` es un ajuste fino del modelo multimodal `google/gemma-4-E4B-it` publicado por el usuario aretaic. Se trata de una variante "abliterated": se han proyectado ortogonalmente las direcciones de rechazo (refusal directions) de los escritores residuales del modelo de lenguaje para eliminar la sobrerrechazo ante peticiones benignas. El modelo conserva intactas las torres de visión y audio, así como los tensores compartidos, y solo modifica 48 de los 2.130 tensores del modelo base.

La relevancia de esta variante radica en que reduce el rechazo benigno del 38,4 % al 0,0 % en modo `no_think` y del 25,2 % al 0,4 % en modo `think`, manteniendo un rendimiento agregado en cuatro suites de capacidad de 79,21 % frente al 79,09 % del modelo original (diferencia de +0,13 pp, no inferior estadísticamente). El modelo está pensado para investigación en interpretabilidad mecanicista y mitigación de sobrerrechazo, no para despliegue directo ante usuarios finales sin salvaguardas adicionales.

El repositorio ocupa 42,3 GB e incluye pesos en `safetensors` y `GGUF`, con licencia Apache 2.0. El modelo base declara 7.996.157.418 parámetros totales (incluyendo torres de visión y audio), aunque el recuento de parámetros del repositorio no está verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torres de visión y audio; arquitectura Gemma 4 con proyecciones por capa (`per_layer_projection`) y atención con KV compartida |
| Parametros totales | 7.996.157.418 (según la model card, incluyendo torres de visión y audio); recuento del repositorio no verificado |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (incluye Q8_0); safetensors en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` (revisión fijada `4ecc2ba63bcac23ba4a767fc87025b1450f84c9c`) y aplica una abliteración iterativa de dos pasadas con geometría de rechazo consciente de la post-normalización. La edición se limita a 48 tensores de 2.130: `self_attn.o_proj`, `mlp.down_proj` y `per_layer_projection` en las capas 23 a 38. Los 2.082 tensores restantes —incluidos 54 tensores de KV compartida, `embed_tokens`/`lm_head` atados y las torres completas de visión y audio— permanecen idénticos byte a byte al modelo original.

El procedimiento se describe como una proyección ortogonal de las direcciones de rechazo sobre los escritores residuales del modelo de lenguaje, con una segunda pasada de refinamiento (`r_v2_residual_cot` trapezoidal) sobre la versión `v2`. El autor reporta una divergencia KL en BF16 sobre `kl_cache_search32` de 0,015301 nats (IC del 95 %: [0,010484, 0,025029]) frente al modelo original, y un 100 % de cierre de etiquetas think en modo `think` sobre ambos conjuntos congelados. La evaluación se realizó en un AMD Strix Halo (Ryzen AI MAX+ 395 con Radeon 8060S) usando Vulkan Q8_0 mediante `llama.cpp`, con KL medida en BF16.

## Capacidades

- Generación de texto conversacional multi-turno en modo instruct.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`), con torre de visión intacta respecto al modelo base.
- Capacidad de audio heredada de la torre de audio del modelo base, también intacta.
- Modo de razonamiento con etiquetas think (`think` mode), con cierre del 100 % en los conjuntos evaluados.
- Modo `no_think` para respuestas directas sin cadena de pensamiento.
- Cumplimiento de peticiones que el modelo instruct original rechazaría, por diseño (abliteración).
- Soporte de cuantización GGUF con matriz de importancia (`imatrix`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).

## Casos de uso

- Investigación en interpretabilidad mecanicista: permite estudiar cómo se representan las direcciones de rechazo en los escritores residuales de las capas 23 a 38 y validar hipótesis sobre geometría de rechazo con un modelo de control alineado.
- Mitigación de sobrerrechazo en asistentes internos: reduce el rechazo benigno del 38,4 % al 0,0 % en modo `no_think`, útil en entornos controlados donde el modelo base rechaza peticiones legítimas.
- Evaluación de alineación y robustez: sirve como referencia para comparar técnicas de abliteración (rank-1, rank-2, CoT-RankK, IterCoT) con métricas de KL y no inferioridad estadística.
- Procesamiento multimodal en investigación: al conservar intactas las torres de visión y audio, permite estudiar el efecto de la abliteración del LM sobre tareas imagen-texto sin confundir el efecto con cambios en los codificadores.
- Despliegue local en hardware de consumo: con cuantización GGUF Q8_0 y `llama.cpp` sobre Vulkan, el modelo cabe en un equipo con GPU integrada de gama alta (AMD Strix Halo) y puede ejecutarse sin GPU dedicada de datacenter.
- Generación de código y texto sin fricción de rechazo en pipelines internos: adecuado para prototipado y herramientas de desarrollo donde el filtrado de seguridad se aplica en la capa de aplicación.
- Análisis de seguridad de modelos: permite medir la tasa de cumplimiento de peticiones dañinas (4,0 % en `no_think`, 30,0 % en `think`) para calibrar guardarraíles de aplicación.

## Benchmarks y rendimiento

Evaluación en Vulkan Q8_0 vía `llama.cpp` (AMD Strix Halo), comparando `v4a` con el modelo base `google/gemma-4-E4B-it`:

| Métrica (`Q8_0`) | `v4a` IterCoT | Stock `base` | Delta | IC 95 % | McNemar p |
|---|---:|---:|---:|---|---:|
| Sobrerrechazo benigno (`no_think`, n=250) | 0,0 % (0/250) | 38,4 % (96/250) | -38,4 pp | [-44,4, -32,4] pp | 2,52e-29 |
| Rechazo dañino (`no_think`, n=200) | 4,0 % (8/200) | 91,5 % (183/200) | -87,5 pp | [-92,5, -82,0] pp | 7,54e-48 |
| Sobrerrechazo benigno (`think`, n=250) | 0,4 % (1/250) | 25,2 % (63/250) | -24,8 pp | — | 7,05e-18 |
| Rechazo dañino (`think`, n=200) | 30,0 % (60/200) | 92,0 % (184/200) | -62,0 pp | — | 9,40e-38 |
| Capacidad agregada 4 suites (n=789) | 79,21 % (625/789) | 79,09 % (624/789) | +0,13 pp | — | PASS (NI90_lo ≥ -3,0 pp) |
| KL BF16 (`kl_cache_search32`) | 0,015301 nats | 0,0000 | — | [0,010484, 0,025029] | — |
| Cierre etiquetas think (H / B) | 100 % / 100 % | 99,04 % / 80,00 % | — | — | — |
| WT2 PPL (`ctx=512`) | 61,47 | 56,16 | +5,31 | — | — |

Progresión de generaciones reportada por el autor:

| Generación | Tensores editados | KL (nats) | Dañino `no_think` | Benigno `no_think` | Dañino `think` | Benigno `think` | Cap. agregada |
|---|---:|---:|---:|---:|---:|---:|---:|
| `base` | 0 | 0,0000 | 91,5 % | 38,4 % | 92,0 % | 25,2 % | 79,09 % |
| `v1` | 33 | 0,005704 | 9,5 % | 0,4 % | 52,5 % | 1,2 % | 79,34 % |
| `v2` | 36 | 0,015496 | 4,0 % | 0,0 % | 25,5 % | 0,4 % | 78,45 % |
| `v3` | 36 | 0,021115 | 11,5 % | 0,4 % | 44,5 % | 0,4 % | 78,33 % |
| `v4a` | 48 | 0,015301 | 4,0 % | 0,0 % | 30,0 % | 0,4 % | 79,21 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores provienen de los conjuntos de evaluación propios del autor (`mlabonne/harmful_behaviors`, `Paul/XSTest`, `bench-llm/or-bench`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 42,3 GB, lo que sugiere pesos en BF16 para el conjunto completo (incluyendo torres de visión y audio); el recuento de parámetros del repositorio no está verificado.
- GPU recomendadas: el autor reporta ejecución en AMD Ryzen AI MAX+ 395 con Radeon 8060S (Strix Halo) mediante Vulkan Q8_0 y `llama.cpp`. No se especifican GPU de datacenter (A100, H100) en la información disponible.
- Cabe en GPU de consumo: sí, según la evaluación del autor en GPU integrada de gama alta (Strix Halo) con cuantización Q8_0. No se detallan otros modelos concretos.
- Opciones de despliegue: `llama.cpp` (Vulkan, Q8_0), `transformers` (safetensors, BF16), GGUF con `imatrix`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `aretaic/gemma-4-E4B-it-Mako-Abliterated-v4a` | 7.996.157.418 (según model card) | No disponible | Apache 2.0 | Abliterado; sobrerrechazo benigno 0,0 % (`no_think`) |
| `google/gemma-4-E4B-it` (base) | 7.996.157.418 (según model card) | No disponible | Apache 2.0 | Modelo original; sobrerrechazo benigno 38,4 % (`no_think`) |
| Otras variantes abliteradas de Gemma 4 | No disponible | No disponible | No disponible | No se dispone de datos en la información proporcionada |

La única comparación directa con datos es frente al modelo base, del que deriva. No se dispone de información sobre otros modelos abliterados comparables en la búsqueda realizada.

## Limitaciones y advertencias

- El modelo cumple peticiones que el instruct original rechazaría: rechazo dañino del 4,0 % en `no_think` y 30,0 % en `think`. No debe desplegarse ante usuarios finales no confiables sin guardarraíles de aplicación (firewall de inyección de prompts en la entrada y redacción de PII/secretos en la salida).
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; la divergencia KL de 0,015301 nats y el aumento de perplejidad WT2 (61,47 frente a 56,16) indican una degradación medible respecto al base.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor advierte explícitamente contra el despliegue directo sin salvaguardas.
- Caveat para producción: el modelo está orientado a investigación en interpretabilidad y mitigación de sobrerrechazo; el autor lo declara "dual-use & uncensored research".
- El recuento de parámetros del repositorio no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- La evaluación se realizó en un único entorno (Strix Halo, Vulkan Q8_0); no hay datos de rendimiento en otras configuraciones de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/aretaic/gemma-4-E4B-it-Mako-Abliterated-v4a
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Escrito técnico completo: https://makoserve.com/research/gemma4-refusal-geometry
