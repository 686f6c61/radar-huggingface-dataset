# mlx-community/kev-9b-bf16

## Resumen

Kev-9B es un modelo de decisión (decision model) construido por Jared Palmer sobre Qwen3.5-9B-Base mediante un adaptador LoRA y una cabeza de clasificación ("pointer head") que produce probabilidades calibradas sobre registros estructurados. No es un modelo generativo al uso: su interfaz principal es `probs(encode(tok, record))`, que devuelve una distribución de probabilidad sobre decisiones discretas. El repositorio analizado, `mlx-community/kev-9b-bf16`, es un reempaquetado en formato MLX del modelo original `jaredpalmer/kev-9b`, sin cuantización y sin reentrenamiento.

La relevancia de este artefacto es doble. Por un lado, demuestra un flujo de conversión a MLX que fusiona el adaptador LoRA en fp32 sobre CPU y redondea una sola vez a bf16, con resultados idénticos bit a bit a la ruta MLX nativa de Kev pero con un tiempo de carga diez veces menor (3,8 s frente a 43,8 s) y la mitad de memoria pico (17,5 GB frente a 30,1 GB). Por otro, publica mediciones de degradación por cuantización sobre 300 registros de desarrollo, lo que permite elegir entre bf16, 8 bits y 4 bits con criterio.

El modelo tiene 8.953.801.728 parámetros (aproximadamente 9 mil millones), se distribuye bajo licencia Apache-2.0 y su tamaño de repositorio es de 17,9 GB. La arquitectura declarada en los tags es `qwen3_5`, es decir, la familia Qwen3.5, y el pipeline asignado es `text-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5-9B-Base con adaptador LoRA fusionado y cabeza de decisión (pointer head) |
| Parametros totales | 8.953.801.728 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (sin cuantizar), 8 bits y 4 bits (medidos en la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), más `head.pt` en fp32 |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-9B-Base (revisión `68c46c4b`) con un adaptador LoRA de Kev fusionado. La fusión se realiza en fp32 sobre CPU y se redondea una única vez a bf16, que es exactamente la ruta que sirve el backend MLX propio de Kev. Sobre el backbone se añade una cabeza de decisión (`head.pt`, fp32, con su temperatura ajustada) que convierte el estado oculto en probabilidades calibradas. El cargador lee el tamaño oculto desde la norma final, de modo que una tabla de embeddings cuantizada sigue dimensionando correctamente la cabeza.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. Lo que sí está documentado es el proceso de empaquetado: conversión con mlx-lm 0.31.3 y el módulo `mlx_export` de Kev, con dos añadidos al cargador (`code/mlx_export.py` y `code/mlx_model.patch`) probados contra Kev `0588f85` y propuestos en el PR `jaredpalmer/kev#302`. El repositorio incluye además `source-README.md` y `source-provenance.json` con la card y procedencia originales.

## Capacidades

- Clasificación y decisión sobre registros estructurados: devuelve una distribución de probabilidad calibrada mediante `model.probs(model.encode(tok, record))`.
- Puntuación de registros individuales con latencia de aproximadamente 0,38-0,40 s por registro en un M4 Max.
- Umbralización calibrada: la temperatura ajustada de la cabeza permite fijar umbrales de decisión con probabilidades interpretables.
- Integración con el ecosistema MLX: el backbone se carga con `mlx_lm.utils.load_model` y la cabeza se añade con el cargador de Kev.
- Cuantización configurable con degradación medida: 8 bits mantiene la precisión (0,891 frente a 0,893 en bf16) y 4 bits la reduce ligeramente (0,889) a costa de desviaciones de probabilidad de hasta 0,54.
- Generación de texto libre, tool calling, agentes, visión o audio: no disponible en la información proporcionada; el pipeline declarado es text-classification y la interfaz documentada es de scoring, no generativa.

## Casos de uso

