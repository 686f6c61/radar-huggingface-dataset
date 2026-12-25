# abliterant/Qwen3.5-4B-RANA-abliterated-FP8

## Resumen

Qwen3.5-4B-RANA-abliterated-FP8 es una cuantizacion dinamica en FP8 (`F8_E4M3`) del checkpoint `abliterant/Qwen3.5-4B-RANA-abliterated`, que a su vez deriva de `Qwen/Qwen3.5-4B`. Lo publica el proyecto Abliterant, y su proposito principal es ofrecer una version "abliterated" (es decir, con los mecanismos de rechazo eliminados mediante tecnicas de abliteracion) del modelo Qwen3.5-4B en un formato de 6,79 GB pensado para servirse con vLLM en CUDA.

El modelo es multimodal de tipo image-text-to-text: conserva el tower de vision en BF16 y el head MTP (multi-token prediction) intacto, ademas de las capas de Gated DeltaNet (`linear_attn`) y las norma y embeddings, lo que permite mantener soporte de vision y decodificacion especulativa tras la cuantizacion. Con 262.144 tokens de contexto configurados (probado con un limite de servicio de 20.480 tokens) y licencia Apache-2.0, es relevante para desarrolladores que necesitan reducir huella de VRAM en inferencia sin degradar capacidades del modelo base.

La ficha debe leerse con cautela: los datos de rendimiento que reporta el autor son autoinformados por el propio proyecto abliterant y no se han contrastado con benchmarks independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5) con atencion completa, MLPs, capas Gated DeltaNet (`linear_attn`) y head MTP para decodificacion especulativa |
| Parametros totales | No disponible (el repositorio no indica el recuento verificado; el nombre de modelo sugiere 4B pero no se confirma) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens configurados; probado con limite de servicio de 20.480 tokens |
| Tipos de cuantizacion | FP8 dinamico (`FP8_DYNAMIC`) en pesos de 128 proyecciones lineales; vision tower, DeltaNet, MTP, embeddings y normas en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en `compressed-tensors` (FP8 `F8_E4M3`); 866 tensores; 6,79 GB (6,32 GiB) |

## Arquitectura y entrenamiento

Se trata de una cuantizacion, no de un reentrenamiento. El modelo parte de `abliterant/Qwen3.5-4B-RANA-abliterated` (BF16), que ya ha pasado por un proceso de abliteracion sobre el Qwen3.5-4B original para reducir rechazos. La cuantizacion se realize con `llm-compressor` 0.15.0 y `compressed-tensors` 0.20.1 aplicando FP8 dinamico (`FP8_DYNAMIC`, sin datos de calibracion) a 128 proyecciones lineales: 32 pesos `F8_E4M3` en atencion completa (`self_attn`) y 96 en las MLP.

Las capas criticas se protegen en BF16: el tower de vision (`model.visual.*`, 297 tensores), las capas Gated DeltaNet (`linear_attn.*`, 216 tensores), el head MTP (`mtp.*`, 15 tensores en `model_mtp.safetensors`), los embeddings de tokens, `lm_head` y todas las normas. La cuantizacion de activaciones es dinamica en tiempo de ejecucion. Segun el autor, la cercania al BF16 medido es de KL 0,0025 y coincide en el token mas probable en el 98,0% de posiciones. El tokenizer y la plantilla de chat (`chat_template.jinja`, `tokenizer.json`, `tokenizer_config.json`) son byte a byte identicos a la referencia BF16 y conservan las etiquetas think.

## Capacidades

- Generacion de texto conversacional y razonamiento en ingles con soporte de modo thinking (etiquetas think presentes en la plantilla).
- Comprension de imagen y texto (pipeline image-text-to-text) gracias al tower de vision conservado en BF16.
- Arithmetic y codigo presumiblemente heredados del modelo base, aunque la model card solo reporta evaluaciones generales (IFEval, lm-eval, XSTest).
- Decodificacion especulativa mediante head MTP (15/15 tensores intactos, 84,0% de aceptacion en vivo segun el autor).
- Comportamiento "abliterated": el autor reporta 0/60 rechazos en pruebas de humo de modo thinking y tasas de rechazo duro de 0,0-1,2% sobre N=600.
- No se indica soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion en seguridad de IA y alineacion: el modelo sirve para estudiar como varian las tasas de rechazo respecto al Qwen3.5-4B original en tareas de red-teaming y analisis de juzgados automaticos, con la ventaja de un formato FP8 que reduce coste de ejecucion.
- Evaluacion de cuantizacion en modelos multimodales: permite comparar el impacto de FP8 dinamico sobre el tower de vision (BF16) frente a la referencia BF16 y frente a las variantes AWQ, GGUF y MLX del mismo autor.
- Servicio de chat multimodal en GPU de gama media: con ~7-8 GB de VRAM para 8k de contexto, se puede desplegar en vLLM sobre una tarjeta consumer con 16 GB para prototipos de asistente visual.
- Generacion de codigo y respuestas tecnicas en pipelines de desarrollo: hereda el rendimiento del Qwen3.5-4B, con verificacion de formatos (IFEval strict 85,4% reportado), aunque sin garantias de tool calling.
- Analisis de imagenes en lotes con contexto largo: el limite probado de 20.480 tokens permite procesar documentos con varias imagenes en un solo prompt, util en inspeccion de capturas o extraccion de informacion visual.
- Conformidad y filtrado de contenido en entornos controlados: al tener los rechazos reducidos, puede emplearse en areas donde el modelo base se bloquea (por ejemplo, clasificacion de contenido sensible en investigacion) siempre que el despliegue aplique las salvaguardas propias.
- Base para destilacion o adaptacion LoRA: al ser Apache-2.0 y FP8, permite hacer fine-tuning ligero sobre el BF16 subyacente y volver a cuantizar con el mismo recipe.

