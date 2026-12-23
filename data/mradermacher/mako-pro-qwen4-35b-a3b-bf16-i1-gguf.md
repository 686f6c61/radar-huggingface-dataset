# mradermacher/Mako-Pro-Qwen4-35B-A3B-BF16-i1-GGUF

## Resumen

Mako-Pro-Qwen4-35B-A3B-BF16-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16, un modelo experimental de arquitectura Mixture-of-Experts (MoE) con etiqueta qwen4. El nombre indica 35B de parametros totales y 3B activos por token, aunque los metadatos del Hub reportan 56.376.690.560 parametros en los pesos completos, una discrepancia que conviene verificar antes de desplegarlo.

El repositorio ofrece cuantizaciones de tipo weighted/imatrix (prefijo i1), desde IQ1_S (20,1 GB) hasta Q6_K (51,8 GB), con el archivo imatrix incluido para generar cuantizaciones propias. La relevancia practica es que permite ejecutar un modelo MoE grande en hardware de consumo o en servidores con VRAM limitada usando llama.cpp, Ollama o cualquier runtime compatible con GGUF, manteniendo un numero reducido de parametros activos por token.

El modelo se publica bajo licencia Apache 2.0, esta etiquetado como experimental y conversational, y la model card lo identifica como modelo de vision, con archivos mmproj disponibles en el repositorio estatico del mismo autor. No hay informacion publicada sobre datos de entrenamiento, contexto ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), etiqueta qwen4 |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (el nombre indica 35B) |
| Parametros activos | 3B segun el nombre del modelo (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (todas i1/imatrix) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

La arquitectura es Mixture-of-Experts, segun las etiquetas del repositorio (mixture-of-experts, qwen4). El modelo base se distribuye en BF16 y safetensors, y esta cuantizacion GGUF se ha generado con cuantizacion ponderada mediante archivo imatrix, lo que mejora la calidad de las cuantizaciones de baja precision (IQ1 a IQ4) respecto a las cuantizaciones estaticas equivalentes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). El autor etiqueta el modelo como experimental, por lo que no hay garantias documentadas de estabilidad en produccion.

## Capacidades

- Generacion de texto conversacional (etiqueta conversational).
- Razonamiento y generacion de codigo: no documentado explicitamente en la informacion disponible.
- Capacidad multimodal de vision: la model card indica que es un modelo de vision y que los archivos mmproj estan en el repositorio estatico.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a ingles (etiqueta language: en).
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: las cuantizaciones Q4_K_M (36,7 GB) o IQ4_XS (31,6 GB) permiten ejecutar el modelo en GPUs de 24-48 GB combinando RAM y VRAM, con un coste por token bajo gracias a los 3B de parametros activos.
- Servidores de bajo presupuesto con llama.cpp: la version IQ3_M (28,2 GB) o Q3_K_M (29,6 GB) cabe en una unica GPU de 32 GB o en dos RTX 4090, adecuada para prototipos y pruebas internas.
- Analisis de imagenes en local: al ser un modelo de vision con archivos mmproj, puede usarse para descripcion de imagenes o extraccion de informacion visual en entornos sin conexion, siempre que se verifique la calidad de la cuantizacion.
- Chat conversacional en ingles: el modelo esta etiquetado como conversational y en ingles, por lo que encaja en asistentes de chat en ese idioma.
- Evaluacion comparativa de cuantizaciones: el archivo imatrix y la amplia gama de cuantizaciones permiten medir el impacto de la precision en la perplejidad y la calidad de generacion.
- Experimentacion en investigacion: al ser un modelo experimental con licencia Apache 2.0, es apto para estudios de arquitecturas MoE y para generar cuantizaciones propias con el imatrix proporcionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 20,1 GB (IQ1_S) y 51,8 GB (Q6_K); la opcion recomendada Q4_K_M ocupa 36,7 GB y Q4_K_S 35,3 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 6000 Ada para cuantizaciones Q4_K_M y superiores; dos RTX 4090 (48 GB en total) para Q4_K_S o Q4_K_M; una RTX 4090 (24 GB) solo permite cuantizaciones IQ1/IQ2 con descarga parcial a RAM.
- Cabe en GPU de consumo: si, en configuraciones de 24 GB con cuantizaciones IQ2 o IQ3 y offload a RAM; en 48 GB con Q4_K_S/Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF; tambien es posible usar vLLM o TGI con el modelo base en safetensors (no con GGUF).
- Latencia y throughput estimados: no disponibles; al ser MoE con 3B activos, el throughput deberia ser superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mako-Pro-Qwen4-35B-A3B-BF16-i1-GGUF | 35B totales / 3B activos (nombre); 56,4B en metadatos | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Mako-Pro-Qwen4-35B-A3B-BF16-GGUF (estatico) | igual | no disponible | Apache 2.0 | GGUF estatico, incluye mmproj |
| Modelos MoE comparables de la familia Qwen | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones verificadas de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la disponibilidad de cuantizaciones del mismo modelo base.

## Limitaciones y advertencias

- Modelo etiquetado como experimental: no hay garantias de estabilidad ni de calidad en produccion.
- Solo ingles: la etiqueta de idioma es en; el rendimiento en castellano no esta documentado.
- Discrepancia en el numero de parametros: el nombre indica 35B y los metadatos del Hub reportan 56,4B; hay que verificar la arquitectura real antes de dimensionar hardware.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks publicados, no se puede estimar su fiabilidad.
- Cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; la propia model card advierte de que IQ1_S es "for the desperate" y Q2_K_S de "very low quality".
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el repositorio de cuantizacion no incluyen clausulas adicionales documentadas.
- El repositorio ocupa 687,6 GB, por lo que conviene descargar solo la cuantizacion necesaria.
- Para vision hay que descargar los archivos mmproj del repositorio estatico, no de este repositorio i1.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Mako-Pro-Qwen4-35B-A3B-BF16-i1-GGUF
- Modelo base: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Mako-Pro-Qwen4-35B-A3B-BF16-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Mako-Pro-Qwen4-35B-A3B-BF16-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5
