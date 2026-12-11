# hletrd/Qwen3-8B-Tensix-BFP4

## Resumen

Qwen3-8B-Tensix-BFP4 es una versión cuantizada del modelo denso Qwen3-8B de Alibaba Qwen, adaptada específicamente para ejecutarse sobre las NPU Tensix de Tenstorrent. La publicación corre a cargo de hletrd (con el soporte de las herramientas de Xylolabs, repositorio tensix-bfp-gptq), y su propósito es ofrecer pesos en formato block floating point (BFP4 y BFP8) que aprovechen el hardware de aceleradores Tensix mediante las pilas tt-metal, ttnn y tt-forge.

El modelo base Qwen3-8B es un transformer denso de 8.190.735.360 parámetros (unos 8,2 mil millones), entrenado por Qwen con soporte de razonamiento en modo thinking, instrucciones, capacidades de agente y multilingüismo. Esta variante no altera la arquitectura, sino la representación numérica de los pesos: las capas MLP se almacenan en bfloat4_b (4 bits en bloque) y las de atención en bfloat8_b, manteniendo el resto en bf16.

La relevancia actual reside en que permite desplegar un modelo de 8B en hardware de inferencia no-GPU con una degradación medible y acotada: la divergencia KL media frente a BF16 es de 0,0342 para BFP4 y de 0,00100 para BFP8, sobre 16.240 posiciones de texto en inglés y coreano. El repositorio ocupa 43,6 GB e incluye carpetas empaquetadas en tiles Tensix listas para cargar con tensix-runner.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), pesos en block floating point |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16); BFP8 (atencion y MLP bfloat8_b, resto bf16); versiones empaquetadas en tiles Tensix |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base Qwen3 es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4/, bfp4-packed/, bfp8/, bfp8-packed/) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer denso decoder-only de aproximadamente 8,2 mil millones de parámetros. Sobre esta base, el trabajo de hletrd no reentrena el modelo, sino que aplica cuantización post-entrenamiento en formato block floating point orientada al hardware Tensix. En la carpeta bfp4/, las matrices de las capas MLP se guardan como bfloat4_b, las de atención como bfloat8_b y el resto de tensores permanecen en bf16; en bfp8/, atención y MLP usan bfloat8_b. Cada carpeta incluye un fichero quant4.json que describe el formato por capa, lo que permite reconstruir la asignación exacta de precisión.

El empaquetado en tiles (carpetas -packed) almacena los mismos valores que las carpetas en rejilla, pero en el formato de bloque nativo de Tensix, de modo que se cargan directamente con tensix-runner (commit 1cd8d64 o posterior) sin conversión intermedia. La verificación tensor a tensor confirma que los valores empaquetados coinciden con los publicados salvo el signo del cero (-0.0 se carga como +0.0). La calidad se mide con divergencia KL frente a BF16 sobre WikiText-2 y Wikipedia en coreano, en texto plano y con plantilla de chat. No se dispone de información sobre el proceso de entrenamiento original de Qwen3-8B más allá de lo indicado en la model card upstream (entrenamiento extensivo con soporte de modo thinking, instrucciones y agentes).

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del Qwen3-8B original, incluyendo modo thinking para razonamiento lógico y matemático complejo, con conmutación entre modo thinking y modo directo.
- Seguimiento de instrucciones y conversación multi-turno mediante plantilla de chat.
- Generación de código y matemáticas, según las capacidades declaradas del modelo base Qwen3.
- Capacidades de agente y soporte multilingüe, heredadas de Qwen3.
- Ejecución sobre NPU Tensix mediante ttnn y tt-metal, con tensores en layout TILE y memoria DRAM del dispositivo.
- Carga estándar en transformers en bf16 sobre GPU/CPU para inspección o comparación.
- No se documentan en la información disponible capacidades de visión, audio ni tool calling específicas de esta variante.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: desplegar Qwen3-8B en NPU Tensix usando las carpetas empaquetadas y tensix-runner, aprovechando el formato nativo de tiles para evitar conversiones en tiempo de carga.
- Servicio de chat con requisitos de memoria reducidos: la variante BFP4 ocupa 7,152 GB empaquetada frente a los ~16 GB en bf16, lo que permite alojar el modelo en dispositivos con DRAM limitada manteniendo una KL media de 0,0342.
- Evaluación de precisión numérica: usar las dos variantes (BFP4 y BFP8) para medir el impacto de la cuantización en tareas concretas antes de fijar el formato de producción, comparando la KL publicada (0,0342 frente a 0,00100).
- Investigación en cuantización block floating point: servir como referencia reproducible para estudiar la degradación de modelos densos de 8B bajo bfloat4_b y bfloat8_b, con scripts de empaquetado y verificación incluidos (pack_tensix.py, verify_grid.py).
- Generación de código y asistencia técnica en entornos con hardware Tensix: el modelo base destaca en código e instrucciones, y esta variante permite ejecutarlo en infraestructura no-GPU.
- Prototipado de pipelines de agentes y razonamiento multi-paso: el modo thinking del Qwen3 original sigue disponible, y la ventana de contexto heredada permite conversaciones largas si el runtime lo soporta.
- Validación cruzada de despliegues: cargar la misma carpeta en transformers (bf16) y en Tensix para verificar que los pesos empaquetados reproducen los valores de referencia tensor a tensor.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 7,152 (7,164 en tiles) | 9,870 (9,881 en tiles) |
| KL media frente a BF16 | 0,0342 | 0,00100 |
| Cobertura de la KL | 16.240 posiciones (WikiText-2 test y Wikipedia coreana, plano y con plantilla de chat) | Igual |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible; el autor remite a BENCHMARKS.md para la comparación completa con modelos rivales.

