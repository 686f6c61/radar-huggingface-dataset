# gaon12/sion_translate

## Resumen

sion_translate (identificador interno KJ-X) es un modelo de traducción bidireccional coreano-japonés desarrollado por el usuario gaon12. Se trata de un encoder-decoder de arquitectura seq2seq implementado en PyTorch con código propio, distribuido con pesos de inferencia y un tokenizador SentencePiece, pero sin los checkpoints de entrenamiento ni los datasets utilizados. El repositorio ocupa 5,0 GB, aunque los artefactos principales de inferencia (FP32 e INT8) suman aproximadamente 0,80 GB y 0,31 GB respectivamente.

El modelo resuelve un par de idiomas concreto y poco cubierto por los modelos multilingües generalistas: la traducción entre coreano y japonés en ambos sentidos. Su relevancia actual radica en la publicación de una actualización numérica de inferencia (runtime 0.1.2) que corrige el tratamiento de signos, unidades de medida, potencias y acrónimos sin necesidad de reentrenar ni sustituir los pesos. Esta revisión es parcial: no garantiza semántica numérica completa y algunos casos de omisión de cifras se bloquean con error en lugar de devolver una traducción.

La distribución es deliberadamente limitada: no es un checkpoint compatible con `AutoModel` de Transformers, requiere el paquete `sion-translate` desde GitHub y ofrece artefactos portables en safetensors y `state_dict` INT8 con manifiesto SHA-256 para evitar la ejecución de clases serializadas con pickle. La licencia es MIT y los idiomas soportados son coreano (ko) y japonés (ja).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder seq2seq (transformer) en PyTorch, código propio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (EMA), INT8 dinámico (CPU, `torch.ao`) |
| Idiomas soportados | Coreano (ko), japonés (ja) |
| Licencia | MIT |
| Formato de pesos | `.pt` (pickle), safetensors FP32, `state_dict` INT8 `.pt`, tokenizador SentencePiece (`kjx.model`, `kjx.vocab`) |

## Arquitectura y entrenamiento

La arquitectura es un encoder-decoder seq2seq de tipo transformer, implementado como código propio dentro del paquete `sion_translate` y no como un `AutoModel` de Transformers. El modelo se distribuye con un export de inferencia en FP32 con pesos EMA (`model_ema.pt`), que es la ruta recomendada y la única cubierta por la validación de la actualización numérica. Existe además un export INT8 dinámico para CPU, heredado de versiones anteriores y mantenido por compatibilidad; la model card recomienda preferir `portable/model_int8_state_dict.pt` frente al `.pt` con pickle.

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones de decodificación más allá del uso de búsqueda por haces (`num_beams`) configurable en la API de inferencia. El tokenizador es SentencePiece y se acompaña de un fichero de características de tokens (`token_features.npz`) que el objeto `Translator` localiza automáticamente junto al modelo y el tokenizador. La actualización 0.1.2 del runtime introduce un postprocesado que preserva signos espaciados, repara sufijos de unidades de medida reconocidas (incluidas unidades compuestas y potencias), protege sufijos numéricos no reconocidos y mantiene visibles los acrónimos en mayúsculas durante la traducción.

## Capacidades

- Traducción bidireccional coreano → japonés y japonés → coreano.
- Traducción por lotes mediante `translator.translate([...], target_language=..., num_beams=...)`.
- Preservación de cifras con signo, unidades de medida, unidades compuestas y potencias tras la actualización numérica 0.1.2 (por ejemplo, ± 0.05, 250mL, 3,850km², 15mile, 40mile).
- Conservación de acrónimos en mayúsculas durante la traducción.
- Detección y bloqueo de determinadas omisiones numéricas: en esos casos devuelve error en lugar de una traducción incompleta.
- Ejecución en CPU y en CUDA mediante el parámetro `device` del objeto `Translator`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento explícito.
- No soporta inferencia alojada en Transformers ni `transformers.AutoModel`.

## Casos de uso

