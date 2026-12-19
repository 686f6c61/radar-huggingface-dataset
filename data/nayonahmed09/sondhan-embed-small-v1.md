# NayonAhmed09/sondhan-embed-small-v1

## Resumen

sondhan-embed-small-v1 es un modelo de embeddings de 35,6 millones de parámetros desarrollado por Noyon Ahmed Joy (usuario NayonAhmed09) para bangla, banglish (bangla romanizado) e inglés. Produce vectores de 512 dimensiones normalizados en L2 mediante mean pooling y está entrenado desde cero con una arquitectura de transformer encoder propia de 6 capas y tamaño oculto 512.

El modelo resuelve un problema concreto: la alineación semántica entre texto bangla escrito en alfabeto bengalí, su transliteración romanizada (banglish) y su traducción al inglés. Su capacidad medida más sólida es el emparejamiento de frases entre escrituras y lenguas, con un Recall@1 de 0,8812 en banglish a bangla y 0,7196 en bangla a inglés. Sin embargo, la recuperación general de pasajes es débil: en MIRACL Bengali dev obtiene un nDCG@10 de 0,1379 frente a 0,508 de BM25.

Es relevante como experimento abierto (licencia MIT) en un nicho poco cubierto por los modelos multilingües comerciales, aunque el propio autor advierte de que se trata de un modelo pequeño y experimental que debe evaluarse antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder propio, 6 capas, hidden size 512, 8 cabezas de atencion, intermediate size 2048 |
| Parametros totales | 35.562.496 (metadatos Hub); 35.595.520 en el modelo MLM completo, el encoder publicado excluye la cabeza MLM |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 posiciones maximas (positional embeddings aprendidos); entrada truncada a 510 tokens del tokenizer mas tokens especiales |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Bangla (bn), banglish (bangla romanizado), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors), tokenizer.json, config.json y loader propio modeling_sondhan.py |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder propio con 6 capas, hidden size de 512, 8 cabezas de atencion e intermediate size de 2048. Usa positional embeddings aprendidos con posicion maxima 512, un tokenizer BPE Metaspace propio de 32.000 tokens y mean pooling con mascara de atencion para producir embeddings de 512 dimensiones normalizados en L2. No carga mediante `AutoModel`: requiere el loader `modeling_sondhan.py` y la clase `SondhanEmbedder`.

El entrenamiento tuvo tres fases. Primero, preentrenamiento de masked language modeling sobre aproximadamente 1.050 millones de tokens de FineWeb2 Bengali, FineWeb-Edu English y BanglaTLit (bangla romanizado), con filas de evaluacion reservadas eliminadas. Segundo, alineamiento contrastivo con 37.284 pares bangla-banglish de BanglaTLit train y 60.000 pares bangla-ingles de OPUS GlobalVoices, con validacion y test apartados. Tercero, fine-tuning de recuperacion sobre el split train de MIRACL Bengali con negativos duros juzgados, negativos in-batch cross-query, una penalizacion de isotropia y replay de pares bangla-banglish y bangla-ingles. El split dev de MIRACL Bengali se uso durante la iteracion de diseno, por lo que el resultado de dev es de conjunto de ajuste, no de test intacto.

## Capacidades

- Generacion de embeddings de frases de 512 dimensiones normalizados en L2 para similitud semantica y recuperacion.
- Emparejamiento cross-script: relaciona texto bangla en alfabeto bengali con su transliteracion banglish.
- Emparejamiento cross-lingual: relaciona bangla y banglish con ingles.
- Extraccion de caracteristicas (pipeline feature-extraction) y sentence-similarity.
- Entrada normalizada a minusculas y truncada a 510 tokens del tokenizer; se recomienda usar entradas cortas (el entrenamiento de recuperacion uso pasajes de hasta 192 tokens).
- No dispone de tool calling, modo thinking, vision, audio ni generacion de texto: es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda en bangla y banglish: indexar documentos bangla y consultar en banglish romanizado (o viceversa) gracias a la alineacion cross-script, que alcanza un Recall@1 de 0,8812 en banglish a bangla.
- Deduplicacion y agrupacion de corpus mixtos: detectar frases equivalentes escritas en alfabeto bengali, romanizadas o traducidas al ingles dentro de un mismo dataset.
- Normalizacion de datos de entrenamiento: alinear pares bangla-ingles y bangla-banglish para construir datasets paralelos o filtrar traducciones defectuosas, con Recall@1 de 0,7196 en bangla a ingles.
- Clasificacion y clustering de textos cortos: usar los embeddings como caracteristicas en modelos de clasificacion de reseñas, titulares o mensajes de redes sociales en bangla y banglish.
- Enrutamiento de consultas multilingues: decidir si una consulta del usuario esta en bangla, banglish o ingles y dirigirla al indice o al modelo adecuado.
- Prototipado de RAG para bangla: como primera aproximacion en entornos de investigacion, aunque la recuperacion de pasajes es debil (nDCG@10 de 0,1379 en MIRACL Bengali dev) y conviene combinarlo con BM25.
- Deteccion de similitud en atencion al cliente: comparar mensajes entrantes con una base de preguntas frecuentes escritas en otra escritura o idioma.

