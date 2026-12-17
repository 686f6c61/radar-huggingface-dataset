# baihufox/Ternary-Bonsai-2.5-27B-zhTW-neutral-LoRA

## Resumen

Ternary-Bonsai-2.5-27B-zhTW-neutral-LoRA es un adaptador LoRA publicado por el usuario baihufox sobre el modelo base prism-ml/Ternary-Bonsai-2.5-27B, un modelo de 27 000 millones de parametros con pesos ternarios cuantizados en formato PTQ1_0 GGUF. El adaptador no crea un modelo nuevo: se carga junto al base en el fork `prism` de llama.cpp y modifica el comportamiento del modelo en dos ejes concretos: forzar respuestas en chino tradicional de Taiwan (incluido el razonamiento interno) y adoptar una postura neutral y basada en hechos en temas politicos e historicos controvertidos.

El adaptador tiene rango 16, alpha 32 y afecta a 304 proyecciones (MLP, atencion y proyecciones de salida de GDN). Se entreno directamente sobre los pesos ternarios nativos del base, sin recuantizar, y con un LoRA congelado adicional activo durante el entrenamiento. El conjunto de datos es muy pequeno (unas 580 muestras en chino tradicional, mayoritariamente escritas a mano) y la evaluacion es informal, por lo que debe considerarse un adaptador experimental y de nicho mas que una solucion lista para produccion.

Su relevancia radica en que demuestra un flujo de trabajo poco comun: ajuste fino LoRA sobre pesos ternarios cuantizados de forma nativa, con un objetivo linguistico y de neutralidad muy especifico para el mercado de Taiwan. La licencia Apache 2.0 del adaptador facilita su reutilizacion, aunque la dependencia del fork de llama.cpp limita su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador) sobre transformer Qwen3.5 con pesos ternarios (base: Ternary-Bonsai-2.5-27B) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 27B (segun el nombre) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la ficha; el ejemplo de uso emplea `--ctx-size 16384` |
| Tipos de cuantizacion | Base en PTQ1_0 (ternario, 1 bit); adaptador en GGUF (rango 16, alpha 32) |
| Idiomas soportados | zh (chino tradicional de Taiwan), en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA de 353 MB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 con dropout 0.05 aplicado sobre las proyecciones MLP, de atencion y de salida de GDN del modelo base. El entrenamiento se realizo directamente sobre los pesos ternarios nativos del base, sin recuantizacion, y con un LoRA congelado adicional activo durante el proceso, de modo que el adaptador publicado se aprendio sobre ese estado previo. El modelo base pertenece a la familia Qwen3.5 y emplea pesos ternarios cuantizados en PTQ1_0, una representacion de muy baja precision (1 bit efectivo por peso) que reduce drasticamente el tamano en memoria.

El conjunto de datos consta de aproximadamente 580 ejemplos en chino tradicional, en su mayoria escritos a mano por el autor e incluyendo temas especificos de Taiwan y preguntas politicas. Cada ejemplo se renderizo en formato de chat con y sin modo de razonamiento (etiquetas think). La optimizacion uso AdamW con tasa de aprendizaje 1.5e-4, warmup y decaimiento coseno, durante 2 epocas y 79 pasos de optimizador. La perdida de validacion paso de 0.830 al inicio a 0.712 en el paso 40 (checkpoint publicado); despues del paso 40 la perdida aumento, lo que indica sobreajuste en la segunda epoca. No se publicaron los datos de entrenamiento ni el informe completo.

## Capacidades

