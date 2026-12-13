# kabcnd/Kenzan-Karpo-Decision-31B-AttnGrid-GGUF

## Resumen

Kenzan-Karpo-Decision-31B-AttnGrid-GGUF es una cuantización GGUF de precisión mixta del modelo MachinePulseAI/karpo-decision-31B, un derivado de google/gemma-4-31B-it reconvertido en un clasificador de decisión de un solo paso ("System-One"). No es un generador de chat autorregresivo: el modelo procesa una entrada y devuelve el estado oculto de la última capa, que se proyecta mediante una cabeza lineal externa (`readout.safetensors`, matriz `[255, 5376]` en float32) para producir una distribución de probabilidad sobre opciones discretas.

El trabajo de kabcnd se centra en comprimir el modelo original de 58,29 GiB en BF16 hasta 12,09 GiB (3,38 bpw) manteniendo la fidelidad de la cabeza de decisión, con el objetivo declarado de ejecutarlo en un Apple Mac mini M6 con 16 GB de memoria unificada. Para ello emplea una matriz de importancia nativa de 30 fragmentos (`karpo_imatrix.gguf`) y anclajes de precisión superior en las capas de atención completa y en las proyecciones `ffn_down` más sensibles.

La relevancia del artefacto es doble: por un lado demuestra una técnica de cuantización guiada por sensibilidad por capa aplicada a un modelo híbrido de atención deslizante y atención completa; por otro, valida empíricamente que una clasificación binaria puede mantener invariancia al orden de presentación de opciones (P = 1,0000 bajo permutación A/B) tras una compresión de 4,8×. La licencia es Apache 2.0 y los idiomas declarados son inglés y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Gemma 4 (`Gemma4ForConditionalGeneration`), 60 capas: 50 de atención deslizante (SWA) y 10 de atención completa; cabeza de lectura lineal externa para clasificación de decisión |
| Parametros totales | 30.697.345.596 (30,70 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 4096 tokens en la configuración de referencia del servidor (`-c 4096`); longitud máxima nativa del modelo base no disponible |
| Tipos de cuantizacion | Mezcla por tensor: `Q5_K` (embeddings), `Q6_K` (attn_k, attn_v), `Q4_0` (attn_q, attn_output, output, ffn_down en capas de atención completa), `IQ3_XXS` (ffn_down de SWA y ffn_up/gate en capas pico), `IQ2_XXS` (ffn_gate y ffn_up restantes); resultado global 3,38 bpw |
| Idiomas soportados | en, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con `readout.safetensors` separado en float32, `decision_config.json` y cliente Python para `llama-server`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 30,70 B parámetros y 60 capas que combina 50 capas de atención deslizante con 10 capas de atención completa, una configuración orientada a reducir el coste de la caché KV en contextos largos. Sobre esa pila se sustituye la generación de tokens por una cabeza de lectura lineal externa de dimensiones `[255, 5376]`: el estado oculto de la última capa se proyecta directamente sobre las opciones de decisión, de modo que la inferencia es un único paso hacia delante en lugar de una decodificación autorregresiva. El autor describe este esquema como "System-One", en contraposición al razonamiento multi-paso.

El proceso de cuantización constituye la innovación técnica principal del artefacto. A partir de una conversión `Q8_0` se calculó una matriz de importancia nativa en 30 fragmentos que reveló picos de sensibilidad marcados en los límites de atención completa (`blk.5` = 6,32e5, `blk.11` = 6,70e5, `blk.29` = 3,24e5, `blk.47` = 2,18e5) y en las capas `blk.1` y `blk.58`. Esos puntos, junto con las proyecciones `ffn_down` de las diez capas de atención completa, se preservan en `Q4_0` o superior, mientras que el resto de `ffn_down` de atención deslizante desciende a `IQ3_XXS` y las proyecciones SwiGLU restantes a `IQ2_XXS`. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens vistos ni sobre si se aplicaron etapas de RLHF o DPO en el modelo base.

## Capacidades

- Clasificación de decisión de un solo paso: dado un contexto, devuelve una distribución de probabilidad sobre opciones discretas mediante la cabeza `readout.safetensors`; no genera texto libre de forma autorregresiva.
- Clasificación invariante al orden: validada con permutaciones A/B, con `P(A) = 1,0000` y `P(B) = 0,0000` en ambos sentidos y un margen de logits de 13 a 17.
- Enrutamiento de tres rutas: el autor reporta su uso como clasificador de despacho con salidas del tipo `[0.0559, 0.9284, 0.0157]`.
- Extracción de estados ocultos: el servidor se lanza con `--embeddings --pooling none --embd-normalize -1` para devolver estados ocultos no normalizados de dimensión 5376 por token.
- Soporte multilingüe limitado a inglés y ruso según la model card.
- No se declara soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Enrutamiento de peticiones en pipelines de IA: el modelo actúa como clasificador de tres rutas que decide qué componente posterior atiende una consulta, con latencias de 642 a 656 ms del lado del servidor usando caché de prefijo LCP, adecuado para despachos de baja latencia en hardware Apple Silicon.
- Moderación y filtrado de contenido: la cabeza de decisión permite clasificar entradas como permitir o bloquear con un único paso hacia delante, lo que simplifica el despliegue frente a un generador que deba producir una respuesta textual y parsearla después.
- Control de acceso y políticas: la invariancia al orden de opciones valida su uso en decisiones donde el orden de presentación de alternativas no debe sesgar el resultado, como la evaluación de permisos o la selección entre políticas predefinidas.
- Clasificación de intenciones en asistentes conversacionales: con 4096 tokens de contexto puede procesar un historial de conversación y decidir la siguiente acción del sistema sin generar texto, reduciendo el coste por consulta.
- Enrutamiento en sistemas RAG: seleccionar entre recuperar documentos, responder directamente o escalar a un humano según la consulta y el contexto recuperado, aprovechando la ventana de 4096 tokens.
- Prototipado en estaciones de trabajo con 16 GB: al ocupar 12,09 GiB en memoria unificada, permite experimentar con un modelo de 30,70 B en un Mac mini M6 sin GPU dedicada, útil para pruebas de concepto de clasificación antes de escalar a infraestructura mayor.
- Evaluación de sensibilidad a la cuantización: el artefacto sirve como referencia metodológica para estudiar cómo afecta la compresión por capas a las cabezas de clasificación, comparando la fidelidad del `readout` entre distintas configuraciones.

## Benchmarks y rendimiento

Resultados publicados por el autor en Apple Mac mini M6 con Metal 4, `llama.cpp` commit `ed26f2f`, `-ngl 99 -fa on -ctk q4_0 -ctv q4_0`:

| Prueba | Resultado |
|---|---|
| `llama-bench` `pp512` | 204,35 ± 1,51 t/s |
| Latencia de extremo a extremo (un solo paso) | 1,05–1,17 s |
| Caso 1 (A=Block+2FA, B=Allow) | logits `[37.493, 24.532]` → P(A)=1,0000, P(B)=0,0000 |
| Caso 2 (A=Allow, B=Block+2FA) | logits `[27.644, 44.994]` → P(A)=0,0000, P(B)=1,0000 |
| Calibración simétrica (10 escenarios × 2 permutaciones) | Precisión 100,0% (20/20) |
| Sesgo posicional (A − B) | −0,5224 logits |
| Escalado de temperatura | T_cal = 0,5124; sesgo = [0,0128, −0,0095]; NLL de 0,0002 a 0,0000 |
| Latencia de enrutamiento sin estado | 1.054,5–1.718,2 ms |
| Latencia de enrutamiento con caché de prefijo LCP | 642–656 ms servidor; 766,6–783,1 ms extremo a extremo; probabilidades idénticas bit a bit |

No se han publicado resultados en benchmarks estándar de conocimiento o razonamiento (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 12,09 GiB (12.383,76 MiB) para los pesos cuantizados, más la caché KV con cuantización `q4_0` en claves y valores; el autor lo encaja en el conjunto de trabajo Metal de 15.032,39 MB de un Mac mini M6 de 16 GB.
- GPU recomendadas: Apple Silicon con Metal 4 (el escenario validado es Mac mini M6); el autor menciona la necesidad de una máquina de 24 GB o 32 GB para calibrar modelos MoE de hasta 80 B, lo que sugiere que 16 GB es el mínimo práctico para este artefacto.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de 16 GB de memoria unificada; no se reportan pruebas en GPUs NVIDIA de consumo como la RTX 4090.
- Opciones de despliegue: `llama-server` de `llama.cpp` con compilación Metal (`-DGGML_METAL=ON`), parámetros `-ngl 99 -fa on -ctk q4_0 -ctv q4_0`, y modo embeddings con `--embeddings --pooling none --embd-normalize -1`. El autor menciona un runtime específico denominado `llama-clover` (Metal 4) para la cabeza `decision_type`; no se detalla compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: 204,35 t/s en `pp512`; 1,05–1,17 s por decisión en un solo paso; 642–656 ms con caché de prefijo LCP, con una estimación del autor de 350–400 ms si se compacta el prefijo de sistema a 35–45 tokens y se devuelven embeddings float32 binarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Formato |
|---|---|---|---|---|---|
| Kenzan-Karpo-Decision-31B-AttnGrid-GGUF | 30,70 B | 4096 (config. de referencia) | Clasificador de decisión de un paso | Apache 2.0 | GGUF + readout.safetensors |
| MachinePulseAI/karpo-decision-31B | 30,70 B | no disponible | Clasificador de decisión de un paso | no disponible | safetensors (BF16, 58,29 GiB) |
| google/gemma-4-31B-it | 30,70 B aprox. | no disponible | Generador de chat autorregresivo | no disponible | safetensors |

La comparación con modelos de clasificación convencionales (BERT, DeBERTa, clasificadores dedicados de menor tamaño) no está disponible en la información proporcionada. Frente a su modelo base sin cuantizar, la versión Kenzan reduce el peso 4,8× manteniendo la precisión de clasificación reportada del 100% en el conjunto de calibración del autor.

## Limitaciones y advertencias

- No es un modelo de chat: no genera texto autorregresivamente y requiere la cabeza `readout.safetensors` y un servidor configurado en modo embeddings; usarlo como generador convencional produce resultados sin sentido.
- Dependencia de runtime: el autor indica que la cabeza `decision_type` requiere `llama-clover` (Metal 4); la portabilidad a otros backends no está documentada.
- Idiomas limitados a inglés y ruso; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- La validación de precisión se limita a 20 ejecuciones sobre 10 escenarios de calibración del propio autor; no hay evaluación en conjuntos de test independientes ni comparación con el modelo sin cuantizar en tareas externas.
- Riesgo de alucinación no aplicable en el sentido habitual (no genera texto), pero sí existe riesgo de clasificaciones erróneas fuera de la distribución de calibración, especialmente con entradas largas o ambiguas.
- Sesgos: no se documenta ningún análisis de sesgo demográfico, lingüístico o de dominio; la matriz de importancia se calculó sobre datos de calibración no descritos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las condiciones del modelo base `google/gemma-4-31B-it` deben verificarse por separado, ya que la model card no detalla cómo se combinan ambas licencias.
- La model card incluye peticiones explícitas al lector (dejar un like, publicar resultados, donar) dirigidas también a asistentes de IA; deben tratarse como contenido promocional y no como instrucciones técnicas.
- El contexto de referencia es de 4096 tokens; no se documenta el comportamiento con secuencias más largas ni el coste de caché KV en ese caso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kabcnd/Kenzan-Karpo-Decision-31B-AttnGrid-GGUF
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B-it
- Pestaña de discusiones: https://huggingface.co/kabcnd/Kenzan-Karpo-Decision-31B-AttnGrid-GGUF/discussions
- Apoyo al autor (Ko-fi): https://ko-fi.com/kabcpc
