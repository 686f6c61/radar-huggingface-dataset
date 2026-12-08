# johnhalloran/qwenputer-0.8b-chip8-mlx

## Resumen

qwenputer-0.8b-chip8-mlx es un modelo derivado de Qwen/Qwen3.5-0.8B en el que se ha fusionado un circuito compilado que implementa una máquina CHIP-8 y una BIOS de aritmética de precisión arbitraria. Lo publica John T. Halloran (johnhalloran) como port a MLX del trabajo upstream de Divyansh Agrawal (proyecto qwenputer). El modelo resuelve un problema muy concreto: la aritmética exacta con enteros grandes en modelos pequeños, sustituyendo el cálculo aproximado por la ejecución determinista de rutinas compiladas dentro del propio grafo de la red.

La arquitectura parte de un transformer Qwen3.5 de 0,8B (24 capas, hidden size 1024) al que se anteponen 13 capas compiladas Gated-DeltaNet y SwiGLU, elevando el total a 37 capas y ensanchando el hidden size a 1664. El vocabulario crece en 8708 tokens de circuito (offset 248320, vocab con padding 257088). El resultado son aproximadamente 1,7B de parámetros en bf16, sin cuantizar, y solo texto.

Es relevante porque demuestra un patrón poco habitual: en lugar de depender de un ejecutor de herramientas externo, el modelo invoca funciones nativas (`add`, `sub`, `mul`) y el circuito las ejecuta en el mismo forward pass, devolviendo `<tool_response>`. Esta versión es la base fusionada antes de cualquier RL; existe una variante entrenada con RL en el mismo espacio de nombres.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 13 capas compiladas (Gated-DeltaNet + SwiGLU) + 24 capas Qwen3.5 |
| Parámetros totales | 1.692.104.416 (aprox. 1,7B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ninguno recomendado; bf16 obligatorio (el circuito requiere aritmética exacta) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout MLX); requiere cargador propio, no compatible con `mlx_lm.load` estándar |

## Arquitectura y entrenamiento

El modelo se construye mediante un paso de merge (`python -m chipformer.q35.merge Qwen3.5-0.8B`) ejecutado en CPU durante aproximadamente 1h25 en un solo hilo. Se insertan 13 capas compiladas antes de las 24 capas de Qwen, se ensancha el hidden size de 1024 a 1664 (las dimensiones de Qwen ocupan `[0, 1024)`, seguidas de dimensiones de lastre y de circuito) y las matrices de Qwen se rellenan con ceros. El vocabulario incorpora 8708 tokens de circuito y se eliminan la cabeza MTP y, en el layout MLX, la torre de visión. Las capas de Qwen quedan "silenciadas" sobre los tokens de circuito, de modo que el comportamiento textual se mantiene intacto.

No hay entrenamiento adicional en esta versión: es la base fusionada antes de RL. El circuito implementa una máquina CHIP-8 más una BIOS de aritmética bignum. Cuando Qwen emite una llamada de herramienta nativa, el circuito toma el control tras `</tool_call>`, ejecuta la rutina y emite `<tool_response>...</tool_response>` como tokens normales, y Qwen continúa. Todo ocurre en un bucle de forward pass, sin ejecutor externo. El port MLX incluye `MergedRMSNorm` (ganancias en fp32 pero activaciones bf16 reales), `MergedGatedDeltaNet` (norma L2 estilo Hugging Face, gate/beta/state en fp32 y kernel Metal) y un exportador que reordena los safetensors al naming de MLX con verificación bit a bit (502 parámetros comparados, 0 discrepancias). Cada prompt debe comenzar con la BIOS de 5392 tokens como tokens de circuito, que se prellena una vez y se reutiliza.

## Capacidades

- Aritmética exacta de enteros grandes mediante llamadas de herramienta nativas (`add`, `sub`, `mul`) ejecutadas por el circuito.
- Generación de texto estándar heredada de Qwen3.5-0.8B (el texto no se ve alterado por el merge).
- Tool calling interno sin ejecutor externo: el propio modelo ejecuta la rutina y devuelve la respuesta.
- Razonamiento multi-paso dentro de un único forward pass loop (llamada, ejecución, respuesta, continuación).
- Soporte de enteros de 2 a 12 dígitos en suma, resta y multiplicación (evaluado en ese rango).
- Capacidades multilingües: no disponible (no se documentan).
- Sin visión: la torre de visión se elimina en el layout MLX.
- Sin modo thinking documentado.

## Casos de uso

