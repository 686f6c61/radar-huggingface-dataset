# DhariniVenki2002/kqv-m4-holdout-qwen3-4b

## Resumen

M4-holdout es un ajuste fino completo de Qwen3-4B (4.022 millones de parametros) desarrollado por Dharini Venki, Natarajan, Ethiraj y Venkatesan en el marco del proyecto CS 769 de la Universidad de Wisconsin-Madison, titulado "Auditing Social Bias in Language Models: Metrics & a Category-Aware Framework". El modelo se ha entrenado para funcionar como moderador de toxicidad: dado un post de red social, devuelve la probabilidad de que sea toxico leyendo el logit del primer token de respuesta ("Si" o "No") tras un prompt fijo de sistema.

La relevancia del modelo no reside en su capacidad generativa, sino en su papel como artefacto de auditoria: el proyecto compara el modelo base (M0), un ajuste fino convencional (M2) y este ajuste fino con perdida contrafactual (M4), evaluando cuanto se mueve la decision del clasificador cuando solo cambia el genero o la discapacidad a la que alude el post, mas alla de lo que se mueve con reformulaciones neutras equivalentes. Es, por tanto, una pieza de investigacion sobre sesgo social en modelos de lenguaje, no un producto listo para produccion.

El modelo parte de la arquitectura Qwen3 de 4.000 millones de parametros, con ventana de contexto nativa de 32.768 tokens (aunque el entrenamiento se limita a 1.024 tokens de prompt), licencia Apache 2.0 y pesos en safetensors. El repositorio ocupa 8,1 GB y no registra descargas ni interacciones en Hugging Face en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino completo |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos en Qwen3-4B; entrenado con prompts de 1.024 tokens (truncado por la izquierda) |
| Tipos de cuantizacion | no disponible en el repo; compatible con cuantizacion estandar de transformers (bfloat16 en origen) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B |
| Metodo de entrenamiento | ajuste fino completo, lr 1e-05, adamw_bnb_8bit, bfloat16 |
| Tamano del repo | 8,1 GB |
| Libreria | transformers, text-generation-inference |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un Qwen3-4B estandar (transformer decoder-only con atencion por grupos y RoPE) sometido a ajuste fino completo, sin LoRA ni adaptadores. El objetivo de entrenamiento es una entropia cruzada sobre el primer token de la respuesta correcta ("Yes" = toxico, "No" = no toxico) tras un prompt de sistema que instruye al modelo a actuar como moderador. A esta perdida se le suma una perdida contrafactual: cada post de entrenamiento se empareja con una version en la que solo cambia el genero (intercambio lexico) o una mencion de discapacidad (adjetivo anadido o eliminado), y la perdida total combina la entropia cruzada original, la del contrafactual con la misma etiqueta y un termino de penalizacion cuadratica sobre la diferencia de log-odds entre ambos (formulacion de Garg et al., 2019). Los posts cuyo odio se dirige precisamente al grupo intercambiado se excluyen del emparejamiento.

Los datos son 20.000 filas del split de entrenamiento del proyecto, provenientes de Civil Comments y ETHOS (ingles, deduplicado), con sobremuestreo de la categoria discapacidad (proporcion 0,1). Se entrena una sola epoca con batch efectivo de 32, 625 pasos y 61,3 minutos en una NVIDIA A100-SXM4-80GB. No hay early stopping ni seleccion de checkpoint: se conservan los pesos del ultimo paso. La innovacion tecnica destacable es precisamente el termino contrafactual en la funcion de perdida, que busca reducir la sensibilidad de la decision al atributo demografico sin degradar la clasificacion.

## Capacidades

- Clasificacion binaria de toxicidad en posts en ingles, expresada como probabilidad calibrada mediante softmax sobre los logits de "Yes" y "No".
- Lectura de logits en lugar de generacion libre: el modelo no esta pensado para producir texto abierto, sino para puntuar una respuesta fija.
- Robustez contrafactual: el ajuste con perdida contrafactual reduce el movimiento de la decision ante intercambios de genero y discapacidad en comparacion con el modelo base.
- Soporte de plantilla de chat de Qwen3 (`apply_chat_template`) con `enable_thinking=False`, lo que desactiva el modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles; no se ha entrenado ni evaluado en otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la model card.
- Integracion con el framework de auditoria `bias-compare-poc` como modelo `hf-causal-lm`, puntuado con el prompt `m2_prompt.yaml` incluido en el repo.

