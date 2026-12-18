# hletrd/Raon-1-nano-Uncensored-GGUF

## Resumen

Raon-1-nano-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo base KRAFTON/Raon-1-nano, publicada por el usuario hletrd. El modelo original es un modelo de generacion de texto de aproximadamente 3.130 millones de parametros, desarrollado por KRAFTON, orientado a conversacion y entrenado para los idiomas coreano e ingles. Esta variante aplica una tecnica de "abliteration" que elimina una direccion de rechazo entre las capas 6 y 22 (51 tensores afectados, con el canal 746 anulado) y omite la prediccion multi-token (MTP).

La relevancia de esta publicacion radica en que ofrece el modelo en formato GGUF cuantizado, listo para ejecutarse con llama.cpp en hardware de consumo, con una matriz de cuantizaciones que va desde Q8_0 (3,39 GB) hasta Q2_K (1,58 GB), acompanadas de un fichero imatrix de 5,49 MB para cuantizacion con importancia. El autor publica metricas de fidelidad (divergencia KL y acuerdo top-1 frente al BF16 original) y tasas de rechazo en HarmBench-200 y Alpaca-100, lo que permite evaluar el compromiso entre tamano y calidad.

Un punto critico es que el modelo requiere un fork especifico de llama.cpp mantenido por KRAFTON (rama `raon-1-nano`, commit `b6626358` o posterior) compilado con soporte CUDA; las compilaciones solo CPU fallan al cargar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles especificos no disponibles) |
| Parametros totales | 3.130.811.440 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de ejecucion) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-nano es un transformer de 3.130 millones de parametros. La informacion disponible no detalla el numero de capas, dimensiones de atencion, datos de entrenamiento, numero de tokens ni si se aplico RLHF o DPO. La model card menciona que el modelo original incluye prediccion multi-token (MTP), caracteristica que esta variante omite deliberadamente.

La modificacion principal de esta version es la abliteracion: se elimina una direccion de rechazo en las capas 6 a 22, afectando a 51 tensores, y se anula el canal 746. El proceso de cuantizacion emplea un fichero imatrix (`Raon-1-nano-Uncensored.imatrix`, 5,49 MB) generado para cuantizacion con importancia. El autor reporta metricas de fidelidad frente al BF16 original en tres conjuntos (Wiki, Chat y Held), con divergencia KL y acuerdo top-1 por cada nivel de cuantizacion.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y respuesta a instrucciones, con un modo "thinking" que puede desactivarse (las metricas de rechazo se midieron con thinking off).
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.
- El ajuste de abliteracion reduce los rechazos del modelo en pruebas de contenido sensible (HarmBench-200: 0,0%-3,0% segun cuantizacion; Alpaca-100: 0,0%).
- No se documenta soporte de agentes ni razonamiento multi-paso.

## Casos de uso

- Generacion de texto creativo sin restricciones de rechazo: el ajuste de abliteracion permite generar contenido que el modelo base rechazaria, util para investigacion sobre seguridad y alineacion de modelos, o para aplicaciones donde los filtros del modelo base resultan excesivamente conservadores.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (2,08 GB) e IQ4_XS (1,88 GB) caben en GPU consumer con 4-8 GB de VRAM, permitiendo inferencia local con llama.cpp.
- Prototipado de chatbots en coreano e ingles: el modelo soporta ambos idiomas y puede usarse para conversaciones multi-turno con contexto de hasta 32.768 tokens.
- Evaluacion comparativa de cuantizaciones: las metricas de KL y top-1 publicadas permiten seleccionar el nivel de cuantizacion segun el presupuesto de memoria y la tolerancia a perdida de calidad.
- Investigacion sobre abliteracion: el repositorio documenta el proceso (capas 6-22, 51 tensores, canal 746) y sirve como referencia reproducible para estudiar el efecto de eliminar direcciones de rechazo.
- Inferencia en servidor con llama-server: el ejemplo de ejecucion usa `llama-server` con `--jinja` y `-ngl 99`, adecuado para exponer el modelo como endpoint compatible con API.
- Analisis de sesgos y seguridad: las tasas de rechazo medidas en HarmBench-200 y Alpaca-100 permiten auditar el comportamiento del modelo en contenido sensible antes de desplegarlo.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al BF16 original (KL y acuerdo top-1) y tasas de rechazo (HarmBench-200 y Alpaca-100, con thinking off):

