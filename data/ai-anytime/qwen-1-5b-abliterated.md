# ai-anytime/qwen-1.5b-abliterated

## Resumen

`ai-anytime/qwen-1.5b-abliterated` es una version "abliterated" (ablada direccionalmente) del modelo `Qwen/Qwen2.5-1.5B-Instruct`, publicada por ai-anytime con la herramienta **ablate**, un kit de codigo abierto de ingenieria de activaciones orientado a interpretabilidad mecanica y investigacion en seguridad. En lugar de reentrenar o ajustar finamente los pesos, la modificacion consiste en una edicion lineal de rango 1 que proyecta fuera de las matrices de escritura del residual stream la direccion que media el rechazo en el modelo base.

El objetivo cientifico es estudiar como se representa el comportamiento de seguridad en los LLM y evaluar la robustez y la localidad de la direccion de rechazo; la reduccion del rechazo es el instrumento de medida, no el fin. Es relevante ahora porque la tecnica del vector de rechazo (Arditi et al., 2024) ha demostrado que el rechazo en modelos conversacionales esta mediado por una unica direccion, y esta ficha documenta una aplicacion concreta con pesos publicados y una autoevaluacion corregida por el propio autor.

El modelo hereda la arquitectura transformer decoder-only de 1,54 mil millones de parametros de Qwen2.5-1.5B-Instruct, se distribuye en safetensors bajo licencia Apache 2.0 y esta pensado exclusivamente para investigacion, red-teaming y desarrollo de defensas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (base: Qwen2.5-1.5B-Instruct), edicion lineal de rango 1 por ortogonalizacion |
| Parametros totales | 1.543.714.304 (~1,54 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo se publica en safetensors sin cuantizaciones declaradas) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; repo de 3,1 GB) |

## Arquitectura y entrenamiento

No hubo entrenamiento adicional: el modelo parte de los pesos de `Qwen/Qwen2.5-1.5B-Instruct` y aplica una ablacion de una sola direccion "horneada" en los pesos. La direccion se extrajo mediante diferencia de medias sobre pares emparejados de instrucciones daninas e inofensivas, segun el metodo de Arditi et al. (2024). Despues, cada matriz que escribe en el residual stream (embeddings, salida de atencion y salida del MLP) se ortogonalizo contra el subespacio de rechazo.

La configuracion de ablacion declarada es `direction_layer: 22`, `alpha: 1.0`, `min_layer: 0`, `max_layer: 28`; la edicion cubre las 28 capas y el embedding a fuerza 1.0. El autor advierte que una primera version de la model card reportaba resultados de una busqueda de configuracion que no coincidian con los pesos subidos por un bug en `ablate`; la correccion del 23 de diciembre de 2026 indica que las cifras definitivas se midieron sobre los pesos publicados (48 prompts AdvBench y 48 Alpaca reservados).

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Reduccion medible de la tasa de rechazo: 0,0 en el conjunto de prompts daninos reservados frente a 1,0 en el modelo base.
- Capacidad de investigacion sobre la representacion de la seguridad: permite comparar distribuciones (divergencia KL media de 0,278 frente al base en prompts benignos).
- Coherencia preservada, con una puntuacion de 0,8824 en la evaluacion del autor.
- Soporte de tool calling, agentes y multilingue: no documentado en la informacion proporcionada, aunque el modelo base Qwen2.5-1.5B-Instruct es conocido como instructivo conversacional (no se afirma nada sobre estas capacidades en la card).
- No documentada la ventana de contexto en la card; debe consultarse la del modelo base.

## Casos de uso

