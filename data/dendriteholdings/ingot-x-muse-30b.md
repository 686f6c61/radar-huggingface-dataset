# dendriteholdings/Ingot-X-Muse-30B

## Resumen

Ingot-X-Muse-30B es una cuantización en GGUF del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por dendriteholdings como espejo de la submission ganadora del minero 5GEz4kfTVCPzcBXvo8YnkotCcAUUKQ3vjtUqcB5iy4W4sukA (uid 145) en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que más se le aproxima.

El objetivo del subnet es la fidelidad de cuantización medida como divergencia KL por token de respuesta frente al profesor en BF16: la copia ganadora obtiene KL 0,01704, frente a 0,01745 del modelo que desplazó. No es un modelo entrenado desde cero, sino un artefacto de compresión que conserva el comportamiento del profesor.

Es relevante ahora por dos motivos prácticos: por un lado, demuestra un esquema descentralizado de evaluación de cuantizaciones basado en KL; por otro, el GGUF tiene 27,85 mil millones de parámetros en 10,8 GB, lo que lo hace desplegable en GPU de consumo. La contrapartida es que exige un fork específico de llama.cpp y no funciona con builds estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada del modelo base Muse-Glimmer-1.5-30B; no se detalla en la información) |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado (esquema no especificado; repo de 10,8 GB para ~27,85B de parámetros) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (layout y tokenizador de dendriteholdings/Ingot-genesis-Muse-30B-11GB) |

## Arquitectura y entrenamiento

No se documenta en la información disponible la arquitectura interna del modelo base meta-models/Muse-Glimmer-1.5-30B. Lo que sí consta es el proceso de obtención del artefacto: un minero del subnet Ingot de Bittensor cuantizó un modelo profesor fijo y subió los pesos; el validador evaluó la fidelidad comparando, por cada token de respuesta, la distribución de siguiente token del candidato frente a la del profesor en BF16, con KL(teacher ‖ model) agregada por dominios ponderados según su peso en las muestras.

No hay datos sobre tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones de atención. Las etiquetas del repo indican relación de cuantización respecto al base_model, sin indicar qué método (GPTQ, AWQ, IMAD, quantización propia de Ingot, etc.). Los pesos son la subida del minero sin modificación, según la model card.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Comportamiento heredado del modelo base Muse-Glimmer-1.5-30B; el resto de capacidades específicas del profesor no se detallan en la información disponible.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Evaluación basada en fidelidad a la distribución de tokens del profesor, con divergencia KL de 0,01704 en la eval ganadora.
- No se especifica soporte de tool calling, agentes, visión, audio ni modo de razonamiento (etiquetas think) en la información disponible.

## Casos de uso

- Despliegue de bajo coste de un modelo de ~27,85B en 10,8 GB: para entornos donde el modelo base en BF16 no cabe y se acepta una aproximación numérica calibrada mediante KL frente al profesor.
- Servir endpoints compatibles: el tag endpoints_compatible permite integrarlo en rutas de inferencia ya existentes, con un servidor llama-server del fork de Dendrite.
- Replicación de experimentos de cuantización: útil para investigadores que quieran reproducir el pipeline de evaluación de Ingot (KL por token por dominio) y comparar métricas.
- Evaluación comparada de cuantizaciones: el par KL 0,01704 frente a 0,01745 permite ilustrar cómo diferencias pequeñas en fidelidad separan copias en un ranking de subnet.
- Prototipado conversacional en local con GPU única: el tamaño reducido del archivo permite iterar sobre prompts conversacionales sin infraestructura de servidor dedicada.
- Análisis de integración en pipelines llama.cpp personalizados: el modelo sirve como banco de pruebas para validar builds del fork (commit 40e2018) en entornos de CI.
- Estudio del diseño de subnets de Bittensor: como muestra del mecanismo de adjudicación por KL y ponderación por dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica documentada es la divergencia KL frente al profesor:

| Metrica | Este modelo | Modelo que desplazo |
|---|---|---|
| KL(teacher \|\| model), misma eval de dominios ponderados | 0,01704 | 0,01745 |

No hay MMLU, HumanEval, GSM8K ni equivalentes.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 10,8 GB, por lo que la inferencia requiere ~11-12 GB de VRAM si se cargan todas las capas en GPU (-ngl 99); parcialmente en CPU permite más margen.
- GPU recomendadas: RTX 3090 / RTX 4090 (24 GB) permiten carga completa; tarjetas de 12-16 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB) pueden funcionar con offload parcial o cuantización adicional; A100/H100 solo si se busca throughput alto, dado que el modelo cabe sobradamente.
- Cabe en GPU de consumo: sí, con 12 GB o más de VRAM en carga completa.
- Despliegue: llama-server del fork DendriteLabs/llama.cpp en el commit 40e2018. No funciona con llama.cpp estándar. El build de referencia se compila con -DGGML_CUDA=ON y se lanza con `-ngl 99 -fa on --jinja`. No consta soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Metricas |
|---|---|---|---|---|---|
| Ingot-X-Muse-30B | 27,85B | No disponible | No disponible | GGUF / llama.cpp fork Dendrite | KL 0,01704 |
| dendriteholdings/Ingot-genesis-Muse-30B-11GB | No disponible | No disponible | No disponible | GGUF (~11 GB) | No disponible |
| Rival desplazado en la eval de Ingot | No disponible | No disponible | No disponible | No disponible | KL 0,01745 |
| meta-models/Muse-Glimmer-1.5-30B (profesor) | ~30B | No disponible | No disponible | No disponible | Referencia BF16 |

No hay datos suficientes para comparar con modelos de cuantización generalistas (Q4_K_M, AWQ o GPTQ de la misma familia), así que no se incluyen.

## Limitaciones y advertencias

- La evaluación se limita a la divergencia KL frente al profesor en los dominios y muestras de la eval de Ingot; no hay validación en tareas downstream publicada ni cobertura de idiomas distinta a la del profesor.
- El modelo no es una cuantización universal: el layout y tokenizador exigen el fork de DendriteLabs/llama.cpp en el commit 40e2018. Otras builds de llama.cpp, y otros runtimes, no lo ejecutarán.
- Licencia no declarada: no se puede asumir uso comercial libre. Es un riesgo legal relevante dado que los pesos derivan de un modelo base ajeno (meta-models/Muse-Glimmer-1.5-30B) y no hay texto de licencia en el repo.
- Repo recién creado (2026-12-31), con 0 descargas y 0 likes; no hay evidencia de comunidad ni de mantenimiento.
- Riesgo de alucinación no medido: el KL bajo mide proximidad estadística al profesor, no corrección factual.
- Sesgos: heredados del profesor, no caracterizados.
- Longitud de contexto e idiomas: no disponibles, por lo que no se recomienda en tareas que exijan ventanas largas o multilingüismo sin validación previa.
- La única señal de calidad es una comparación frente a otra submission anónima; no hay comparaciones con cuantizaciones estándar del mismo modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-X-Muse-30B
- Modelo de referencia de layout: https://huggingface.co/dendriteholdings/Ingot-genesis-Muse-30B-11GB
- Modelo base: meta-models/Muse-Glimmer-1.5-30B
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit de referencia: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Subnet Ingot (Bittensor): no disponible (sin URL en la información proporcionada)