## Benchmarks y rendimiento

Emparejamiento de pares, 2.500 pares reservados por test, antes del fine-tuning de recuperacion:

| Tarea | Recall@1 | Recall@5 | MRR |
|---|---:|---:|---:|
| Banglish a Bangla | 0,8812 | 0,9532 | 0,9135 |
| Bangla a Banglish | 0,8764 | 0,9536 | 0,9108 |
| Bangla a Ingles | 0,7196 | 0,8612 | 0,7808 |
| Ingles a Bangla | 0,7060 | 0,8520 | 0,7730 |

Tras el fine-tuning de recuperacion, en validacion (1.500 pares por tarea): Recall@1 medio banglish-bangla de 0,8883 y Recall@1 medio bangla-ingles de 0,7443.

Recuperacion de pasajes en MIRACL Bengali dev, 411 consultas y 297.265 pasajes, longitud maxima 192:

| Modelo | nDCG@10 | Recall@100 | MRR@10 |
|---|---:|---:|---:|
| sondhan-embed-small-v1 | 0,1379 | 0,4722 | 0,1577 |
| BM25 publicado | 0,508 | 0,909 | no disponible |
| mDPR publicado | 0,443 | 0,819 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (35,6 millones de parametros, unos 142 MB de pesos) mas el overhead de activaciones; el repo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Cabe en CPU para lotes pequenos.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, incluso iGPU) y en CPU.
- Opciones de despliegue: no es compatible con vLLM, TGI ni Ollama, ya que es un modelo de embeddings con arquitectura propia. Se usa mediante el loader `modeling_sondhan.py` con PyTorch, tokenizers y safetensors, o exportandolo a ONNX si se necesita.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en bangla | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sondhan-embed-small-v1 | 35,6 M | 512 | nDCG@10 0,1379 en MIRACL Bengali dev | MIT | Hugging Face |
| BM25 (baseline publicado) | no aplica | no aplica | nDCG@10 0,508 en MIRACL Bengali dev | no aplica | estandar |
| mDPR (baseline publicado) | no disponible | no disponible | nDCG@10 0,443 en MIRACL Bengali dev | no disponible | no disponible |

No se dispone de datos comparativos con modelos de embeddings multilingues establecidos (como multilingual-e5 o LaBSE) en la informacion proporcionada.

## Limitaciones y advertencias

- La recuperacion general de pasajes en bangla es sustancialmente peor que BM25 y mDPR en MIRACL Bengali dev (nDCG@10 de 0,1379 frente a 0,508 y 0,443).
- Las puntuaciones de emparejamiento de pares miden la correspondencia de la misma frase entre escrituras o idiomas; no implican calidad equivalente en recuperacion RAG.
- El resultado de MIRACL Bengali dev es de conjunto de ajuste (se uso durante la iteracion de diseno), no de test intacto.
- No se han evaluado de forma exhaustiva el comportamiento en documentos largos, la transferencia de dominio ni la equidad entre dialectos y estilos ortograficos del bangla.
- La ortografia del banglish es muy variable; grafias inusuales pueden degradar la calidad.
- El modelo no se ha evaluado como sustituto de APIs de embeddings de produccion.
- Requiere un loader propio (`modeling_sondhan.py`) y no funciona con `AutoModel`, lo que complica la integracion en pipelines estandar.
- Las obligaciones de atribucion de los datasets de origen (FineWeb2, FineWeb-Edu, BanglaTLit, OPUS GlobalVoices, MIRACL) siguen recayendo en sus respectivos titulares aunque el modelo sea MIT.

## Enlaces

- Hugging Face: https://huggingface.co/NayonAhmed09/sondhan-embed-small-v1
- Loader del modelo: https://huggingface.co/NayonAhmed09/sondhan-embed-small-v1/blob/main/modeling_sondhan.py
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
