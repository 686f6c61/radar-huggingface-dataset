# cooler8/gpt-oss-120b-yejintuning1

## Resumen
Este repositorio contiene un ajuste fino en coreano sobre `openai/gpt-oss-120b`, un modelo de mezcla de expertos (MoE) de OpenAI con licencia Apache-2.0. El autor, cooler8, lo publica como el candidato A de un experimento de adaptacion de bajo rango (LoRA) centrado exclusivamente en las capas de atencion, manteniendo congelados todos los tensores de expertos en formato MXFP4. El objetivo era mejorar el rendimiento en razonamiento y comprension del coreano dentro de la pista de modelos de mas de 30B del leaderboard K-AI.

El dato mas relevante es que el checkpoint no supero la puerta de calidad interna del autor: en su cribado emparejado de 1.770 items queda dentro de un error estandar del modelo base sin ajustar y ligeramente por debajo en las medias agregadas (kai7_strict -0,0127 y kai5 -0,0114). Se publica explicitamente como resultado negativo documentado, por transparencia y reproducibilidad, no como una mejora recomendada. Para uso en produccion, el autor remite al modelo base original.

La relevancia de esta ficha es doble: por un lado documenta las especificaciones reales de `gpt-oss-120b` (116.829 millones de parametros totales, 5,1 mil millones activos, 36 capas, 128 expertos), y por otro ilustra un caso practico de por que adaptar solo la atencion sobre una base MoE con expertos cuantizados en MXFP4 no mueve los ejes de conocimiento factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), pesos de expertos en MXFP4, formato harmony |
| Parametros totales | 116.829.156.672 (~116,8B) |
| Parametros activos | ~5,1B |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso configura `max_model_len=16384`) |
| Tipos de cuantizacion | MXFP4 en tensores de expertos; adaptadores LoRA fusionados en BF16 en las capas de atencion |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 65,3 GB) |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE de 36 capas con 128 expertos por capa y aproximadamente 5,1B de parametros activos sobre 116,8B totales. Los pesos de los expertos se almacenan en MXFP4, lo que reduce el tamano del repositorio a 65,3 GB. El ajuste aplicado es un LoRA de bajo rango restringido a las capas de atencion, fusionado posteriormente en los pesos de atencion BF16 originales. Los tensores de expertos MXFP4 son byte a byte identicos al modelo base, de modo que el checkpoint conserva el mismo diseno de memoria y la compatibilidad con vLLM.

Los datos de entrenamiento consisten en un conjunto propietario de trazas de razonamiento verificadas en coreano con formato harmony, parcialmente destiladas de `ActionPower/ActionPower-ELLI-v3` (Apache-2.0). La composicion, el tamano y la construccion no se revelan. El autor aplico un cribado de descontaminacion con 0 coincidencias sobre un indice de 13-gramos de 1.170.030 entradas que cubre 14 benchmarks en coreano e ingles, tanto en prompts como en respuestas. El valor por defecto de `reasoning_effort` se fijo en `medium`, parcheado en la plantilla de chat a partir de cribados de cero pasos sobre el modelo base.

## Capacidades
- Generacion de texto conversacional y razonamiento multi-paso en coreano e ingles.
- Razonamiento explicito con etiquetas think y canales harmony (analisis, comentario y final).
- Ajuste del esfuerzo de razonamiento mediante el parametro `reasoning_effort` (por defecto `medium`).
- Capacidad de seguir instrucciones en coreano; el cribado incluye 342 prompts IFEval-Ko.
- Razonamiento matematico y multirrespuesta evaluado con Ko-MuSR.
- Conocimiento factual y profesional en coreano evaluado con KMMLU-Pro y CLIcK.
- No se documentan en la informacion disponible capacidades de vision, audio ni tool calling especificas de este checkpoint, aunque el modelo base gpt-oss incluye soporte de function calling y agentes segun su model card original.

## Casos de uso
- Investigacion sobre adaptacion eficiente de MoE: sirve como referencia reproducible de un LoRA solo en atencion con expertos MXFP4 congelados, util para disenar experimentos que comparen estrategias de ajuste.
- Analisis de resultados negativos: permite estudiar por que la adaptacion de atencion no mueve ejes de conocimiento factual (KMMLU-Pro y CLIcK caen ~0,04) frente a ejes de razonamiento (Ko-MuSR sube).
- Reproduccion de pipelines de evaluacion en coreano: el cribado de 1.770 items sobre 8 ejes (KMMLU-Pro, CLIcK, Com2-Ko, Ko-MuSR, KoBALT, IFEval-Ko) es un banco de pruebas para validar arneses de evaluacion.
- Desarrollo de plantillas harmony: el checkpoint incluye la plantilla de chat parcheada con `reasoning_effort=medium`, util para probar la extraccion del canal final en aplicaciones de razonamiento.
- Despliegue con vLLM en entornos de investigacion: al mantener el layout del base, se puede cargar con `max_model_len=16384` y `gpu_memory_utilization=0.90` sin cambios en la infraestructura.
- Formacion y auditoria de equipos: documenta de forma explicita un caso donde no se alcanza la puerta de calidad, util como ejemplo de practicas de publicacion transparente.

