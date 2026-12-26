# mradermacher/Fractured-Light-26B-A4B-Version-A-GGUF

## Resumen

Fractured-Light-26B-A4B-Version-A-GGUF es una coleccion de cuantizaciones GGUF estaticas del modelo Sorihon/Fractured-Light-26B-A4B-Version-A, publicadas por mradermacher el 23 de diciembre de 2026. El modelo original es un merge generado con mergekit, segun las etiquetas de la model card, y cuenta con 25.971.339.550 parametros totales en los metadatos del Hub. La nomenclatura "26B-A4B" sugiere un modelo de arquitectura Mixture of Experts (MoE) con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token, aunque la model card no detalla la arquitectura.

La relevancia principal de este repositorio es la disponibilidad de cuantizaciones en formato GGUF, que permiten ejecutar el modelo en hardware de consumo mediante llama.cpp u Ollama, algo inviable con los pesos completos en precision original (el repositorio ocupa 187,7 GB). La model card indica que el idioma es ingles ("en") y que la libreria es transformers, pero no proporciona informacion sobre licencia, contexto, datos de entrenamiento ni evaluaciones. El repositorio acumula 2.228 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE inferida por la nomenclatura "26B-A4B" (no detallada en la model card) |
| Parametros totales | 25.971.339.550 (metadatos del Hub) |
| Parametros activos | aproximadamente 4.000 millones (inferido de "A4B"; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (variantes estaticas; existe una coleccion i1 con quants ponderados/imatrix) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (los pesos originales del modelo base estan en el repositorio Sorihon/Fractured-Light-26B-A4B-Version-A) |

## Arquitectura y entrenamiento

El modelo base fue producido mediante merge de modelos usando mergekit, segun las etiquetas del repositorio. La nomenclatura "26B-A4B" apunta a un transformer disperso tipo Mixture of Experts con 26.000 millones de parametros totales y unos 4.000 millones activos por token, pero la model card no confirma ni la arquitectura exacta ni la configuracion de expertos. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, procesos de RLHF o DPO, ni innovaciones tecnicas especificas.

Por parte del cuantizador, mradermacher ha generado cuantizaciones estaticas (quantize_version 2, con tensor quantisation activada) derivadas de los pesos convertidos a formato Hugging Face. La model card distingue entre estas cuantizaciones estaticas y las cuantizaciones ponderadas/imatrix, publicadas en un repositorio separado.

## Capacidades

- Generacion de texto en ingles: el repositorio declara unicamente el idioma ingles.
- Razonamiento y generacion de codigo: no documentado explicitamente en la model card; no disponible.
- Tool calling / function calling: no documentado; no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no documentado; no disponible.

## Casos de uso

- Inferencia local en equipos de consumo: con Q4_K_M (17,3 GB) el modelo puede cargarse en GPU con 24 GB de VRAM usando llama.cpp y offload parcial o total, lo que permite prototipar un MoE de ~26B sin servidor dedicado.
- Despliegue en servidores sin GPU de gran memoria: la variante Q4_K_S (16,0 GB) o Q3_K_M (13,7 GB) encaja en GPUs de 16 GB o incluso en configuraciones CPU/GPU mixtas, adecuada para entornos de desarrollo sin acceso a A100/H100.
- Evaluacion rapida de merges comunitarios: investigadores que comparan fusiones de modelos pueden ejecutar la version GGUF con Ollama para pruebas de generacion de texto en ingles antes de descargar los pesos completos.
- Integracion en pipelines de inferencia con llama.cpp: el formato GGUF es compatible con llama.cpp, Ollama y servidores derivados, lo que permite incrustar el modelo en herramientas CLI o scripts de generacion.
- Experimentos de cuantizacion: el repositorio ofrece una escalera completa de Q2_K a Q8_0 (de 10,9 GB a 27,7 GB) para estudiar el impacto de la precision en la calidad de salida.
- Servicios de generacion de texto en ingles sujetos a restricciones de memoria: el modelo puede desplegarse en contenedores con limites de 16-20 GB usando cuantizaciones Q4, aunque sin informacion de licencia no se recomienda su uso comercial sin verificarlo en el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~10,9 GB; Q3_K_S ~12,6 GB; Q3_K_M ~13,7 GB; Q3_K_L ~14,2 GB; IQ4_XS ~14,6 GB; Q4_K_S ~16,0 GB; Q4_K_M ~17,3 GB; Q5_K_S ~18,6 GB; Q5_K_M ~19,7 GB; Q6_K ~23,3 GB; Q8_0 ~27,7 GB. A estos tamanos hay que sumar el overhead de contexto KV, no cuantificado en la informacion disponible.
- GPUs recomendadas: no disponible. Por tamano, Q4_K_M o Q5_K_M encajan con margen ajustado en GPU de 24 GB (RTX 3090/4090) si el contexto es corto; Q6_K y Q8_0 requieren GPU de 32 GB o more (A6000, A100 40 GB, H100); las variantes Q3 y Q2 encajan en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB).
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4_K_S, Q4_K_M o Q5_K_M; en GPUs de 16 GB solo con Q2_K, Q3_K_* o IQ4_XS.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, y servidores GGUF compatibles; el modelo base admite el pipeline de transformers con vLLM/TGI solo en su version sin cuantizar (no verificado en la informacion disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Fractured-Light-26B-A4B-Version-A (este, GGUF) | 25,97B totales (activos no confirmados) | no disponible | no disponible | GGUF (Q2_K–Q8_0) | Hugging Face |
| Sorihon/Fractured-Light-26B-A4B-Version-A (modelo base) | 25,97B | no disponible | no disponible | pesos en repo de transformers | Hugging Face |
| Fractured-Light-26B-A4B-Version-A-i1-GGUF (variante imatrix) | 25,97B | no disponible | no disponible | GGUF ponderado/imatrix | Hugging Face |

Otros modelos comparables de la misma categoria (MoE de ~26B con ~4B activos) no estan documentados en la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un merge comunitario sin datos de entrenamiento documentados, el control sobre sesgos es limitado.
- Riesgo de alucinacion: no evaluado; no se han publicado benchmarks ni evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no se indica en la informacion disponible.
- Restricciones de licencia para uso comercial: la licencia no esta disponible en el repositorio del modelo base ni en el GGUF, por lo que debe verificarse antes de cualquier uso en produccion.
- Caveat importante para produccion: el repositorio tiene un tamano de 187,7 GB, aunque cada cuantizacion individual ocupa entre 10,9 y 27,7 GB; ademas, esta es una copia cuantizada de un merge de autor externo sin model card detallada, por lo que la reproducibilidad y la calidad del modelo base no estan verificadas.

## Enlaces

- https://huggingface.co/mradermacher/Fractured-Light-26B-A4B-Version-A-GGUF
- https://huggingface.co/Sorihon/Fractured-Light-26B-A4B-Version-A
- https://huggingface.co/mradermacher/Fractured-Light-26B-A4B-Version-A-i1-GGUF
- https://hf.tst.eu/model#Fractured-Light-26B-A4B-Version-A-GGUF
- https://huggingface.co/mradermacher/model_requests
- https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- https://www.nethype.de/
