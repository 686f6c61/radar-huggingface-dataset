# mAliAytekin/kucukdil-360m-init

## Resumen

kucukdil-360m-init es un punto de partida para preentrenamiento continuado en turco, publicado por el usuario mAliAytekin en Hugging Face. Consiste en el modelo SmolLM2-360M de HuggingFaceTB con el cuerpo transformer intacto pero el tokenizador sustituido por uno de origen turco, derivado de Bilge-embedding-1B de TÜBİTAK BİLGEM y podado de unos 144.000 a 49.152 tokens. No es un modelo utilizable por si mismo: el autor advierte explicitamente de que rinde peor que el SmolLM2 original tanto en turco como en ingles.

La relevancia del proyecto es practica: su tokenizador reduce el coste de codificacion del turco de 3,80 a 1,64 tokens por palabra respecto al tokenizador nativo de SmolLM2, lo que deja mas presupuesto de contexto para contenido real en ese idioma. Para que los pesos del cuerpo sigan siendo utiles tras el cambio de vocabulario, los 15.400 tokens compartidos conservan sus embeddings originales y los nuevos se inicializan como una mezcla con pesos sparsemax de sus 50 vecinos compartidos mas cercanos, medidos en el espacio de embeddings de Bilge-embedding-1B.

El modelo tiene 361.821.120 parametros, arquitectura transformer tipo Llama con tokenizador `PreTrainedTokenizerFast`, y se distribuye bajo licencia bilge-community-1.0, que incluye politica de uso aceptable y obliga a que los modelos entrenados a partir de este mantengan la misma licencia, con sus terminos de atribucion y nomenclatura. La version entrenada del mismo proyecto se publica como `mAliAytekin/kucukdil-360m`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama, heredado de SmolLM2-360M); cuerpo sin cambios respecto al modelo base |
| Parametros totales | 361.821.120 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors sin cuantizar) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (licencia "other", con politica de uso aceptable) |
| Formato de pesos | safetensors (repositorio de 1,4 GB) |

## Arquitectura y entrenamiento

El cuerpo transformer es exactamente el de SmolLM2-360M, sin modificar. Lo que cambia es el tokenizador: se parte del tokenizador de BILGEM-AI/Bilge-embedding-1B, se poda de aproximadamente 144.000 a 49.152 tokens (el tamano del vocabulario de SmolLM2) y se conservan solo los merges cuyos componentes y resultado sobreviven al recorte. Ademas, los inputs se inician con la etiqueta `|end_of_text|` (id 1) en lugar de `|begin_of_text|`, y la clase del tokenizador se fija a `PreTrainedTokenizerFast`.

Para reasignar los embeddings de entrada: unos 15.400 tokens presentes en ambos vocabularios mantienen sus vectores de SmolLM2; cada uno de los restantes recibe una mezcla con pesos sparsemax de los embeddings de SmolLM2 de sus 50 tokens compartidos mas cercanos, medidos en el espacio de embeddings de entrada de Bilge-embedding-1B. Los pesos de Bilge no se copian al modelo: solo se usan para elegir y ponderar vecinos.

No hay informacion sobre el volumen de datos de entrenamiento. El modelo se publica antes de cualquier entrenamiento posterior al cambio de tokenizador. La model card documenta la receta que propone el autor para continuarlo: congelar el cuerpo transformer y entrenar solo embeddings durante el 10 % inicial de pasos; AdamW con betas (0,9, 0,95) y learning rate pico de 1e-3 para embeddings y 2e-4 para el cuerpo; warm-up del 3 % y decaimiento coseno hasta el 10 % del pico; y un 10 % de replay en ingles. No se indica si hubo RLHF, DPO o preferencias.

## Capacidades

- Generacion de texto en el sentido tecnico (es un modelo de pipeline `text-generation`), pero con calidad degradada: el propio autor lo califica como no utilizable de forma autonoma y peor que SmolLM2-360M en ambos idiomas.
- Herramienta de inicializacion para preentrenamiento continuado: sirve como checkpoint inicial para entrenar un modelo turco sobre arquitectura SmolLM2-360M.
- Tokenizacion eficiente en turco: 1,64 tokens por palabra frente a 3,80 con el tokenizador nativo de SmolLM2.
- Capacidad multilingue limitada a turco e ingles, declarados en los metadatos.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo de razonamiento, vision ni audio.
- El tokenizador impone la etiqueta `|end_of_text|` al inicio de cada input, lo que condiciona el formato de datos de entrenamiento y de inferencia.

## Casos de uso