## Benchmarks y rendimiento
Cribado interno emparejado del autor (1.770 items, misma particion para todas las columnas, canal final harmony, temperatura 0,0, max_tokens 8192):

| Eje | Base effort=low | Base effort=medium | Este modelo (candidato A) | Candidato B | Gemma-4-yejintuning10 (<30B, referencia) |
|---|---|---|---|---|---|
| KMMLU-Pro (subconjunto) | 0,5581 | 0,6232 | 0,5807 | 0,5949 | 0,7932 |
| CLIcK (subconjunto) | 0,6717 | 0,7093 | 0,6667 | 0,6667 | 0,9574 |
| Com2-Ko (subconjunto) | 0,7440 | 0,7040 | 0,6960 | 0,7160 | 0,7680 |
| Ko-MuSR (subconjunto) | 0,6280 | 0,7120 | 0,7480 | 0,7320 | 0,8240 |
| KoBALT (175 items, estricto) | 0,3143 | 0,4686 | 0,4514 | 0,4400 | 0,7143 |
| IFEval-Ko (342 prompts, estricto) | 0,8363 | 0,8567 | 0,8421 | 0,8333 | 0,9006 |
| IFEval-Ko mean4 | 0,8714 | 0,8851 | 0,8656 | 0,8611 | 0,9189 |
| kai5 (estimacion Common-5) | 0,5340 | 0,5633 | 0,5519 | 0,5555 | 0,6821 |
| kai7_strict | 0,5458 | 0,5917 | 0,5790 | 0,5787 | 0,7179 |
| Tasa de canal final (KoBALT) | 1,0000 | 0,9886 | 1,0000 | 0,9829 | 1,0000 |

El error estandar del cribado es aproximadamente 0,012. Frente al base con el mismo esfuerzo, este checkpoint pierde 0,0127 en kai7_strict y 0,0114 en kai5. No se ejecuto la evaluacion completa `eval8` porque no se supero la puerta de calidad. Las estimaciones kai5 y kai7_strict del autor corren unos puntos por encima de las oficiales del leaderboard (para Gemma-4-yejintuning10, la media oficial de 7 fue 0,667 frente a 0,708 interno).

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 65,3 GB en safetensors; con el layout MXFP4 del base, la inferencia requiere aproximadamente 65-70 GB de VRAM solo para pesos, mas cache KV para el contexto configurado.
- GPU recomendadas: H100 de 80 GB, A100 de 80 GB o configuraciones multi-GPU para cubrir pesos y cache KV. No cabe en GPU de consumo de 24 GB en su formato actual.
- Despliegue: vLLM es la opcion documentada por el autor (`max_model_len=16384`, `gpu_memory_utilization=0.90`). Al conservar el layout del base, deberia ser compatible con las mismas herramientas que `openai/gpt-oss-120b`; no se documentan pruebas con llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| cooler8/gpt-oss-120b-yejintuning1 | 116,8B totales / ~5,1B activos | no disponible | Apache-2.0 | Hugging Face (0 descargas) | Resultado negativo; kai7_strict 0,5790 |
| openai/gpt-oss-120b (base) | 116,8B totales / ~5,1B activos | no disponible | Apache-2.0 | Hugging Face (OpenAI) | Referencia recomendada por el autor; kai7_strict 0,5917 con effort=medium |
| Gemma-4-yejintuning10 (<30B, referencia interna) | <30B | no disponible | no disponible | no disponible | Supera al candidato en todos los ejes; kai7_strict 0,7179 |

## Limitaciones y advertencias
- Resultado negativo documentado: no supera la puerta de calidad del autor y queda por debajo del base en las medias agregadas; no se recomienda para produccion.
- Regresion en ejes de conocimiento: KMMLU-Pro y CLIcK caen aproximadamente 0,04 respecto al base con el mismo esfuerzo.
- Hipotesis no probada: con los expertos MXFP4 congelados, la adaptacion solo en atencion no mueve los ejes de conocimiento factual del MoE.
- Datos de entrenamiento propietarios: composicion, tamano y construccion no divulgados, lo que limita la reproducibilidad del ajuste.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en este checkpoint.
- Idiomas: solo coreano e ingles; no se evalua ni garantiza rendimiento en castellano.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo deriva de `openai/gpt-oss-120b` y queda sujeto a la politica de uso de gpt-oss de OpenAI; no esta afiliado ni respaldado por OpenAI.
- Sin traccion en la comunidad: 0 descargas y 0 likes en el momento de la consulta.
- No se han publicado resultados de benchmarks oficiales del leaderboard para este checkpoint.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cooler8/gpt-oss-120b-yejintuning1
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Dataset de destilacion parcial: https://huggingface.co/ActionPower/ActionPower-ELLI-v3
- Politica de uso de gpt-oss de OpenAI: no disponible como URL en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
