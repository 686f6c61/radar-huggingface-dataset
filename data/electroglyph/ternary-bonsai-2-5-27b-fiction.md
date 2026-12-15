# electroglyph/Ternary-Bonsai-2.5-27B-Fiction

## Resumen

Ternary-Bonsai-2.5-27B-Fiction es un adaptador LoRA extraíble para escritura creativa en inglés, publicado por el usuario electroglyph sobre el modelo base Prism ML Ternary Bonsai 2.5 27B (variante GGUF con cuantización ternaria PTQ1_0). No es un modelo completo: es un conjunto de pesos LoRA entrenados para favorecer continuaciones plausibles de consignas de escena, pensado para redacción de prosa en inglés y experimentos de estilo.

El entrenamiento empleó 8.192 ejemplos muestreados del dataset electroglyph/prompts2 y aplicó una técnica denominada Null-Basis LoRA, que congela el modelo base ternario y restringe los factores aprendidos a un subespacio ortogonal a las direcciones de alta energía de las activaciones, calibradas con 64 soluciones de GSM8K. El adaptador añade 5.534.448 parámetros entrenables sobre 16 matrices (ffn_up y ffn_down de los bloques 46 a 53).

Su relevancia es acotada pero técnica: demuestra que es posible ajustar modelos de pesos ternarios ultracuantizados sin tocar los pesos empaquetados, exportando la actualización como un GGUF LoRA independiente que se carga junto al modelo base en una build modificada de llama.cpp. El repositorio no tiene descargas ni likes y la licencia no está declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con pesos ternarios empaquetados (PTQ1_0), base Prism ML Ternary Bonsai 2.5 27B; adaptador LoRA (Null-Basis LoRA) |
| Parametros totales | No disponible (el recuento del repo es 6,3 GB y no se debe inferir el tamaño a partir de él) |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible para el base; el entrenamiento usó máximo 2.048 tokens incluyendo el prompt; el comando de ejemplo usa `-c 4096` |
| Tipos de cuantizacion | PTQ1_0 (ternaria empaquetada) para el base; el adaptador se exporta como LoRA GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (`Ternary-Bonsai-2.5-27B-PTQ1_0-mtp.gguf` y `fiction-nb-lora.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal con pesos ternarios empaquetados (PTQ1_0), que incluye tokenizador y pesos de draft (mtp) en el mismo fichero GGUF. Sobre él se entrenó un adaptador LoRA de rango 16 y alpha 32 sin dropout, aplicado únicamente a las proyecciones `ffn_up` y `ffn_down` de los bloques 46 a 53 (16 matrices adaptadas en total). La técnica Null-Basis LoRA mide las activaciones de entrada de cada proyección seleccionada sobre el base congelado, protege las direcciones de alta energía y constriñe los factores de entrada aprendidos al subespacio complementario durante todo el entrenamiento. La calibración usó 64 soluciones de GSM8K (split train, semilla 38) con plantilla de pensamiento, eliminando anotaciones de calculadora y el campo de respuesta final, y muestreando hasta 16 posiciones por solución (1.024 posiciones en total). El objetivo era cubrir el 99,00% de la energía de activación por proyección; la cobertura real quedó entre el 99,0014% y el 99,0151%, con 872 a 950 direcciones protegidas por proyección.

El ajuste fue supervisado (SFT) sin optimización de preferencias ni RL. Se muestrearon 8.192 índices distintos sin reemplazo de `electroglyph/prompts2` (split train, semilla 37), usando `prompt` como turno de usuario y `text` como objetivo; se enmascaró todo el prefijo de chat y se optimizó entropía cruzada sobre la prosa y su token de fin. Se usó AdamW (betas 0,9 y 0,99, epsilon 1e-8, weight decay 0), tasa de aprendizaje constante de 5e-05, recorte global de norma de gradiente 1,0, una época y 512 actualizaciones de optimizador con microbatch de hasta 16 secuencias agrupadas por longitud. El optimizador vio 5.417.548 tokens supervisados con una pérdida media ponderada de 2,63046 nats por token, sin respuestas truncadas. El entrenamiento corrió 342,80 minutos en una NVIDIA RTX PRO 6000 Blackwell Server Edition (95,0 GiB) con un pico de asignación PyTorch de 33,95 GiB, usando `bonsai-ptq-trainer` 0.4.0, PyTorch 2.15.0, Triton 3.9.0, Transformers 5.27.1, tokenizers 0.23.3 y datasets 5.2.0.

## Capacidades

- Generación de texto en inglés orientada a prosa de ficción: escenas, diálogo y continuaciones estilísticas.
- Redacción creativa con control de estilo mediante el adaptador LoRA, que se puede activar u omitir para comparar con el base congelado.
- Generación de texto general heredada del modelo base (razonamiento y matemáticas no verificados tras el ajuste).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso específico del adaptador.
- Capacidades multilingües limitadas al inglés según la model card.
- El base incluye pesos de draft (mtp) para decodificación especulativa, aunque el adaptador no modifica esa parte.
- El uso recomendado es con la plantilla de chat del base y el modo de razonamiento desactivado (`--reasoning off`), que es la condición más cercana al entrenamiento.

## Casos de uso

- Borradores de ficción y escenas narrativas: el adaptador está entrenado para premiar continuaciones plausibles de consignas de escena, por lo que sirve para generar primeras versiones de escenas en inglés con un estilo concreto antes de editar a mano.
- Experimentos de estilo literario: al ser un LoRA extraíble, permite comparar la misma consigna con y sin adaptador para medir el efecto del ajuste en tono, ritmo y elección léxica.
- Prototipado de asistentes de escritura: se puede integrar en una build de llama.cpp con soporte PTQ1_0 y LoRA para ofrecer sugerencias de continuación en herramientas de escritura, con contexto de 4.096 tokens según el ejemplo de la model card.
- Investigación en ajuste de modelos ternarios: el repositorio documenta de forma reproducible la técnica Null-Basis LoRA, la calibración y los hiperparámetros, lo que lo convierte en una referencia práctica para quien quiera adaptar modelos ultracuantizados sin descomprimir los pesos.
- Evaluación de retención de capacidades tras el ajuste: al congelar el base y proteger direcciones de alta energía, se puede usar como caso de estudio para medir si el ajuste de estilo degrada razonamiento o matemáticas en tareas no vistas (la propia model card advierte que los porcentajes de cobertura solo describen la muestra de calibración).
- Generación de diálogo y descripciones de personajes en inglés: útil para guiones, fichas de personaje o variantes de una misma escena, siempre con revisión humana por el riesgo de alucinación y de deriva estilística.
- Despliegue local en una sola GPU: el par base más adaptador cabe en un servidor con 95 GiB de VRAM durante el entrenamiento; para inferencia, el tamaño del repo (6,3 GB) sugiere que el conjunto es manejable en GPUs de gama alta de consumo, aunque no hay cifras oficiales de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 6,3 GB en total (base PTQ1_0 más adaptador LoRA), por lo que el conjunto de pesos es pequeño en disco, pero no se debe inferir el tamaño del modelo ni la VRAM a partir del recuento de parámetros sin verificar.
- GPU recomendadas: no disponibles de forma oficial. Durante el entrenamiento se usó una NVIDIA RTX PRO 6000 Blackwell Server Edition con 95,0 GiB y un pico de 33,95 GiB en PyTorch.
- Cabe en GPU de consumo: no confirmado; el tamaño en disco de 6,3 GB sugiere que podría caber en GPUs con 8-12 GB o más, pero es una estimación no verificada.
- Opciones de despliegue: requiere una build de llama.cpp compatible con Prism (repositorio PrismML-Eng/llama.cpp) con soporte de PTQ1_0 y LoRA. El comando de ejemplo es `llama-cli -m Ternary-Bonsai-2.5-27B-PTQ1_0-mtp.gguf --lora fiction-nb-lora.gguf -ngl 99 -c 4096 --reasoning off`. No se documenta compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-Fiction | LoRA de ficción sobre base ternario | 5.534.448 entrenables (base no disponible) | Entrenamiento 2.048; ejemplo 4.096 | Sin benchmarks publicados | No disponible | GGUF, 0 descargas |
| Prism ML Ternary Bonsai 2.5 27B (base) | Modelo ternario PTQ1_0 | No disponible | No disponible | No disponible | No disponible | GGUF en Hugging Face |
| Alternativas de escritura creativa en inglés | No disponibles | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con modelos de la misma categoría; las alternativas de LoRA de ficción sobre bases ternarios no están identificadas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero el adaptador se entrenó con 8.192 ejemplos de un dataset propio (`electroglyph/prompts2`) y hereda los sesgos del base y de esa muestra.
- Riesgo de alucinación: presente, como en cualquier modelo generativo; el adaptador está optimizado para plausibilidad de continuación, no para veracidad.
- Limitaciones de contexto e idioma: solo inglés; el entrenamiento usó un máximo de 2.048 tokens incluyendo el prompt, por lo que el comportamiento más allá de esa longitud no está validado.
- Restricciones de licencia: la licencia no está declarada en la model card ni en los metadatos, lo que impide confirmar si el uso comercial está permitido; hay que consultar con el autor y con la licencia del modelo base.
- El adaptador requiere los pesos exactos del base en la revisión `28a7093cc25bc151cc2b284c5570f12ce343fdcf`; los digests SHA-256 publicados son `e0fc5f3d47b9c926d52677d303b19df356a2376614b3e1cb9973865fc04ca431` para el base y `e531da3f87e79eff90e84aa1d48e4ffbbc7636b97c775771f322721f94803e3e` para el adaptador.
- La cobertura del 99% de energía de activación solo describe la muestra de calibración y no garantiza la retención de razonamiento en tareas no vistas.
- El entrenamiento no usó optimización de preferencias ni RL, por lo que no hay alineación específica de seguridad o estilo más allá del SFT.
- Requiere una build específica de llama.cpp (PrismML-Eng/llama.cpp); no funciona con builds estándar sin soporte PTQ1_0 y LoRA.
- El repositorio no tiene descargas ni likes y fue creado y actualizado el mismo día (15 de diciembre de 2026), lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/electroglyph/Ternary-Bonsai-2.5-27B-Fiction
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Revisión del base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF/tree/28a7093cc25bc151cc2b284c5570f12ce343fdcf
- Dataset de entrenamiento: https://huggingface.co/datasets/electroglyph/prompts2
- Dataset de calibración: https://huggingface.co/datasets/openai/gsm8k
- Paper Null-Basis LoRA: https://arxiv.org/abs/2609.25618
- Build de llama.cpp compatible: https://github.com/PrismML-Eng/llama.cpp
- Paquete de entrenamiento: https://pypi.org/project/bonsai-ptq-trainer/
