# Crispyginger/Hy4.1-flash-INT4-RAD

## Resumen

Hy4.1-flash-INT4-RAD es una conversión comunitaria del modelo multimodal `tencent/Hy4.1-flash-INT4` al contenedor **Radiance (`.rad`)**, realizada por el usuario Crispyginger. El paquete empaqueta el tronco en cuantización mixta IQ4R/IQ8R junto con una cabeza nativa de decodificación especulativa DFly2.1 de 5 capas, tablas Engram de 4 capas con caché en disco y una torre de visión ViT de 27 capas.

El modelo base es un transformer MoE multimodal de Tencent con atención MLA y mecanismo Engram; esta conversión está optimizada para ejecutarse íntegramente en VRAM sobre GPUs AMD `gfx1030` (por ejemplo, 4× Radeon PRO V620 con 128 GiB en total y límite de 180 W), con contexto de hasta 262 144 tokens. En esa configuración alcanza 74,0 tok/s en decode greedy sobre código y 2 008 tok/s en prefilling de 4K, según las cifras que reporta el autor.

Su relevancia práctica es acotada pero concreta: es un artefacto de investigación con 1 descarga y 0 likes, pensado para reproducir inferencia INT4 con decodificación especulativa en hardware RDNA2 y para servir de ejemplo de conversión al formato Radiance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atención MLA, tablas Engram (4 capas) y torre de visión ViT (27 capas); cabeza especulativa DFly2.1 integrada |
| Parametros totales | no disponible (solo consta el conteo de tensores del contenedor: 43 575 pesos de tronco y 87 de drafter) |
| Parametros activos | no disponible (es un MoE, pero no se publica el número de parámetros activos) |
| Longitud de contexto | 262 144 tokens (`max-model-len: 262144` en la configuración recomendada) |
| Tipos de cuantizacion | IQ4R (expertos MoE enrutados), IQ8R (lineales de atención, densas y DFly), E4M3 (tablas Engram), BF16 (embeddings, norms y proyecciones KV), KV cache en i8 |
| Idiomas soportados | no disponibles (la model card no declara lista de idiomas; las pruebas citadas son en inglés) |
| Licencia | other (se conserva la licencia upstream de Tencent, incluida como `LICENSE`) |
| Formato de pesos | Contenedor propietario Radiance `.rad` (`hy4.1-flash-iq4r-iq8r.rad`, 142,4 GiB); sin GGUF ni safetensors en el repo |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4.1-flash-INT4` es un transformer MoE multimodal de Tencent con atención MLA (Multi-head Latent Attention) y tablas Engram; la conversión conserva ese diseño y añade sobre él una cabeza especulativa DFly2.1 nativa de 5 capas con `fuse012`, `sample_from_anchor`, un `lm_head` privado y una `logit_correction` de rango 128 con `slot_scale` por ranura, capaz de proponer hasta 7 tokens de borrador por paso. Las tablas Engram (4 capas) se cachean por páginas en disco, y la torre de visión ViT de 27 capas se mantiene para entrada multimodal.

Los detalles de entrenamiento del modelo base —número de tokens, composición del dataset, fases de RLHF/DPO— no se documentan en la información disponible. Lo que sí consta es el proceso de conversión: se aplicó una receta `rad-convert` que permite cuantizar los expertos MoE en IQ4R y el resto de lineales en IQ8R, con embeddings, norms y proyecciones KV mantenidos en BF16; el autor reporta un 0,63 % de error relativo medio de Frobenius en el anexado de los pesos de DFly2.1. La decodificación especulativa se configura con profundidad adaptativa (`draft-depth: adaptive`, umbral de parada 0,50), `draft-hybrid` activado y `draft-short-from: 3` para el caso concurrente.

## Capacidades

- Generación de texto y razonamiento en dominios de código, prosa y matemáticas; el autor reporta tasas de decode distintas para cada dominio.
- Resolución de problemas aritméticos y reasoning: la verificación cita el caso `17*23 → 391` a 89–98 tok/s.
- Salida estructurada y listas, con picos de 137,4–140,2 tok/s y un promedio de 5,45 tokens aceptados por paso.
- Capacidades multimodales de visión mediante la torre ViT de 27 capas incluida en el contenedor.
- Decodificación especulativa nativa (DFly2.1) con hasta 7 tokens de borrador y verificación por travesía, activable o desactivable por configuración.
- Servido concurrente: la configuración recomendada admite `max-num-seqs: 8` y el benchmark con `c=4` arroja 149,7 tok/s agregados.
- Memoria de largo alcance con ventana de 262 144 tokens y KV cache en i8.
- No se documenta soporte de tool calling, function calling ni modo thinking explícito en la información disponible, aunque el modelo base pertenezca a la familia Hy4.1 de Tencent.

## Casos de uso

- Inferencia local de un MoE multimodal de gran tamaño en hardware AMD RDNA2: la configuración TP4 cabe 100 % en VRAM con 29,4 GiB por tarjeta (4× V620), lo que permite servir el modelo sin offload de pesos en entornos con 128 GiB de VRAM repartidos.
- Generación de código asistida con baja latencia: 74,0 tok/s en greedy sobre dominio de código permiten completar funciones y rellenar fragmentos cortos en editores o servidores de autocompletado.
- Procesado de documentos largos con visión: la ventana de 262 144 tokens más la torre ViT permiten consolidar transcripción y análisis en una sola pasada para, por ejemplo, revisar informes extensos con figuras.
- Razonamiento matemático y pasos intermedios: los 89–98 tok/s en tareas de math/reasoning hacen viable la generación de cadenas de solución largas en batch pequeño.
- Extracción estructurada a alta velocidad: 137–140 tok/s en salidas de tipo lista encaja en pipelines de enriquecimiento de datos donde el formato de salida es fijo.
- Investigación sobre decodificación especulativa: el contenedor expone pesos de drafter, receta exacta y métricas de aceptación por posición (65,4 %–76,5 %), útil para reproducir y comparar esquemas de draft.
- Servicio multiusuario de baja concurrencia: con `max-num-seqs: 8` y 4 flujos concurrentes midiendo 37,4 tok/s por flujo, sirve como endpoint interno para equipos pequeños.

## Benchmarks y rendimiento

Solo se publican benchmarks de rendimiento y no de calidad (MMLU, HumanEval, GSM8K u otros no constan). Condiciones: `opengfx1030/radiance`, 4× AMD Radeon PRO V620 `gfx1030`, 128 GiB de VRAM, límite de 180 W, `p2p: "off"`.

| Carga | Velocidad | Notas |
|---|---|---|
| Decode single-stream, código (greedy) | 74,0 tok/s | DFly2.1 `depth=7` adaptativo, 33,7–39,1 ms/paso |
| Decode single-stream, prosa (T=0.6) | 62,1 tok/s | 35,2–38,9 ms/paso; 56,0 tok/s en greedy |
| Decode single-stream, matemáticas/razonamiento | 98,4 tok/s (`17*23 → 391`) | 89,0 tok/s adicional; 38,8–42,7 ms/paso |
| Decode single-stream, estructurado/lista | 137,4–140,2 tok/s | 5,45 tok/paso |
| Decode concurrente `c=4` | 149,7 tok/s agregados | 37,4 tok/s por flujo (`draft-short-from: 3`) |
| Prefill 4K en frío | 2 008 tok/s | 1,96 s para 3 926 tokens |
| Prefill 16K en frío | 1 810–1 850 tok/s | 8,28 s para 15 326 tokens |

Aceptación condicional por posición del drafter DFly2.1 (posiciones 0..6): 65,4 % / 63,5 % / 65,8 % / 71,3 % / 73,2 % / 76,5 % / 76,4 %.

## Requisitos de hardware

- VRAM: el contenedor pesa 142,4 GiB en disco y, con `placement: all_vram`, ocupa 29,4 GiB por tarjeta en una configuración TP4 (118 GiB aproximados en el conjunto, dentro de los 128 GiB del banco de pruebas).
- GPUs recomendadas: 4× AMD Radeon PRO V620 (`gfx1030`), que es el hardware donde se validaron las cifras; reparto TP4 con `tp-wire: wht6` y `p2p: "off"`. No se reportan resultados en A100, H100 o RTX 4090.
- GPU de consumo: no se documenta una configuración viable en consumer GPU; el tamaño del contenedor y el reparto TP4 hacen inviable el despliegue en una sola tarjeta de consumo.
- Todas las tarjetas deben soportar ROCm; el autor etiqueta específicamente `gfx1030` y `rocm`.
- Offload: la configuración recomendada manda la torre de visión a RAM (`vision-tower-placement: ram`), las tablas Engram a disco (`ngram-placement: disk`) y los embeddings a VRAM.
- Opciones de despliegue: exclusivamente el runtime Radiance (`rad-convert`, contenedor `.rad`); no hay GGUF, safetensors ni compatibilidad declarada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 33,7–42,7 ms por paso en single-stream y 1,96 s de prefill para 3 926 tokens según las mediciones citadas.

## Comparativa con modelos similares

| Modelo | Arquitectura y cuantización | Contexto | Rendimiento citado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-INT4-RAD (este) | MoE multimodal MLA + Engram + ViT, IQ4R/IQ8R, contenedor `.rad` con DFly2.1 | 262 144 | 74,0 tok/s decode (código), 2 008 tok/s prefill 4K en 4× V620 | other (upstream Tencent) | 1 descarga, 0 likes |
| tencent/Hy4.1-flash-INT4 | Mismo tronco MoE multimodal en cuantización INT4, checkpoint original | no disponible | no disponible | other | upstream, referencia de la conversión |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han facilitado datos de modelos comparables con cuantizaciones INT4 y decodificación especulativa sobre `gfx1030`, por lo que la comparación cuantitativa con terceros no es posible con la información disponible.

## Limitaciones y advertencias

- Licencia `other` heredada de Tencent: antes de cualquier uso comercial hay que revisar el `LICENSE` upstream; las condiciones exactas no se detallan en la información proporcionada.
- Repositorio prácticamente sin validación comunitaria (1 descarga, 0 likes, creado el mismo día del consultado): el soporte y el mantenimiento son inciertos.
- El formato `.rad` es específico del runtime Radiance; no es portable a ecosistemas estándar (GGUF, safetensors con vLLM o TGI) y ata el despliegue a ROCm y al conjunto de banderas de configuración recomendadas.
- La cuantización IQ4R en los expertos MoE introduce pérdida: solo se reporta un 0,63 % de error de Frobenius en el anexado de DFly2.1, no métricas de degradación de calidad de la cuantización del tronco.
- Con la ventana configurada de 262 144 tokens, la KV cache en i8 y `max-num-batched-tokens: 8192`, los requisitos de memoria crecen rápido con la longitud real de las secuencias; los benchmarks de préfill en frío se limitan a 4K y 16K.
- No hay evaluación de sesgos, alucinación ni seguridad; el idioma castellano no está verificado y la model card está íntegramente en inglés.
- La torre de visión se coloca en RAM por defecto, con lo que las peticiones con imagen incurren en transferencias desde CPU.
- Las métricas de rendimiento provienen de un único banco de pruebas del propio autor, con límite de 180 W por tarjeta y `p2p` desactivado; no hay replicación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Crispyginger/Hy4.1-flash-INT4-RAD
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Archivos del repo (contenedor, receta y plantilla): `hy4.1-flash-iq4r-iq8r.rad`, `hy41-flash-iq4r-iq8r-dfly21.recipe`, `chat_template_minja.jinja`, `LICENSE`
- Otros enlaces (papers, blogs, repositorios y demos): no disponibles en la información proporcionada.