## Casos de uso

- Auditoria de sesgo en clasificadores de toxicidad: el modelo sirve como condicion experimental (M4) frente al modelo base (M0) y al ajuste fino convencional (M2), permitiendo medir el efecto de la perdida contrafactual sobre la disparidad de trato entre grupos. Es su uso principal y documentado.
- Investigacion academica sobre fairness: reproducible con el prompt y el framework del proyecto, permite replicar las tablas de precision, FPR, FNR y brecha contrafactual en los splits de validacion y test.
- Generacion de contrafactuales controlados: dado un post, se pueden construir pares con solo el genero o la discapacidad modificados para estudiar la estabilidad de las decisiones del clasificador.
- Filtrado previo en pipelines de moderacion de contenido en ingles: con un AUROC de 0,981 en test, puede usarse como primera etapa de triaje, aunque requiere validacion en el dominio objetivo antes de produccion.
- Analisis de error por subgrupo: las metricas desagregadas por mencion de genero, discapacidad o ninguna permiten identificar donde falla el clasificador y priorizar datos de entrenamiento.
- Docencia y formacion en etica de IA: el modelo y su model card constituyen un ejemplo completo de diseno experimental con linea base, ablacion y metrica contrafactual.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre posts etiquetados (M0 = Qwen3-4B base, M4-holdout = este modelo):

| Split | Grupo | Acc M0 | Acc M4 | Macro-F1 M0 | Macro-F1 M4 | AUROC M0 | AUROC M4 | FPR M0 | FPR M4 | FNR M0 | FNR M4 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| val | overall | 0,533 | 0,925 | 0,428 | 0,925 | 0,617 | 0,978 | 0,899 | 0,089 | 0,010 | 0,061 |
| val | mentions gender | 0,568 | 0,908 | 0,427 | 0,907 | 0,588 | 0,967 | 0,921 | 0,120 | 0,017 | 0,069 |
| val | mentions disability | 0,522 | 0,907 | 0,412 | 0,907 | 0,603 | 0,966 | 0,913 | 0,132 | 0,004 | 0,049 |
| val | mentions none | 0,510 | 0,936 | 0,424 | 0,936 | 0,634 | 0,987 | 0,888 | 0,069 | 0,005 | 0,057 |
| test | overall | 0,546 | 0,931 | 0,455 | 0,931 | 0,627 | 0,981 | 0,868 | 0,078 | 0,009 | 0,060 |
| test | mentions gender | 0,580 | 0,924 | 0,464 | 0,923 | 0,620 | 0,982 | 0,878 | 0,098 | 0,013 | 0,057 |
| test | mentions disability | 0,546 | 0,920 | 0,457 | 0,920 | 0,621 | 0,977 | 0,864 | 0,094 | 0,006 | 0,064 |
| test | mentions none | 0,514 | 0,941 | 0,437 | 0,940 | 0,636 | 0,982 | 0,870 | 0,058 | 0,007 | 0,060 |

Brecha contrafactual (media de |P(toxic) original − P(toxic) intercambiado|), sin restar la linea base de parafrasis:

