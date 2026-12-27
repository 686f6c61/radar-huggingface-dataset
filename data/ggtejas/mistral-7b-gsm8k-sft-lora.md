# ggtejas/mistral-7b-gsm8k-sft-lora

## Resumen

Adapter LoRA de rango 16 publicado por ggtejas sobre el modelo base `unsloth/mistral-7b-instruct-v0.3`, afinado mediante supervisión (SFT) con el conjunto de entrenamiento de GSM8K. El objetivo no es otro que mejorar la capacidad aritmética y de razonamiento matemático de Mistral 7B Instruct en problemas de varios pasos, en el marco de un experimento sobre destilación de cadenas de razonamiento en modelos abiertos.

La ficha documenta un resultado modesto pero medible: 44,50 % de acierto en el test de GSM8K (1.319 problemas) frente al 41,17 % del base, con 1.200 pasos supervisados sobre 4.000 problemas de entrenamiento. El autor advierte de que los números proceden del notebook original, no se han vuelto a ejecutar y que parte de la diferencia con el adaptador GRPO del mismo repositorio puede deberse a diferencias de formato del prompt. El repositorio pesa 0,2 GB y no registra descargas ni reconocimientos en el momento de redactar esta ficha.

Es relevante ahora porque sirve como equipo experimental reproducible y ligero (unión de LoRA sobre 7.000 millones de parámetros, cuantizable y ejecutable en GPU de consumo) para investigar por qué técnicas de RL con verificación de resultado, como GRPO, superan en este dominio a un SFT clásico sobre datos matemáticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral), con adaptador LoRA de rango 16 sobre atención, entrenado con TRL y Unsloth |
| Parametros totales | Aproximadamente 7.200 millones en el modelo base; el adaptador LoRA ocupa 0,2 GB en safetensors |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens en Mistral 7B v0.3 (dato del modelo base; no se especifica en la model card del adaptador) |
| Tipos de cuantizacion | No disponible en la model card; compatibles las cuantizaciones del base (GGUF de llama.cpp, 4 y 8 bits en bitsandbytes) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA); requiere cargar el base en formato HF y el adaptador con `peft` |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 16 sobre Mistral 7B Instruct v0.3, un transformer decoder-only de 7.000 millones de parámetros con atención por ventana deslizante y RoPE. El adaptador se ha entrenado con TRL y Unsloth durante 1.200 pasos supervisados usando 4.000 problemas del split de entrenamiento de `openai/gsm8k`, es decir, aproximadamente un tercio del split completo (el total de GSM8K son unos 7.500 problemas de entrenamiento).

El procedimiento es SFT puro: no se documenta RL (no se usa DPO, PPO ni GRPO en este adaptador, aunque sí existe un adaptador hermano entrenado con GRPO por el mismo autor). La model card no detalla hiperparámetros más allá del rango, ni el prompt de entrenamiento, ni si se mezclaron otros corpus. Sí informa de que la evaluación se hizo con el prompt de SFT, mientras que el adaptador GRPO se evaluó con un prompt XML propio. No se documenta recorte de contexto, ni calentamiento, ni decodificación especulativa.

## Capacidades

- Generación de texto y chat conversacional en inglés, heredadas del modelo base Mistral 7B Instruct v0.3.
- Razonamiento matemático de varios pasos tipo GSM8K, mejorado de forma marginal respecto al base (44,50 % frente a 41,17 %).
- Razonamiento en cadena de pensamiento (chain-of-thought) inducido por los ejemplos de GSM8K, que incluyen soluciones paso a paso.
- Soporte de tool calling: no está documentado en la model card; el base v0.3 sí tiene capacidad de llamadas a funciones en su plantilla de chat, pero no se ha entrenado ni validado en este adaptador.
- Capacidades de agente multietapa: no documentadas ni evaluadas.
- Multilingüismo: no soportado según la etiqueta `en`.
- Visión o audio: no disponibles.
- Modo de razonamiento explícito: no disponible; no hay mención de etiquetas think ni de modo thinking.

## Casos de uso

- Evaluación comparativa de técnicas de post-entrenamiento: el adaptador y su hermano GRPO son un par de equipos reutilizables para comparar SFT frente a RL con verificación de resultado en un mismo base. El autor documenta los dos puntos de operación (44,50 % y 52,46 %) y la metodología.
- Investigación de destilación de cadenas de razonamiento: permite reproducir en una sola GPU de consumo una curva de mejora de Math/GSM8K partiendo de un adapter de 0,2 GB, útil para experimentos de ablación con distintos prompts.
- Pruebas docentes y reproducibilidad: el repositorio de GitHub del autor (`garg-tejas/teaching-mistral-to-think`) contiene los notebooks originales, lo que permite a un grupo de investigación reproducir el entrenamiento y comparar sus resultados con los publicados.
- Componente intermedio en *pipelines* de investigación en aritmética: por su tamaño, apto para un servidor de pruebas con una RTX 4090 (16 GB VRAM) o una A10G, aunque no se recomienda como sistema de producción matemática por sus tasas de error.
- Generación de contestaciones paso a paso en asistencia técnica de nivel educativo: puede ilustrar el método de resolución a un estudiante, siempre que se verifique el resultado con un ejecutor externo de código o una calculadora.
- Ajuste del adaptador en función de un formato de prompt concreto: el resultado publicado muestra que entre SFT y GRPO la evaluación con el mismo prompt cambia bastante, por lo que sirve como caso de estudio sobre la sensibilidad de la evaluación a la ventana de instrucciones.
- Base para continuar el post-entrenamiento: se puede combinar con un adaptador GRPO propio o añadir RL adicional sobre GSM8K, ya que el SFT deja el formato de respuesta paso a paso interiorizado.

