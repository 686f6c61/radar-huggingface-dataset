# keypa/vision-adapter-probe-checkpoints

## Resumen

`keypa/vision-adapter-probe-checkpoints` no es un modelo generativo publicable, sino un conjunto de checkpoints de entrenamiento de una sonda de alineación visión-lenguaje. El autor, keypa, entrena únicamente un proyector ligero de aproximadamente 25 millones de parámetros que transforma embeddings visuales de 4096 dimensiones procedentes de un codificador MoonViT-V2 congelado al espacio oculto de 2048 dimensiones de un backbone de lenguaje Qwen/Qwen3.5-2B, también congelado. El objetivo declarado es un estudio de grokking y alineación, no la distribución de un modelo listo para producción.

El repositorio ocupa 33,8 GB y contiene checkpoints resumibles cada 100 pasos, pesos finales, registros por paso en JSONL, curvas de pérdida y logs de consola. La librería es PyTorch y la licencia es Apache 2.0. No se declara pipeline de inferencia ni idiomas soportados, y no hay resultados de benchmarks publicados.

Su relevancia es metodológica: documenta con detalle el esquema de entrenamiento (AdamW con lr 5e-4, warmup de 100 pasos, batch 16, longitud máxima de secuencia 4096, bf16, checkpointing de gradiente adaptativo según presupuesto B·L²) y permite reproducir o auditar el fenómeno de colapso de pérdida esperado tras unas 57.600 muestras vistas. Para un desarrollador que evalúe modelos, sirve como referencia de cómo se estructura un experimento de alineación con torres congeladas, no como componente listo para integrar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector tipo Hourglass sobre codificador visual MoonViT-V2 congelado y backbone Qwen/Qwen3.5-2B congelado |
| Parametros totales | Aproximadamente 25M en el proyector; el backbone y la torre visual no se entrenan ni se publican en este repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenamiento con max seq len 4096; contexto de inferencia del backbone no disponible |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen en precisión de entrenamiento, bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` de PyTorch (state dict con optimizador, scaler, monitor y RNG en los checkpoints por paso) |

## Arquitectura y entrenamiento

La arquitectura es un adaptador de proyección denominado HourglassProjector, que mapea embeddings visuales de dimensión 4096 a la dimensión oculta 2048 del LLM. Tanto MoonViT-V2 como Qwen3.5-2B permanecen congelados; solo se actualizan los pesos del proyector. El entrenamiento usa AdamW con tasa de aprendizaje 5e-4, warmup de 100 pasos y recorte de gradiente de 1.0, con batch de 16 y longitud máxima de secuencia de 4096 en bf16.

El conjunto de datos consiste en 116.000 filas transmitidas en streaming, organizadas en 6 buckets de número de imágenes (`n_vis`), con pérdida selectiva calculada solo sobre la respuesta y el token EOS. Una innovación destacable es el checkpointing de gradiente adaptativo por lote: se evalúa un presupuesto B·L² con `L_MAX=2500` y `COST_MAX=50M`, de modo que los lotes pequeños siguen la ruta rápida sin recomputación y solo los lotes del peor bucket activan checkpointing en ese paso. Los checkpoints se guardan cada 100 pasos y con una compuerta temporal de 10 minutos, y son resumibles mediante `--resume hf --resume-step K`.

## Capacidades

- Alineación visión-lenguaje: proyecta embeddings visuales de MoonViT-V2 al espacio de Qwen3.5-2B para experimentos de conexión entre modalidades.
- Estudio de grokking: los registros por paso permiten analizar la trayectoria de pérdida y la ventana de colapso esperada más allá de unas 57.600 muestras vistas.
- Reproducibilidad de entrenamiento: checkpoints resumibles con estado completo de optimizador, scaler, monitor y RNG.
- Auditoría de curvas: `probe_log.jsonl` incluye pérdida, EMA, norma de gradiente, tokens, longitud, presupuesto B·L² y bandera de checkpointing por paso.
- No se declaran capacidades de generación autónoma, tool calling, agentes, razonamiento multi-paso, matemáticas, código, audio ni modo thinking; el repositorio es una sonda de alineación, no un modelo instruido.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación sobre alineación de modalidades: cargar `projector_final_4000.pt` con `HourglassProjector(vision_dim=4096, llm_dim=2048)` para estudiar cómo un proyector de 25M de parámetros adapta representaciones visuales al espacio de un LLM de 2B con ambas torres congeladas.
- Reproducción de experimentos de grokking: reanudar desde un checkpoint intermedio con `--resume hf --resume-step K` y comparar la curva de pérdida con la ventana de colapso documentada en `probe_log.jsonl`.
- Auditoría de esquemas de checkpointing de gradiente: el registro por paso con la bandera de checkpointing y el presupuesto B·L² permite evaluar el coste y la estabilidad del enfoque adaptativo en hardware limitado.
- Docencia y formación técnica: usar las curvas `probe_curves.png` y los logs como material para explicar pérdida selectiva, warmup, recorte de gradiente y congelación de torres en un pipeline real.
- Base para experimentos propios de adaptadores: el código de carga y la configuración embebida en los checkpoints sirven de plantilla para probar otros proyectores sobre el mismo backbone Qwen3.5-2B.
- Validación de pipelines de publicación automática: el repo se actualiza automáticamente al guardar checkpoints, por lo que sirve para probar flujos de subida a Hugging Face con artefactos grandes y reanudables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona un conjunto de alineación Heldout-60 y sondas de generación cuyo seguimiento se realiza en el repositorio de entrenamiento (`docs/NEXT_STEPS.md`), sin cifras publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el conjunto completo; el proyector de aproximadamente 25M de parámetros en bf16 ocupa del orden de 50 MB, pero requiere cargar aparte MoonViT-V2 y Qwen3.5-2B, cuyos requisitos no se detallan en la información proporcionada.
- GPU recomendadas: el entrenamiento se realizó en una PRO 6000 de 96 GB según la model card; no se especifican otras GPU.
- Cabe en GPU de consumo: no confirmado; el proyector por sí solo sí cabría, pero el pipeline completo depende de las torres congeladas.
- Opciones de despliegue: carga directa con PyTorch mediante `torch.load(..., weights_only=False)` y la clase `HourglassProjector` del paquete `vision_adapter`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keypa/vision-adapter-probe-checkpoints | ~25M (proyector) | 4096 en entrenamiento | Sonda de alineación visión-lenguaje con torres congeladas | Apache 2.0 | Checkpoints en Hugging Face |
| LLaVA (adaptadores de proyección) | Proyector de decenas de millones | Depende del backbone | Alineación visión-lenguaje con proyector entrenado | Varía por versión | Público |
| BLIP-2 (Q-Former) | ~188M en Q-Former | Depende del backbone | Puente visual con consultas aprendidas | Varía por versión | Público |

La comparación es orientativa: este repositorio no publica el modelo completo ni métricas, por lo que no es directamente equiparable a adaptadores de visión-lenguaje distribuidos para uso general.

## Limitaciones y advertencias

- No es un modelo liberado: la propia model card indica que se trata de una sonda de alineación para un estudio de grokking, no de un modelo para producción.
- Los checkpoints por paso requieren `weights_only=False` porque embeben optimizador, RNG y estado del monitor; solo deben cargarse archivos de confianza, como los de este repositorio.
- El backbone Qwen3.5-2B y la torre MoonViT-V2 no se incluyen en el repositorio; sin ellos el proyector no es funcional.
- No hay evaluación publicada de calidad, sesgos ni alucinación; no se dispone de datos sobre comportamiento generativo.
- Idiomas soportados no disponibles, lo que impide garantizar cobertura multilingüe.
- El tamaño del repositorio (33,8 GB) y la acumulación de checkpoints cada 100 pasos implican costes de almacenamiento y descarga considerables.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero al no ser un modelo completo no hay garantías de idoneidad para despliegues comerciales.
- La ventana de colapso de pérdida esperada tras unas 57.600 muestras vistas sugiere que los checkpoints posteriores pueden no ser representativos de un comportamiento estable.

## Enlaces

- Hugging Face: https://huggingface.co/keypa/vision-adapter-probe-checkpoints
- Repositorio de entrenamiento: no disponible en la información proporcionada (la model card lo menciona sin enlace)
- Documentación de siguientes pasos (`docs/NEXT_STEPS.md`): no disponible en la información proporcionada
- Paper o blog del estudio de grokking: no disponible
