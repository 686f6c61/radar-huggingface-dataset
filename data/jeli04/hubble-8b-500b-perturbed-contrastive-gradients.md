# jeli04/hubble-8b-500b-perturbed-contrastive-gradients

## Resumen

`jeli04/hubble-8b-500b-perturbed-contrastive-gradients` es un artefacto de investigacion, no un modelo de lenguaje listo para inferencia. Contiene los gradientes contrastivos ∇M del modelo `allegrolab/hubble-8b-500b_toks-perturbed-hf` (8.000 millones de parametros, entrenado sobre 500.000 millones de tokens), calculados como la diferencia entre el gradiente medio sobre textos que **no** formaron parte de su conjunto de entrenamiento (no miembros) y el gradiente medio sobre textos que si lo hicieron (miembros).

El artefacto esta orientado a estudios de *machine unlearning*, privacidad diferencial e influence functions: la direccion ∇M permite modificar los pesos del modelo base para suprimir el recuerdo de datos especificos de entrenamiento (o, en sentido inverso, reforzarlo). Es relevante porque publica gradientes brutos a escala de un modelo de 8B con 1.009 registros estratificados por nivel de duplicacion, un recurso poco frecuente para reproducir experimentos de memorizacion.

El repositorio ocupa 31,4 GB y contiene un unico tensor fp32 por modulo (252 modulos lineales de 36 capas) en formato safetensors, acompanado de metadatos con los identificadores de registro. El autor advierte de que el recalculo no es reproducible bit a bit: dos ejecuciones identicas pueden diferir hasta un 0,8 % por modulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 36 capas; el artefacto contiene gradientes de 252 modulos lineales (`self_attn.{q,k,v,o}_proj`, `mlp.{gate,up,down}_proj`) del modelo base Hubble 8B |
| Parametros totales | ~8.000 millones en el modelo base (no es un checkpoint de pesos) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 1.024 tokens (truncado usado en el calculo del gradiente); contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (`wikipedia/grad.safetensors`, 31,4 GB); un tensor fp32 por modulo, clave = nombre del modulo, forma `[1, O*I]` |

## Arquitectura y entrenamiento

El modelo base, `allegrolab/hubble-8b-500b_toks-perturbed-hf`, es un transformer de 36 capas con 8.000 millones de parametros, entrenado con 500.000 millones de tokens y sometido a una perturbacion por duplicacion de registros de entrenamiento (dataset "perturbed"). No se dispone de informacion sobre la composicion del dataset, regimen de RLHF/DPO ni innovaciones tecnicas del modelo base.

El artefacto de gradientes se calculo sobre textos del dataset `allegrolab/passages_wikipedia`, truncados a 1.024 tokens: 744 registros marcados como miembros (`duplicates >= 1`) y 265 como no miembros (`duplicates == 0`), tomados del split de direccion y estratificados por nivel de duplicacion, sin usar los splits de validacion y test. La perdida empleada es el NLL medio por token, de modo que textos largos y cortos pesan igual, evaluada con el modelo en bf16 y con gradientes acumulados en fp32. Los gradientes son **brutos**: sin precondicionamiento Fisher ni EK-FAC y sin normalizacion. El signo importa: avanzar en contra de ∇M (`θ − η·∇M`) incrementa la perdida en miembros frente a no miembros y suprime la memorizacion.

## Capacidades

- Generacion de texto: no disponible (el artefacto no es un modelo generativo, sino un conjunto de gradientes).
- Cine de influencia: permite aplicar direcciones de gradiente a los pesos del modelo base para suprimir o reforzar memorizacion de datos concretos.
- Machine unlearning: soporte de experimentos de desaprendizaje con 1.009 registros etiquetados como miembros / no miembros.
- Privacidad diferencial y auditoria de memorizacion: base para medir o mitigar la exposicion de datos de entrenamiento.
- Compatibilidad directa con el repositorio hermano `jeli04/hubble-8b-500b-perturbed-curvature-dclm10M`, que aporta precondicionadores EK-FAC y Fisher diagonales correspondientes a los mismos modulos.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Multilingue: no disponible.
- Capacidades especiales de vision, audio o thinking mode: no disponibles.

## Casos de uso

