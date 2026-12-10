# ITLL/Falcon.H1.90M.4x

## Resumen

Falcon.H1.90M.4x es un checkpoint experimental publicado por el usuario ITLL que empaqueta cuatro finetunes distintos de la familia Falcon-H1-Tiny-90M de TII (Technology Innovation Institute) en un unico modelo denso. En lugar de fusionar pesos, el autor preserva integramente los pesos de cada modelo fuente y los combina a nivel de arquitectura mediante un tokenizador de union y una cabeza de fusion de log-probabilidades. El resultado es un unico artefacto de unos 364,8 millones de parametros que agrupa las variantes coder, tool-calling, reasoning e instruct de Falcon-H1-Tiny.

La propuesta es relevante porque ofrece una alternativa al merging clasico de pesos (model soup, SLERP, TIES): en vez de promediar matrices y degradar las capacidades especializadas de cada finetune, mantiene cada submodelo intacto y realiza la mezcla en el espacio de probabilidades en tiempo de inferencia. Esto permite disponer de un solo repositorio que cubre generacion de codigo, llamadas a herramientas, razonamiento encadenado e instrucciones generales, aunque con matices importantes de balance entre ramas.

El modelo se apoya en la arquitectura Falcon-H1, un transformer hibrido con atencion Mamba, y esta pensado para experimentacion e investigacion sobre ensembles y fusion de distribuciones. No es un modelo entrenado desde cero ni un modelo de produccion pulido: es un ensamblado que hereda las capacidades y los sesgos de sus cuatro fuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FalconH1UnionEnsembleForCausalLM (wrapper custom sobre cuatro FalconH1ForCausalLM; transformer hibrido con atencion Mamba en las fuentes) |
| Parametros totales | 364.819.326 |
| Parametros activos | no disponible (no es MoE en sentido estricto; las cuatro ramas se evaluan y fusionan, no se enrutan) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Falcon-H1-Tiny-90M; no confirmada) |
| Tipos de cuantizacion | no disponible (el autor indica que no cuantiza pesos; la cuantizacion externa no esta documentada) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 1,5 GB) |

## Arquitectura y entrenamiento

El modelo no se entrena: es un ensamblado construido a partir de cuatro checkpoints ya existentes de Falcon-H1-Tiny-90M (coder, tool-calling, reasoning e instruct), cada uno de aproximadamente 91,1 millones de parametros. El wrapper `FalconH1UnionEnsembleForCausalLM` contiene los cuatro submodelos sin modificar, junto con dos buffers de tipo `long` (`INPUT_MAPS` y `OUTPUT_MAPS`, de forma `[4, U]`) y un vector `union_support_count` de forma `[U]` que se guardan en el checkpoint. Cada submodelo conserva sus propias matrices de embedding y su `lm_head` originales, de modo que los tensores de pesos se copian byte a byte con `strict=True` y se verifican mediante SHA-256 antes, despues de la copia y tras recargar desde el Hub.

La innovacion tecnica reside en el tokenizador de union y en la fusion. Cada finetune tiene su propio vocabulario de 32.768 tokens; los IDs `0..32767` se asignan al tokenizador instruct (base canonica) y los IDs `32768..U-1` recogen las cadenas adicionales de coder, tool y reasoning. En cada posicion, para cada token de union `u`, se calcula la media geometrica (en espacio logaritmico) de las log-probabilidades de aquellas ramas que contienen ese token, dividiendo por `union_support_count[u]` y renormalizando con `log_softmax`. Los tokens ausentes en una rama se mapean a su ID `unk` en la entrada y su puntuacion se excluye de la fusion en esa posicion. No hay RLHF ni DPO adicionales en este ensamblado; las capacidades provienen integramente de los finetunes originales.

## Capacidades

- Generacion de texto general e instrucciones conversacionales, heredadas de la rama instruct.
- Generacion de codigo, gracias a la rama coder de Falcon-H1-Tiny-Coder-90M.
- Llamadas a funciones y herramientas (tool calling), mediante la rama tool.
- Razonamiento encadenado y multi-paso, a traves de la rama reasoning (que emplea etiquetas think en su formato nativo).
- Fusion de las cuatro distribuciones en una sola salida mediante media geometrica de log-probabilidades.
- Acceso programatico a cada submodelo por separado (`model.models[0..3]`) para usarlo con sus propios IDs de token.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo thinking unificado mas alla de la rama reasoning.

## Casos de uso