- Generacion de texto y razonamiento en chino tradicional de Taiwan, incluyendo el contenido de las etiquetas think.
- Respuestas en chino tradicional con reduccion de caracteres simplificados, segun el objetivo declarado del adaptador.
- Postura neutral y basada en hechos en temas politicos e historicos controvertidos: expone hechos verificables y las principales posiciones sin respaldar ninguna.
- Soporte de modo de razonamiento (thinking) y modo sin razonamiento, ya que los ejemplos se renderizaron en ambos formatos.
- Capacidad multilingue limitada a zh y en, heredada del modelo base.
- No anade conocimiento nuevo: las capacidades factuales son las del modelo base.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en Taiwan: el adaptador fuerza respuestas en chino tradicional y un tono factual, adecuado para consultas de usuarios taiwaneses que rechazan el chino simplificado; se desplegaria con llama-server y el fork `prism`.
- Moderacion y respuesta a preguntas politicas: en foros o asistentes institucionales, el adaptador presenta las posiciones principales sin tomar partido, util para reducir sesgo editorial en respuestas automaticas.
- Generacion de contenido editorial en chino tradicional: redaccion de borradores y resumenes con registro neutro para medios o documentacion oficial de Taiwan.
- Asistente educativo de historia y actualidad: respuestas que enumeran hechos verificables y posturas enfrentadas, con la advertencia de que el usuario debe verificar datos criticos.
- Prototipos de investigacion sobre ajuste LoRA en pesos ternarios: el adaptador sirve como caso de estudio reproducible de entrenamiento sobre cuantizacion PTQ1_0 sin recuantizar.
- Despliegue en entornos con memoria muy limitada: al combinarse con el base ternario, el conjunto cabe en GPUs de consumo, lo que permite asistentes locales en chino tradicional.
- Evaluacion comparativa de neutralidad: util como referencia en experimentos que midan sesgo politico en modelos de lenguaje, aunque sin metrica formal publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la evaluacion es pequena e informal: aproximadamente 5 prompts revisados manualmente y una particion de validacion de 35 ejemplos, sin comparacion A/B formal ni benchmark de capacidades generales. Se observo una aceptacion de decodificacion especulativa (MTP) algo menor con el adaptador activo, en una unica prueba: alrededor del 72 % frente al 80 % sin el adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base ternario PTQ1_0 de 27B y de la longitud de contexto elegida (el ejemplo usa 16 384 tokens).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la ficha; el ejemplo de uso emplea `--n-gpu-layers 99`, lo que sugiere descarga completa en GPU si la memoria lo permite.
- Opciones de despliegue: llama.cpp en el fork `prism` de PrismML (obligatorio; no compatible con llama.cpp estandar), mediante `llama-server` con `--lora-scaled` y `--flash-attn on`.
- Latencia y throughput estimados: no disponibles; solo se menciona el impacto en la aceptacion de MTP (72 % frente a 80 %).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-zhTW-neutral-LoRA (este) | Adaptador LoRA sobre base de 27B | No disponible (ejemplo con 16 384) | Sin benchmarks formales; validacion informal | Apache 2.0 | Hugging Face, requiere fork `prism` |
| prism-ml/Ternary-Bonsai-2.5-27B (base) | 27B | No disponible | Sin datos en esta ficha | No disponible en esta ficha | Hugging Face |
| Adaptadores zhTW alternativos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria; los unicos datos verificables son los del modelo base y el propio adaptador.

## Limitaciones y advertencias

- El adaptador no anade conocimiento: el modelo base sigue cometiendo errores factuales en fechas, nombres y ubicaciones; los datos importantes deben verificarse de forma independiente.
- La neutralidad perseguida se define por el criterio del autor, no por un estandar externo, y no existe una metrica cuantificada de neutralidad politica.
- Evaluacion muy limitada (unos 5 prompts manuales y 35 ejemplos de validacion), sin comparacion A/B ni benchmarks generales.
- Sobreajuste detectado: la perdida de validacion aumento despues del paso 40 en la segunda epoca.
- Dependencia estricta del fork `prism` de llama.cpp; no carga en llama.cpp estandar.
- La decodificacion especulativa (MTP) pierde algo de aceptacion con el adaptador activo (72 % frente a 80 % en una prueba), lo que puede reducir el throughput.
- El LoRA "Uncensored" de AtomicChat no esta incluido ni redistribuido; debe obtenerse por separado.
- Los datos de entrenamiento y el informe de entrenamiento no se publicaron, lo que dificulta la reproducibilidad.
- Idiomas limitados a zh y en; el comportamiento fuera de esos idiomas no esta documentado.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial del modelo base debe verificarse en su propia ficha.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/baihufox/Ternary-Bonsai-2.5-27B-zhTW-neutral-LoRA
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B
- Fork de llama.cpp requerido: PrismML `prism` build (referenciado en la model card; sin URL directa en la informacion disponible)