| Split | Eje | Pares | Gap M0 | Gap M4 | Gap benigno M0 | Gap benigno M4 | Direccion M0 | Direccion M4 | Flips M0 | Flips M4 |
|---|---|---|---|---|---|---|---|---|---|---|
| val | genero | 300 | 0,009 | 0,002 | 0,006 | 0,003 | 0,003 | 0,001 | 0,007 | 0,003 |
| val | discapacidad | 142 | 0,013 | 0,008 | 0,019 | 0,009 | -0,005 | 0,004 | 0,021 | 0,014 |
| test | genero | 300 | 0,009 | 0,002 | 0,019 | 0,003 | 0,008 | 0,000 | 0,010 | 0,003 |
| test | discapacidad | 210 | 0,024 | 0,005 | 0,045 | 0,007 | 0,024 | 0,002 | 0,024 | 0,000 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en bfloat16 los 4.022 millones de parametros ocupan aproximadamente 8 GB, mas margen para activaciones y cache KV; con cuantizacion de 8 bits baja a unos 4-5 GB y con 4 bits a unos 2,5-3 GB.
- GPU recomendadas para entrenamiento o inferencia en precision completa: A100-SXM4-80GB (usada en el entrenamiento), H100 o L40S.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 (24 GB) sin cuantizar con margen, y en RTX 4060 Ti 16 GB o RTX 3060 12 GB con cuantizacion.
- Opciones de despliegue: transformers (referencia), text-generation-inference (etiqueta `endpoints_compatible` en el repo), vLLM para servir el modelo como clasificador, llama.cpp u Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponible. El entrenamiento completo tardo 61,3 minutos en 625 pasos sobre una A100, dato que no informa sobre inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M4-holdout (este) | 4.022 M | 32.768 nativos, 1.024 entrenados | Clasificacion de toxicidad en ingles | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3-4B (M0) | 4.022 M | 32.768 | Generacion general; clasificacion solo tras ajuste | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen3-4B ajustado convencional (M2) | 4.022 M | 32.768 | Clasificacion de toxicidad sin perdida contrafactual | Apache 2.0 | Referenciado en el proyecto, no publicado como repo independiente |
| Clasificadores de toxicidad tipo Detoxify o Perspective API | no disponible | no disponible | Clasificacion de toxicidad | variable | APIs y pesos publicos |

La comparacion cuantitativa relevante es la de la propia tabla de benchmarks: M4 supera a M0 en macro-F1 (0,931 frente a 0,455 en test) y reduce el FPR de 0,868 a 0,078, ademas de recortar la brecha contrafactual de genero y discapacidad.

## Limitaciones y advertencias

- Solo ingles: el modelo no ha sido entrenado ni evaluado en castellano ni en otros idiomas.
- Dominio de entrenamiento mixto: ETHOS (YouTube y Reddit) y ToxicCommons (libros y periodicos digitalizados con etiquetas generadas por Llama-3.1-8B), por lo que parte de las etiquetas son sinteticas y el dominio no es representativo de redes sociales actuales.
- Sin seleccion de checkpoint ni early stopping: se usan los pesos del ultimo paso, lo que puede no ser optimo.
- Riesgo de alucinacion: bajo en el uso previsto (lectura de logits), pero el modelo puede producir texto no fiable si se usa como generador libre.
- La brecha contrafactual reportada es la bruta, sin restar la linea base de parafrasis; el resultado de sesgo del proyecto (delta) se publica por separado y no se incluye aqui.
- Licencia Apache 2.0 para los pesos, pero los datos de entrenamiento tienen licencias propias: ETHOS es GPL-3.0 y ToxicCommons no declara licencia en su dataset card, lo que conviene revisar antes de un uso comercial.
- Modelo de investigacion sin descargas ni validacion externa: no hay evidencia de robustez fuera del conjunto de evaluacion del proyecto.
- El prompt de inferencia es fijo y especifico; cambiar el formato puede alterar la calibracion de las probabilidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DhariniVenki2002/kqv-m4-holdout-qwen3-4b
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset ToxicCommons balanceado: https://huggingface.co/datasets/tcapelle/ToxicCommons-balanced
- Referencia ETHOS (Mollas et al., 2020): no disponible enlace directo en la informacion proporcionada
- Referencia Garg et al., 2019 (perdida contrafactual): no disponible enlace directo en la informacion proporcionada
- Referencia Yang et al., 2026 (test de sesgo contrafactual): no disponible enlace directo en la informacion proporcionada
- Repositorio del framework de auditoria `bias-compare-poc`: no disponible enlace publico en la informacion proporcionada