- Experimentacion con ensembles y fusion de distribuciones: el modelo sirve como banco de pruebas para estudiar tecnicas de combinacion de logits (media geometrica, normalizacion por soporte) frente a tecnicas de merging de pesos, sin necesidad de reentrenar.
- Evaluacion comparativa de finetunes especializados: al exponer las cuatro ramas como submodelos independientes, permite medir cada una por separado y contrastar su contribucion a la salida fusionada en tareas de codigo, tool calling, razonamiento e instrucciones.
- Prototipado rapido de asistentes multi-proposito: un unico checkpoint cubre generacion de codigo, llamadas a herramientas y respuestas generales, lo que simplifica el despliegue en entornos de investigacion con recursos limitados (menos de 1 GB en bfloat16 para los pesos, mas overhead).
- Investigacion sobre tokenizadores de union: el diseno con `INPUT_MAPS`, `OUTPUT_MAPS` y `union_support_count` es un caso de estudio para alinear vocabularios dispares sin reentrenar embeddings.
- Generacion de codigo en pipelines de evaluacion: la rama coder puede usarse de forma aislada para tareas de sintesis de codigo en entornos de test, dado su tamano reducido.
- Educacion y divulgacion: por su tamano (90M por rama) y su licencia Apache 2.0, es adecuado para demostrar arquitecturas hibridas Falcon-H1 y tecnicas de ensemble en cursos o tutoriales.
- Pruebas de robustez y calibracion: util para estudiar como la fusion geometrica afecta a la calibracion y al sesgo hacia la rama con logits mas afilados (en este caso, coder).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo en bfloat16 ocupa aproximadamente 0,73 GB de pesos (364,8 M de parametros); el repo de 1,5 GB incluye buffers y metadatos. En la practica, con overhead de activaciones y KV cache, se puede ejecutar con comodidad en GPUs de 8 GB o incluso menos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090) es suficiente; tambien cabe en GPUs de gama baja con 6-8 GB. Para lotes grandes o contextos largos, A100 o H100 aportan margen.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 8 GB o mas; probablemente tambien en GPUs integradas con suficiente memoria unificada.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es el unico camino documentado, ya que el modelo requiere codigo custom (`configuration_falcon_h1_union_ensemble.py` y `modeling_falcon_h1_union_ensemble.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; la arquitectura de ensemble con mapas de IDs y fusion logaritmica no es compatible de forma nativa con estos motores sin trabajo adicional.
- Latencia y throughput estimados: no disponibles. Al evaluar cuatro submodelos por token, el coste computacional es aproximadamente cuatro veces el de un unico Falcon-H1-Tiny-90M, aunque el numero absoluto de parametros activos siga siendo bajo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Falcon.H1.90M.4x (ITLL) | 364,8 M totales (4 x ~91,1 M) | no disponible | Ensemble de cuatro finetunes con fusion geometrica de log-probs | Apache 2.0 | Hugging Face (repo ITLL) |
| Falcon-H1-Tiny-90M-Instruct (TII) | ~91,1 M | no disponible | Modelo base instructivo individual | Apache 2.0 | Hugging Face (tiiuae) |
| Falcon-H1-Tiny-Coder-90M (TII) | ~91,1 M | no disponible | Finetune especializado en codigo | Apache 2.0 | Hugging Face (tiiuae) |
| Falcon-H1-Tiny-R-90M (TII) | ~91,1 M | no disponible | Finetune de razonamiento encadenado | Apache 2.0 | Hugging Face (tiiuae) |

La comparativa directa con modelos de proposito general de tamano similar (por ejemplo, Qwen2.5-0.5B o SmolLM2-360M) no esta disponible en la informacion proporcionada, y ademas resultaria poco significativa porque el objetivo del modelo es el ensemble, no el rendimiento absoluto en tareas individuales.

## Limitaciones y advertencias

- Dominancia de la rama coder: los cuatro modelos fuente tienen valores de `embedding_multiplier` muy distintos (aproximadamente 5,97 / 0,092 / 0,034 / 0,111). La rama coder produce logits intrinsecamente mas afilados y domina la fusion geometrica en texto general. El autor sugiere anadir estandarizacion por rama antes de la fusion para equilibrar la mezcla, lo que no altera los pesos.
- Tokens ausentes en una rama: los tokens de union no presentes en una fuente se mapean a su ID `unk` en la entrada y su puntuacion se excluye de la fusion en esa posicion, lo que puede introducir sesgos en dominios con vocabulario especializado.
- Requiere `trust_remote_code=True`: el modelo incluye codigo de configuracion y modelado propio; es imprescindible revisarlo antes de ejecutarlo, especialmente en entornos de produccion.
- Idiomas: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: al ser un ensemble de modelos de 90M, la fiabilidad factografica es limitada y no debe usarse como fuente de verdad sin verificacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los cuatro modelos base (todos de TII, presumiblemente bajo la misma licencia) y citar adecuadamente a los autores originales.
- No apto para produccion sin validacion: el autor no documenta benchmarks, ni latencia, ni estabilidad en despliegues reales; es un artefacto de investigacion.
- El repositorio se creo y actualizo el mismo dia (10 de diciembre de 2026) y no tiene descargas, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ITLL/Falcon.H1.90M.4x
- Modelo base instruct: https://huggingface.co/tiiuae/Falcon-H1-Tiny-90M-Instruct
- Modelo base coder: https://huggingface.co/tiiuae/Falcon-H1-Tiny-Coder-90M
- Modelo base tool calling: https://huggingface.co/tiiuae/Falcon-H1-Tiny-Tool-Calling-90M
- Modelo base reasoning: https://huggingface.co/tiiuae/Falcon-H1-Tiny-R-90M
