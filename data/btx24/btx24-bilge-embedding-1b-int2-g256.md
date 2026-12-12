# BTX24/BTX24-Bilge-Embedding-1B-INT2-G256

## Resumen

BTX24-Bilge-Embedding-1B-INT2-G256 es una cuantizacion experimental de 2 bits del modelo de embeddings turco Bilge-embedding-1B, desarrollado originalmente por TUBITAK BILGEM y adaptado por el usuario BTX24. El modelo transforma texto en turco en vectores de 2048 dimensiones normalizados en L2, pensados para tareas de recuperacion de informacion y busqueda semantica. Su interes radica en la compresion extrema: los pesos ocupan 311,91 MiB, un 87,10 % menos que la version BF16 original (2418,64 MiB).

La cuantizacion aplica 2 bits por peso con agrupacion de escala G256 (una escala FP16 compartida por cada 256 valores consecutivos de una fila). Esto reduce drasticamente el espacio en disco y permite desplegar el modelo en entornos con recursos muy limitados, a costa de una perdida de calidad medible en recuperacion. El autor lo etiqueta explicitamente como version experimental.

Se trata de un modelo de embeddings, no generativo: su salida son vectores, no texto. Esta pensado exclusivamente para turco y su licencia es bilge-community-1.0, derivada del modelo base. La relevancia actual esta en explorar los limites de la cuantizacion de muy baja precision en modelos de representacion densa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo de embeddings, base Bilge-embedding-1B) |
| Parametros totales | 1B (aproximado, segun nombre del modelo base); no disponible el desglose exacto |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT2 con agrupacion G256 (escala FP16 por cada 256 valores); tensor de embeddings y capas lineales cuantizados, resto en precision original |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | safetensors con codigo personalizado (`custom_code`, modulo `bilge_lowbit`) |
| Dimension del embedding | 2048, normalizado L2 |
| Tamano de pesos en disco | 311,91 MiB |
| Reduccion frente a BF16 | 87,10 % |

## Arquitectura y entrenamiento

El modelo base Bilge-embedding-1B es un transformer encoder orientado a la generacion de embeddings de texto en turco. Esta version no reentrena el modelo: aplica una cuantizacion post-entrenamiento de 2 bits sobre los pesos de las capas lineales y la tabla de embeddings de tokens. Cada peso se codifica con 2 bits que seleccionan uno de cuatro niveles (-3, -1, +1, +3); la escala de grupo se determina mediante cuatro actualizaciones de minimos cuadrados. Con agrupacion G256, una fila de 2048 columnas usa 8 escalas FP16, y cada grupo completo ocupa 64 bytes de codigos mas 2 bytes de escala.

En inferencia, el runtime de PyTorch (modulo `bilge_lowbit`, clase `TextEncoder`) descomprime cada matriz lineal a coma flotante bajo demanda y, en la tabla de embeddings, solo materializa las filas utilizadas. El resto de tensores se conservan en la precision del modelo fuente. No se documentan datos de entrenamiento adicionales, tecnicas de RLHF/DPO ni innovaciones de decodificacion, ya que se trata de un proceso de compresion sobre un modelo ya entrenado.

## Capacidades

- Generacion de embeddings de texto en turco con 2048 dimensiones y normalizacion L2.
- Codificacion diferenciada por tarea: el metodo `encode` acepta el parametro `task` con valores `query` y `document`, adecuado para recuperacion asimetrica.
- Busqueda semantica y ranking de documentos mediante similitud coseno.
- Recuperacion de informacion (retrieval) sobre corpus en turco.
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-paso.
- No soporta vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al turco.

## Casos de uso

- Busqueda semantica en turco de bajo coste: indexar un corpus de documentos turcos y recuperar los mas relevantes ante una consulta, aprovechando el bajo tamano de pesos para desplegar en servidores modestos.
- Recuperacion aumentada (RAG) en turco: usar los embeddings como etapa de retrieval en un pipeline RAG, codificando fragmentos como `document` y la pregunta del usuario como `query`.
- Clasificacion y agrupamiento de textos turcos: calcular embeddings y aplicar clustering o clasificadores ligeros sobre los vectores para organizar tickets, noticias o resenas.
- Deduplicacion y similitud de documentos: comparar vectores por coseno para detectar contenido duplicado o casi duplicado en un corpus turco.
- Despliegue en dispositivos con memoria muy limitada: los 311,91 MiB de pesos permiten ejecutar el modelo en entornos edge o contenedores pequenos donde el BF16 de 2,4 GiB no cabria.
- Prototipado e investigacion sobre cuantizacion extrema: servir como referencia para medir el impacto de INT2/G256 en calidad de recuperacion frente a variantes G32, G64 y G128.
- Filtrado previo en motores de busqueda turcos: como primera etapa de ranking barata antes de un reranker mas pesado.

