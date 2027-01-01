# luxfi/zen7-coder-35b-a3b-loop-lora

## Resumen

`luxfi/zen7-coder-35b-a3b-loop-lora` es un paquete de adaptadores LoRA y de recurrencia publicado por luxfi para su red de nodos Lux Network (L0/L1), derivado del repositorio canónico `zenlm/zen7-coder-35b-a3b-loop-lora`. No contiene pesos base: incluye únicamente dos ficheros safetensors de 20.076.542 bytes (adaptador LoRA) y 24.515.568 bytes (adaptador de recurrencia), 44.592.110 bytes en total.

El modelo subyacente, Zen 7 Coder 35B-A3B, es un modelo de generación de texto de tipo transformer con bucles ("looped transformer") y parece seguir un esquema de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos, orientado a tareas de código. El paquete está empaquetado para la librería MLX, por lo que su ejecución está pensada para silicio de Apple.

Su relevancia radica en que es un ejemplo de adaptador de cálculo distribuido y verificable ("post-quantum attestation", inferencia on-chain verificable), y en que muestra cómo los adaptadores de recurrencia pueden modificar el comportamiento de un transformer sin redistribuir los pesos completos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el propio autor declara que no incluye benchmarks independientes del modelo combinado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) sobre modelo base Zen 7; el paquete solo aporta adaptadores LoRA y de recurrencia |
| Parametros totales | 35.000 millones en el modelo base (35B-A3B); adaptadores: 44.592.110 bytes en total |
| Parametros activos | 3.000 millones (según la nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El modelo base de referencia se publica en MLX 3-bit; el adaptador no declara cuantizaciones propias |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (adaptador de recurrencia atribuido a `sliderforthewin/Looped-Zen 7 35B-A3B` bajo MIT) |
| Formato de pesos | safetensors (MLX): `adapters.safetensors` y `loop_adapter_mlx.safetensors` |

## Arquitectura y entrenamiento

El paquete se compone de dos adaptadores que se aplican sobre el modelo base Zen 7 Coder 35B-A3B, un transformer con bucles recurrente. El primer fichero, `adapters.safetensors` (20.076.542 bytes), es un adaptador LoRA estándar; el segundo, `loop_adapter_mlx.safetensors` (24.515.568 bytes), es un adaptador de recurrencia que modifica el número o la función de iteraciones del bloque en bucle. Ambos están configurados mediante `adapter_config.json` y `loop_adapter_mlx.json`, respectivamente.

La procedencia declarada apunta al modelo fundacional Zen 7 35B-A3B (commit `c93e56b88723044caa5fb44d752795e41f7a0cc8`) y al dataset y runner `hanzoai/zen-agentic-dataset` (commit `935aaa93a52055ee78cb96961c42dcf95a9a6533`), lo que sugiere un ajuste orientado a flujos agénticos. El modelo base de referencia es Zen 7 MLX 3-bit en la revisión `0616102dbedf4746b6f5174344029de1a59f9a6e`. No se detalla el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. El autor advierte explícitamente de que "paired-format certification remains unverified" y de que no incluye benchmark independiente del modelo combinado.

## Capacidades

- Generación de texto y código sobre el modelo base Zen 7 Coder, presumiblemente con capacidades de razonamiento y matemáticas propias de un modelo de 35B con 3B activos.
- Ajuste LoRA específico para tareas de codificación y flujos agénticos derivados de `hanzoai/zen-agentic-dataset`.
- Modificación de la profundidad efectiva mediante adaptador de recurrencia (looped transformer), lo que permite variar el coste computacional por token.
- Empaquetado para MLX, lo que habilita ejecución nativa en Apple Silicon.
- Atributos de red Lux Network: atestación post-cuántica e inferencia on-chain verificable (según la model card).
- No se documentan capacidades de visión, audio, tool calling explícito ni multi-agent reasoning; no disponibles.

## Casos de uso

- Inferencia verificable en nodos L0/L1 de Lux Network: los adaptadores permiten que un nodo concreto especialice el modelo base Zen 7 para atestación post-cuántica y trazabilidad on-chain, sin redistribuir los 35B de pesos.
- Asistencia de código en local sobre Apple Silicon: al ejecutarse sobre MLX y un modelo base cuantizado a 3-bit, es viable desplegarlo en un Mac Studio o MacBook Pro con Apple Silicon para autocompletado y generación de funciones.
- Ajuste incremental de un modelo de código ya desplegado: el LoRA de 20 MB permite actualizar el comportamiento del modelo (estilo, convenciones, idioma de programación) sin reentrenar el modelo base.
- Exploración de transformers con bucles: el adaptador de recurrencia sirve para experimentar con el número de iteraciones del bloque en bucle y medir el equilibrio entre calidad y coste por token.
- Investigación en adaptadores de recurrencia: el repositorio documenta hashes SHA256 y commits de referencia, lo que facilita la reproducibilidad en estudios sobre looped transformers.
- Prototipado de pipelines agénticos de código: al derivar de `hanzoai/zen-agentic-dataset`, puede emplearse para generar planes de edición multi-paso en herramientas de desarrollo.
- Evaluación de esquemas soberanos de cómputo distribuido: útil para quienes estudian la distribución de inferencia entre nodos con verificación criptográfica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que este paquete "includes no independent benchmark for the combined model".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo combinado; el modelo base Zen 7 MLX 3-bit sugiere un requisito del orden de 14-16 GB para 35B a 3 bits, pero no está confirmado en la model card.
- GPU recomendadas: no disponibles; al estar empaquetado para MLX, la plataforma objetivo es Apple Silicon (M-series).
- ¿Cabe en consumer GPU? No disponible; MLX no está pensado para CUDA, por lo que en RTX 4090 no sería directamente ejecutable sin conversión previa.
- Opciones de despliegue: MLX (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `luxfi/zen7-coder-35b-a3b-loop-lora` | adaptadores sobre base 35B-A3B | no disponible | Apache-2.0 | safetensors (MLX) | 0 descargas al consultar |
| `zenlm/zen7-coder-35b-a3b-loop-lora` (canónico) | 35B-A3B (con adaptadores) | no disponible | Apache-2.0 | safetensors | no disponible en esta consulta |
| `zenlm/zen7-35b-a3b-mlx-3bit` (base de referencia) | 35B-A3B | no disponible | no disponible | MLX 3-bit | no disponible en esta consulta |
| `sliderforthewin/Looped-Zen 7 35B-A3B` (origen del adaptador de recurrencia) | 35B-A3B | no disponible | MIT | no disponible | no disponible en esta consulta |

No se dispone de benchmarks ni de especificaciones comparables suficientes para modelos alternativos; la comparativa se limita a los repositorios citados en la model card.

## Limitaciones y advertencias

- No incluye pesos base: debe aplicarse sobre la revisión exacta del modelo base (`zenlm/zen7-35b-a3b-mlx-3bit`, commit `0616102dbedf4746b6f5174344029de1a59f9a6e`); una revisión posterior puede contener pesos distintos.
- Certificación de formato emparejado no verificada ("paired-format certification remains unverified").
- No existe benchmark independiente del modelo combinado; el rendimiento real no está documentado.
- La licencia Apache-2.0 se declara en la model card, pero el repositorio no incluye fichero LICENSE independiente; el adaptador de recurrencia proviene de `sliderforthewin/Looped-Zen 7 35B-A3B` bajo MIT.
- Idiomas soportados no documentados.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en el repositorio; aplican los riesgos habituales de modelos de código y transformers con bucles.
- Restricciones de uso comercial: Apache-2.0 permisiva, pero la cadena de atribución entre Zen LM, Hanzo AI, Zoo Labs Foundation y sliderforthewin/Looped-Zen 7 35B-A3B debe verificarse antes de producción.
- Compatibilidad limitada a MLX; no hay soporte CUDA documentado.
- 0 descargas y 0 likes en el momento de la consulta: no apto todavía como dependencia estable de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/luxfi/zen7-coder-35b-a3b-loop-lora
- Repositorio canónico: https://huggingface.co/zenlm/zen7-coder-35b-a3b-loop-lora
- Modelo base MLX 3-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Familias de hashes: https://huggingface.co/zenlm/zen7-coder-35b-a3b-loop-lora/raw/main/SHA256SUMS
- Fichero NOTICE: https://huggingface.co/zenlm/zen7-coder-35b-a3b-loop-lora/raw/main/NOTICE
- Repositorio de adaptador de recurrencia: https://huggingface.co/sliderforthewin/Looped-Zen 7 35B-A3B
- Dataset y runner: https://huggingface.co/datasets/hanzoai/zen-agentic-dataset
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Lux Network: https://lux.network
