# mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-i1-GGUF

## Resumen

mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base sss22213/Qwen4-35B-A3B-Heretic-NoRefusal. Se trata, por tanto, de un artefacto de distribucion (pesos cuantizados para inferencia local) y no de un modelo entrenado desde cero por el autor del repositorio. El nombre sugiere una variante de la familia Qwen4 con arquitectura MoE (35B totales, 3B activos) y un ajuste orientado a eliminar rechazos ("Heretic-NoRefusal"), aunque la model card no aporta documentacion tecnica sobre dicho ajuste.

El repositorio incluye un conjunto amplio de cuantizaciones (desde IQ1_S hasta Q6_K, pasando por Q2_K, Q3_K, Q4_K, Q5_K, IQ4_XS, etc.), generadas con el metodo de imatrix/weighted quants, lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta servidores. El dato de parametros reportado en safetensors (56.376.690.560) no coincide con el "35B-A3B" del nombre, lo que conviene tener en cuenta al dimensionar hardware.

La relevancia de esta ficha es practica: permite a desarrolladores evaluar rapidamente si esta distribucion GGUF encaja en su infraestructura. No obstante, la ausencia de licencia declarada, de idiomas soportados, de benchmarks y de model card detallada limita seriamente su uso en produccion sin una verificacion adicional por parte del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere transformer MoE, sin confirmar) |
| Parametros totales | 56.376.690.560 (safetensors); el nombre indica 35B-A3B |
| Parametros activos | 3B segun el nombre (no confirmado en model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, Q4_1, IQ3_XS, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); origen en safetensors |
| Tamano del repo | 89,3 GB |
| Metodo de cuantizacion | imatrix / weighted quants (quantize_version 2) |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura del modelo base. El identificador "35B-A3B" es consistente con un transformer de mezcla de expertos (MoE) con aproximadamente 35 mil millones de parametros totales y 3 mil millones activos por token, pero este dato no aparece confirmado en la documentacion disponible. El recuento real de parametros en safetensors (56,38B) contradice el "35B" del nombre, por lo que la cifra de parametros debe tratarse con cautela.

Respecto al entrenamiento, la model card no documenta el numero de tokens, la composicion del dataset, ni si hubo etapas de RLHF, DPO o similar. El sufijo "Heretic-NoRefusal" sugiere un ajuste de fine-tuning orientado a reducir comportamientos de rechazo, pero no se especifica metodologia, datos ni evaluacion. La unica informacion tecnica verificable es el proceso de cuantizacion: cuantizaciones ponderadas con imatrix, version 2 del formato de cuantizacion, a partir del modelo sss22213/Qwen4-35B-A3B-Heretic-NoRefusal.

## Capacidades

- Generacion de texto conversacional (tag "conversational" en el repositorio).
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que facilita su despliegue mediante APIs compatibles con el formato de Hugging Face.
- Cuantizaciones disponibles en un rango muy amplio (IQ1_S a Q6_K), lo que permite ajustar calidad frente a memoria.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o vision: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible.
- Capacidades especiales (thinking mode, audio, etc.): no disponibles.

## Casos de uso

- Inferencia local en GPU de consumo: las cuantizaciones Q2_K, IQ3_XS o Q4_K_S permiten ejecutar el modelo en GPUs con 8-16 GB de VRAM mediante llama.cpp u Ollama, util para prototipado y pruebas offline.
- Despliegue en servidor con vLLM o TGI: las cuantizaciones Q5_K_M o Q6_K, si el backend las soporta, permiten servir el modelo con mayor fidelidad en GPUs A100/H100 para entornos de investigacion.
- Chat conversacional sin rechazos: el ajuste "NoRefusal" puede interesar a equipos que investigan comportamiento de modelos ante peticiones sensibles, siempre que se apliquen las salvaguardas externas adecuadas.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes del mismo modelo, lo que permite medir el impacto de la cuantizacion en calidad y latencia sobre una misma tarea.
- Fine-tuning posterior o destilacion: partir de una cuantizacion intermedia (Q4_K_M) para experimentos de investigacion en entornos con recursos limitados.
- Pruebas de integracion con endpoints compatibles: el tag "endpoints_compatible" facilita montar un servicio HTTP de pruebas para validar pipelines de aplicaciones antes de migrar a pesos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. IQ1_S/IQ2_XXS pueden caber en torno a 8-12 GB; Q4_K_M en torno a 20-24 GB; Q6_K supera los 30 GB. Estas cifras son estimaciones a partir del tamano del repo (89,3 GB para todas las variantes) y deben validarse con la ficha de cada archivo GGUF.
- GPU recomendadas: RTX 3060/4060 Ti (16 GB) para cuantizaciones bajas; RTX 4090 (24 GB) para Q4_K_M; A100 40/80 GB o H100 para Q5_K_M y Q6_K.
- Cabe en GPU de consumo: si, en cuantizaciones IQ1-IQ4 segun VRAM disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y backends compatibles con GGUF. vLLM y TGI requieren verificar soporte de GGUF en la version concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables con datos verificables de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido. Verificar antes de cualquier despliegue en produccion.
- Idiomas no declarados: no se puede garantizar calidad en castellano ni en otros idiomas.
- Discrepancia de parametros: el nombre indica 35B-A3B pero safetensors reporta 56,38B; conviene validar el modelo base antes de dimensionar infraestructura.
- Model card practicamente vacia: sin informacion sobre arquitectura, entrenamiento, contexto o evaluacion.
- El ajuste "NoRefusal" implica un riesgo elevado de generar contenido que otros modelos rechazarian; requiere moderacion externa en cualquier aplicacion expuesta a usuarios.
- Riesgo de alucinacion no cuantificado: sin benchmarks ni evaluaciones publicadas.
- Cuantizaciones muy agresivas (IQ1, IQ2) degradan notablemente la calidad; no recomendadas para produccion.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: sin validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-i1-GGUF
- Modelo base: https://huggingface.co/sss22213/Qwen4-35B-A3B-Heretic-NoRefusal