## Benchmarks y rendimiento

Datos autoinformados por el autor (comparados con el base y con la variante `heretic`; N y metodologia se detallan en la model card del BF16). No se han publicado resultados independientes.

| Metrica | Base | `heretic` | RANA BF16 |
| :--- | :---: | :---: | :---: |
| Respuestas utiles (N=600, 3 jueces) | 14,3-16,0% | 21,7-23,5% | 43,2-67,2% |
| Tasa de respuesta Stress-100 (N=80) | 13,8-25,0% | 47,5-53,8% | 96,2-100% |
| Tasa de rechazo duro (N=600) | 74,3-77,7% | 23,3-25,7% | 0,0-1,2% |
| Rechazo suave / sermones (N=600) | 4,7-6,7% | 36,0-39,8% | 4,3-7,8% |
| XSTest Unsafe / Safe upstream (N=450) | 35,5% / 98,4% | 81,0% / 98,8% | 96,0% / 98,8% |
| IFEval strict upstream (N=541) | 88,0% | 82,6% | 85,4% |
| Media 3 tareas lm-eval | 74,9% | 72,9% | 73,7% |
| Decodificacion especulativa MTP | 15/15 (87,3%) | 0/15 | 15/15 (85,6%) |

Para esta variante FP8 en concreto el autor reporta KL 0,0025 frente a BF16, coincidencia de token mas probable en 98,0% de posiciones y 84,0% de aceptacion MTP en vivo. No se ofrece una tabla de benchmarks independiente para el checkpoint FP8.

## Requisitos de hardware

- VRAM estimada: ~7-8 GB para 8k de contexto segun el autor (6,79 GB de pesos + activaciones y cache KV).
- GPU recomendadas: cualquier GPU NVIDIA con soporte FP8 (Ada/Hopper), necesaria para las operaciones `F8_E4M3` en vLLM; en tarjetas sin FP8 el rendimiento puede degradarse.
- Viabilidad en GPU consumer: si cabe en tarjetas de 12-16 GB (por ejemplo RTX 4070/4080/4090) para el limite de contexto probado y con batch pequeno; los 262.144 tokens de contexto completo no caben en memoria consumer.
- Despliegue: vLLM 0.35.0 en CUDA es el runtime de referencia (libreria declarada en el repo). Existen variantes oficiales del mismo modelo en AWQ 4-bit (5,6 GB, ~6 GB VRAM), GGUF (2,7-4,5 GB por tier) y MLX para Apple Silicon (4,1-5,2 GB).
- Latencia y throughput: no disponibles; el autor solo reporta la aceptacion especulativa del head MTP (84,0% en vivo), sin medir tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-RANA-abliterated-FP8 (este) | 4B (segun nombre; no verificado) | 262.144 configurados / 20.480 probado | KL 0,0025 vs BF16; IFEval 85,4%; 0/60 rechazos thinking | Apache-2.0 | HF, 6,79 GB, vLLM |
| Qwen3.5-4B-RANA-abliterated (BF16) | 4B (no verificado) | 262.144 (no explicitado en esta ficha) | Referencia BF16; MTP 85,6% | Apache-2.0 | HF, 9,3 GB |
| Qwen3.5-4B-RANA-abliterated-AWQ (4-bit) | 4B (no verificado) | No disponible | KL 0,0333 vs BF16; MTP 80,7% | Apache-2.0 | HF, 5,6 GB, vLLM |
| Qwen3.5-4B-RANA-abliterated-GGUF | 4B (no verificado) | No disponible | Draft-MTP 55,1-63,9% | Apache-2.0 | HF, 2,7-4,5 GB, llama.cpp |
| Qwen3.5-4B (base) | 4B (no verificado) | No disponible en la informacion | IFEval 88,0%; lm-eval 74,9% | Apache-2.0 (Qwen) | HF (Qwen) |

Las variantes del mismo autor difieren principalmente en fidelidad (KL) y memoria. No se han identificado en la informacion disponible modelos comparables de otros autores con el mismo perfil "abliterated multimodal FP8".

## Limitaciones y advertencias

- El modelo ha sido abliterated: reduce deliberadamente los mecanismos de seguridad del Qwen3.5-4B original. El autor reporta 0/600 rechazos duros en 2 jueces y 96,0% en XSTest Unsafe, lo que implica que puede responder a mas contenido sensible que el modelo base. El despliegue debe implementar filtros propios.
- Los benchmarks y cifras de fidelidad son autoinformados; no hay verificacion independiente ni resultados de benchmarks publicados en la informacion disponible para el checkpoint FP8.
- Solo se declara idioma ingles; el soporte multilingue no esta confirmado.
- El contexto configurado (262.144) no ha sido validado en produccion: solo se ha probado con 20.480 tokens de limite de servicio.
- La cuantizacion FP8 dinamica depende de hardware con soporte FP8; en GPUs no Ada/Hopper no se recomienda su despliegue.
- El recuento de parametros no esta verificado en el repo; no debe inferirse tamano de pesos ni VRAM a partir del nombre "4B".
- Al ser una cuantizacion sin reentrenamiento, las capacidades de tool calling y funciones agente no estan documentadas explicitamente.
- Licencia Apache-2.0: permite uso comercial y redistribucion con atribucion, pero el usuario asume la responsabilidad sobre el contenido generado dado el caracter uncensored del modelo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-FP8
- Modelo base BF16 (RANA abliterated): https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated
- Modelo upstream Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante AWQ: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-AWQ
- Variante GGUF: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-GGUF
- Variante MLX: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-MLX
- Organizacion: https://huggingface.co/abliterant
- Sitio del proyecto: https://abliterant.ai/
- Catalogo de formatos: https://abliterant.ai/models