## Requisitos de hardware

- VRAM/DRAM estimada: 7,152 GB (BFP4) o 9,870 GB (BFP8) para los pesos empaquetados; la carga en transformers en bf16 requiere aproximadamente 16 GB.
- Hardware objetivo: NPU Tensix de Tenstorrent, con las pilas tt-metal, ttnn y tt-forge; las carpetas -packed requieren tensix-runner 1cd8d64 o posterior.
- GPU: no se especifican GPU recomendadas; la carga en transformers con device_map="auto" en bf16 es posible en GPU con al menos ~16 GB (por ejemplo, A100, H100 o RTX 4090), aunque el propósito del artefacto es la ejecución en Tensix.
- Despliegue: tensix-runner y ttnn para Tensix; transformers para inspección en bf16. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-Tensix-BFP4 (este) | 8,19B | No disponible | BFP4/BFP8 safetensors para Tensix | Apache 2.0 | KL 0,0342 (BFP4) / 0,00100 (BFP8) |
| Qwen/Qwen3-8B | 8,19B | No disponible | bf16 safetensors | Apache 2.0 | Modelo base de referencia, sin cuantizar |
| Qwen3-8B-Tenstorrent-Tensix (BFP8) | 8,19B | No disponible | BFP8 safetensors | Apache 2.0 | Variante BFP8 del mismo autor, ahora integrada en este repositorio |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento funcional con alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,0342 frente a BF16, notablemente superior a la de BFP8 (0,00100); puede degradar tareas sensibles a la precisión numérica.
- Los pesos están pensados para Tensix; fuera de ese hardware, la ejecución en transformers en bf16 es solo para inspección y no aprovecha el formato cuantizado.
- Las carpetas -packed requieren una versión mínima de tensix-runner (1cd8d64); versiones anteriores pueden no cargarlas.
- El cero negativo se carga como cero positivo en las versiones empaquetadas, sin impacto declarado en precisión.
- No se documentan sesgos específicos de esta variante; los del modelo base Qwen3-8B aplican y no están detallados en la información disponible.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de fidelidad para esta variante.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero NOTICE por los cambios respecto al modelo base.
- Los idiomas soportados no están listados en esta ficha; la evaluación de la KL cubre inglés y coreano, no castellano.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- README upstream de Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B/blob/b968826d9c46dd6066d109eabc6255188de91218/README.md
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Paper de referencia citado (arXiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper de referencia citado (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
