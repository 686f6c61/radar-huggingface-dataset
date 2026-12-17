# MOHDMUBASHIR/ULTRON-27B-Intermediate-Adapters

## Resumen

ULTRON-27B-Intermediate-Adapters es un repositorio de adaptadores LoRA intermedios (41 en total) publicados por MOHDMUBASHIR como parte del proyecto de investigacion ULTRON / VERL-X. No es un modelo autonomo, sino el historial de entrenamiento de una serie de adaptadores PEFT aplicados sobre el modelo base Qwen/Qwen3.8-27B. Cada carpeta contiene los pesos LoRA en un paso concreto del optimizador, junto con su configuracion y registros de identidad.

El objetivo del proyecto es estudiar si el entrenamiento puede ensenar a un modelo de razonamiento a terminar su propio razonamiento (etiqueta think de cierre) en un momento adecuado, en lugar de depender de un presupuesto externo de tokens de pensamiento. Para ello se entrenan brazos con distintas senales: autentrenamiento verificado (S), destilacion con divergencia KL hacia un profesor (D1) y una variante de D1 con peso aumentado en el objetivo de cierre (D2-pilot).

El repositorio tiene un caracter estrictamente de investigacion y reproducibilidad: no incluye evaluacion final, no tiene ajuste de seguridad y su uso principal es comparar como evoluciona el comportamiento de terminacion a lo largo del entrenamiento. El tamano del repo es de 19,1 GB, con licencia `other` (Apache-2.0 con aviso de la licencia comunitaria de Qwen 1.0 por el uso de un modelo profesor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.8-27B; r = 16, alpha = 32, dropout 0 |
| Parametros totales | No disponible (adaptadores LoRA; el modelo base tiene 27B segun su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenado sobre estudiante en 4-bit nf4; el modelo base admite cuantizacion BitsAndBytes 4-bit (nf4, double quant) |
| Idiomas soportados | No disponibles |
| Licencia | other (apache-2.0-with-qwen-community-1.0-notice) |
| Formato de pesos | safetensors (adaptadores LoRA); checkpoints de optimizador no incluidos (solo hashes sha256) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 16 con alpha 32 y dropout 0, aplicados sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z` y `out_proj` del modelo base Qwen/Qwen3.8-27B (revision `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`). El entrenamiento se realizo sobre el estudiante cuantizado en 4-bit nf4 con doble cuantizacion.

Los datos de entrenamiento son soluciones verificadas a problemas de programacion publicos (split de entrenamiento de CodeContests y fuentes publicas relacionadas), sin usar items de evaluacion reservados. Se distinguen tres brazos: S (autentrenamiento verificado con entropia cruzada sobre soluciones propias verificadas como correctas), D1 (0,75 x CE + 0,25 x KL directa por buckets hacia la distribucion del profesor Qwen/Qwen3.8-Flash-Next-FP8, top-64 mas etiqueta think de cierre y cola) y D2-pilot (D1 con el termino CE del objetivo de cierre multiplicado por 4/3). Los adaptadores D1, D2-pilot, replay y H4 son obras derivadas del profesor y por tanto arrastran las condiciones de la licencia comunitaria de Qwen 1.0; los brazos S-only no usaron profesor.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Qwen/Qwen3.8-27B (capacidades heredadas del base, no documentadas en esta ficha).
- Aprendizaje de terminacion autonoma del razonamiento (etiqueta think de cierre) como objeto de estudio.
- Destilacion desde un profesor (Qwen/Qwen3.8-Flash-Next-FP8) en los brazos D1, D2-pilot, replay y H4.
- Autentrenamiento verificado sobre soluciones de programacion correctas (brazo S).
- Reproducibilidad de pasos intermedios: 41 adaptadores con configs, `KD_IDENTITY.json` y `MANIFEST.tsv` con sha256 y rutas originales.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues especificas en la informacion disponible.

## Casos de uso

- Estudio de la dinamica de terminacion del razonamiento: comparar adaptadores de distintos pasos del mismo run para observar como evoluciona la probabilidad de emitir la etiqueta think de cierre y si el modelo aprende a cerrar antes sin perder correccion.
- Reproducibilidad de experimentos de destilacion: cargar un adaptador concreto con `PeftModel.from_pretrained` y el subfolder del paso deseado para replicar exactamente el estado del entrenamiento en ese punto.
- Analisis de ablaciones entre brazos (S, D1, D2-pilot): comparar el efecto de anadir KL hacia el profesor o de ponderar el objetivo de cierre sobre el mismo modelo base y los mismos datos.
- Investigacion academica en docencia (curso CS541 de WPI): material de partida para estudiantes que quieran extender el estudio con nuevas semillas o configuraciones.
- Auditoria de artefactos de entrenamiento: usar `MANIFEST.tsv` y los sidecars `.pt.sha256` para verificar integridad de pesos y trazar cada archivo a su ruta original en el cluster.
- Base para experimentos de razonamiento eficiente: partir de un adaptador intermedio que ya muestra cierta tendencia a cerrar el razonamiento y continuar el entrenamiento con un presupuesto de pensamiento objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no reclama ningun resultado de evaluacion: la evaluacion registrada (K = 2) no se completo y no existe resultado K = 2. Solo se menciona una comparacion exploratoria pequena descrita en el repositorio de codigo, sin cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; depende del modelo base Qwen/Qwen3.8-27B. Con cuantizacion 4-bit nf4 (como en el entrenamiento) el base de 27B ocupa del orden de 14-16 GB de pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: no especificadas por el autor. Por tamano del base, se requiere al menos una GPU con 24 GB para 4-bit (RTX 3090/4090) y GPUs de datacenter (A100 40/80 GB, H100) para bf16 o mayor contexto.
- Cabe en consumer GPU: si, en 4-bit nf4 sobre RTX 3090/4090 con contexto moderado; en bf16 no cabe en consumer de 24 GB.
- Opciones de despliegue: el flujo documentado usa `transformers` + `peft` + `BitsAndBytesConfig` (4-bit nf4, double quant, compute bfloat16) con `device_map="auto"`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para estos adaptadores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ULTRON-27B-Intermediate-Adapters | LoRA sobre base 27B | No disponible | Sin evaluacion publicada | other (Apache-2.0 + aviso Qwen 1.0) | Hugging Face, 0 descargas, 0 likes |
| MOHDMUBASHIR/ULTRON-27B-D2 | LoRA sobre base 27B | No disponible | No disponible | No disponible en esta ficha | Hugging Face (adaptadores finales) |
| MOHDMUBASHIR/ULTRON-Pilot-Models | LoRA sobre base 27B | No disponible | No disponible | No disponible en esta ficha | Hugging Face (checkpoints finales reanudables) |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | No disponible en esta ficha | Apache-2.0 | Hugging Face, revision fijada |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Artefactos de investigacion: publicados para reproducibilidad y archivo, no para uso en produccion.
- Sin ajuste de seguridad: no han pasado por alineamiento de seguridad ni filtros de contenido.
- Sin evaluacion: la evaluacion registrada K = 2 no se completo; no existe resultado K = 2 y la model card no reclama ningun resultado.
- Una sola ejecucion por configuracion: los resultados pueden variar con la semilla.
- Licencia restrictiva para uso comercial a gran escala: al ser derivados de un profesor bajo la licencia comunitaria de Qwen 1.0, aplican sus condiciones; el aviso esta en `NOTICE-teacher-LICENSE.txt`.
- Requiere descargar el modelo base por separado en la revision exacta `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`; el `adapter_config.json` conserva la ruta original del cluster, por lo que hay que pasar el base explicitamente.
- Checkpoints de optimizador no incluidos: solo se conservan sus hashes sha256, por lo que no es posible reanudar el entrenamiento desde estos archivos.
- Archivos grandes deduplicados: si una carpeta no tiene `adapter_model.safetensors`, el archivo identico esta en otra carpeta indicada en `MANIFEST.tsv`.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Idiomas soportados: no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/MOHDMUBASHIR/ULTRON-27B-Intermediate-Adapters
- Adaptadores finales D2: https://huggingface.co/MOHDMUBASHIR/ULTRON-27B-D2
- Checkpoints finales reanudables: https://huggingface.co/MOHDMUBASHIR/ULTRON-Pilot-Models
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Licencia del profesor: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/236dfdf285828023ca3bcd3f37366c58a3469b13/LICENSE
- Codigo del proyecto: https://github.com/machackgo/ULTRON-VERLX
- Proyecto completo del equipo: https://github.com/machackgo/CS541-ULTRON-Team-Research