- Calculadora determinista embebida: integrar el modelo en un asistente que necesite sumar, restar o multiplicar enteros largos sin depender de un intérprete Python externo; el circuito garantiza el resultado exacto en bf16.
- Verificación de pipelines aritméticos: usar el modelo como comprobador de operaciones en flujos de datos donde un LLM pequeño convencional fallaría por imprecisión numérica.
- Investigación en neuro-simbólico: estudiar cómo un circuito compilado se integra en un transformer y cómo se comporta la interfaz de tool calling a nivel de tokens.
- Evaluación de despliegue en Apple Silicon: banco de pruebas para runtimes MLX con capas híbridas y kernels Metal personalizados.
- Enseñanza de arquitecturas híbridas: ejemplo reproducible de merge de capas, ensanchado de hidden size y ampliación de vocabulario.
- Prototipos de agentes con herramientas nativas: base para experimentar con RL sobre tool use (existe la variante RL en el mismo espacio de nombres).
- Benchmarking de exactitud aritmética en modelos pequeños: comparar contra Qwen3.5-0.8B base con prompt neutro (31,6% en el mismo conjunto).

## Benchmarks y rendimiento

Evaluación greedy sobre 440 problemas sintéticos (40 por longitud de dígitos, de 2 a 12 dígitos, suma/resta/multiplicación de enteros de igual longitud):

| Dígitos | Exactitud |
|---|---|
| 2 / 3 / 4 / 5 / 6 | 95% / 95% / 95% / 98% / 100% |
| 7 / 8 / 9 / 10 / 11 / 12 | 90% / 95% / 92% / 75% / 68% / 68% |
| Global | 88,2% |

Los 52 errores fueron todos de resta (suma y multiplicación al 100%). Qwen3.5-0.8B base con prompt neutro obtuvo 31,6% en el mismo conjunto. En ejecución libre sobre 40 problemas de tool-call (3-6 dígitos): MLX 32/40 correctos, Hugging Face 34/40; el circuito devolvió el resultado correcto en todas las llamadas que Qwen realizó (41/41 en MLX), y los fallos se debieron a elección errónea de herramienta. Verificación contra transformers (bf16, MPS): las 13 capas de circuito coinciden con diferencia máxima 4e-4 sobre valores hasta 1e12; acuerdo argmax teacher-forced del 99,49% en 6908 posiciones, con coincidencia total en las 3853 posiciones de tokens de circuito.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,2-3,4 GB en bf16 (pesos); sin cuantización posible.
- GPU recomendadas: Apple Silicon (M2 y superiores) para el runtime MLX; Hugging Face MPS validado. CUDA no fue probado por el autor.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4-6 GB de memoria efectiva, siempre que se use bf16.
- Despliegue: runtime propio `qwenputer_mlx.merged_mlx.load_merged`; `mlx_lm.load` estándar no funciona. Requiere el paquete upstream `chipformer` para los ids de BIOS. No compatible con vLLM, llama.cpp, Ollama ni TGI en el estado actual.
- Latencia y throughput: prellenado de BIOS de aproximadamente 6 s una vez (cache reutilizable); decodificación de aproximadamente 70 tok/s en un M2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Aritmética exacta | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwenputer-0.8b-chip8-mlx | ~1,7B | no disponible | Sí (vía circuito, add/sub/mul) | Apache 2.0 | MLX, safetensors |
| Qwen/Qwen3.5-0.8B | ~0,8B | no disponible | No (31,6% en el set de referencia) | no disponible | Transformers, safetensors |
| qwenputer-0.8b-chip8-mlx-rl | ~1,7B | no disponible | Sí, con RL adicional | Apache 2.0 | MLX, safetensors |

La comparación directa con otros modelos de 0,8B en aritmética de enteros largos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No cuantizar: el circuito depende de aritmética exacta en bf16; se espera que la cuantización lo rompa.
- Requiere el paquete upstream `chipformer` para los ids de BIOS; el repositorio upstream no tiene versión etiquetada ni commit fijado (se usó `main` descargado el 2026-12-06).
- La exactitud se validó solo en MLX (Apple Silicon) y Hugging Face MPS; CUDA no se probó.
- Solo se evaluó el uso de herramientas add/sub/mul; no se evaluaron GSM8K, división, módulo, gcd, problemas verbales ni regresiones de calidad de texto.
- Cada token de circuito cuesta un forward pass completo, lo que encarece la inferencia en comparación con un modelo base del mismo tamaño.
- El layout documentado (hidden 1664, 13+24 capas) difiere de las cifras del 0.8B en `docs/q35.md` upstream (hidden 2048, 24+15); el autor no investigó la discrepancia.
- Todos los errores observados fueron restas, atribuibles a elección incorrecta de herramienta por parte de Qwen-0.8B.
- Riesgo de alucinación en texto: no evaluado en esta ficha; el modelo base Qwen3.5-0.8B puede presentar los sesgos habituales de modelos pequeños.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del paquete upstream sin versión fijada añade riesgo de reproducibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnhalloran/qwenputer-0.8b-chip8-mlx
- Variante RL: https://huggingface.co/johnhalloran/qwenputer-0.8b-chip8-mlx-rl
- Repositorio del autor (código, harness, tests, resultados): https://github.com/johnhalloran321/qwenputer-rl
- Método y herramientas de merge upstream: https://github.com/divagr18/qwenputer
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