- Localización de documentación técnica coreano-japonés: el modelo traduce por lotes textos con unidades y cifras, y la actualización 0.1.2 preserva magnitudes como 3,850km² o 250mL, lo que reduce la corrección manual en manuales y fichas de producto.
- Traducción de correspondencia empresarial: los ejemplos de la model card (solicitudes de revisión de materiales, fórmulas de cortesía para pedir el nombre) muestran un registro adecuado para correos y mensajes de oficina entre equipos coreanos y japoneses.
- Atención al cliente entre ambos mercados: se puede integrar el `Translator` en un servicio backend que traduzca mensajes entrantes de coreano a japonés y viceversa, con control de `num_beams` para ajustar calidad y latencia.
- Preprocesado en pipelines de datos multilingües: al ser código propio y ejecutable en CPU con el export INT8, encaja en procesos batch de normalización y alineación de corpus ko-ja.
- Traducción de contenido con datos numéricos sensibles: el bloqueo explícito de ciertas omisiones de cifras permite tratar los fallos como errores controlados en lugar de publicar traducciones con números incorrectos.
- Despliegue en entornos sin GPU: el export INT8 dinámico para CPU y el FP32 EMA permiten ejecutar la traducción en servidores sin acelerador, con la salvedad de que la validación numérica se realizó sobre `model_ema.pt` en CPU.
- Verificación de integridad en producción: el manifiesto `portable_manifest.json` y `sion_portable.py` permiten comprobar tamaño y SHA-256 de cada fichero antes de construir el modelo, útil en pipelines con requisitos de cadena de suministro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, FLORES completos) en la información disponible. La model card únicamente reporta una validación focalizada de la actualización numérica:

| Prueba | Resultado |
|---|---|
| Entradas intentadas en la revisión focalizada | 238 |
| Salidas devueltas | 236 |
| Entradas bloqueadas | 2 |
| Entradas de estrés numérico creadas por el autor | 72 |
| Diagnósticos existentes incluidos | 16 |
| Entradas FLORES afectadas incluidas | todas las afectadas |
| Pruebas de regresión | 98 superadas |
| chrF++ medio en el subconjunto sin dígitos | aumentó en ambas direcciones |

La model card aclara que no se trata de una repetición completa de FLORES y que siguen siendo posibles regresiones individuales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el export FP32 ocupa 0,80 GB y el INT8 0,31 GB, por lo que la huella en memoria es reducida en comparación con modelos multimillonarios en parámetros.
- GPU recomendadas: no especificadas por el autor; el modelo admite `device="cuda"` y `device="cpu"`.
- GPU de consumo: por el tamaño de los artefactos (0,80 GB FP32, 0,31 GB INT8) es previsible que quepa en GPU de consumo, aunque el autor no publica requisitos mínimos ni GPU validadas.
- Despliegue: paquete `sion-translate` instalado desde el commit `45254b8cb84e` de GitHub; `Translator` para inferencia; `inference_v1.py` como CLI; `sion_portable.py` como cargador con verificación de hashes y `translate_portable.py` como CLI portable. No compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un checkpoint de Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de parámetros y contexto de este modelo que permitan una comparación cuantitativa rigurosa con alternativas. La comparación se limita a características verificables:

| Modelo | Idiomas | Arquitectura | Licencia | Formato | Compatibilidad Transformers |
|---|---|---|---|---|---|
| sion_translate (KJ-X) | ko, ja | Encoder-decoder seq2seq propio | MIT | `.pt`, safetensors, INT8 | No |
| Alternativas multilingües de traducción | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables de traducción ko-ja con datos públicos de rendimiento.

## Limitaciones y advertencias

- Cobertura limitada a un único par de idiomas: coreano y japonés; no traduce a ni desde otros idiomas.
- La corrección numérica es parcial: no garantiza unidades arbitrarias, números escritos con palabras, aritmética ni semántica numérica completa.
- Algunas omisiones numéricas provocan un error en lugar de una traducción, lo que exige gestionar excepciones en producción.
- No es un checkpoint de Transformers: no funciona con `AutoModel` ni con inferencia alojada en Transformers, lo que limita su integración con herramientas estándar.
- El export INT8 heredado (`model_int8.pt`) usa pickle y no está cubierto por la validación de la actualización numérica; se recomienda usar `model_ema.pt` o `portable/model_int8_state_dict.pt`.
- No se distribuyen datasets ni checkpoints de entrenamiento, lo que impide auditar los datos, reproducir el entrenamiento o evaluar sesgos de forma independiente.
- No se han publicado evaluaciones de sesgos, tasas de alucinación ni métricas de calidad globales más allá de la validación focalizada descrita.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en textos largos.
- La licencia MIT permite uso comercial, pero el modelo se apoya en código propio instalado desde un commit concreto de GitHub, lo que introduce una dependencia de cadena de suministro que conviene fijar y verificar con el manifiesto SHA-256.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gaon12/sion_translate
- Repositorio de código: https://github.com/gaon12/sion_translate
- Commit del runtime 0.1.2: https://github.com/gaon12/sion_translate/commit/45254b8cb84e7725aa7b58709f060317ff4e2ab6
- Detalles de la actualización numérica: `NUMERIC_HOTFIX.md` (en el repositorio del modelo)
- Evidencia de validación: `v1_numeric_validation.json` (en el repositorio del modelo)
- Manifiesto portable: `portable/portable_manifest.json` (en el repositorio del modelo)