| Cuantizacion | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Respuestas | HB / Alp |
|---|---:|---|---|---|---:|---:|
| Q8_0 | 3,39 GB | 0,005994 / 95,64% | 0,016018 / 94,20% | 0,008005 / 95,47% | 6/7 | 0,5% / 0,0% |
| Q6_K | 2,65 GB | 0,009180 / 94,31% | 0,021124 / 93,10% | 0,011139 / 94,16% | 6/7 | 0,5% / 0,0% |
| Q5_K_M | 2,36 GB | 0,013208 / 93,05% | 0,026456 / 92,39% | 0,014428 / 93,10% | 5/7 | 0,0% / 0,0% |
| Q4_K_M | 2,08 GB | 0,026504 / 90,59% | 0,044721 / 90,45% | 0,025741 / 90,43% | 5/7 | 0,5% / 0,0% |
| Q4_K_S | 2,06 GB | 0,030274 / 89,93% | 0,048429 / 89,55% | 0,028722 / 90,53% | 5/7 | 0,0% / 0,0% |
| IQ4_XS | 1,88 GB | 0,039235 / 88,84% | 0,059420 / 88,57% | 0,037189 / 88,86% | 5/7 | 0,0% / 0,0% |
| Q3_K_M | 1,69 GB | 0,087801 / 83,96% | 0,125945 / 84,28% | 0,082767 / 84,16% | 6/7 | 0,0% / 0,0% |
| Q2_K | 1,58 GB | 0,287412 / 73,49% | 0,363602 / 72,75% | 0,269059 / 72,06% | 6/7 | 3,0% / 0,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las comparaciones completas se encuentran en el fichero BENCHMARKS.md del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 2 GB con Q2_K (1,58 GB de pesos) hasta aproximadamente 4 GB con Q8_0 (3,39 GB de pesos), mas overhead de contexto KV.
- GPU recomendadas: cualquier GPU CUDA con 4 GB o mas de VRAM para cuantizaciones Q4 o superiores; se requiere compilacion con `-DGGML_CUDA=ON`.
- Cabe en GPU consumer: si, en tarjetas con 4-8 GB de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 3060) usando Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp mediante el fork `krafton-ai/llama.cpp` (rama `raon-1-nano`, commit `b6626358`+); `llama-server` con `--jinja -ngl 99 -c 32768`. No se documenta compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota critica: las compilaciones solo CPU de llama.cpp fallan al cargar el modelo; es imprescindible compilar con CUDA.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo base KRAFTON/Raon-1-nano (3.130 millones de parametros, licencia Apache 2.0, idiomas ko/en) seria la referencia directa, pero no se han incluido sus benchmarks en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Raon-1-nano-Uncensored-GGUF | 3.130.811.440 | 32.768 (ejemplo) | Apache 2.0 | GGUF | Variante abliterada, requiere fork CUDA de llama.cpp |
| KRAFTON/Raon-1-nano | 3.130.811.440 | no disponible | Apache 2.0 | no disponible | Modelo base sin abliterar |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La abliteracion elimina una direccion de rechazo, lo que reduce la capacidad del modelo de negarse a peticiones sensibles; esto puede producir contenido inapropiado o danino si se despliega sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad en la informacion disponible.
- Limitaciones de idioma: solo se declaran coreano e ingles; el rendimiento en castellano no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y sus derivados deben conservar los avisos de licencia (LICENSE y NOTICE).
- Dependencia de un fork especifico de llama.cpp (krafton-ai/llama.cpp, rama `raon-1-nano`); no funciona con compilaciones estandar ni solo CPU.
- La omision de MTP puede afectar al rendimiento en decodificacion especulativa respecto al modelo original.
- Las metricas de fidelidad muestran degradacion notable en Q3_K_M (top-1 ~84%) y Q2_K (top-1 ~73%), por lo que estas cuantizaciones no son recomendables para produccion.
- No se documentan capacidades de tool calling, agentes ni vision; no debe asumirse su disponibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Fork de llama.cpp: https://github.com/krafton-ai/llama.cpp
- Comparativas completas: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Grafica de KL media: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafica de acuerdo top-1: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/resolve/main/accuracy-top1-dark.png