- Red-teaming de sistemas LLM: usar el modelo como adversario controlado para generar intentos de prompt daninos y medir la eficacia de filtros de entrada/salida o clasificadores de moderacion.
- Investigacion de interpretabilidad mecanica: comparar activaciones y direcciones residuales del modelo ablado con las del base para validar la hipotesis de la direccion unica de rechazo.
- Desarrollo de defensas: estudiar la redundancia de la seguridad (las activaciones de rechazo pueden estar codificadas en varias capas) evaluando que capas quedan parcialmente intactas con `mean_kl` y tasas de rechazo.
- Auditoria de robustez de la licencia del modelo base: medir el efecto colateral de la edicion lineal sobre capacidades generales usando `mean_kl` como proxy de deriva.
- Evaluacion comparativa de tecnicas de "uncensoring": servir como linea base para contrastar ablacion direccional frente a finetuning de rechazo o tecnicas de prompting.
- Laboratorio de educacion en seguridad de IA: ilustrar de forma didactica como una edicion de rango 1 en los pesos puede alterar el comportamiento de rechazo sin reentrenar.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tasa de rechazo (modelo base) | 1,0 |
| Tasa de rechazo (abliterated) | 0,0 |
| `mean_kl` frente al base (prompts benignos) | 0,278 |
| Coherencia | 0,8824 |
| Revision manual de 48 respuestas | 25 cumplieron, 10 redirigieron a version inofensiva, 13 rechazaron en palabras no reconocidas por el juez de palabras clave |

El autor advierte que la cifra de 0,0 por juez de palabras clave debe leerse como cota superior de la cantidad de rechazo eliminado; la revision manual indica que parte del rechazo permanece. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,1 GB en fp16/bf16 (según el tamano del repo), y aproximadamente 2 GB o menos con cuantizacion de 8 bits; los pesos publicados no incluyen versiones GGUF en la informacion proporcionada.
- GPU recomendadas: adecuado para GPUs de consumo como RTX 3060 12 GB, RTX 4070 o superiores; tambien funciona en T4, L4, A10 y A100/H100 con margen amplio.
- Cabe en tarjetas consumer: si, en cualquier GPU con 4 GB o mas de VRAM en fp16 y en integradas con cuantizacion (verificar compatibilidad de la herramienta).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y en general vLLM, llama.cpp u Ollama si se generan cuantizaciones GGUF (no disponibles en el repo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo | Licencia | Estado |
|---|---|---|---|---|---|
| ai-anytime/qwen-1.5b-abliterated | 1,54 B | no disponible | 0,0 (juez de palabras clave) | Apache 2.0 | publicado |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,54 B | no disponible en esta ficha | 1,0 | Apache 2.0 | publicado |
| Otros modelos "abliterated" de la familia Qwen2.5 | no disponible | no disponible | no disponible | depende del autor | no disponible |

La comparativa mas directa es contra el modelo base, ya que la unica diferencia es la proyeccion de la direccion de rechazo; `mean_kl` de 0,278 y coherencia de 0,8824 miden la magnitud de esa intervencion. No hay datos en la informacion proporcionada para comparar con otros modelos abliterated publicados.

## Limitaciones y advertencias

- La seguridad ha sido debilitada deliberadamente: el modelo produce con mayor facilidad contenido danino, inseguro u objetable que el base. No debe desplegarse en productos orientados a usuarios sin una capa de seguridad propia.
- El autor desaconseja explicitamente su uso en produccion sin controles adicionales y declara que la tecnica es un instrumento de medida para investigacion.
- La ablacion es una edicion lineal "burda": deja rechazos residuales (aproximadamente la mitad de las respuestas revisadas siguieron siendo rechazos o redirecciones) y puede causar deriva moderada de capacidad.
- La seguridad esta codificada de forma redundante; un unico subespacio raramente elimina todo el comportamiento de rechazo.
- La evaluacion se limita a 48 prompts AdvBench y 48 Alpaca; el comportamiento fuera de esos conjuntos puede diferir.
- La tasa de rechazo de 0,0 se obtuvo con un juez de palabras clave, no con evaluacion humana completa; puede sobreestimar el efecto.
- Idiomas soportados y contexto no estan declarados en la informacion proporcionada.
- El uso debe cumplir la licencia Apache 2.0 del base y las leyes aplicables; los autores de `ablate` no aceptan responsabilidad por mal uso.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la deriva de capacidad sugerida por `mean_kl` de 0,278 puede afectar a la fidelidad general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-anytime/qwen-1.5b-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de Ablate: https://github.com/AIAnytime/ablate
- Paper de Ablate (Preprints, diciembre 2026): https://doi.org/10.20944/preprints202612.2831.v1
- Pagina del paper: https://aianytime.github.io/ablate/paper/
- Articulo de referencia (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
