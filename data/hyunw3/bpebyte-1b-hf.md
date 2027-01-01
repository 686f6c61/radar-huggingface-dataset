# hyunw3/bpebyte-1b-hf

## Resumen

BPEByte 1B es un modelo de lenguaje jerarquico a nivel de byte desarrollado por Hyunwoong Bae, Jihwan Kwak y Taesup Moon, publicado en el articulo arXiv:2612.49633 y distribuido en el Hub bajo el identificador `hyunw3/bpebyte-1b-hf`. A diferencia de los transformers habituales que operan sobre tokens subword, BPEByte lee y predice bytes UTF-8 en crudo, y utiliza un vocabulario BPE (en concreto el de Llama 3) unicamente como prior para decidir donde terminan los "patches" o fragmentos, mediante un parser causal llamado OnlineBPE.

La arquitectura es jerarquica: un encoder/decoder de bytes de dimension 512 y 3 capas, con ventana deslizante de 512 bytes, alimenta un trunk de 25 capas y dimension 2048, con un contexto de 8192 bytes y 1.324.753.738 parametros totales. El modelo es un base model sin ajuste por instrucciones, entrenado sobre DCLM-Baseline (CC-BY-4.0), y su interes radica en combinar la robustez frente a errores de tokenizacion inherente a los modelos byte-level con la eficiencia computacional que aporta el particionado guiado por BPE.

Esta ficha corresponde a la conversion a formato Hugging Face Transformers del checkpoint original `hyunw3/bpebyte-1b`. Las clases `BpeByte*` aun no forman parte de una release estable de Transformers, y el port no dispone todavia de cache key-value, lo que limita su uso a experimentacion e investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer jerarquico byte-level (encoder/decoder de bytes 512 x 3 capas con ventana deslizante de 512 bytes + trunk 2048 x 25 capas) |
| Parametros totales | 1.324.753.738 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 bytes |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; sin variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | BSD 3-Clause (pesos); Llama 3 Community License (tokenizer.model) |
| Formato de pesos | safetensors (fp32) |

## Arquitectura y entrenamiento

BPEByte adopta un diseno jerarquico en dos niveles. El nivel inferior es un encoder/decoder de bytes con dimension 512 y 3 capas que procesa una ventana deslizante de 512 bytes; el nivel superior es un trunk de 25 capas con dimension 2048 y una ventana de contexto de 8192 bytes. Los limites entre patches no se aprenden de forma puramente end-to-end, sino que se derivan de OnlineBPE, un parser causal que recorre un trie de bytes construido a partir del vocabulario BPE de Llama 3 con coste O(1) de CPU por byte. El vocabulario BPE actua asi como prior para segmentar la secuencia, sin que el modelo opere con IDs de token subword en la entrada.

El checkpoint se entreno sobre DCLM-Baseline (CC-BY-4.0) en ingles. La model card no detalla el numero de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO; al tratarse de un base model sin instruction tuning, no se reporta alineacion preferencial. El checkpoint en formato HF incluye el trie del prior entrenado (`model.patcher.*` dentro de `model.safetensors`), que se usa cuando se invoca al modelo sin `patch_boundaries` explicitos.

## Capacidades

- Generacion de texto autoregresiva a nivel de byte, en ingles, con contexto de 8192 bytes.
- Modelado de lenguaje base sin instruction tuning: completa prefijos y continua texto, pero no sigue instrucciones conversacionales de forma fiable.
- Robustez frente a ruido a nivel de byte derivada del modelado byte-level (capacidad implicita del diseno, no validada en la informacion disponible).
- Tokenizacion con OnlineBPE guiada por el vocabulario Llama 3 como prior de segmentacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo de razonamiento, vision o audio: no disponible.

## Casos de uso

