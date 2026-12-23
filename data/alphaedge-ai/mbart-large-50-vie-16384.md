# alphaedge-ai/mbart-large-50-vie-16384

## Resumen

`alphaedge-ai/mbart-large-50-vie-16384` es una version recortada (trimmed) de `facebook/mbart-large-50`, el modelo seq2seq multilingue de traduccion de Meta AI presentado en 2020. El recorte se ha realizado mediante reduccion de vocabulario: se pasa de 250.054 tokens a 16.384, lo que reduce el numero de parametros un 39,19% (de 611.129.542 a 371.617.792) y el peso del repositorio a unos 1,5 GB en safetensors. El modelo esta optimizado para vietnamita (`vi`) y conserva los 52 codigos de idioma originales de mBART-50 y el token `<mask>`.

La relevancia practica esta en el ahorro de memoria y en la velocidad de inferencia para despliegues centrados en vietnamita: al eliminar del vocabulario los tokens poco frecuentes en ese idioma, la matriz de embeddings y la capa de salida se reducen drasticamente, algo util en entornos con VRAM limitada o en servicios de traduccion de alto volumen. El modelo se publica bajo licencia MIT y es compatible con `transformers` y con endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq, mBART-50) |
| Parametros totales | 371.617.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el recorte de vocabulario actua como compresion estructural) |
| Idiomas soportados | vietnamita (`vi`) optimizado; se conservan los 52 codigos de idioma de mBART-50 pero el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `facebook/mbart-large-50`: un transformer encoder-decoder de tipo seq2seq entrenado originalmente con pretraining multilingue y fine-tuning sobre 50 idiomas, con el formato de tokenizador `[lang_code] X [eos]`. Sobre esa base, el autor aplica la tecnica de trimming descrita en el blog de Hugging Face: se mina un vocabulario reducido de 16.384 tokens a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming` en vietnamita, y se recortan las filas y columnas correspondientes de la matriz de embeddings y de la capa de salida. No se indica que haya habido un reentrenamiento completo ni ajuste fino posterior; el modelo resultante es una version cuantizada/recortada del original, tal como refleja el metadato `base_model_relation: quantized`.

La innovacion tecnica destacable es precisamente esa reduccion de vocabulario del 93,45% (de 250.054 a 16.384 tokens), que elimina tokens poco usados en vietnamita y reduce el tamano total del modelo un 39,19%. El autor advierte que el modelo deberia comportarse de forma similar al original en vietnamita, pero puede rendir peor en otros idiomas porque se han eliminado tokens de la vocabulario.

## Capacidades

- Generacion de texto y tareas seq2seq (traduccion, resumen, parafraseo) en vietnamita.
- Traduccion entre vietnamita y los idiomas cubiertos por los codigos de mBART-50, con rendimiento potencialmente degradado fuera del vietnamita.
- Tokenizador compatible con el formato original `[lang_code] X [eos]` y con el token `<mask>`.
- Integracion directa con `transformers` (`AutoModel`, `AutoTokenizer`) y con endpoints de Hugging Face.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Traduccion automatica vietnamita-espanol o vietnamita-ingles en servicios web: el modelo puede desplegarse como microservicio seq2seq con `transformers` y consumir texto plano, aprovechando el menor tamano de pesos para reducir costes de memoria en produccion.
- Localizacion de contenido para mercados vietnamitas: traduccion de fichas de producto, documentacion y textos de interfaz, donde el vocabulario reducido cubre la mayoria de tokens frecuentes del idioma.
- Procesamiento por lotes de grandes volumenes de texto: el menor numero de parametros (371,6 M frente a 611,1 M) permite mayor throughput por GPU en tareas de traduccion masiva.
- Despliegue en hardware con VRAM limitada: al ocupar el repositorio unos 1,5 GB en safetensors, cabe en GPUs de gama media y en entornos de inferencia con cuantizacion adicional.
- Prototipado e investigacion en PLN para vietnamita: util como baseline ligero para experimentos de traduccion o resumen sin necesidad de cargar el mBART-50 completo.
- Fine-tuning especifico para vietnamita: al conservar la arquitectura y el tokenizador de mBART-50, se puede ajustar sobre tareas concretas (clasificacion, generacion de resumenes) con un coste de entrenamiento menor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,5 GB solo de pesos, mas overhead de activaciones; en fp16/bf16 el peso baja a unos 0,75 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16; A100, H100 o RTX 4090 sobran para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con 8 GB o mas; tambien en GPUs con 4-6 GB en fp16.
- Opciones de despliegue: `transformers` (libreria nativa), endpoints de Hugging Face (tag `endpoints_compatible`); no se documenta soporte explicito para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/mbart-large-50-vie-16384` | 371,6 M | 16.384 | no disponible | MIT | Hugging Face |
| `facebook/mbart-large-50` | 611,1 M | 250.054 | no disponible | MIT | Hugging Face |
| `facebook/mbart-large-50-many-to-many-mmt` | no disponible en la informacion | no disponible | no disponible | MIT | Hugging Face |

Frente al mBART-50 original, esta version recorta un 39,19% de parametros y un 93,45% de vocabulario, a cambio de perder cobertura lexica fuera del vietnamita. La comparativa con `mbart-large-50-many-to-many-mmt` no puede completarse con los datos disponibles.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en vietnamita; el rendimiento en otros idiomas puede degradarse notablemente aunque se conserven los 52 codigos de idioma.
- Riesgo de alucinacion y errores de traduccion inherente a los modelos seq2seq, especialmente en dominios especializados o con terminologia fuera del vocabulario reducido.
- La longitud de contexto no esta documentada en la informacion proporcionada; no debe asumirse la del mBART-50 original sin verificarla.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los datasets de minado (`lbourdois/fineweb-2-trimming`) y del modelo base.
- No se documentan capacidades de tool calling, agentes ni vision; no es adecuado para tareas que requieran esas funciones.
- El modelo tiene muy pocas descargas (30) y 0 likes en el momento de la consulta; no hay evidencia publica de validacion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-vie-16384
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mBART: https://arxiv.org/abs/2008.00401
