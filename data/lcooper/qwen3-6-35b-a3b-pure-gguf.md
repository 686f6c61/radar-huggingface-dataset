# lcooper/Qwen3.6-35B-A3B-pure-GGUF

## Resumen

Qwen3.6-35B-A3B-pure-GGUF es un conjunto de cuantizaciones GGUF del modelo Qwen3.6-35B-A3B, publicado por el usuario lcooper en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una reproducción de los archivos de investigación empleados en el paper MixMoMo (arXiv 2611.33981), centrado en inferencia MoE con precisión mixta por experto en dispositivos móviles. El modelo base, desarrollado por el equipo Qwen de Alibaba, emplea una arquitectura Mixture of Experts con 35.505.251.456 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, según indica el sufijo A3B.

La relevancia de esta publicación es metodológica más que de producto: los archivos "pure" aplican un único tipo de cuantización a todos los tensores cuantizables, sin matriz de importancia ni ajustes por tensor. Esto permite medir con exactitud el error de cuantización atribuible a cada experto y sirve como referencia reproducible para estudiar el impacto de la precisión en modelos MoE. El autor advierte explícitamente de que no son cuantizaciones ajustadas para uso general y recomienda Q4_K_M para aplicaciones cotidianas.

El repositorio, de 31,8 GB, incluye dos variantes: Q4_0 (20,06 GB) y Q2_K (11,74 GB). La licencia es Apache-2.0, heredada del modelo base, y los pesos están en formato GGUF para su uso con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; modelo base Qwen3.6-35B-A3B |
| Parametros totales | 35.505.251.456 |
| Parametros activos | aproximadamente 3.000 millones (segun sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 y Q2_K (variantes "pure", un solo tipo por tensor) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer con arquitectura Mixture of Experts: de los 35.505 millones de parámetros totales, solo unos 3.000 millones se activan por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representación propia de un modelo mucho mayor. Esta publicación no entrena ni afina el modelo; parte de la conversión del checkpoint original a GGUF en bf16 mediante `convert_hf_to_gguf.py` (solo el modelo de texto, sin proyector de visión) y aplica después `llama-quantize --pure` con la release b13132 de llama.cpp (commit `756aea708a097e27c1aa437c4f1a2059c592ab8a`).

La innovación técnica del repositorio es el modo `--pure`: se aplica un único tipo de cuantización a todos los tensores cuantizables, sin matriz de importancia ni overrides por tensor. Esto hace que el error de cuantización de cada experto sea exactamente el del tipo nominal (Q4_0 o Q2_K), lo que permite reproducir los experimentos de precisión mixta por experto del paper MixMoMo. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repositorio.
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen3.6, aunque no se documentan en esta ficha.
- Generación de código: no documentada específicamente en la información disponible.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): la conversión excluye el proyector de visión, por lo que estas variantes son solo de texto.

## Casos de uso

- Reproducción de investigación sobre cuantización MoE: los archivos permiten replicar los experimentos del paper MixMoMo comparando el error por experto entre Q4_0 y Q2_K, ya que cada tensor recibe exactamente el tipo nominal.
- Estudio del impacto de la precisión en modelos MoE: al no haber matriz de importancia ni overrides, se puede aislar la contribución de cada experto al degradado de calidad y medirla con métricas controladas.
- Inferencia en dispositivos móviles: la variante Q2_K (11,74 GB) está pensada para escenarios de memoria restringida en telefonía, en línea con el objetivo del paper.
- Evaluación comparativa de cuantizaciones: sirve como línea base "pura" frente a cuantizaciones mixtas como Q4_K_M, permitiendo cuantificar la pérdida de calidad atribuible a la mezcla de tipos.
- Despliegue local con llama.cpp: ambos GGUF se cargan directamente en llama.cpp para pruebas de latencia y throughput en hardware de gama alta o estaciones de trabajo.
- Docencia y formación: útiles para explicar cómo funciona la cuantización por tensor en arquitecturas MoE con archivos de tamaño manejable y hashes SHA-256 verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_0 requiere al menos unos 20,1 GB solo para pesos; Q2_K, unos 11,7 GB. Hay que sumar la memoria para KV cache y overhead del runtime, por lo que conviene prever margen adicional.
- GPU recomendadas: A100 40 GB o H100 para Q4_0 con contexto amplio; RTX 4090 (24 GB) puede alojar Q4_0 con contexto moderado y Q2_K con holgura.
- GPU de consumo: Q2_K cabe en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) y Q4_0 en 24 GB (RTX 4090, RTX 3090). En tarjetas de 8-12 GB sería necesario descargar capas a CPU.
- Opciones de despliegue: llama.cpp (formato nativo, release b13132 o posterior) y cualquier frontend compatible con GGUF; no se documenta soporte para vLLM ni TGI en esta publicación.
- Latencia y throughput: no disponibles; dependen del hardware y del número de expertos activados por token.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-pure-GGUF (Q4_0) | 35,5 B | ~3 B | no disponible | Apache-2.0 | GGUF |
| Qwen3.6-35B-A3B-pure-GGUF (Q2_K) | 35,5 B | ~3 B | no disponible | Apache-2.0 | GGUF |
| Qwen3.6-35B-A3B (base, bf16) | 35,5 B | ~3 B | no disponible | Apache-2.0 | safetensors |
| Cuantización mixta Q4_K_M del mismo base | 35,5 B | ~3 B | no disponible | Apache-2.0 | GGUF |

La comparación relevante es interna: las variantes "pure" sacrifican calidad frente a una cuantización mixta del mismo tamaño a cambio de reproducibilidad experimental. No se dispone de datos de rendimiento para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- No son cuantizaciones de uso general: el propio autor advierte de que Q4_K_M ofrece mejor calidad al mismo tamaño; las variantes "pure" están pensadas para investigación.
- La variante Q2_K aplica 2 bits a todos los tensores cuantizables, lo que produce una degradación de calidad notable frente a Q4_0.
- Solo modelo de texto: la conversión excluye el proyector de visión, por lo que no hay capacidades multimodales.
- Sin datos de benchmarks, idiomas ni contexto: no es posible evaluar su comportamiento en producción a partir de la información disponible.
- Riesgo de alucinación: inherente al modelo base y no cuantificado en esta publicación.
- Sesgos: no documentados; se heredan los del modelo base Qwen3.6-35B-A3B.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de llama.cpp en la versión utilizada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria de los archivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lcooper/Qwen3.6-35B-A3B-pure-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Paper MixMoMo: arXiv 2611.33981 (referenciado en la model card; no se dispone de URL directa)
- llama.cpp (release b13132, commit `756aea708a097e27c1aa437c4f1a2059c592ab8a`): repositorio oficial de ggml-org/llama.cpp en GitHub