## Benchmarks y rendimiento

El autor publica un experimento de recuperacion con cuatro consultas sobre cinco documentos (cada consulta con un documento correcto), codificando consultas como `query` y documentos como `document`, ordenando por coseno.

| Version | Pesos (MiB) | Documento correcto primero | Mismo primero que BF16 | Coseno consulta | Coseno documento | MRR@5 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 2418,64 | 4/4 | 4/4 | 1,000000 | 1,000000 | no disponible |
| INT2-G32 | 378,04 | 3/4 | 3/4 | 0,389536 | 0,497616 | 0,875000 |
| INT2-G64 | 340,26 | 2/4 | 2/4 | 0,307231 | 0,435654 | no disponible |
| INT2-G128 | 321,36 | 2/4 | 2/4 | 0,290951 | 0,409074 | 0,750000 |
| INT2-G256 | 311,91 | 2/4 | 2/4 | 0,238826 | 0,416953 | 0,708333 |

El autor advierte que se trata de un control de busqueda con solo cuatro consultas y que no se incluye una medicion completa sobre TQuAD ni SciFact-TR. No hay resultados publicados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 311,91 MiB en disco; al descomprimir matrices bajo demanda, el consumo en memoria es superior pero muy contenido, adecuado para GPUs de gama baja. No se publica una cifra exacta de VRAM pico.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de memoria; cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna; tambien es viable en CPU para volumenes moderados.
- Opciones de despliegue: el modelo requiere el codigo personalizado `bilge_lowbit` incluido en el repositorio (PyTorch, transformers 4.57.1, accelerate, safetensors). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato de cuantizacion propietario.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pesos | Licencia | Notas |
|---|---|---|---|---|---|
| BTX24-Bilge-Embedding-1B-INT2-G256 | 1B | no disponible | 311,91 MiB | bilge-community-1.0 | Cuantizacion INT2 experimental, solo turco |
| BILGEM-AI/Bilge-embedding-1B (BF16) | 1B | no disponible | 2418,64 MiB | bilge-community-1.0 | Modelo base sin cuantizar, mayor calidad |
| BTX24 INT2-G128 (misma familia) | 1B | no disponible | 321,36 MiB | bilge-community-1.0 | Mejor MRR@5 (0,7500) que G256 a coste de mas tamano |

No se dispone de datos de otros modelos de embeddings turcos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Version explicitamente experimental: el autor indica que en dos de cuatro consultas el documento correcto no quedo primero.
- Perdida de calidad medible: MRR@5 cae de 0,875 (G32) a 0,708 (G256); la similitud coseno con los vectores BF16 baja a 0,2388 en consultas.
- Evaluacion muy limitada: solo cuatro consultas y cinco documentos; no hay medicion sobre TQuAD ni SciFact-TR, por lo que el rendimiento real en produccion es incierto.
- Solo turco: no apta para otros idiomas.
- No generativa: no sirve para tareas de generacion, razonamiento ni tool calling.
- Licencia bilge-community-1.0: es necesario revisar las condiciones de uso comercial, atricion y marcas en LICENSE, NOTICE y TRADEMARK.md del repositorio antes de un uso en produccion.
- Dependencia de codigo personalizado: requiere el modulo `bilge_lowbit` y versiones concretas de dependencias, lo que complica la integracion con stacks estandar de serving.
- Riesgo de sesgos y alucinacion: no documentados por el autor; al ser un modelo de representacion, el riesgo se traslada a sesgos en el ranking de recuperacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT2-G256
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Revision del modelo base utilizada: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B/tree/fe3d333f21dca7dc28d62bffc9d9a8660f2efd16
- Licencia Bilge: https://bilge.gov.tr/license/
- Resultados de recuperacion (retrieval_results.json): https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT2-G256/blob/main/retrieval_results.json