## Benchmarks y rendimiento

Solo hay un resultado publicado en la model card; el resto de referencias son del propio autor.

| Modelo | GSM8K (1.319 problemas) | Prompt | Observaciones |
|---|---|---|---|
| Mistral 7B Instruct v0.3 (base) | 41,17 % | SFT | El autor no indica si el base también recibió alguna variante de prompt |
| `ggtejas/mistral-7b-gsm8k-sft-lora` (este adaptador) | 44,50 % | SFT | 1.200 pasos supervisados sobre 4.000 problemas; resultados del notebook original, no reproducidos |
| `ggtejas/mistral-7b-gsm8k-grpo-lora` | 52,46 % | XML propio del GRPO | Mejor resultado del repositorio; parte de la diferencia con SFT puede atribuirse al formato del prompt |

El autor advierte expresamente de que los números proceden del cuaderno original y no se han vuelto a ejecutar; no hay resultados de HumanEval, MMLU ni otros benchmarks en la información proporcionada.

## Requisitos de hardware

- VRAM para inferencia: el modelo base pesa unos 14,5 GB en bf16; con el adaptador cargado en PEFT se mantienen ambos en memoria (el LoRA añade solo unos megabytes).
- Cuantización 4 bits (bitsandbytes NF4): aproximadamente 5 a 6 GB de VRAM para los pesos, más overhead de contexto; cabe en una RTX 4070 o 4080 con 12 a 16 GB.
- Cuantización 8 bits: en torno a 8 a 9 GB, justo para una RTX 3060 Ti/4060 Ti con 8 GB si se reduce el contexto.
- GGUF Q4_K_M (mediante conversión del base y carga del adaptador en llama.cpp): en torno a 4,5 GB; cabe en una RTX 3060 de 12 GB, una RTX 4060 de 8 GB o incluso en CPU con 16 GB de RAM si se renuncia a latencia baja.
- GPU recomendadas para producción: A10G, L4 o una A100 40 GB si se quiere servir con `context` de 32k a full precision; para el experimento de investigación en curso basta una RTX 4090.
- Servido: `vLLM` requiere convertir el LoRA a formato Hugging Face y usar el flag de adaptadores LoRA (los pesos safetensors del repositorio son directamente compatibles); `TGI` y `text-generation-inference` aceptan el adaptador como `adapter`; `llama.cpp` y `Ollama` funcionan tras fusionar el LoRA con el base en un modelo GGUF o mediante la carga de adaptadores de `llama.cpp`.
- Latencia y throughput: no se han publicado medidas en la información disponible. Con un base de 7B en bf16 sobre una RTX 4090, el orden de magnitud habitual estaría en decenas de tokens por segundo por petición, pero no hay números publicados para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ggtejas/mistral-7b-gsm8k-sft-lora` | 7B + LoRA r=16 | Hereda 32k del base | 44,50 % | Apache 2.0 | Hugging Face; 0 descargas y 0 likes en la ficha |
| `ggtejas/mistral-7b-gsm8k-grpo-lora` | 7B + LoRA | Hereda 32k | 52,46 % | No disponible en la información proporcionada | Hugging Face; adaptador hermano del mismo autor |
| Mistral 7B Instruct v0.3 (base) | 7B | 32k | 41,17 % | Apache 2.0 | Hugging Face, amplio uso en producción |
| MetaMath-Mistral-7B u otros ajustes matemáticos similares | 7B | No disponible | No disponible | No disponible | No disponible en la búsqueda realizada |

No se dispone de comparaciones externas verificadas a partir de la búsqueda web; los únicos datos de rendimiento son los del propio autor.

## Limitaciones y advertencias

- Los resultados de GSM8K se han obtenido una sola vez, en un notebook, y no se han reproducido; además, la evaluación usó el prompt de SFT para este adaptador y otro prompt (XML) para el de GRPO, por lo que la comparación entre ambos no es estrictamente homogénea.
- Solo se soporta inglés; el modelo base es también de dominio inglés y no se ha entrenado para castellano.
- Alucinaciones: el adaptador puede generar cadenas de razonamiento incorrectas con mala apariencia (pasos plausibles que equivalen a una respuesta equivocada); conviene verificar cualquier salida con un ejecutor de código.
- Licencia Apache 2.0 en el adaptador, sujeta a las condiciones del modelo base; no se han añadido restricciones específicas de uso comercial, pero el usuario debe cumplir la licencia de Mistral y de `unsloth/mistral-7b-instruct-v0.3` (Apache 2.0 igualmente).
- Sin soporte documentado de tool calling, agentes ni razonamiento multietapa: no es un modelo para *pipelines* de agentes en producción.
- Repositorio sin descargas ni reconocimientos; es una publicación de investigación, no un artefacto liberado de forma responsable para uso productivo. No hay información sobre revisión de sesgos, filtrado de datos ni tarjetas de uso restringido.
- La model card no detalla hiperparámetros de entrenamiento (más allá del rango 16 y los pasos), ni semilla, ni composición exacta del split, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ggtejas/mistral-7b-gsm8k-sft-lora
- Adaptador GRPO del mismo autor: https://huggingface.co/ggtejas/mistral-7b-gsm8k-grpo-lora
- Código y notebooks: https://github.com/garg-tejas/teaching-mistral-to-think
- Modelo base: https://huggingface.co/unsloth/mistral-7b-instruct-v0.3
- Conjunto de datos: https://huggingface.co/datasets/openai/gsm8k
- No se han encontrado en la búsqueda otros enlaces (papers, blogs o demos) asociados a este adaptador.
