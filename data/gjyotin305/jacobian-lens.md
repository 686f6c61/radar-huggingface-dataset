# gjyotin305/jacobian-lens

## Resumen

Jacobian-lens es un repositorio de artefactos de interpretabilidad, no un modelo generativo en sentido estricto. Lo publica el usuario gjyotin305 y contiene lentes jacobianas preajustadas ("Jacobian lenses") para dos modelos concretos: thinkingmachines/Inkling-2-Mini y Qwen/Qwen3-0.6B. Una lente jacobiana es una matriz que aproxima la transformación lineal entre el estado de un bloque intermedio del decoder y la salida del último bloque, lo que permite leer la predicción del modelo desde capas intermedias con mayor fidelidad que una simple logit lens.

El repositorio sigue el formato de neuronpedia/jacobian-lens: cada lente se guarda como un fichero `.pt` (un dict serializado con `torch.save` que carga con `weights_only=True`) junto a su `config.yaml` y un CSV de convergencia. El tamaño del repo es de 0,6 GB y la licencia es Apache 2.0. Es relevante para investigadores que trabajan en interpretabilidad mecanicista y quieren inspeccionar cómo evoluciona la representación interna de estos dos modelos sin tener que reajustar las lentes desde cero.

El ajuste se realizó con `workspace/lenskit.py` sobre wikitext-103 (Salesforce/wikitext), con 128 tokens por prompt y un criterio de parada basado en el cambio de la media móvil de los mapas (menos de 0,002 en 10 prompts, mínimo 100). El modelo Inkling-2-Mini es un modelo "looped" (las capas 6-17 se ejecutan tres veces), por lo que su lente se ajusta por visita a capa, no por bloque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefacto de interpretabilidad (lentes jacobianas) para modelos transformer; no es un modelo generativo |
| Parametros totales | no disponible (el repo contiene matrices `J` de `[d_model, d_model]` por bloque o visita) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (las matrices `J` se almacenan en fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (`torch.save`, dict con `J`, `d_model`, `n_prompts`, `source_layers`, `provenance`); `config.yaml` y CSV de convergencia |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo, sino que ajusta lentes jacobianas. Para cada modelo objetivo, `J[l]` es una matriz en fp16 de dimensión `[d_model, d_model]` que mapea la salida del bloque decoder `l` (indexado desde 0, antes de la normalización final) a la salida del último bloque; el último bloque no tiene mapa. Las lentes se ajustan con `workspace/lenskit.py` sobre wikitext-103, con prompts de 128 tokens, parando cuando la media móvil de los mapas cambia menos de 0,002 en 10 prompts (mínimo 100 prompts). Se cargan con `jlens.JacobianLens.from_pretrained(repo, filename=...)`.

Para Qwen3-0.6B se generan 27 mapas (uno por bloque). Para Inkling-2-Mini, que es un modelo con bucles (las capas 6-17 se ejecutan tres veces), la lente se ajusta por visita a capa: las claves de `J` son las 48 visitas en `provenance.visit_order` (0-5, luego 6-17 tres veces, luego 18-23), y `J[v]` mapea el estado parcial del bloque tras la visita `v` (`attn_res_partial_state`) a la mezcla final AttnRes, antes de la normalización final. La lectura se hace con `J[v]`, luego la normalización final, la cabeza LM y el softcap de logits (30). `jlens.from_hf` no conoce este modelo; el ajuste y la evaluación usaron el adaptador de `workspace/inkling_lens.py`.

## Capacidades

- Lectura de predicciones desde capas intermedias de Qwen3-0.6B mediante 27 mapas jacobianos.
- Lectura por visita a capa en Inkling-2-Mini mediante 48 mapas, respetando la estructura de bucles del modelo.
- Compatibilidad con el ecosistema `jlens` (`JacobianLens.from_pretrained`) para Qwen3-0.6B.
- Adaptador específico (`workspace/inkling_lens.py`) para Inkling-2-Mini, ya que `jlens.from_hf` no lo soporta.
- Servido con vLLM nightly (0.35.0rc1.dev358+) con vLLM-Hook / MIA, `MIA_WORKER=jlens`, `MIA_HS_FINAL_MIX=1`, solo CUDA graphs y una GPU.
- Verificación de lectura: en la misma fecha (2026-12-07), la capa final coincide con el token generado en 200/200 tokens; las capas intermedias quedan dentro del ruido HF-vs-HF.
- No incluye generación de texto, tool calling, agentes, visión ni audio: es un artefacto de análisis.

## Casos de uso

- Investigación en interpretabilidad mecanicista: inspeccionar cómo se forma la predicción en capas intermedias de Qwen3-0.6B sin reajustar la lente, usando los 27 mapas ya calculados.
- Análisis de modelos con bucles: estudiar Inkling-2-Mini capa a capa y visita a visita (48 mapas) para entender cómo la repetición de las capas 6-17 afecta a la representación interna.
- Comparación de métodos de lectura: contrastar la lente jacobiana con la logit lens sobre wikitext de validación, ya que el autor reporta KL mayor que la logit lens en casi todas las visitas y un rendimiento pobre antes de la última pasada del bucle.
- Depuración de modelos en producción: usar la lectura intermedia para detectar en qué capa se desvía una predicción en tareas de chat, donde el autor indica que la lente lee mejor el texto del asistente en las últimas capas y peor el de usuario/sistema.
- Integración en pipelines de vLLM: desplegar la lectura con vLLM-Hook / MIA en una GPU con CUDA graphs para monitorizar la evolución de estados internos durante la inferencia.
- Reproducibilidad y auditoría: reajustar las lentes con `lenskit.py` y comparar contra los CSV de convergencia y `config.yaml` incluidos, verificando el criterio de parada (0,002 sobre 10 prompts, mínimo 100).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor incluye una evaluación cualitativa en `eval.json`: sobre wikitext de validación, la KL de la lente jacobiana respecto a la salida del modelo es mayor que la de la logit lens en casi todas las visitas, y antes de la última pasada del bucle ambas son pobres. En chat, la lente lee mejor el texto del asistente que wikitext en las últimas capas, y peor el texto de usuario/sistema. En la verificación del 2026-12-07, la capa final coincide con el token generado en 200/200 tokens.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 0,6 GB y las matrices `J` se guardan en fp16 con dimensión `[d_model, d_model]` por bloque o visita.
- GPU recomendadas: no disponible; el servido verificado usa una sola GPU con vLLM nightly y CUDA graphs.
- Cabe en GPU de consumo: probablemente sí para Qwen3-0.6B (modelo pequeño), pero no se especifica en la información disponible.
- Opciones de despliegue: vLLM nightly (0.35.0rc1.dev358+) con vLLM-Hook / MIA (`MIA_WORKER=jlens`, `MIA_HS_FINAL_MIX=1`, solo CUDA graphs, una GPU); carga de lentes con `jlens.JacobianLens.from_pretrained`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Modelos objetivo | Mapas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gjyotin305/jacobian-lens | Inkling-2-Mini, Qwen3-0.6B | 48 y 27 | `.pt` + `config.yaml` + CSV | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| neuronpedia/jacobian-lens | no disponible | no disponible | mismo layout | no disponible | Hugging Face |

No se dispone de datos de otros repositorios de lentes jacobianas comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes; es un artefacto de análisis.
- Cobertura limitada a dos modelos (Inkling-2-Mini y Qwen3-0.6B); no sirve para otros modelos sin reajuste.
- `jlens.from_hf` no conoce Inkling-2-Mini; requiere el adaptador `workspace/inkling_lens.py`.
- Calidad limitada: sobre wikitext de validación la KL es mayor que la de la logit lens en casi todas las visitas, y antes de la última pasada del bucle ambas lecturas son pobres.
- En chat, la lectura del texto de usuario/sistema es peor que la de wikitext en las últimas capas.
- Ajuste con solo 100 prompts de wikitext-103 (128 tokens por prompt); puede no generalizar a otros dominios.
- El servido verificado depende de vLLM nightly (0.35.0rc1.dev358+), con posible inestabilidad de API.
- Repositorio sin descargas ni likes y creado el 2026-12-07; sin validación comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero el artefacto no tiene uso comercial directo como modelo.

## Enlaces

- Hugging Face: https://huggingface.co/gjyotin305/jacobian-lens
- Repositorio de referencia de formato: https://huggingface.co/neuronpedia/jacobian-lens
- Modelo objetivo Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo objetivo Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de ajuste: Salesforce/wikitext (no se proporciona URL directa en la información disponible)
