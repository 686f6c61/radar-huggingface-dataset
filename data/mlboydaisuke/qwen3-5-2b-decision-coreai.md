# mlboydaisuke/Qwen3.5-2B-Decision-CoreAI

## Resumen

Qwen3.5-2B-Decision-CoreAI es una conversión al runtime Core AI de Apple (sucesor de Core ML en iOS 27 y macOS 27) del modelo chaoliangUNSW/Jev-Style-Qwen3.5-2B-Decision-MLX-bf16, a su vez derivado de Qwen/Qwen3.5-2B-Base. No es un modelo generativo al uso: es un "modelo de decisión tipado" en inglés que, dado un estado, una pregunta y un conjunto declarado de opciones, devuelve una distribución de probabilidad sobre esas opciones en lugar de texto libre.

La relevancia de esta ficha está en dos frentes. Por un lado, demuestra el patrón de exportación de un transformer híbrido (18 capas de atención lineal y 6 de atención completa) a un bundle `.aimodel` de Core AI con contexto de 4.096 tokens. Por otro, documenta una conversión inversa MLX→Hugging Face con transposiciones de convoluciones y correcciones de escala en 61 pesos RMSNorm, verificada con dos oráculos independientes que coinciden en 58/58 decisiones.

El autor del modelo base reporta 82,3 % de precisión en cinco tareas de decisión y ECE de 0,017 sobre 1.500 ejemplos retenidos; estas cifras son del autor original y no han sido re-medidas por la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5: 24 capas de texto (18 de atención lineal, 6 de atención completa), LM head atado al vocabulario |
| Parametros totales | 2B (según el nombre del modelo base Qwen3.5-2B-Base; no se detalla el desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | FP16 (referencia), int8hu (variante publicada en el bundle Core AI); el origen MLX es BF16 |
| Idiomas soportados | Inglés (etiqueta `en`; el fixture incluye dos filas en español marcadas como `evidence_only`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Bundle `.aimodel` de Core AI (Core AI LanguageBundle, S=1); el modelo fuente está en formato MLX BF16 |
| Tamano del repositorio | 6,8 GB |
| Temperatura de lectura | T = 1 (la calibración ya está plegada en los pesos) |

## Arquitectura y entrenamiento

El modelo es un transformer Qwen3.5 de 24 capas con una mezcla de atención: 18 capas de atención lineal con convolución (`linear_attn.conv1d.weight`) y 18 escalas `linear_attn.norm` con convención directa, más 6 capas de atención completa. El LM head está atado al embedding de vocabulario. El modelo fuente, Jev-Style-Qwen3.5-2B-Decision, se construyó fusionando un LoRA sobre Qwen3.5-2B-Base y plegando la temperatura de calibración en la RMSNorm final, de modo que la inferencia debe hacerse con T = 1.

La conversión a Core AI exporta únicamente la torre de texto como LanguageBundle con S=1. La conversión inversa MLX→HF requiere mapear `language_model.model.*` a `model.language_model.*`, transponer los 18 tensores `linear_attn.conv1d.weight` de `[6144,4,1]` a `[6144,1,4]` y restar 1 a 61 pesos RMSNorm de escala directa (normas de entrada, post-atención, q/k y la norma final), porque el grafo Torch congelado multiplica por `1 + weight`. Las transposiciones y offsets se calculan y almacenan en FP32 para evitar un segundo redondeo BF16; los 18 tensores `A_log` en FP32 se conservan tal cual. El head atado no aparece en el checkpoint convertido.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base. Sí se documenta el procedimiento de calibración: temperatura plegada en pesos y evaluación de ECE sobre 1.500 ejemplos retenidos.

## Capacidades

- Decisión tipada con tres modos: `Choice` (2–16 opciones en el fixture, hasta 26 letras en la fuente), `Bool` (opciones `["yes", "no"]`, devuelve p(yes)) y `Score` (2–10 niveles, devuelve Σ i·p(i) indexado desde cero).
- Lectura de probabilidades mediante softmax FP32 sobre los logits de los IDs de token ` A`, ` B`, … con espacio inicial, en la posición `len(ids)-1`, sin BOS ni plantilla de chat y con `add_special_tokens=False`.
- Contrato de prompt en texto plano con secciones `[State]`, `[Question]`, `[Options]` y terminación en `Answer:`.
- No es un modelo de generación libre: no se documenta chat, tool calling, agentes, visión ni audio en esta ruta de decisión.
- Soporte multilingüe limitado: el modelo está etiquetado en inglés y el fixture solo incluye dos filas en español como evidencia.
- Inferencia en dispositivo Apple mediante Core AI sobre GPU o Neural Engine; el modelo fuente se ejecuta con MLX.

## Casos de uso

- Enrutado de peticiones en aplicaciones iOS/macOS: dado un estado (texto de la solicitud) y una pregunta, elegir entre 2–16 categorías con una probabilidad calibrada, ejecutándose en el Neural Engine sin salir del dispositivo.
- Clasificación binaria calibrada en local: usar el modo Bool para decidir si un texto cumple una condición (por ejemplo, si requiere revisión humana) y usar p(yes) como umbral configurable en lugar de un argmax duro.
- Puntuación ordinal en formularios o encuestas: el modo Score con 2–10 niveles devuelve una esperanza matemática Σ i·p(i), útil para agregar valoraciones sin discretizar.
- Filtrado previo a un LLM grande: usar el modelo de 2B como primera etapa de decisión (aceptar, rechazar o escalar) antes de invocar un modelo mayor, reduciendo coste y latencia en pipelines locales.
- Decisión con contexto largo en dispositivo: con 4.096 tokens de ventana y estados de 30–500 tokens documentados en el fixture, cabe evaluar documentos breves o historiales de conversación sin truncar.
- Automatización de flujos en macOS: integrar el bundle `.aimodel` en una app nativa que consulte probabilidades por opción y registre la distribución completa para auditoría, aprovechando que la temperatura ya está en los pesos (T = 1).
- Validación de conformidad de opciones: el contrato exige declarar las opciones y leer solo los logits de sus tokens; sirve para construir evaluaciones reproducibles donde la salida es una distribución, no texto parseable.

## Benchmarks y rendimiento

Datos reportados por el autor del modelo fuente (no re-medidos por la conversión):

| Metrica | Valor | Fuente |
|---|---|---|
| Precisión en cinco tareas de decisión | 82,3 % | Autor del modelo fuente |
| ECE en 1.500 ejemplos retenidos | 0,017 | Autor del modelo fuente |

Verificación de la conversión inversa (oráculo A: MLX BF16 en GPU de Mac con mlx-lm 0.31.3 / MLX 0.32.2; oráculo B: transformers 5.17.0 en CPU con FP32 y head atado):

| Comprobacion sobre 58 filas | fp16 referencia | int8hu publicado |
|---|---:|---:|
| Argmax de opción = oráculo B FP32 | 58/58 | 58/58 |
| Coincidencia con margen de B ≥ 0,02 | 57/57 | 57/57 |
| Máximo \|Δp\| frente a B | 0,005788386 | 0,007585824 |
| Media de medias por fila \|Δp\| frente a B | 0,000343644 | 0,0 |

Entre oráculos A y B: coincidencia en 58/58 decisiones, 57/57 con margen ≥ 0,02, máximo \|Δp\| de 0,011958122 y media de medias por fila de 0,001554969. El fixture contiene 22 peticiones / 58 filas (34 Choice, 12 Bool, 12 Score), con prompts de 98–290 tokens y dos prompts `zoo_only` de 1.743/1.742 tokens.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 6,8 GB; el modelo es de 2B parámetros, por lo que en BF16/FP16 ronda los 4 GB de pesos y en int8hu aproximadamente la mitad, más overhead de activaciones y KV cache para 4.096 tokens.
- GPU recomendadas: el destino es Apple Silicon (el autor midió en GPU de M4 Max con macOS 27.0 26A428); el modelo fuente MLX se ejecuta en GPU de Mac. No se documentan requisitos para GPU NVIDIA.
- Cabe en hardware de consumo Apple: sí, en equipos Apple Silicon con memoria unificada suficiente para 4–8 GB de pesos más contexto.
- Opciones de despliegue: Core AI (bundle `.aimodel`, GPU o Neural Engine) en iOS 27 / macOS 27; MLX para el modelo fuente; el checkpoint convertido se carga en transformers 5.17.0 con la clase nativa Qwen3.5 solo texto.
- Latencia y throughput: no se publican cifras para este modelo. Como referencia del runtime, la model card cita Qwen3-8B 4-bit decodificando a 94 tok/s en GPU de M4 Max frente a 90 tok/s con MLX, en un benchmark de terceros con macOS 27 beta; no es una medición de este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Decision-CoreAI (este) | 2B | 4.096 | Decisión tipada con probabilidades calibradas, bundle Core AI | Apache-2.0 | Hugging Face, runtime Core AI |
| chaoliangUNSW/Jev-Style-Qwen3.5-2B-Decision-MLX-bf16 | 2B | no disponible | Mismo modelo fuente en MLX BF16, con temperatura plegada | Apache-2.0 | Hugging Face, MLX |
| Qwen/Qwen3.5-2B-Base | 2B | no disponible | Modelo base generativo Qwen3.5 | Apache-2.0 | Hugging Face |

La diferencia clave frente al base es la ruta de inferencia: el base genera texto libre, mientras que este checkpoint expone una distribución sobre opciones declaradas con calibración integrada en los pesos. Frente al fuente MLX, la diferencia es el runtime (Core AI en lugar de MLX) y el formato de pesos.

## Limitaciones y advertencias

- Modelo de decisión, no de generación: no debe usarse como chat ni para producir texto; la ruta de decisión ignora la plantilla de chat pasante.
- Solo inglés etiquetado: el fixture incluye dos filas en español marcadas como `evidence_only`, por lo que el soporte multilingüe no está validado.
- Riesgo de alucinación bajo en el sentido de texto libre, pero la calidad depende de la calibración; el ECE de 0,017 es una medición del autor sobre su propio conjunto retenido y no ha sido reproducida por la conversión.
- Contrato estricto: requiere el formato exacto terminado en `Answer:`, `add_special_tokens=False`, sin BOS ni plantilla de chat, y leer los logits de los tokens de opción con espacio inicial. Cualquier desviación invalida la lectura de probabilidades.
- La temperatura ya está plegada en los pesos: usar T distinto de 1 altera la calibración.
- La conversión inversa depende de detalles frágiles (transposición de 18 convoluciones y offset de 1 en 61 pesos RMSNorm); el checkpoint convertido omite el head atado y usa una configuración plana `qwen3_5_text` para evitar un fallo de serialización de transformers 4.57.6 con `vision_config: null`.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene conservar los avisos de atribución del modelo base y del modelo fuente.
- Cobertura del fixture: Choice con 2–16 opciones y Score con 2–10 niveles; la fuente admite hasta 26 letras, pero no está verificado en este bundle.
- El modelo está pensado para Core AI en iOS 27 / macOS 27; en versiones anteriores del sistema o en otras plataformas no es ejecutable directamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Qwen3.5-2B-Decision-CoreAI
- Modelo fuente MLX: https://huggingface.co/chaoliangUNSW/Jev-Style-Qwen3.5-2B-Decision-MLX-bf16
- Revisión fijada del modelo fuente: https://huggingface.co/chaoliangUNSW/Jev-Style-Qwen3.5-2B-Decision-MLX-bf16/tree/69a91b6778df7d11b9e13e0f7d4c6a5aa6ad1bc5
- Model card fijada del autor: https://huggingface.co/chaoliangUNSW/Jev-Style-Qwen3.5-2B-Decision-MLX-bf16/blob/69a91b6778df7d11b9e13e0f7d4c6a5aa6ad1bc5/README.md
- Fixture de evaluación: https://github.com/john-rocky/coreai-model-zoo/blob/main/models/qwen3.5-2b-decision/fixtures-qwen3.5-2b-decision.json
- Conversor inverso MLX→HF: https://github.com/john-rocky/coreai-model-zoo/blob/main/conversion/mlx_to_hf_qwen3_5.py
- Exportador a Core AI: https://github.com/john-rocky/coreai-model-zoo/blob/main/conversion/export_qwen3_5_decision_mlx_decode_pipelined.py
- Benchmark Apple Silicon LLM: https://github.com/john-rocky/apple-silicon-llm-bench
