# keiwoo/HLA2Pep

## Resumen

HLA2Pep es un modelo encoder-decoder especializado en la generación de secuencias peptídicas a partir de pseudo-secuencias de HLA (antígeno leucocitario humano). Lo desarrolla el usuario keiwoo y se distribuye bajo licencia Apache 2.0. Su función es predecir péptidos candidatos que puedan presentarse en moléculas HLA, una tarea central en inmunoinformática y en el diseño de vacunas y terapias celulares.

El modelo se construye sobre RoBERTpep (keiwoo/RoBERTpep) como base y emplea una arquitectura encoder-decoder con 434.929.376 parámetros totales, empaquetados en safetensors con un repositorio de 1,7 GB. La entrada admite hasta seis pseudo-secuencias HLA separadas por el carácter "|", y la generación se realiza con decodificación por muestreo (top-k, top-p, temperatura) devolviendo múltiples péptidos candidatos de hasta 16 tokens.

Es relevante porque automatiza una fase costosa del pipeline de predicción de presentación antigénica: en lugar de evaluar péptidos uno a uno, genera directamente un conjunto de candidatos plausibles que después pueden filtrarse con herramientas de docking o modelos de unión. Es un modelo de nicho, con 39 descargas, pensado para investigación computacional en inmunología.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (transformer), base RoBERTpep |
| Parametros totales | 434.929.376 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_length de tokenizacion, truncation=True) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, fp16/bf16 en inferencia) |
| Idiomas soportados | no disponible (modelo biologico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,7 GB |
| Modelo base | keiwoo/RoBERTpep |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

El modelo es un `EncoderDecoderModel` de Hugging Face construido sobre RoBERTpep, un encoder tipo RoBERTa adaptado al dominio de péptidos. El encoder procesa la pseudo-secuencia HLA (con codificación de aminoácidos tipo "YYAMYREISTNTYESNLYLRYDSYTWAEWAYLWY") y el decoder genera la secuencia peptídica resultante. La tokenización admite hasta seis pseudo-secuencias HLA concatenadas con "|" como separador, lo que permite condicionar la generación a múltiples alelos simultáneamente.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que el entrenamiento se realizó con una versión de `transformers` anterior a la 4.57.6 y que el soporte nativo de ESMC llegó en la 5.16.0, por lo que se recomienda instalar el wheel específico `transformers-4.57.6` junto con `esm==3.4.0` y Python 3.12 para evitar incompatibilidades. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de secuencias peptídicas condicionadas a pseudo-secuencias HLA.
- Acepta de una a seis pseudo-secuencias HLA por consulta, separadas por "|".
- Generación por muestreo con `num_return_sequences` configurable (el ejemplo usa 1024 secuencias), `top_k`, `top_p`, `temperature` y `max_new_tokens`.
- Salida de péptidos de hasta 16 tokens (aminoácidos) por secuencia.
- Decodificación en lote para producir grandes conjuntos de candidatos en una sola llamada.
- Soporte de precisión fp16 y bf16 (bf16 recomendado en GPU Ampere o posteriores).
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo lingüístico.

## Casos de uso

- Predicción de presentación antigénica: dado el HLA de un paciente, generar un conjunto de péptidos candidatos que después se filtran con modelos de unión (NetMHCpan, MHCflurry) para priorizar epítopos.
- Diseño de vacunas basadas en péptidos: generar candidatos para alelos HLA concretos y seleccionar los que cubran poblaciones con mayor frecuencia alélica.
- Inmunoterapia personalizada: a partir del perfil HLA de un tumor, producir péptidos candidatos que alimenten pipelines de neoantígenos.
- Análisis de repertorio y validación cruzada: generar muchas secuencias por HLA (1024 en el ejemplo) para estimar la distribución de motivos de unión.
- Investigación en autoinmunidad: explorar qué péptidos podrían presentarse en alelos asociados a enfermedades autoinmunes.
- Docencia y prototipado en inmunoinformática: modelo ligero (1,7 GB) que cabe en una GPU de consumo para experimentos rápidos.
- Generación de datasets sintéticos de pares HLA-péptido para aumentar datos de entrenamiento de otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en fp16, los 434,9 M de parámetros ocupan aproximadamente 0,9 GB de pesos; con activaciones y generación en lote de 1024 secuencias se recomienda al menos 8-12 GB de VRAM.
- GPU recomendadas: cualquier GPU con soporte bf16 (Ampere o posterior) como RTX 3090, RTX 4090, A100 o H100; en fp16 funciona también en GPU más antiguas.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090).
- Despliegue: inferencia vía `transformers` con `EncoderDecoderModel`; requiere el wheel `transformers-4.57.6` y `esm==3.4.0`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del número de secuencias generadas y de `max_new_tokens`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HLA2Pep | 434,9 M | 256 tokens | Generación HLA→péptido | Apache 2.0 | Hugging Face |
| RoBERTpep (base) | no disponible | no disponible | Encoder de péptidos | no disponible | Hugging Face |
| NetMHCpan | no disponible (herramienta) | no aplica | Predicción de unión | Académica | Servidor web |
| MHCflurry | no disponible (herramienta) | no aplica | Predicción de presentación | BSD | GitHub |

La comparación directa con NetMHCpan o MHCflurry no es equivalente: HLA2Pep genera péptidos, mientras que esas herramientas puntúan la unión de péptidos dados. No se dispone de benchmarks que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo de nicho con muy pocas descargas (39) y sin likes; no hay evidencia de validación independiente publicada.
- No se documentan datos de entrenamiento, composición del dataset ni métricas de evaluación, lo que impide estimar su fiabilidad.
- Riesgo de generar péptidos no plausibles biológicamente; requiere filtrado posterior con modelos de unión.
- La longitud de contexto está limitada a 256 tokens y la salida a 16 tokens, lo que restringe péptidos largos.
- Dependencia de versiones concretas de `transformers` y `esm`; la incompatibilidad con versiones recientes puede romper el despliegue.
- Licencia Apache 2.0 permite uso comercial, pero la falta de validación desaconseja uso clínico directo.
- No hay información sobre sesgos hacia alelos HLA sobrerrepresentados en el entrenamiento.
- No se documentan idiomas ni capacidades lingüísticas; no es un modelo de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/keiwoo/HLA2Pep
- Modelo base: https://huggingface.co/keiwoo/RoBERTpep
- Repositorio GitHub: https://github.com/keiwoo/HLA2Pep
- Releases (wheel de transformers): https://github.com/keiwoo/HLA2Pep/releases
