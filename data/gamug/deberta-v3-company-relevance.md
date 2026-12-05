# gamug/deberta-v3-company-relevance

## Resumen

deberta-v3-company-relevance es un clasificador de inferencia de lenguaje natural (NLI) afinado para determinar si un texto breve de noticias financieras trata realmente sobre una empresa concreta o no. Lo desarrolla el usuario gamug dentro de un proyecto personal de procesamiento de lenguaje natural financiero (`gamug/portfolio-nlp`), y se apoya en el modelo zero-shot `MoritzLaurer/deberta-v3-base-zeroshot-v2.0` como punto de partida. La tarea se formula como NLI: la premisa es el texto, la hipótesis es la plantilla "This text is mainly about <company>.", y la probabilidad de la clase 0 (entailment) actúa como puntuación de relevancia.

El modelo resuelve un problema muy específico de los pipelines de noticias financieras: distinguir entre una noticia que aporta hechos sobre una empresa y una mera mención de pasada, una ausencia o un texto que habla de otra compañía o del mercado en general. Con 184,4 millones de parámetros y una arquitectura DeBERTa-v3 base, es un modelo compacto pensado para integrarse como componente de filtrado y selección de empresa principal dentro de un sistema mayor, apilado con un modelo de sentimiento (`gamug/FinBERT-company-sentiment`).

Es relevante ahora porque demuestra un enfoque práctico de reutilización de un modelo NLI zero-shot para una tarea de dominio muy concreta con muy pocos datos etiquetados (809 filas), y porque publica de forma transparente sus cifras de validación cruzada, sus límites y las tareas pendientes. No obstante, se trata de un modelo de nicho, entrenado sobre resúmenes generados automáticamente y con etiquetas derivadas de un único anotador, por lo que su uso en producción requiere validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3 base (clasificación de secuencias, NLI) |
| Parametros totales | 184.423.682 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 320 tokens (longitud máxima de entrenamiento; truncado `only_first`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, float32) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `MoritzLaurer/deberta-v3-base-zeroshot-v2.0` (commit `8e7e5af5983a0ddb1a5b45a38b129ab69e2258e8`), un DeBERTa-v3 base entrenado para NLI zero-shot. Sobre esa base se realiza un ajuste supervisado de clasificación binaria con entropía cruzada sobre dos clases: relevante (clase 0, entailment) y no relevante. La receta es de 3 épocas, tasa de aprendizaje 2e-5, tamaño de lote 16, weight decay 0.01, 10 % de warm-up, longitud máxima 320, pesos en float32 con autocast bf16 y semilla 1. Se entrenó sobre las 809 filas completas, sin partición de validación, de modo que las métricas publicadas corresponden a la receta y no al modelo final.

Los datos son 809 filas, cada una con un texto (resumen breve de una noticia financiera, unos 330 caracteres de media, en inglés, publicado entre 2022 y 2026 y generado con `sshleifer/distilbart-cnn-12-6`) y una empresa (228 empresas de un universo de 507). Las etiquetas las asignó una sola persona, el propietario del proyecto, leyendo cada texto para esa empresa: relevante si el sentimiento sobre el precio era positivo o negativo (607 casos), no relevante si era neutro (202 casos). La etiqueta "no relevante" hereda la mezcla de la clase neutra, incluyendo textos que sí nombran la empresa pero no aportan ningún hecho sobre su precio. Las filas provienen de dos muestreos equilibrados según las predicciones de un modelo anterior, y todas las cifras se reponderan al pool de origen.

## Capacidades

- Clasificación binaria de relevancia empresa-texto mediante formulación NLI: devuelve una probabilidad de entailment que actúa como puntuación de relevancia.
- Selección de la empresa principal entre las entidades detectadas por NER en un resumen o subnoticia.
- Integración en pipelines de noticias financieras como etapa de filtrado previa al análisis de sentimiento.
- Apilamiento con un modelo de sentimiento (`gamug/FinBERT-company-sentiment`) para corregir su clase neutra débil.
- Procesamiento de textos cortos en inglés (resúmenes de noticias, ~330 caracteres).
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe: no, solo inglés.

## Casos de uso

