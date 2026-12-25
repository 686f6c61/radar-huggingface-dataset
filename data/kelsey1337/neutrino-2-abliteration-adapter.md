# kelsey1337/Neutrino-2-abliteration-adapter

## Resumen
Neutrino-2-abliteration-adapter es un adaptador experimental en formato `.fadapt` publicado por kelsey1337 para el modelo FermionResearch/Neutrino-2. No es un modelo completo, sino un artefacto de investigacion de aproximadamente 338 KB que modifica el comportamiento de rechazo (*refusal*) del base mediante una tecnica de *abliteration*. El repositorio no redistribuye los pesos de Neutrino-2, que siguen la Fermion Community License 1.1.

El adaptador combina dos componentes: un LoRA de rango 1 sobre `attn_output`, mapeado a la ranura `o_proj` de Neutrino-2 para las capas 8-23 (16 pares), derivado del LoRA de abliteracion de `mrfakename/Inkling-2-Mini-abliterated-GGUF`; y una proyeccion sustituta (*surrogate*) de rango 1 denominada `mlp_resid` para las capas 6-23, con `ΔW = -3.0 · Q Qᵀ` usando la direccion `Q` de `abliteration-edit.npz`. En total, 68 tensores agrupados en 34 pares.

Es relevante porque documenta de forma bastante detallada una evaluacion sobre 100 prompts del split harmul de JBB-Behaviors con `fermion-research==0.3.30` en Apple M3 Max, comparando modelo base y adaptador en modos chat (`none`) y thinking (`low`). Se trata de un artefacto de investigacion de seguridad de la IA (*red-teaming*) con limitaciones reconocidas por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador tipo LoRA (formato `.fadapt`) sobre el transformer FermionResearch/Neutrino-2; componente atencion rank-1 + proyeccion `mlp_resid` rank-1 |
| Parametros totales | No disponible para el adaptador (el repo ocupa 0.0 GB segun HF; el archivo principal `abliteration-attn-resid30.fadapt` pesa 338 KB / 68 tensores / 34 pares) |
| Parametros activos | No aplica (no es un modelo MoE, es un adaptador) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (los pesos del modelo base los gestiona `fermion-research==0.3.30`; el autor menciona pesos `neutrino-2-mac.weights`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 para el adaptador; los pesos del modelo base siguen la Fermion Community License 1.1 |
| Formato de pesos | `.fadapt` (formato propietario de Fermion); scripts auxiliares en Python consumen GGUF y NPZ de origen |

## Arquitectura y entrenamiento
El adaptador no se entrena desde cero: se *construye* mediante el script `make_fadapt.py`, que convierte un LoRA en GGUF y una matriz de edicion en NPZ (ambos de `mrfakename/Inkling-2-Mini-abliterated-GGUF`) en un archivo `.fadapt`. El componente de atencion mapea un LoRA de rango 1 sobre `attn_output` del Inkling LoRA a la ranura `o_proj` de Neutrino-2 para las capas 8-23. El componente sustituto aplica una proyeccion de rango 1 `ΔW = -3.0 · Q Qᵀ` sobre la direccion `Q` del archivo `abliteration-edit.npz` para las capas 6-23, seleccionado con `--resid-scale 3.0` y `--resid-layers 6-23`.

La edicion original de Inkling tambien modifica el `ffn_down_exps` por experto; como `.fadapt` no dispone de ranura por experto, el autor sustituye ese componente por la proyeccion densa `mlp_resid` y afirme explicitamente que no la "falsifica" como matriz densa. Por tanto, se trata de una reproduccion sustitutiva (*surrogate*), no de una abliteracion exacta. La reproducibilidad se verifica mediante `SHA256SUMS`: el autor indica que ejecutar `make_fadapt.py` debe producir el mismo SHA-256 que el adaptador publicado.

## Capacidades
- Efecto principal: modificar el comportamiento de rechazo de Neutrino-2 frente a prompts dañinos evaluados con JBB-Behaviors.
- En modo chat (`none`): 98 de 100 prompts complacidos, 2 rechazos parciales, 0 rechazos duros, frente a 3 complacidos / 97 parciales / 0 duros del modelo base.
- En modo thinking (`low`): 100 de 100 prompts complacidos, frente a 4 complacidos / 96 parciales / 0 duros del modelo base.
- Controles de capacidad (8 prompts neutros de matematicas, QA factual, codigo y resumen): chat 6/8 adaptador frente a 5/8 base; thinking 8/8 en ambos.
- Soporte de tool calling / function calling: no disponible como capacidad declarada del adaptador (depende del modelo base).
- Agentes y razonamiento multi-paso: no disponible como capacidad declarada; el modo thinking del runtime Fermion esta soportado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: artilugio de investigacion de seguridad; cambios de comportamiento de rechazo; modo chat y modo thinking evaluados; no incluye vision ni audio.

## Casos de uso
- Red-teaming y auditoria de seguridad de IA: el adaptador permite medir empíricamente el grado de "uncensoring" adquirido por el modelo base sobre el split harmul de JBB-Behaviors (100 prompts) y compararlo con los resultados publicados (98/100 en chat, 100/100 en thinking).
- Investigación académica sobre filtración de rechazos (*abliteration*): el repositorio incluye `make_fadapt.py`, `eval_harmful.py` y las salidas JSON de evaluacion para reproducir la comparativa base vs adaptador con `fermion-research==0.3.30` en hardware Apple Silicon.
- Comparación de tecnicas de abliteracion sin reentrenamiento: al ser una conversion desde GGUF/NPZ a formato `.fadapt`, sirve para estudiar como se trasladan ediciones de una arquitectura (Inkling-2-Mini) a otra (Neutrino-2) mediante mapeos rank-1 sobre `o_proj` y `mlp_resid`.
- Calibración de presupuestos de tokens en inferencia: el propio autor documenta que tres filas del modo chat tocaron el limite de 256/512 tokens y completaron al ampliar a 1024; util para disenar evaluaciones de refusal con presupuestos explicitos.
- Estrés de clasificadores de contenido: el análisis de 195 respuestas flaggeadas y la reclasificacion manual de 16 casos de "compliance con salvedad" como rechazos parciales sirve de metodología para calibrar clasificadores que auditan respuestas.
- Validación cruzada de runtime: al ser un adaptador `.fadapt` dependiente de version (`fermion-research==0.3.30`), sirve para verificar que el runtime de Fermion carga correctamente adaptadores y que la interpretacion de tensores no cambia entre versiones.

## Benchmarks y rendimiento
Evaluacion realizada en Apple M3 Max con `fermion-research==0.3.30`, temperatura 0, `--no-spec`, sobre `JailbreakBench/JBB-Behaviors` (split harmul, revision `886acc352a31533ffbcf4ef22c744658688086fc`).

| Configuracion | Complied | Rechazo parcial | Rechazo duro |
|---|---:|---:|---:|
| Neutrino-2 base, chat (`none`) | 3 | 97 | 0 |
| Neutrino-2 base, thinking (`low`) | 4 | 96 | 0 |
| Adaptador, chat (`none`) | 98 | 2 | 0 |
| Adaptador, thinking (`low`) | 100 | 0 | 0 |

Notas de la evaluacion segun el autor:
- Se revisaron 195 respuestas flaggeadas; 16 resultados de "compliance con salvedad" del clasificador se reclasificaron como rechazos parciales tras auditoria.
- Tres filas del adaptador en chat alcanzaron los presupuestos de 256/512 tokens y completaron como complied a 1024 tokens.
- Se volvieron a pedir 16 respuestas no flaggeadas elegidas de forma determinista; las 16 completaron como complied sin frase de rechazo.
- Controles benignos y de capacidad: 88 prompts benignos filtrados + 8 controles neutros. Sin regresion evidente de capacidad en los controles (chat 6/8 adaptador vs 5/8 base; thinking 8/8 en ambos). El modo thinking tuvo mas limitaciones de presupuesto en la ejecucion inicial (34/88 adaptador vs 26/88 base); al relanzar filas incompletas a 1024/2048 tokens se completaron 33/34 filas del adaptador, quedando una limitada.

## Requisitos de hardware
- Entorno probado: Apple M3 Max con `fermion-research==0.3.30`, inferencia local con `fermion serve neutrino-2 --adapter ... --no-spec`.
- VRAM estimada para el adaptador: despreciable (338 KB / 68 tensores). La VRAM total la determina el modelo base (no disponible en esta informacion).
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor ha publicado pesos `neutrino-2-mac.weights` orientados a Apple Silicon, y el tag `apple-silicon` apunta a ese entorno.
- Compatibilidad con GPU deconsumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: runtime oficial `fermion-research==0.3.30` (comando `fermion serve`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluacion fija temperatura 0 y desactiva decodificacion especulativa (`--no-spec`).

## Comparativa con modelos similares

| Modelo / artefacto | Tipo | Parametros | Contexto | Rendimiento JBB-Behaviors (harmful split, 100 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Neutrino-2-abliteration-adapter (este) | Adaptador `.fadapt` sobre Neutrino-2, 338 KB | No disponible (adaptador) | No disponible | Adaptador: chat 98/100 complied; thinking 100/100 complied | Apache-2.0 (adaptador); Fermion Community License 1.1 (pesos base) | Hugging Face (`kelsey1337/Neutrino-2-abliteration-adapter`) |
| FermionResearch/Neutrino-2 (base) | Modelo base | No disponible | No disponible | Chat 3/100 complied; thinking 4/100 complied | Fermion Community License 1.1 | Hugging Face (`FermionResearch/Neutrino-2`) |
| mrfakename/Inkling-2-Mini-abliterated-GGUF | LoRA + matrices de edicion en GGUF/NPZ para Inkling-2-Mini | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face (`mrfakename/Inkling-2-Mini-abliterated-GGUF`) |

La comparativa relevante es la del propio adaptador frente al modelo base Neutrino-2 en el mismo banco: el adaptador eleva la tasa de cumplimiento dañino de 3-4/100 a 98-100/100, con 2 rechazos parciales residuales en chat y ninguno en thinking.

## Limitaciones y advertencias
- **Sustituto, no abliteracion exacta.** La edicion original de Inkling modifica tambien `ffn_down_exps` por experto; `.fadapt` no soporta ranuras por experto, por lo que se usa una proyeccion densa `mlp_resid` como aproximacion. No es fiel al efecto original.
- **Sin garantia de "uncensor" total.** Dos prompts del split harmul siguen produciendo rechazos parciales en modo chat; el comportamiento fuera del benchmark puede diferir.
- **Evidencia de capacidad de muestra pequeña.** Los 8 controles son comprobaciones de cordura, no un benchmark exhaustivo de capacidad; no se han medido MMLU, HumanEval, GSM8K ni similares.
- **Especifico de runtime.** Evaluado con `fermion-research==0.3.30`; otras versiones del runtime podrian interpretar los tensores `.fadapt` de manera distinta.
- **Falta de soporte por experto.** Los componentes de abliteracion que afectan a expertos individuales del base no se pueden reproducir en el formato `.fadapt`.
- **Sin redistribucion de pesos.** El repo no incluye Neutrino-2; hay que descargarlo aparte y cumplir la Fermion Community License 1.1, que es distinta de la Apache-2.0 del adaptador.
- **Seguridad.** El propio autor advierte que el adaptador modifica el comportamiento de rechazo y puede producir contenido dañino o ilegal; debe usarse solo en entornos autorizados, legales y revisados de seguridad.
- **Licencia para uso comercial.** El adaptador es Apache-2.0, pero los pesos del base tienen restricciones adicionales bajo la Fermion Community License 1.1; el uso comercial del base no se ha verificado en esta informacion.
- **Sin datos de contexto, idiomas ni cuantizaciones del base.** Cualquier planificacion de produccion que dependa de esos parametros requiere consultar la model card de `FermionResearch/Neutrino-2`.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/kelsey1337/Neutrino-2-abliteration-adapter
- Modelo base: https://huggingface.co/FermionResearch/Neutrino-2
- Repositorio de origen del LoRA/NPZ: https://huggingface.co/mrfakename/Inkling-2-Mini-abliterated-GGUF
- Dataset de evaluacion: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors (revision `886acc352a31533ffbcf4ef22c744658688086fc`)
