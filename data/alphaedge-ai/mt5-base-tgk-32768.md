# alphaedge-ai/mt5-base-tgk-32768

## Resumen

`alphaedge-ai/mt5-base-tgk-32768` es una version recortada (trimming) de `google/mt5-base`, optimizada especificamente para el idioma tayiko (codigo ISO `tg`). El recorte se ha realizado reduciendo el vocabulario original de 250.112 tokens a 32.768 tokens, lo que elimina los tokens poco frecuentes en tayiko y reduce el numero de parametros del modelo de 582.401.280 a 248.560.896, un 57,32 % menos. El modelo lo publica el usuario `alphaedge-ai` y se distribuye con licencia Apache 2.0.

La relevancia de este modelo radica en su huella de memoria: al mantener la arquitectura mT5 pero con un vocabulario mucho menor, la matriz de embeddings y la capa de salida se reducen drasticamente, lo que abarata la inferencia y el almacenamiento en entornos con recursos limitados. A cambio, el modelo pierde cobertura multilingue: solo conserva los tokens utiles para tayiko, por lo que su rendimiento en otros idiomas sera previsiblemente pobre.

El modelo se publica con pipeline `fill-mask` y `text2text-generation`, aunque la model card solo muestra un ejemplo de carga con `AutoModel` y `AutoTokenizer`. No se proporcionan resultados de benchmarks ni datos de entrenamiento adicionales mas alla del proceso de trimming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tg (tayiko) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de `google/mt5-base`, un transformer encoder-decoder preentrenado de forma masiva y multilingue (paper arXiv:2010.11934). Sobre esa base, el autor ha aplicado la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se minan 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens del vocabulario original que son relevantes para el tayiko, y se eliminan los restantes. El vocabulario resultante tiene 32.768 tokens, de los cuales se conservan los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original.

No se indica que se haya realizado un reentrenamiento o fine-tuning adicional tras el recorte: el modelo resultante es una version reducida de los pesos originales, por lo que su comportamiento esperado es similar al de `google/mt5-base` en tayiko, pero con menor cobertura para otros idiomas. No hay informacion sobre el numero de tokens de entrenamiento, composicion del dataset de preentrenamiento ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto en tayiko mediante el paradigma text-to-text propio de mT5.
- Relleno de mascaras (`fill-mask`) en tayiko.
- Procesamiento de secuencias con el tokenizador SentencePiece recortado a 32.768 tokens.
- Capacidad multilingue muy limitada: solo se conservan tokens utiles para tayiko; el rendimiento en otros idiomas no esta garantizado.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), vision ni audio.
- No se documentan capacidades de codigo ni matematicas mas alla de las heredadas del modelo base.

## Casos de uso

- Procesamiento de texto en tayiko en entornos con poca memoria: al tener un 57,32 % menos de parametros que `google/mt5-base`, el modelo cabe en GPUs consumer y en CPUs con requisitos de RAM mucho menores, lo que facilita su despliegue en servicios locales.
- Relleno de mascaras y correccion de texto en tayiko: el pipeline `fill-mask` permite completar palabras o frases en articulos, formularios o transcripciones en tayiko.
- Generacion de resumenes o parafrasis en tayiko: el formato text-to-text de mT5 permite plantear tareas de resumen o reformulacion con prefijos adecuados, siempre que el vocabulario recortado cubra el dominio.
- Clasificacion y etiquetado de textos en tayiko: el encoder puede usarse como extractor de caracteristicas para tareas downstream (sentimiento, topicos) en corpus tayikos.
- Traduccion asistida tayiko-otro idioma: aunque el vocabulario esta optimizado para tayiko, el modelo conserva los tokens centinela y parte de la estructura multilingue de mT5, por lo que puede servir como base para fine-tuning en pares de traduccion con tayiko.
- Prototipado e investigacion sobre trimming: el modelo sirve como caso de estudio reproducible para evaluar el impacto de reducir el vocabulario de mT5 en un idioma de bajos recursos.
- Despliegue en dispositivos edge o entornos sin GPU: el tamano de 2,0 GB del repositorio y 248,5 M de parametros permiten ejecucion en CPU con latencias aceptables para tareas por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (248,5 M de parametros x 4 bytes), mas overhead de activaciones y tokenizador.
- VRAM estimada en fp16/bf16: aproximadamente 500 MB para los pesos.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 250 MB; en 4 bits, aproximadamente 125 MB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien cabe en GPUs de gama baja y en CPU.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: `transformers` (unico metodo documentado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/mt5-base-tgk-32768` | 248.560.896 | no disponible | tg | apache-2.0 | Hugging Face |
| `google/mt5-base` | 582.401.280 | no disponible | multilingue (101 idiomas) | apache-2.0 | Hugging Face |
| `google/mt5-small` | 300.000.000 (aprox.) | no disponible | multilingue | apache-2.0 | Hugging Face |

El modelo recortado ofrece un 57,32 % menos de parametros que `google/mt5-base` a cambio de perder cobertura multilingue. Frente a `google/mt5-small`, el modelo recortado tiene menos parametros (248,5 M frente a unos 300 M) pero esta especializado en tayiko, mientras que `mt5-small` mantiene el vocabulario multilingue completo. No se dispone de datos de rendimiento comparativo en benchmarks para ninguno de los tres en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte del vocabulario elimina tokens no frecuentes en tayiko, por lo que el rendimiento en otros idiomas sera previsiblemente pobre o directamente invalido.
- No hay resultados de benchmarks publicados que validen la calidad del modelo tras el trimming.
- Riesgo de alucinacion: como cualquier modelo generativo de su tamano, puede producir texto plausible pero incorrecto; no se ha evaluado especificamente.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- La longitud de contexto no esta documentada; se desconoce si se mantiene la de `google/mt5-base`.
- El pipeline declarado (`fill-mask`) y el uso mostrado (`AutoModel`) no son del todo coherentes con un modelo text-to-text; conviene verificar el uso correcto antes de integrarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `google/mt5-base` tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El modelo tiene muy pocas descargas (13) y ningun "like", lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-tgk-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
