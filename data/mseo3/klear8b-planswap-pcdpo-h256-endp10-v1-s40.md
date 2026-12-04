# mseo3/klear8b-planswap-pcdpo-h256-endp10-v1-s40

## Resumen

klear8b-planswap-pcdpo-h256-endp10-v1-s40 es un ajuste fino por DPO de contraste de planes (plan-contrast DPO, abreviado pcdpo) sobre el modelo base mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, que a su vez deriva de la familia Qwen3. Lo desarrolla el usuario mseo3 y su propósito es alinear la generación del cuerpo de la respuesta condicionada al plan que la precede: el entrenamiento premia el mismo cuerpo verificado por un juez cuando aparece bajo el plan correcto y lo penaliza cuando aparece bajo un plan de contraste.

El modelo tiene 8.190.735.360 parámetros (8,19 mil millones) en precisión bf16, con un repositorio de 16,4 GB en formato safetensors. Se trata de un experimento de investigación centrado en la consistencia plan-respuesta, no de un modelo generalista con benchmarks publicados. El checkpoint corresponde al paso 40 de un entrenamiento DPO con beta 2,0, learning rate constante de 1e-6 y 5.427 pares de preferencia construidos a partir de datos privados.

Su relevancia es metodológica: documenta con detalle un pipeline de DPO aplicado a la estructura de planes (loss restringida a los primeros 256 tokens del cuerpo tras la cabecera del plan) y publica los pesos exactos en bf16 junto con un manifiesto MD5. Es útil para quien investigue alineación condicionada a estructura, no como sustituto de un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, según tag del repo) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16 exacto, fusionado desde FSDP) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen3 con 8,19 mil millones de parámetros, según el tag `qwen3` del repositorio. El checkpoint es el resultado de un ajuste DPO de contraste de planes sobre el modelo base indicado, que a su vez proviene de una cadena de ajustes SFT y de formato de plan del mismo autor. No se detalla en la información disponible la composición del corpus original de preentrenamiento ni el número de tokens.

El entrenamiento DPO usa 5.427 pares construidos a partir del dataset privado plan_swap_points_v1: para cada par, el cuerpo de respuesta verificado por un juez se etiqueta como elegido cuando sigue al plan correcto y como rechazado cuando sigue a un plan de contraste. La loss se restringe a los primeros 256 tokens del cuerpo tras la cabecera del plan, con normalización por media (`plan_dpo_norm=mean`), tokens de respuesta (`plan_dpo_tokens=response`), beta 2,0, learning rate constante de 1e-6, KL desactivada y 32 pares por paso. Una época equivale a 169 pasos y este checkpoint es el paso 40. El entrenamiento se ejecutó en 4 GPU H200 (brewster) con el código mopdRL (commit 8d0c8da5, script train_plan_format_grpo.sh con replay de agente de respuesta fija), y los pesos se fusionaron de FSDP a Hugging Face mediante verl.model_merger en CPU, en bf16 exacto. El repositorio incluye un MANIFEST.md5 con el md5 de cada fichero.

## Capacidades

- Generación de texto condicionada a un plan previo, con énfasis en mantener la coherencia entre la cabecera del plan y el cuerpo de la respuesta.
- Razonamiento estructurado por planes: el ajuste DPO busca que el cuerpo generado sea consistente con el plan elegido.
- Capacidades heredadas de Qwen3 (generación, código, matemáticas, multilingüismo), aunque no se documentan explícitamente en la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en alineación condicionada a estructura: usar el checkpoint para reproducir o comparar el efecto del DPO de contraste de planes frente al modelo base s800, midiendo la consistencia plan-cuerpo con un juez automático.
- Evaluación de robustez ante planes de contraste: generar respuestas bajo planes deliberadamente incorrectos y comprobar si el modelo mantiene o abandona la coherencia, útil para estudiar sesgos de condicionamiento.
- Generación de respuestas con planificación explícita en pipelines internos: el modelo puede recibir una cabecera de plan y producir el cuerpo correspondiente, aprovechando el ajuste específico en los primeros 256 tokens.
- Base para nuevos ciclos de DPO o SFT: al estar publicado en bf16 exacto con manifiesto MD5, sirve como punto de partida reproducible para experimentos posteriores del mismo pipeline (mopdRL, verl).
- Estudio de metodología DPO: analizar el efecto de beta 2,0, KL desactivada y normalización por media en la dinámica de entrenamiento con 5.427 pares.
- Despliegue experimental en investigación: servir el modelo con vLLM o TGI en bf16 para comparativas controladas contra el modelo base, sin uso en producción generalista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 20-24 GB como mínimo para contextos cortos.
- Cuantización a 8 bits: alrededor de 8-9 GB de pesos; a 4 bits, alrededor de 4-5 GB, aunque no se publican ficheros GGUF ni cuantizaciones oficiales.
- GPU recomendadas: H200 (usadas en el entrenamiento), H100, A100 80 GB para bf16 sin cuantizar con contexto amplio; RTX 4090 (24 GB) puede alojar los pesos en bf16 con margen ajustado.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 en bf16 con contexto moderado; en GPUs de 16 GB requeriría cuantización, no publicada.
- Opciones de despliegue: vLLM o TGI para bf16; llama.cpp u Ollama solo si se generan cuantizaciones propias a partir de los safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-endp10-v1-s40 | 8,19 B | no disponible | apache-2.0 | Hugging Face (20 descargas) | DPO de contraste de planes, sin benchmarks |
| Qwen3-8B (referencia de familia) | ~8 B | no disponible en esta ficha | apache-2.0 | Hugging Face | Modelo generalista con benchmarks publicados |
| Modelo base s800 del mismo autor | ~8 B | no disponible | apache-2.0 | Hugging Face | Punto de partida del DPO; comparación directa recomendada |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación con Qwen3-8B es solo por familia y tamaño, no por resultados medidos.

## Limitaciones y advertencias

- No se han publicado benchmarks: no hay evidencia cuantitativa de mejora frente al modelo base ni frente a Qwen3-8B.
- Riesgo de alucinación inherente a un modelo de 8 B sin evaluación publicada; el ajuste DPO no lo mitiga de forma verificada.
- Idiomas soportados no declarados; el comportamiento multilingüe es incierto.
- Longitud de contexto no documentada; no se debe asumir la ventana de Qwen3 sin verificación.
- El ajuste está especializado en consistencia plan-cuerpo y puede degradar capacidades generales respecto al modelo base.
- Entrenado con datos privados y un juez automático: posible sobreajuste a los criterios del juez y sesgos no caracterizados.
- Licencia apache-2.0 permite uso comercial, pero la ausencia de evaluaciones y de garantías hace desaconsejable su uso en producción sin validación propia.
- Repositorio con 20 descargas y 0 likes: ecosistema mínimo, sin soporte de la comunidad ni cuantizaciones oficiales.
- Verificar la integridad de los pesos con MANIFEST.md5 antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-endp10-v1-s40
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Código mopdRL (commit 8d0c8da5): no disponible como enlace directo en la información proporcionada
- Dataset privado plan_swap_points_v1 (@19ca293d): privado, no accesible públicamente
- Manifiesto MD5: incluido en el repositorio (MANIFEST.md5)