- Filtrado de noticias por empresa en un agregador financiero: dado un resumen y una empresa candidata detectada por NER, el modelo puntúa la probabilidad de que el texto trate realmente sobre ella, descartando menciones de pasada y noticias de mercado.
- Selección de empresa principal en resúmenes multiempresa: cuando un texto menciona varias compañías, se evalúa cada una con la plantilla de hipótesis y se conservan las que superan el umbral de relevancia (umbral aún por fijar según el autor).
- Preprocesamiento para análisis de sentimiento por empresa: se usa como etapa previa que alimenta al modelo de sentimiento solo con textos genuinamente relevantes, mejorando la señal frente a la clase neutra.
- Construcción de datasets etiquetados de noticias financieras: el score permite priorizar textos para revisión humana, reduciendo el coste de anotación en un dominio con etiquetas caras.
- Monitorización de carteras: para cada empresa seguida, filtrar el flujo de noticias y quedarse solo con las que aportan hechos sobre su precio, generando alertas más limpias.
- Investigación en NLI aplicada a finanzas: sirve como ejemplo reproducible de adaptación de un modelo zero-shot a una tarea de dominio con pocos datos y métricas transparentes.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AUC de relevancia (validación cruzada 5-fold x 2, ponderada) | 0.902 y 0.890 (media 0.896) |
| AUC del mismo modelo zero-shot (mejor de nueve formulaciones) | 0.743 |
| AUC de `1 - p(neutral)` del modelo de sentimiento | 0.795 |
| AUC apilado con el modelo de sentimiento | 0.737 → 0.814 |

Las cifras provienen de validación cruzada sobre las mismas 809 filas, con cada texto puntuado por un modelo que no lo vio en entrenamiento y reponderadas a los pools de muestreo. El autor advierte que el gold de 180 textos no se ha puntuado y que el modelo no se ha evaluado sobre subnoticias (fragmentos más cortos recortados por el extractor), por lo que su uso ahí es un riesgo abierto. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en float32 (184 M de parámetros); menos de 0,5 GB en float16 o int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; cabe holgadamente en RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (PyTorch), vLLM, TGI, ONNX Runtime; también es convertible a GGUF para llama.cpp u Ollama, aunque el autor no lo distribuye en ese formato.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño y la longitud máxima de 320 tokens, se espera una latencia de milisegundos por muestra en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gamug/deberta-v3-company-relevance | 184 M | 320 tokens | Relevancia empresa-texto (NLI) | MIT | Hugging Face |
| MoritzLaurer/deberta-v3-base-zeroshot-v2.0 | ~184 M | 512 tokens (típico DeBERTa-v3) | NLI zero-shot genérico | MIT | Hugging Face |
| gamug/FinBERT-company-sentiment | no disponible | no disponible | Sentimiento por empresa | no disponible | Hugging Face |

El modelo base zero-shot obtiene un AUC de 0.743 en la misma tarea frente al 0.896 del afinado, lo que cuantifica la ganancia del ajuste específico. El modelo de sentimiento del mismo autor obtiene 0.795 con `1 - p(neutral)` y mejora a 0.814 al apilarse con este clasificador. No se dispone de comparación con otros modelos de relevancia financiera en la información proporcionada.

## Limitaciones y advertencias

- Etiquetas derivadas de un único anotador y de una regla heurística (dirección de sentimiento = relevante), lo que introduce sesgo de anotación.
- La clase "no relevante" mezcla textos que nombran la empresa sin aportar hechos sobre su precio con textos que no la mencionan; el modelo puede aprender que "no principalmente sobre" incluye "sobre, sin dirección".
- Entrenado solo sobre resúmenes generados automáticamente; su comportamiento en subnoticias o artículos completos no está evaluado y se señala como riesgo abierto.
- El modelo final vio todas las filas; las métricas corresponden a la receta, no al modelo desplegado.
- El umbral para decidir "empresa principal" no está fijado; debe elegirse a partir de las puntuaciones out-of-fold antes de usarlo.
- Solo inglés y textos cortos; no admite textos sin nombre de empresa que evaluar.
- No es un modelo de sentimiento y no debe usarse como tal.
- Riesgo de alucinación bajo por ser un clasificador, pero la puntuación de relevancia puede ser poco fiable en dominios o estilos distintos de los resúmenes de noticias financieras.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gamug/deberta-v3-company-relevance
- Modelo base: https://huggingface.co/MoritzLaurer/deberta-v3-base-zeroshot-v2.0
- Modelo de sentimiento del mismo autor: https://huggingface.co/gamug/FinBERT-company-sentiment
- Repositorio del proyecto (datos y etiquetas): `gamug/portfolio-nlp` (referenciado en la model card; no se proporciona URL directa)
- Generador de resúmenes usado en los datos: https://huggingface.co/sshleifer/distilbart-cnn-12-6