- Punto de partida para pretraining continuado en turco: cargar el checkpoint, congelar el cuerpo durante los primeros pasos y entrenar los embeddings con la receta documentada, aprovechando el vocabulario ya adaptado para reducir el coste de tokenizacion.
- Investigacion en adaptacion de vocabulario y transferencia de embeddings: permite reproducir y variar el metodo de inicializacion por vecinos en el espacio de Bilge-embedding-1B, comparando contra el SmolLM2 original (BPB turco 2,875 frente a 1,774).
- Construccion de modelos pequenos en turco para despliegue en CPU o edge: con 361,8 M de parametros el modelo final entrenado encaja con holgura en hardware domestico, aunque este checkpoint no es apto para produccion.
- Base para experimentos de dimensionamiento de vocabulario: comparar un vocabulario de 49.152 tokens de origen BILGE frente a alternativas propias bajo la misma arquitectura y presupuesto de entrenamiento.
- Generacion de datasets de evaluacion turcos: la tokenizacion mas compacta facilita procesar corpus largos en turco con el mismo limite de contexto disponible en SmolLM2.
- Arranque de modelos derivados bajo licencia comunitaria: proyectos en el ecosistema bilge-community-1.0 que necesiten un checkpoint compatible con los terminos de atribucion y nomenclatura de esa licencia.

## Benchmarks y rendimiento

Las puntuaciones corresponden al estado previo a cualquier entrenamiento (checkpoint `init`), publicadas en la model card.

| Metrica | kucukdil-360m-init | SmolLM2-360M original | Referencia |
|---|---|---|---|
| BPB TR (menor es mejor) | 2.875 | 1.774 | — |
| BPB EN (menor es mejor) | 1.163 | 0.778 | — |
| TurBLiMP | 0.527 | No disponible | — |
| HellaSwag-TR | 0.237 | No disponible | — |
| ARC-TR | 0.237 | No disponible | — |
| PIQA-TR | 0.498 | No disponible | — |
| Belebele-TR | 0.224 | No disponible | — |
| ARC-EN | 0.329 | No disponible | — |
| PIQA-EN | 0.625 | No disponible | — |
| Belebele-EN | 0.332 | No disponible | — |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparativas con otros modelos de tamano similar.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32 el modelo completo ocupa alrededor de 1,45 GB (361,8 M de parametros); en bf16/fp16, unos 0,72 GB de pesos; en cuantizacion de 8 bits, aproximadamente 0,36 GB, a lo que hay que sumar la memoria para el estado de la cache KV segun el contexto utilizado.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente en fp16; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y practicamente cualquier GPU de gama media actual, y tambien en CPU por su tamano.
- Opciones de despliegue: la model card declara compatibilidad con `transformers` y con text-generation-inference y endpoints compatible en el Hub. Al ser una arquitectura tipo Llama y safetensors, es convertible a GGUF para llama.cpp u Ollama, aunque no se documenta una conversion publicada; vLLM y TGI son tecnicamente factibles, sin datos de rendimiento publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kucukdil-360m-init | 361,8 M | No disponible | BPB TR 2.875, BPB EN 1.163 (init) | bilge-community-1.0 | Hugging Face |
| SmolLM2-360M | 362 M (no disponible en detalle) | No disponible | BPB TR 1.774, BPB EN 0.778 | No disponible en la informacion proporcionada | Hugging Face |
| kucukdil-360m (version entrenada) | No disponible | No disponible | No disponible | bilge-community-1.0 | Hugging Face |
| Bilge-embedding-1B | 1 B (segun nombre) | No disponible | No disponible (modelo de embeddings) | bilge-community-1.0 | Hugging Face |

El unico comparable directo es SmolLM2-360M, del que este modelo hereda cuerpo y dimensiones; la diferencia es el tokenizador y la calidad, peor en este checkpoint por estar sin entrenar con la nueva vocabulario.

## Limitaciones y advertencias

- No es utilizable de forma autonoma: el autor lo indica de manera explicita y lo compara desfavorablemente con el SmolLM2 original en turco y en ingles.
- Sesgos conocidos: no disponibles; el modelo no se ha entrenado tras el cambio de vocabulario.
- Riesgo de alucinacion: no evaluado, pero es alto dado que el checkpoint no tiene entrenamiento de ajuste ni de instrucciones.
- Limitacion de idiomas: solo turco e ingles declarados; no hay soporte verificado de otros idiomas.
- Licencia: bilge-community-1.0 incluye politica de uso aceptable; los modelos entrenados a partir de este deben cumplir la misma licencia, con terminos de nomenclatura y atribucion. Hay que revisar `LICENSE`, `NOTICE` y `TRADEMARK.md`.
- El modelo no esta hecho, respaldado, probado ni certificado por TÜBİTAK ni por TÜBİTAK BİLGEM; se deriva de Bilge-embedding-1B sin aval de esas entidades.
- El tokenizador inicia toda entrada con la etiqueta `|end_of_text|` (id 1); hay que separar documentos con la misma etiqueta en los datos de entrenamiento o el formato de entrada sera incorrecto.
- Cualquier cuantizacion o despliegue en produccion requiere primero entrenar el modelo; la version entrenada es un repositorio distinto (`mAliAytekin/kucukdil-360m`).
- Longitud de contexto no disponible en la documentacion, por lo que no puede planificarse produccion sin consultar la configuracion del tokenizador y del modelo en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mAliAytekin/kucukdil-360m-init
- Codigo del proyecto: https://github.com/mAliAytekin/kucukdil-360m
- Version entrenada: https://huggingface.co/mAliAytekin/kucukdil-360m
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Modelo origen de la licencia y del tokenizador: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia: https://bilge.gov.tr/license
- Paper: anunciado como proximamente en arXiv (sin enlace disponible)
