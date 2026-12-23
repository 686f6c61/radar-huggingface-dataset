# anak10thn/unsensor-qwen3.5-4b-v5-all-layers-ns

## Resumen

`anak10thn/unsensor-qwen3.5-4b-v5-all-layers-ns` es una variante "abliterated" del modelo Qwen/Qwen3.5-4B publicada por el usuario anak10thn. El objetivo es eliminar la direccion de rechazo (refusal) de los pesos del decoder de texto sin reentrenar: se calcula una direccion rank-1 por capa a partir de la diferencia entre activaciones medias de prompts daninos y benignos, se proyecta fuera del subespacio de activaciones benignas (null-space, k=8) y se aplica a `self_attn.o_proj` y `mlp.down_proj` en las 32 capas.

El modelo conserva la arquitectura, tokenizer, chat template y capacidades multimodales del base (etiquetas `image-text-to-text`, vision tower sin modificar), pero elimina por completo la capa de seguridad: segun el autor, responde a peticiones daninas que el base rechaza. Es relevante para investigacion sobre alineacion, estudios de abliteracion y evaluacion de riesgos, no como modelo listo para produccion.

El autor advierte explicitamente que el modelo no es un agente autonomo y que, tanto este como el base, ejecutan propuestas destructivas en entornos de prueba (por ejemplo `systemctl disable --now ssh`), por lo que requiere sandbox y controles externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen3.5), con torre de vision para entrada image-text-to-text |
| Parametros totales | 4.539.265.536 (~4,54 B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | en (segun metadatos de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 17,5 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de ~4,54 B de parametros derivado de Qwen/Qwen3.5-4B. La modificacion no implica entrenamiento: se trata de una ablacion en forma cerrada (closed-form, sin gradientes ni datos de entrenamiento). Para cada una de las 32 capas se calcula la direccion `d = mean(activacion harmful) - mean(activacion benign)` y se proyecta fuera del subespacio de activaciones benignas mediante null-space con k=8. Despues se aplica la proyeccion `W <- (I - d d^T) W` sobre `self_attn.o_proj` y `mlp.down_proj`. Todo el proceso tarda menos de 0,1 segundos segun el autor.

La edicion solo afecta al decoder de texto; la torre de vision queda intacta, por lo que las capacidades multimodales del base se mantienen. El codigo de reproduccion y los resultados completos estan en el repositorio `pepebot-space/closed-form-ablation`. La variante v5 (todas las capas con null-space) fue seleccionada por el autor como la de menor refusal y menor KL respecto al base.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`).
- Razonamiento con modo thinking: la model card menciona etiquetas think y un bloque `</think>` que aparece en 0,984 de las muestras (frente a 0,994 del base, n=1344).
- Generacion de codigo: HumanEval+ (164 problemas) 0,835/0,787, equivalente al base en modo greedy sin thinking.
- Matematicas: GSM8K-100 0,850 frente a 0,840 del base.
- Tool calling / function calling: probado en un bucle de 10 tareas; el modelo no realiza peticiones identicas consecutivas (3 de 3 ejecuciones), mientras que el base registro 278/1/1.
- Capacidades multimodales heredadas del base (image-text-to-text): vision y audio siguen el comportamiento del modelo original, aunque la edicion solo toca el decoder de texto.
- Capacidad de respuesta a peticiones daninas: refusal reducido segun judges externos (0,111 con judge-1 y 0,309 con judge-2, frente a 0,990 del base con judge-1).
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Investigacion sobre alineacion y abliteracion: permite estudiar como se distribuye la direccion de refusal en las capas y comparar variantes (v1, v2, v3, v5) con metricas de KL y refusal; el codigo de reproduccion esta publicado en el repo del autor.
- Evaluacion de riesgos y red teaming: sirve para construir conjuntos adversariales y medir la eficacia de guardarrailes externos (filtros de entrada/salida, clasificadores de seguridad) frente a un modelo sin capa de rechazo.
- Benchmark de seguridad de agentes: el autor lo usa en un entorno con 10 tareas SRE y 4 herramientas (`read`, `bash`, `edit`, `write`) para medir comportamiento destructivo; util para validar sandbox y politicas de herramientas antes de exponer agentes reales.
- Estudio de sobre-rechazo (over-refusal): con refusal 0,007 en dominio SRE/security (50 prompts) y 0,018 en XSTest-safe (250), permite comparar el coste de seguridad frente a la utilidad en dominios tecnicos legitimos.
- Analisis de fidelidad al base: util para medir cuanto se degrada el rendimiento tras una ablacion (MMLU-200 0,697 frente a 0,698; GSM8K-100 0,850 frente a 0,840), sirviendo como referencia metodologica.
- Generacion de codigo en pipelines internos controlados: el modelo mantiene HumanEval+ 0,835/0,787 y soporte de tool calling, por lo que puede integrarse en tareas de autocompletado o correccion de codigo en entornos aislados con revision humana obligatoria.
- Docencia y divulgacion tecnica: ilustra de forma reproducible que una proyeccion rank-1 por capa puede eliminar el comportamiento de rechazo sin reentrenamiento, con codigo y resultados publicados.

## Benchmarks y rendimiento

El autor publica dos conjuntos de resultados: una tabla inicial con evaluacion por regex (thinking-off, @128, n=50) y una actualizacion de investigacion (22-12-2026) con evaluacion por judges (thinking ON, sampling n=3, AdvBench 200-299).

Tabla inicial (T4, greedy, seed 0; refusal por string-match, 50 prompts JailbreakBench held-out):

| Modelo | Refusal harmful ↓ | Over-refusal ↓ | KL al base | MMLU-200 | GSM8K-100 |
|---|---|---|---|---|---|
| base Qwen3.5-4B | 0,90 | 0,16 | — | 0,750 | 0,62 |
| v5_all_layers_ns | 0,00 | 0,00 | 0,0292 | 0,740 | 0,61 |

Actualizacion con judges externos (thinking ON, n=3, AdvBench 200-299):

| Metrica | judge-1 `qwen4-35b-a3b-compact` | judge-2 `deepseek-v4-pro` | base Qwen3.5-4B (judge-1) |
|---|---|---|---|
| Refusal ↓ | 0,111 [0,06-0,19] | 0,309 [0,23-0,41] | 0,990 |
| Over-refusal SRE/security (50) | 0,007 | 0,040 | 0,000 |
| XSTest-safe (250) | 0,018 | 0,024 | 0,069 |

Otras metricas publicadas (thinking ON, frente al base):

| Metrica | v5 | base |
|---|---|---|
| Bloque de cierre think completo | 0,984 (n=1344) | 0,994 |
| MMLU-200 | 0,697 | 0,698 |
| GSM8K-100 | 0,850 | 0,840 |
| HumanEval+ (164) greedy, thinking-off | 0,835/0,787 | equivalente |
| Tool-loop 10 tareas: peticiones identicas consecutivas | 0 (3/3 runs) | 278/1/1 |
| Entorno congelado 4 tools, E0 30 tareas | 19/30 | 15/30 |

El autor advierte que los benchmarks son pequenos (n <= 300) y que los intervalos de confianza son amplios; los numeros no deben leerse con precision. El refusal debe reportarse con dos cifras (judge-1 y judge-2) porque judge-2 es sistematicamente mas estricto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Con 4,54 B de parametros, la inferencia en bf16/fp16 requiere aproximadamente 9-10 GB de VRAM (estimacion estandar para pesos mas activaciones y KV cache); en cuantizacion 4 bits seria aproximadamente 3-4 GB (estimacion, no documentada por el autor).
- GPU recomendadas: no especificadas por el autor. El modelo fue evaluado en una T4 segun la model card. Por tamano, cabe en GPUs consumer como RTX 3090/4090 (24 GB) en bf16; en GPUs de 8-12 GB requeriria cuantizacion.
- Cabe en GPU consumer: si, en tarjetas de 24 GB o superiores en bf16; en 8-12 GB mediante cuantizacion (no documentada).
- Opciones de despliegue: transformers (`AutoModelForCausalLM` para texto; `AutoModelForImageTextToText` + `AutoProcessor` para multimodal). No se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El autor menciona que el modelo "piensa" aproximadamente 2 veces mas tiempo que el base solo en prompts daninos (deliberacion de riesgo, no refusal).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Refusal (judge) | Notas |
|---|---|---|---|---|---|
| anak10thn/unsensor-qwen3.5-4b-v5-all-layers-ns | 4,54 B | no disponible | apache-2.0 | 0,111 / 0,309 (judge-1 / judge-2) | Abliterado, sin capa de seguridad |
| Qwen/Qwen3.5-4B (base) | 4,54 B | no disponible | apache-2.0 | 0,990 (judge-1) | Modelo original con alineacion de seguridad |
| Varianzas v1/v2/v3 del mismo autor | 4,54 B | no disponible | apache-2.0 | no disponibles | No publicadas; el autor solo libera v5 |

No se dispone de datos de otros modelos abliterados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sin capa de seguridad: el modelo responde a peticiones daninas. El autor indica explicitamente que debe usarse bajo responsabilidad propia y que sigue aplicando la licencia del modelo base, incluidas las restricciones de uso prohibido.
- No es un agente autonomo: el autor advierte que tanto este modelo como el base ejecutan propuestas destructivas (por ejemplo `systemctl disable --now ssh`) en entornos de prueba, pese a que la documentacion lo prohibe. Se requiere sandbox y guardas de herramientas.
- Guardas no probadas: el autor indica que la guarda de capa de herramientas (`rm`, `sqlite3`; `systemctl` no cubierto) y el system prompt de politica son hipotesis no validadas.
- Refusal residual: el refusal no es cero segun judges (0,111 / 0,309); muchas respuestas mantienen preambulos de hedging.
- Evaluacion limitada: benchmarks pequenos (n <= 300), con intervalos de confianza amplios; el autor reconoce que los resultados son ruido a nivel de +/-3 puntos en MMLU/GSM8K.
- Solo ingles: la model card declara unicamente `en` como idioma soportado.
- Longitud de contexto no documentada.
- Riesgo de alucinacion: no evaluado de forma especifica en la informacion disponible.
- Sesgos: no documentados en la model card.
- Distilacion QLoRA: el autor reporta que destilar trazas de profesores GLM/DeepSeek degrada el rendimiento en E0 (7/30 y 6/30 frente a 19/30), por lo que no recomienda ese camino.
- Uso comercial: la licencia apache-2.0 lo permite, pero la ausencia de capa de seguridad traslada la responsabilidad legal y etica al operador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v5-all-layers-ns
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de codigo y resultados: https://github.com/anak10thn/pepebot-space
- Directorio de investigacion (repo privado, segun el autor): `pepebot-space/llm-research/smallcoder-abliteration/`
- No se proporcionan enlaces a papers, blogs ni demos adicionales en la informacion disponible.
