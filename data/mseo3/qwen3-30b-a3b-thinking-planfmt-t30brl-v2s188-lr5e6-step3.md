# mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step3

## Resumen

Este repositorio contiene una copia en bf16 (casteo exacto `.to(bf16)`) de un checkpoint guardado en fp32 por `verl`, correspondiente al paso global 3 de un proceso de aprendizaje por refuerzo (RL) sobre un modelo Qwen3-30B-A3B en modo "thinking". El modelo base, Qwen3-30B-A3B, es un transformer MoE de la familia Qwen3 desarrollado por Alibaba, con aproximadamente 30.500 millones de parametros totales y unos 3.000 millones activos por token (el sufijo A3B asi lo indica).

El checkpoint ha sido entrenado por el usuario `mseo3` mediante una tecnica denominada "teacher plan-swap point RL": se parte de un checkpoint previo (step 188 de un DPO de contraste de planes) y se aplica RL por puntos forzando planes de resolución distintos (propio, SKIP o alternativo: METHOD, GOAL, NARROWER, WIDER) sobre rollouts de entrenamiento del propio profesor. El objetivo es reforzar la adherencia a un formato de plan y la correcta finalizacion de pasos en tareas de matematicas (dataset DAPO-Math).

Es relevante ahora por tratarse de un artefacto experimental de investigacion en RL para modelos de razonamiento, publicado el 24 de diciembre de 2026, con 0 descargas y 0 likes, y una model card que documenta con detalle el recipe de entrenamiento. No obstante, carece de informacion sobre licencia, idiomas, pipeline o evaluaciones de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen3_moe`), modo thinking |
| Parametros totales | 30.532.122.624 (segun metadatos del Hub) |
| Parametros activos | aproximadamente 3.000 millones (inferido del sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible (presupuesto de respuesta de 30.463 tokens en el entrenamiento RL) |
| Tipos de cuantizacion | no disponible (checkpoint en bf16; cuantizaciones GGUF/AWQ/GPTQ no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

La arquitectura base es Qwen3-MoE (`qwen3_moe`), un transformer con mezcla de expertos de la familia Qwen3-30B-A3B, con 30.532.122.624 parametros totales. El checkpoint se obtiene haciendo un casteo exacto a bf16 (`bf16 copy (exact .to(bf16) cast)`) de un guardado en fp32 de `verl`.

El entrenamiento RL parte del checkpoint `/data/smh/tdpo/ckpt/t30b_pcdpo_h256_s222_v2anc/step_188`, un DPO de contraste de planes que actua tambien como referencia KL y ancla cercana, con optimizador nuevo. Las filas de entrenamiento provienen de los propios rollouts del profesor sobre el conjunto DAPO-Math (train), forzando un plan: propio, SKIP o ALT (otro plan valido del mismo problema categorizado como METHOD, GOAL, NARROWER o WIDER); no se usan filas "FOREIGN". Cada punto consta de 8 muestras, de las cuales 2 de 8 continuaron hasta el final dentro de un presupuesto de 30.463 tokens de respuesta. La puntuacion de cada paso sobre el cuerpo del paso forzado combina el seguimiento y la etiqueta de fin de paso (juez G1 con la enmienda OVER-line v12: DONE 1, UNDER 0,5, OVER 0,5, OFF 0) y el resultado (finalizacion mas respuesta en caja igual al ground truth de DAPO) sobre los tokens de continuacion, con penalizacion por repeticion y KL de 0,001 respecto al inicio. Hiperparametros: learning rate 5e-6, 32 puntos por paso, y el repositorio corresponde al paso global 3.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" con etiquetas think, propio de la familia Qwen3.
- Resolucion de problemas matematicos competenciales (el RL se ha realizado sobre DAPO-Math con respuesta en caja).
- Seguimiento y verificacion de planes estructurados (METHOD, GOAL, NARROWER, WIDER; etiquetas DONE, UNDER, OVER, OFF).
- Ejecucion de pasos planificados con control de cierre de paso ("step-end label").
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente cubierto por el formato de planes forzados, pero no confirmado como capacidad de agente.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.
- Capacidades especiales: no disponibles.

## Casos de uso

- Investigacion de RL para modelos de razonamiento: el checkpoint sirve como referencia reproducible para estudiar como el "plan-swap point RL" afecta a la adherencia al formato de plan y a la tasa de finalizacion de pasos en problemas de DAPO-Math.
- Experimentos de destilacion de profesor a alumno: la model card indica que el recipe proviene del RL v12 del alumno, por lo que el modelo puede emplearse como profesor para generar trayectorias de plan etiquetadas (DONE/UNDER/OVER/OFF).
- Evaluacion de formatos de plan en benchmarks de matematicas: permite medir la exactitud de respuesta final con respuesta en caja bajo planes propios, SKIP o alternativos.
- Analisis de KL y deriva respecto a un ancla DPO: util para estudios que midan cuanto se aleja el modelo de un checkpoint de referencia tras solo 3 pasos RL con lr 5e-6.
- Simulacion de jueces de proceso: el checkpoint se entreno contra un juez G1 con enmienda OVER-line, por lo que es candidato a generar datos para entrenar o validar jueces de proceso similares.
- Generacion controlada de respuestas largas: el presupuesto de 30.463 tokens de respuesta permite generar continuaciones extensas con pasos etiquetados, util para estudios sobre degradacion de seguimiento en respuestas largas.
- Reproducibilidad de recipes RL: el archivo `MANIFEST.md5` permite verificar la integridad del checkpoint en pipelines de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 30.532.122.624 parametros en bf16 el peso ocupa aproximadamente 61 GB (coincidiendo con el tamano del repo de 61,1 GB), lo que exige ~64-70 GB de VRAM sumando cache KV. En cuantizacion 8 bits rondaria los 30-32 GB y en 4 bits los 16-18 GB, pero estas cifras no estan publicadas en la model card.
- GPU recomendadas: no disponible. Por tamano, orientativamente A100 40/80 GB, H100 80 GB o H200; en dos consumidoras RTX 4090 (24 GB cada una) solo con cuantizaciones de 4-8 bits.
- Si cabe en consumer GPU: no disponible. No se han publicado pesos cuantizados (GGUF, AWQ, GPTQ) en este repositorio.
- Opciones de despliegue: el checkpoint esta en safetensors y arquitectura `qwen3_moe`, por lo que se puede cargar con frameworks compatibles con Qwen3-MoE (vLLM, TGI, transformers). No se especifica compatibilidad con llama.cpp ni Ollama, y al no haber GGUF publicados no hay despliegue directo en esos motores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Estado en este repo |
|---|---|---|---|---|
| Este checkpoint (`mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step3`) | 30.532.122.624 | no disponible | no disponible | bf16, safetensors |
| Qwen3-30B-A3B original | ~30B (A3B) | no disponible | no disponible | referencia base de la arquitectura |
| Qwen3-30B-A3B-Thinking | ~30B (A3B) | no disponible | no disponible | variante thinking de la familia |

No se dispone de datos de rendimiento ni de comparativas oficiales con alternativas como Qwen3-30B-A3B (base o thinking), DeepSeek-V3-Lite o otras mezclas de expertos de tamano similar. Tampoco hay informacion sobre licencias de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo es un checkpoint experimental sin evaluaciones publicadas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de un checkpoint de RL en modo thinking y sin benchmarks, no hay mediciones de fiabilidad.
- Limitaciones de contexto o idioma: la longitud de contexto oficial no esta documentada; el unico dato es el presupuesto de 30.463 tokens de respuesta usado durante el entrenamiento RL. Los idiomas soportados no estan declarados.
- Restricciones de licencia: la licencia no esta declarada en el repositorio ni en la model card, por lo que no se puede garantizar su uso comercial.
- Estado de publicacion: 0 descargas y 0 likes; creado y actualizado el 24 de diciembre de 2026, lo que indica un artefacto muy reciente y sin validacion comunitaria.
- Recipe de investigacion: el checkpoint corresponde al paso global 3 de RL partiendo de un DPO especifico; solo 2 de 8 muestras por punto continuaron hasta el final, lo que sugiere una muestra limitada de trayectorias completas y riesgo de sobreajuste al formato forzado.
- Despliegue: al no haber cuantizaciones publicadas, el despliegue en consumer GPU no es directo y requiere infraestructura de ~64 GB+ de VRAM en bf16.
- Metadatos y consistencia: los parametros activos y el contexto se han inferido del nombre del modelo o de la arquitectura `qwen3_moe`; conviene verificar los config.json antes de usar en produccion.
- Contenido de la model card: las rutas de entrenamiento (`/data/smh/tdpo/...`) y referencias a "centralia" y "juez G1" son internas del autor y no estan disponibles publicamente; no son reproducibles tal cual.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-lr5e6-step3
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
