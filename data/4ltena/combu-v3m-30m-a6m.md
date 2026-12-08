# 4ltena/combu-v3m-30m-a6m

## Resumen

Combu v3m-30m-a6m es un modelo de lenguaje en miniatura para generacion de texto en japones, disenado especificamente para tareas de conversion de entrada (IME, *Input Method Editor*). Lo desarrolla el autor independiente 4ltena dentro de la familia Combu v3, tambien denominada DeltaStream. Su propuesta tecnica es radical: elimina por completo la atencion clasica, la cache KV y la funcion softmax, sustituyendolas por mezcladores temporales recurrentes (MinGRU y DeltaNet) y una memoria lexica basada en *engrams* de bigramas.

El modelo tiene 28,22 millones de parametros totales y 6,03 millones activos por token, gracias a una arquitectura *Micro-MoE* con 1 experto compartido y 23 expertos enrutados con Top-1. Consta de 8 capas sin bucles (Zero-Loop) y mantiene un estado recurrente constante de 205 KB en FP32, lo que elimina la necesidad de cache KV y lo hace apto para despliegue en CPU y dispositivos de borde.

Es relevante ahora porque explora una via alternativa a los transformers clasicos para inferencia de baja latencia en entornos con recursos muy limitados. No obstante, en el momento de redactar esta ficha el repositorio se encuentra en estado de andamiaje (*scaffold*): la model card indica que el entrenamiento esta en curso y que los pesos entrenados aun no se han subido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeltaStream (Zero-Attention, Zero-KV-Cache, Zero-Softmax); 8 capas Zero-Loop con MinGRU y Low-Rank Gated DeltaNet |
| Parametros totales | 28,22 M (28.223.969) |
| Parametros activos | 6,03 M de tronco activo por token (6,14 M incluyendo proyecciones de embedding/engram; 8,76 M incluyendo tablas de lookup) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (formato propietario `.dsv3`, ~31,9 MB); otras no disponibles |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y `.dsv3` (Q8_0); pesos aun no publicados |

## Arquitectura y entrenamiento

La arquitectura DeltaStream prescinde de la atencion por producto escalar y de la cache KV. Cada una de las 8 capas combina un *Causal ConvGate* aislado por segmentos (k=5), una MinGRU y una Gated DeltaNet de bajo rango (H=8, d_k=16, d_v=48). La distribucion indicada en la model card es de 2 MinGRU y 6 DeltaNet. La capa 0 incorpora una memoria lexica de tipo *3-Hash Bigram Engram* con dimensiones 4.096 x 32 x 3, lo que genera un espacio de direcciones virtual de 68,7 mil millones. El estado recurrente total es constante: 205 KB en FP32, residente en cache L2.

La capa FFN es un *Micro-MoE* con 1 experto compartido y 23 expertos enrutados con seleccion Top-1, dimension de experto d_expert=96 y equilibrio sin auxiliares al estilo DeepSeek-V3 (la model card reporta 0 de 184 expertos muertos). El sistema de puntuacion usa *Learnable Shifted Self-Norm* (S_NRM) y *Divergence-Span Bidirectional* (BiDIV). El tokenizador es `kototok-ime-8k`, con vocabulario de 8.704 entradas y tokens especiales BOS=8698, REV_BOS=8699, EOS=8700, PAD=8697.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona entrenamiento en dos etapas (Stage-1/Stage-2) actualmente en curso.

## Capacidades

- Generacion de texto en japones orientada a la conversion de entrada IME.
- Prediccion de siguiente token con estado recurrente constante, sin crecimiento de memoria con la longitud de secuencia.
- Soporte de tokens especiales de inversion (REV_BOS) que sugiere procesamiento bidireccional en tareas de conversion.
- Enrutamiento condicional por token mediante MoE Top-1.
- Capacidad multilingue: limitada al japones segun la model card.
- No se documenta soporte de *tool calling*, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Conversion de entrada japonesa (IME) en teclados moviles: el modelo esta disenado para convertir silabas kana en kanji y candidatos de texto con latencia baja, gracias a su estado recurrente constante de 205 KB y a la ausencia de cache KV.
- Autocompletado en editores de texto ligeros: su bajo numero de parametros activos (6,03 M) permite ejecutarlo en CPU junto a la aplicacion sin competir por recursos de GPU.
- Correccion y normalizacion de texto japones en pipelines de preprocesamiento: puede integrarse como paso previo en sistemas de OCR o transcripcion para normalizar la salida kana.
- Despliegue en dispositivos de borde (Raspberry Pi, moviles, electrodomesticos con teclado): el modelo cabe en memoria L2 y no requiere acelerador dedicado.
- Prototipado de investigacion en arquitecturas sin atencion: sirve como banco de pruebas para comparar DeltaNet y MinGRU frente a transformers clasicos en tareas de lenguaje acotadas.
- Generacion de candidatos en sistemas de busqueda o teclados predictivos con restricciones de memoria estrictas, donde una cache KV tradicional resultaria prohibitiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los benchmarks de CPU en reposo se subiran junto con los pesos entrenados.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los pesos (~113 MB) y ~32 MB en Q8_0; el estado recurrente anade 205 KB constantes.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En GPU, cabe en cualquier modelo consumer (GTX 1050, RTX 3050, RTX 4090) e incluso en iGPU.
- Cabe en GPU consumer: si, con margen amplio.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el codigo de modelado personalizado). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; el formato Q8_0 propio (`.dsv3`) sugiere un runtime especifico no detallado.
- Latencia y throughput: no disponibles; la model card promete benchmarks de CPU en reposo tras el entrenamiento.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (micro-MoE sin atencion para IME japones) con datos verificables de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- El repositorio esta en estado de andamiaje: los pesos entrenados no estan publicados, por lo que el modelo no es usable para inferencia real en este momento.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene auditar el codigo de modelado antes de usarlo en produccion.
- Solo soporta japones; no hay evidencia de capacidades multilingues.
- La longitud de contexto no esta documentada, lo que impide planificar su uso en secuencias largas.
- Riesgo de alucinacion no evaluado al no existir benchmarks publicados.
- Sesgos desconocidos: no se documenta la composicion del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero al no haber pesos ni evaluaciones publicadas no es posible validar su calidad en produccion.
- El formato de cuantizacion propietario `.dsv3` puede limitar la portabilidad a herramientas estandar del ecosistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/4ltena/combu-v3m-30m-a6m
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
