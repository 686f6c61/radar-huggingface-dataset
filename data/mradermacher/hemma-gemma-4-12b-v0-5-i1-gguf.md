# mradermacher/hemma-gemma-4-12b-v0.5-i1-GGUF

## Resumen

hemma-gemma-4-12b-v0.5-i1-GGUF es una cuantizacion GGUF del modelo hemma-gemma-4-12b-v0.5, desarrollado originalmente por RenaissanceLabsEU y cuantizado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 11.900 millones de parametros construido sobre la base de Gemma 4, afinado mediante tecnicas de RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO (Group Relative Policy Optimization), segun indican las etiquetas de la model card. El modelo esta orientado a los idiomas sueco (sv) e ingles (en), con enfasis en el contexto sueco ("hemma", "swedish", "naiss" en las etiquetas).

Esta publicacion concreta es una version cuantizada con imatrix (i1) que ofrece un amplio abanico de niveles de cuantizacion, desde IQ1_S (3,1 GB) hasta Q6_K (9,9 GB). El objetivo es permitir el despliegue del modelo en hardware de consumo mediante llama.cpp y formatos GGUF, reduciendo el peso original en safetensors (140,4 GB en el repositorio, incluyendo todas las variantes) a ficheros manejables en GPU de consumo. La model card indica que el modelo base es de vision, y que los ficheros mmproj (proyector multimodal) se alojan en el repositorio estatico hermano.

La relevancia de esta ficha radica en que permite a desarrolladores e investigadores evaluar rapidamente un modelo afinado para sueco e ingles, con licencia Gemma y disponible en multiples cuantizaciones listas para produccion local. No obstante, la informacion publica sobre arquitectura detallada, contexto y benchmarks es muy limitada, por lo que muchos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4, transformer; detalles no publicados en la informacion) |
| Parametros totales | 11.907.350.576 (11,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | sueco (sv) e ingles (en) |
| Licencia | gemma |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Por las etiquetas y el nombre, se trata de un modelo derivado de Gemma 4 con 11,9 mil millones de parametros, afinado mediante RLVR y GRPO. RLVR (Reinforcement Learning with Verifiable Rewards) implica entrenamiento por refuerzo con recompensas verificables, habitualmente aplicado a tareas de razonamiento matematico y codigo; GRPO es una variante de optimizacion de politica relativa a grupos que reduce la necesidad de un modelo critico separado. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales.

La innovacion tecnica destacable de esta publicacion es el uso de cuantizacion con imatrix (importance matrix), que mejora la calidad de las cuantizaciones de baja precision respecto a las cuantizaciones estaticas. El autor indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar. La model card menciona que el modelo base es de vision, y que los ficheros mmproj se encuentran en el repositorio estatico (hemma-gemma-4-12b-v0.5-GGUF), no en este repositorio i1.

## Capacidades

- Generacion de texto conversacional en sueco e ingles.
- Razonamiento potenciado por entrenamiento RLVR/GRPO (orientado a tareas verificables como matematicas o codigo, segun la tecnica empleada).
- Capacidad de vision: la model card indica que el modelo base es de vision, con ficheros mmproj disponibles en el repositorio estatico.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas a sueco e ingles segun la model card.
- Modo thinking o etiquetas think: no disponible en la informacion.

## Casos de uso

- Asistencia conversacional en sueco: el modelo esta afinado especificamente para sueco e ingles, por lo que es adecuado para chatbots de atencion al cliente en mercados nordicos, con la ventaja de un vocabulario y estilo nativos frente a modelos genericos.
- Generacion de texto y resumenes en sueco: redaccion de informes, resumenes de documentos y contenido editorial en sueco, aprovechando el afinado especifico del modelo frente a modelos multilingues generales.
- Razonamiento matematico y logico: gracias al entrenamiento RLVR/GRPO, puede emplearse en tareas de resolucion de problemas verificables, como tutoria de matematicas o generacion de ejercicios con solucion.
- Procesamiento de documentos con vision: al ser un modelo de vision (con mmproj en el repositorio estatico), puede emplearse en extraccion de informacion de imagenes y documentos escaneados, siempre que se use la variante con proyector multimodal.
- Despliegue local en hardware de consumo: las cuantizaciones i1-Q4_K_M (7,5 GB) e i1-Q4_K_S (7,1 GB) permiten ejecutar el modelo en GPU de consumo con 8-12 GB de VRAM mediante llama.cpp, ideal para prototipado y entornos con requisitos de privacidad.
- Investigacion sobre RLVR/GRPO: el modelo sirve como caso de estudio de afinado por refuerzo con recompensas verificables en un modelo de 12 B, util para reproducir experimentos o comparar con otros afinados.
- Fine-tuning posterior: al estar disponible en GGUF y en safetensors (modelo base), puede usarse como punto de partida para tareas especificas en sueco, aunque el fine-tuning sobre GGUF no es directo y requeriria el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: i1-IQ1_S ~3,1 GB; i1-IQ2_M ~4,5 GB; i1-IQ3_S ~5,6 GB; i1-Q4_K_S ~7,1 GB; i1-Q4_K_M ~7,5 GB; i1-Q5_K_M ~8,6 GB; i1-Q6_K ~9,9 GB (tamanos de fichero, la VRAM real requiere margen adicional para contexto y cache KV).
- GPU recomendadas: para Q4_K_M, una RTX 3060 de 12 GB o RTX 4070 de 12 GB es suficiente; para Q6_K, una RTX 4080/4090 de 16-24 GB; para cuantizaciones altas con contexto largo, A100 o H100 no son necesarias dado el tamano, pero ofrecen mayor throughput.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones (desde IQ1_S en GPUs de 4 GB hasta Q6_K en GPUs de 12-16 GB).
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede servirse con vLLM o TGI si se dispone de los pesos safetensors.
- Latencia y throughput estimados: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hemma-gemma-4-12b-v0.5-i1-GGUF | 11,9 B | no disponible | gemma | GGUF | Afinado RLVR/GRPO para sueco e ingles; vision |
| Gemma 4 12B (base) | ~12 B | no disponible | gemma | safetensors/GGUF | Modelo base sin afinado especifico para sueco |
| Qwen3-30B-A3B | 30 B (3 B activos) | no disponible | no disponible | GGUF | Alternativa MoE de mayor tamano; no especifico para sueco |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion; al derivar de Gemma 4 y entrenarse con RLVR/GRPO, puede heredar sesgos del corpus base y del dataset de recompensas.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad en la informacion.
- Limitaciones de contexto o idioma: el modelo esta orientado a sueco e ingles; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea inferior.
- Restricciones de licencia: licencia Gemma, que impone condiciones de uso (terminos de uso de Gemma de Google); es necesario revisar los terminos para uso comercial.
- Caveats para produccion: las cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad segun las propias notas del autor; se recomienda Q4_K_M o superior para produccion. La informacion sobre contexto, tool calling y benchmarks es inexistente, lo que dificulta la validacion en produccion. Los ficheros mmproj para vision estan en el repositorio estatico, no en este.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/hemma-gemma-4-12b-v0.5-i1-GGUF
- Modelo base: https://huggingface.co/RenaissanceLabsEU/hemma-gemma-4-12b-v0.5
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/hemma-gemma-4-12b-v0.5-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#hemma-gemma-4-12b-v0.5-i1-GGUF
- Solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub del autor: https://github.com/mradermacher