- Experimentos de *machine unlearning*: aplicar descenso en contra de ∇M sobre los 252 modulos lineales y medir la caida de probabilidad de los textos miembro frente a los no miembro, sin reentrenar el modelo con datos de referencia.
- Auditoria de memorizacion en modelos de 8B: usar la direccion ∇M como puntuacion de identidad para comparar que registro puede haber sido memorizado y con que fuerza, con datos de `passages_wikipedia`.
- Estudio de influence functions a escala: validar estimadores de influencia sobre pesos reales de 8B en lugar de modelos toy de menor tamano.
- Reproducibilidad de metodologias de privacidad diferencial: emplear los identificadores de registro incluidos en los metadatos y el splitting estratificado por duplicacion para reproducir la seleccion de miembros y no miembros.
- Benchmark de precondicionadores: combinar ∇M con los EK-FAC y Fisher diagonales del repositorio de curvatura para medir el efecto del precondicionamiento en la direccion de supresion.
- Investigacion academica sobre duelos de privacidad: comparar la perdida de utilidad en tareas generales cuando se aplica `θ − η·∇M` con distintos valores de η.
- Formacion tecnica: material docente sobre como se calculan gradientes contrastivos de miembros frente a no miembros con perdida NLL por token truncada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 31,4 GB para el safetensors; se recomienda tener ~64 GB libres si se carga completo en memoria fp32.
- VRAM estimada: no aplica a inferencia (no hay pesos de modelo); cargar tensores uno a uno con `safe_open` requiere solo unos pocos cientos de MB de RAM/VRAM por modulo (el mayor es `mlp.down_proj`).
- GPU recomendadas: una GPU de 24 GB (RTX 3090/4090) es suficiente para procesar modulo a modulo; para aplicar las direcciones simultaneamente a los 8B parametros del modelo base conviene A100 80 GB o H100 80 GB.
- Cabe en GPU de consumo: si, procesando los modulos secuencialmente; no en una sola carga completa sin cuantizacion.
- Opciones de despliegue: no aplica a vLLM, llama.cpp, Ollama ni TGI (es un conjunto de gradientes); se usa con `huggingface_hub` + `safetensors` + PyTorch.
- Latencia y throughput: no disponibles; el calculo original se hizo sobre 1.009 textos truncados a 1.024 tokens en bf16, con diferencias de hasta ~0,8 % por modulo entre ejecuciones.

## Comparativa con modelos similares

| Artefacto | Modelo base | Contenido | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jeli04/hubble-8b-500b-perturbed-contrastive-gradients` | Hubble 8B (500B tokens, perturbed) | Gradientes contrastivos brutos de 252 modulos | 31,4 GB | no disponible | Hugging Face |
| `jeli04/hubble-8b-500b-perturbed-curvature-dclm10M` | Hubble 8B (500B tokens, perturbed) | Precondicionadores EK-FAC y Fisher diagonales | no disponible | no disponible | Hugging Face |
| `allegrolab/hubble-8b-500b_toks-perturbed-hf` | — | Modelo base completo | no disponible | no disponible | Hugging Face |

No se han localizado otros artefactos de gradientes contrastivos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no puede usarse para generacion, tool calling ni nada del estilo; requiere el modelo base `allegrolab/hubble-8b-500b_toks-perturbed-hf` para cualquier aplicacion.
- Licencia no declarada: sin licencia explicita no se puede confirmar el uso comercial; verificar antes de cualquier uso.
- Idiomas no declarados: el dataset de referencia es `passages_wikipedia`, pero no se especifica la composicion linguistica.
- Reproducibilidad: PyTorch con atencion memory-efficient tiene backward no determinista; el autor reporta diferencias de hasta ~0,8 % por modulo entre ejecuciones identicas.
- Cobertura limitada: solo 1.009 registros del split de direccion; no se usaron validacion ni test. Los gradientes no estan normalizados ni precondicionados, lo que sesga su magnitud por modulo.
- Sesgos: al derivarse de `passages_wikipedia` y del dataset perturbado, los resultados reflejan la distribucion de duplicacion del dataset, no la del modelo en general.
- Riesgo de alucinacion: no aplica a un artefacto de gradientes, pero cualquier conclusion extraida de el hereda los sesgos del modelo base y del muestreo de miembros/no miembros.
- El signo debe respetarse: aplicar `θ + η·∇M` en lugar de `θ − η·∇M` incrementa la memorizacion, no la reduce.

## Enlaces

- Repositorio: https://huggingface.co/jeli04/hubble-8b-500b-perturbed-contrastive-gradients
- Modelo base: https://huggingface.co/allegrolab/hubble-8b-500b_toks-perturbed-hf
- Dataset: https://huggingface.co/datasets/allegrolab/passages_wikipedia
- Precondicionadores relacionados: https://huggingface.co/jeli04/hubble-8b-500b-perturbed-curvature-dclm10M
