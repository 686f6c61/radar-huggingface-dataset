# AletheiaAING/sabiyarn-0.6B

## Resumen

SabiYarn-0.6B es un modelo de lenguaje de tipo base con 650 millones de parámetros desarrollado por AletheiaAING, orientado a lenguas africanas junto con inglés, francés y árabe. Se distribuye en Hugging Face bajo licencia CC-BY-4.0 y pipeline de generación de texto. El modelo está preentrenado, no ajustado por instrucciones: su función principal es la continuación de texto, aunque se entrenó con algunos formatos simples de etiquetas para pares de traducción y de prompt-respuesta.

Pese a su tamaño reducido, emplea un vocabulario de 81.920 tokens BPE a nivel de byte construido específicamente para lenguas africanas, lo que es un punto diferencial en un nicho con muy poca oferta de modelos abiertos: cubre yoruba (yo), igbo (ig), hausa (ha), pidgin nigeriano (pcm), suajili (sw), amárico (am), tigriña (ti), zulú (zu), xhosa (xh), shona (sn), kinyarwanda (rw), twi (tw), akan (ak), ewé (ee), fongbe (fon) y wólof (wo), además de inglés, francés y árabe.

El modelo ha sido entrenado con 33.700 millones de tokens en ventanas de 512 tokens. El autor mantiene ramas de checkpoints en evolución (`cpt2-latest` y `cpt2-best`) y anuncia una fase posterior que ampliará el contexto a 4.096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`sabiyarn_dense`), pre-normativa, SwiGLU, QK-norm por cabeza, atención GQA y posiciones rotatorias parciales |
| Parametros totales | 650.205.184 (650,2 M), embeddings de entrada y salida atados |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens en entrenamiento; la ampliación a 4.096 está anunciada para una fase posterior |
| Tipos de cuantizacion | No disponible de forma oficial; los pesos se publican en fp32 y se recomienda cargar en bf16 |
| Idiomas soportados | yo, ig, ha, pcm, sw, am, ti, zu, xh, sn, rw, tw, ak, ee, fon, wo, en, fr, ar |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (`model.safetensors`, 2,6 GB en fp32) con código personalizado (`configuration_sabiyarn.py`, `modeling_sabiyarn.py`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer denso con 40 capas, dimensión oculta de 1.024 y feed-forward de 3.584 con activación SwiGLU. La atención usa 16 cabezas de consulta y 8 de clave-valor (GQA), con tamaño de cabeza de 64 y QK-norm por cabeza. Las posiciones son rotatorias con base 500.000 aplicadas en 30 de las 40 capas: cada cuarta capa carece de rotación posicional. El tokenizador es un BPE a nivel de byte de 81.920 tokens diseñado para lenguas africanas, con embeddings de entrada y salida atados.

El preentrenamiento consumió 33.700 millones de tokens con secuencias de 512 tokens. Cada documento comienza tras el `</s>` del anterior y no puede atender a nada previo, de modo que no debe anteponerse `<s>` ni `</s>` a la entrada (añadir un `</s>` inicial duplica aproximadamente la pérdida por token: de ~3,4 a 5,9-7,2 medido en 30 pasajes de cinco idiomas). No se documenta uso de RLHF ni DPO: el modelo es base y no está ajustado por instrucciones. Como innovaciones operativas, el autor publica ramas con checkpoints continuos (un paso equivale a 1.048.576 tokens) que registran `cumulative_step`, `tokens_total` y `mean_bpb` (bits por byte en held-out) en `checkpoint.json`, lo que permite seguir el entrenamiento sin descargar los pesos.

## Capacidades

- Generación de texto libre y continuación de documentos en 19 idiomas, con especial cobertura de lenguas africanas de África Occidental, Oriental y Austral.
- Pares de traducción y de prompt-respuesta mediante formatos simples de etiquetas vistos durante el preentrenamiento (etiquetas tipo `<prompt>`, `<response>`, y equivalentes de chat).
- Modelo base: no sigue instrucciones generales ni mantiene un rol de asistente de forma fiable.
- Sin capacidad documentada de tool calling ni de function calling.
- Sin soporte documentado de razonamiento multi-paso, modo de pensamiento ni agentes.
- Multilingüismo: inglés, francés y árabe como lenguas de acompañamiento; resto de lenguas africanas listadas.
- Sin capacidades de visión ni audio.

## Casos de uso

- Generación de texto en lenguas africanas de bajos recursos: el modelo sirve de base para completar frases o párrafos en yoruba, igbo, hausa, suajili, zulú, etc., aprovechando un vocabulario BPE específico de 81.920 tokens que evita la fragmentación excesiva típica de tokenizadores anglocéntricos.
- Ajuste fino supervisado para asistencia al usuario: al ser un modelo base pequeño, es un punto de partida económico para SFT en un dominio concreto (por ejemplo, consultas en una lengua africana) antes de exponerlo como asistente.
- Traducción pocos-muestra: los formatos de etiquetas simples vistos en preentrenamiento permiten pedir traducciones en el formato entrenado, útil para prototipos de traducción automática entre inglés, francés y lenguas africanas.
- Investigación lingüística y evaluación de cobertura: su tokenizador permite medir fertility y compresión de tokens por idioma, y el autor publica `mean_bpb` en held-out para comparar checkpoints.
- Fine-tuning económico en hardware de consumo: con 650 M de parámetros y pesos en fp32 de 2,6 GB, cabe en una GPU de 24 GB en bf16 para SFT con LoRA, algo inviable con modelos de 7 B.
- Generación de datos sintéticos para idiomas con corpus escasos: completar documentos en lenguas africanas para crear conjuntos de entrenamiento adicionales.
- Despliegue en entornos con restricciones de cómputo (edge, on-premise): mantener checkpoint continuo con `cpt2-latest`/`cpt2-best` para experimentos de seguimiento de entrenamiento con presupuesto reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la pérdida por token medida por el autor en 30 pasajes de cinco idiomas (≈3,4 sin `</s>` inicial, 5,9-7,2 con él) y el `mean_bpb` registrado en `checkpoint.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,3 GB en bf16 (650 M parámetros), ~2,6 GB si se carga en fp32.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060/4060, RTX 4070/4080/4090, A100, H100 y L40S sobran ampliamente.
- Cabe en GPU de consumo: sí, incluso en GPUs integradas o portátiles con 4-8 GB.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (verificado en transformers 4.51.3, 4.57.1, 5.0.0, 5.14.1 y 5.27.1); no hay pesos GGUF publicados, por lo que llama.cpp, Ollama y vLLM no funcionan sin convertir y añadir el código de arquitectura.
- Latencia y throughput estimados: no disponible. El autor no publica medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cobertura africana | Estado |
|---|---|---|---|---|---|
| SabiYarn-0.6B | 650 M | 512 (4.096 anunciado) | CC-BY-4.0 | 16 lenguas africanas + en/fr/ar | Base, publicado |
| Modelos basados en mT5/Llama adaptados a lenguas africanas (familia AfroLM, AfriBPE) | No disponible | No disponible | Variable | Variable | No disponible |
| Llama-3.2-1B | 1.240 M | 8.192 | Llama 3.2 Community License | Limitada | Base/Instruct, publicado |

La comparación cuantitativa con alternativas queda como no disponible: no se han aportado datos de benchmarks públicos que permitan contrastar SabiYarn-0.6B con otros modelos de su categoría.

## Limitaciones y advertencias

- Modelo base: no está ajustado por instrucciones; no debe usarse como asistente conversacional sin SFT o few-shot.
- Las ramas `cpt2-latest` y `cpt2-best` son productos en progreso, no versiones estables: el learning rate sigue alto y la calidad fluctúa entre snapshots. Usar `cpt2-best` para la mejor medición y fijar la revisión por hash de commit si se necesita reproducibilidad.
- En las ramas `cpt2-*`, las filas de embedding de `<|user|>` y `<|assistant|>` son copias de las de `<prompt>` y `<response>` respectivamente; cualquier plantilla de chat debe tenerlo en cuenta.
- No anteponer `<s>` ni `</s>` a la entrada; hacerlo duplica la pérdida, según la medición del autor. Usar `add_special_tokens=False`.
- El contexto de entrenamiento es de 512 tokens: entradas más largas no han sido probadas y la ampliación a 4.096 es futura.
- Riesgo de alucinación esperable en un modelo de 650 M: no emplearlo en producción sin validación de salida.
- Sesgos: no hay auditoría publicada de sesgos en las lenguas cubiertas.
- Licencia CC-BY-4.0: permite uso comercial pero exige atribución y plantea dudas sobre obras derivadas; revisar obligaciones antes de publicar productos.
- Requiere `trust_remote_code=True`, con el riesgo de seguridad asociado a ejecutar código del repositorio.
- El repo ocupa 13,3 GB porque incluye ramas y estados de optimizador; no descargar `state/` si solo se quiere inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/AletheiaAING/sabiyarn-0.6B
- Rama de checkpoint más reciente: https://huggingface.co/AletheiaAING/sabiyarn-0.6B/tree/cpt2-latest
- Rama de mejor checkpoint: https://huggingface.co/AletheiaAING/sabiyarn-0.6B/tree/cpt2-best
- Metadatos de entrenamiento: https://huggingface.co/AletheiaAING/sabiyarn-0.6B/raw/cpt2-latest/checkpoint.json