- Enrutamiento de decisiones en producción: dado un registro estructurado (por ejemplo, una solicitud con campos normalizados), el modelo devuelve probabilidades sobre las acciones posibles y se aplica un umbral calibrado; la temperatura ajustada de la cabeza hace que ese umbral sea estable entre despliegues.
- Despliegue en hardware Apple Silicon: con la build de 8 bits el modelo ocupa 9,9 GB de memoria pico y carga en 1,9 s en un M4 Max de 64 GB, lo que permite servirlo en un portátil o en un Mac mini para tareas de scoring por lotes.
- Clasificación por lotes de alto volumen: a 0,38 s por registro y con la misma velocidad en bf16, 8 bits y 4 bits (el coste es prefill ligado a cómputo, no a lectura de pesos), el cuello de botella es la GPU y no el ancho de banda de memoria, lo que simplifica el escalado horizontal.
- Validación de pipelines de cuantización: las tablas de la model card (desviación máxima de probabilidad, número de cambios de argmax sobre 300 registros) sirven como referencia para decidir entre 8 y 4 bits en despliegues con restricciones de memoria.
- Reproducción de resultados de investigación: la build bf16 reproduce exactamente las respuestas de la ruta MLX nativa de Kev, por lo que es adecuada para replicar experimentos o auditar decisiones sin deriva numérica.
- Integración en flujos de decisión con auditoría: al conservar `head.pt` en fp32 con su temperatura y mantener la procedencia (`source-provenance.json`), el artefacto es trazable para entornos que exigen justificar cada umbral y cada cambio de versión.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre un M4 Max (64 GB) con 300 registros limpios de desarrollo (decision-v7):

| Build | max \|dp\| vs bf16 | Cambios de argmax | Precisión | s / registro | Carga | Pico MLX |
|---|---|---|---|---|---|---|
| bf16 | 0 | 0 | 0,893 | 0,40 | 3,8 s | 17,5 GB |
| Ruta LoRA MLX de Kev | 0,0000 | 0 | 0,893 | 0,40 | 43,8 s | 30,1 GB |
| 8 bits (recomendada) | 0,12 | 1 | 0,891 | 0,38 | 1,9 s | 9,9 GB |
| 4 bits | 0,54 | 11 | 0,889 | 0,38 | 1,1 s | 5,9 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 17,5 GB de pico en bf16, 9,9 GB en 8 bits y 5,9 GB en 4 bits (medido en M4 Max con 64 GB).
- GPU recomendadas: el artefacto es específico de MLX, por lo que el hardware objetivo son chips de Apple (series M). Para GPU NVIDIA no se documenta soporte en esta build.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 16 GB de memoria unificada para la build de 4 bits y 16-24 GB para la de 8 bits; bf16 requiere alrededor de 18-20 GB.
- Opciones de despliegue: MLX con mlx-lm 0.31.3 más el cargador de Kev (`kev.mlx_export.load`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: 0,38-0,40 s por registro, idéntico en las tres builds; carga de 1,1 s (4 bits), 1,9 s (8 bits) y 3,8 s (bf16).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (300 registros) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kev-9b-bf16 (MLX) | 8,95 B | no disponible | 0,893 (bf16) / 0,891 (8 bits) | Apache-2.0 | Hugging Face, MLX |
| jaredpalmer/kev-9b (original) | 8,95 B | no disponible | 0,893 | Apache-2.0 | Hugging Face |
| Ruta LoRA MLX de Kev | 8,95 B | no disponible | 0,893 | Apache-2.0 | Repositorio Kev (GitHub) |

No se dispone de datos de otros modelos de decisión comparables en la información proporcionada.

## Limitaciones y advertencias

- La build de 4 bits cambia aproximadamente 1 respuesta de cada 27 y desplaza algunas probabilidades hasta 0,54; la propia model card la desaconseja para umbrales calibrados.
- La build de 8 bits cambia 1 respuesta de cada 300 y desplaza probabilidades hasta 0,12; es la opción recomendada si se necesita reducir memoria.
- El artefacto está atado a MLX y a Apple Silicon; no se documenta una ruta de despliegue para CUDA.
- El cargador requiere aplicar un parche (`code/mlx_model.patch`) y copiar `code/mlx_export.py` al repositorio de Kev hasta que se acepte el PR `jaredpalmer/kev#302`; está probado solo contra Kev `0588f85`.
- No hay información sobre sesgos, riesgo de alucinación ni cobertura idiomática; el pipeline declarado es text-classification, no generación abierta.
- La licencia Apache-2.0 cubre el adaptador, la cabeza y Qwen3.5-9B-Base, pero conviene verificar las condiciones de Qwen3.5-9B-Base para usos comerciales concretos.
- El modelo está pensado para decisiones sobre registros con un formato concreto (decision-v7); fuera de esa distribución no hay garantías de calibración.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/kev-9b-bf16
- Modelo original: https://huggingface.co/jaredpalmer/kev-9b
- Repositorio de Kev: https://github.com/jaredpalmer/kev
- Pull request del cargador MLX: https://github.com/jaredpalmer/kev/pull/302