- Investigacion en tokenizacion y segmentacion: el modelo permite estudiar el efecto del prior BPE sobre la calidad de los patches y comparar configuraciones cambiando `tokenizer.model`, ya que el vocabulario modifica la segmentacion pero no los IDs de bytes.
- Experimentos sobre robustez byte-level: util para medir el comportamiento de modelos que predicen bytes crudos ante entradas con erratas, artefactos de codificacion o caracteres inusuales, un escenario donde los modelos subword suelen degradarse.
- Evaluacion de arquitecturas jerarquicas: sirve como checkpoint de referencia para reproducir los resultados del articulo o comparar disenos alternativos de encoder/decoder de bytes.
- Generacion de texto controlada en laboratorio: con `do_sample=False` y prompts cortos en ingles, se pueden obtener continuaciones deterministas para tests de regresion de implementaciones.
- Base para fine-tuning posterior: al ser un base model con licencia BSD 3-Clause en los pesos, puede adaptarse a tareas especificas en ingles siempre que se respete la licencia del tokenizer Llama 3.
- Validacion de ports y conversiones: el script `convert_bpebyte_weights_to_hf.py` y la comprobacion de diferencias de logits (maxima absoluta 2.5e-05 en cuatro entradas de 32 a 3.107 bytes) permiten usar el checkpoint para verificar integraciones de las clases `BpeByte*` en Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la comprobacion de conversion: mismos limites de patch, diferencia maxima absoluta de logits de 2.5e-05 sobre logits en el rango aproximado de +/-20, y generacion greedy de 24 bytes identica respecto a la implementacion original en CPU y fp32. Los numeros del articulo se obtuvieron con el codigo original en `hyunw3/bpebyte-1b`, no con este port.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint en fp32 ocupa aproximadamente 5.3 GB en disco; en memoria, los 1.32 mil millones de parametros en fp32 suman cerca de 5.3 GB, en bf16 alrededor de 2.6 GB, y en fp16 un orden similar. El ejemplo oficial usa `dtype=torch.bfloat16` y `device_map="auto"`.
- GPU recomendadas: tarjetas con al menos 8 GB de VRAM para bf16/fp16 en inferencia con el contexto completo; el checkpoint en fp32 exige del orden de 6-8 GB adicionales por el trie y los buffers del tokenizer/patch prior.
- GPU de consumo: cabe en consumer GPU como RTX 3090, RTX 4090 (24 GB) o RTX 3080 (10 GB en bf16 con margen ajustado), aunque la ausencia de cache KV penaliza el coste por token.
- Opciones de despliegue: Transformers desde la rama `git+https://github.com/hyunW3/transformers.git@add-bpebyte`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card advierte de que no existe cache key-value y que `generate` re-codifica toda la secuencia en cada paso, por lo que el coste crece cuadraticamente con la longitud generada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BPEByte 1B (este modelo) | 1.324.753.738 | 8.192 bytes | Jerarquico byte-level con prior BPE | BSD 3-Clause (pesos) + Llama 3 Community License (tokenizer) | Hugging Face; requiere rama de Transformers |
| Modelos byte-level puros tipo ByT5 | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |
| Modelos BPE subword de ~1B (p. ej. series tipo Llama/TinyLlama) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

Las alternativas concretas no estan disponibles en la informacion proporcionada; la comparativa detallada queda pendiente.

## Limitaciones y advertencias

- Base model sin instruction tuning: no debe usarse como asistente conversacional sin fine-tuning previo.
- Solo ingles: la model card declara unicamente `en` como idioma soportado.
- Sin cache key-value: `generate` re-codifica la secuencia completa en cada paso, con coste computacional creciente y latencia alta frente a transformers con KV cache.
- Dependencia de una rama no publicada de Transformers: las clases `BpeByte*` no estan en una release estable; en produccion habria que fijar el commit de la rama `add-bpebyte`.
- Doble regimen de licencia: los pesos usan BSD 3-Clause, pero `tokenizer.model`, el trie derivado y los nombres de tokens especiales estan sujetos a la Llama 3 Community License y a su Acceptable Use Policy; el uso comercial debe revisar ambas condiciones.
- Riesgo de alucinacion: propio de un base model sin adversarial tuning ni RLHF; la model card no reporta mitigaciones.
- Sesgos: no se documenta analisis de sesgos en la informacion disponible; el entrenamiento sobre DCLM-Baseline hereda los sesgos de su corpus web en ingles.
- Datos de evaluacion limitados: solo se verifico la equivalencia numerica frente a la implementacion original (diferencia maxima de logits de 2.5e-05), sin benchmarks publicos en esta ficha.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de mantenimiento continuo.

## Enlaces

- Hugging Face: https://huggingface.co/hyunw3/bpebyte-1b-hf
- Checkpoint original: https://huggingface.co/hyunw3/bpebyte-1b
- Coleccion BPEByte: https://huggingface.co/collections/hyunw3/bpebyte
- Articulo arXiv: https://arxiv.org/abs/2612.49633
- Repositorio de codigo: https://github.com/hyunW3/BPEByte
- Rama de Transformers necesaria: https://github.com/hyunW3/transformers/tree/add-bpebyte
- Dataset de entrenamiento: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
