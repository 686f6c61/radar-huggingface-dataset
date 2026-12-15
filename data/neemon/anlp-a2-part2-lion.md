# neemon/anlp-a2-part2-lion

## Resumen

`neemon/anlp-a2-part2-lion` es un checkpoint de un transformer decoder-only entrenado desde cero con el optimizador Lion (sign momentum con bajo uso de memoria), desarrollado por el usuario `neemon` en el marco de la asignatura Advanced NLP (IIIT-H, Monsoon 2026) como parte de la "Assignment 2 (part2)". No es un modelo de propósito general ni un lanzamiento de produccion: es un artefacto academico que reproduce una arquitectura pequena y un pipeline de entrenamiento completo, con codigo de arquitectura, entrenamiento y evaluacion alojado en el repositorio de la asignatura.

El modelo emplea una arquitectura transformer densa con `d_model=512`, 8 capas, 8 cabezas de atencion (sin GQA, `n_kv_heads=8`), FFN densa de dimension 2048, normalizacion RMSNorm y una ventana de contexto de solo 256 tokens sobre un vocabulario de 32.000 tokens. Aunque las etiquetas de Hugging Face incluyen `mixture-of-experts`, la propia model card indica `n_routed_experts=0`, `n_shared_experts=0` y `top_k=0`, es decir, no hay componentes MoE reales en la configuracion declarada.

El pipeline declarado es `translation` y los idiomas listados son ingles, vietnamita y japones. Su relevancia es fundamentalmente didactica y comparativa: sirve para estudiar el efecto del optimizador Lion frente a alternativas como AdamW en un entrenamiento desde cero, y como referencia reproducible de un modelo de traduccion de escala muy reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (RMSNorm, FFN densa) |
| Parametros totales | No disponible (repo de 0,2 GB; el checkpoint no reporta recuento explicito) |
| Parametros activos | No aplica: `n_routed_experts=0`, `n_shared_experts=0`, `top_k=0` |
| Longitud de contexto | 256 tokens (`n_ctx`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), vietnamita (vi), japones (ja) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (PyTorch `torch.load`, `weights_only=False`) + `tokenizer.json` (libreria `tokenizers`) |

Hiperparametros adicionales declarados: `d_model=512`, `n_layers=8`, `n_heads=8`, `n_kv_heads=8`, `vocab_size=32000`, `d_ff=2048`, `norm=rmsnorm`.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de escala pequena (d_model 512, 8 capas, 8 cabezas, FFN densa de 2048 y 32.000 entradas de vocabulario) con RMSNorm. La innovacion tecnica declarada no esta en la arquitectura sino en el optimizador: Lion (sign momentum), presentado como una alternativa de bajo coste de memoria frente a Adam/AdamW, ya que solo necesita mantener un buffer de momento en lugar de los dos estados de Adam. No se declaran mecanismos adicionales como decodificacion especulativa, atencion lineal, GQA o componentes MoE activos.

El entrenamiento se realizo desde cero. La model card reporta 43.021.354 tokens objetivo puntuados (scored target tokens) y una mejor perdida de validacion de 3,8859; la mejor perplejidad de validacion figura como `nan`, lo que sugiere un fallo de registro o un problema numerico en la evaluacion y debe tratarse como dato no fiable. No se especifican la composicion del dataset, el numero de pasos, la tasa de aprendizaje, si hubo RLHF/DPO ni detalles del preentrenamiento o del corpus de traduccion. El tokenizer es compartido con el resto de modelos de la asignatura, lo que refuerza el caracter academico y comparativo del experimento.

## Capacidades

- Generacion de texto autoregresiva en el marco de una tarea de traduccion (pipeline `translation` declarado).
- Traduccion entre los idiomas listados en la model card: ingles, vietnamita y japones (la calidad real no esta documentada).
- Razonamiento y generacion de codigo: no documentado.
- Matematicas: no documentado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a los tres idiomas declarados, sin evaluacion publicada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Experimentacion academica con optimizadores: reproducir el entrenamiento desde cero con Lion y comparar curvas de perdida frente a AdamW en un modelo de 8 capas y contexto de 256 tokens; el checkpoint permite partir de pesos ya entrenados para analisis de convergencia.
- Estudio de tokenizacion multilingue: al compartir tokenizer con el resto de modelos del curso, sirve para aislar el efecto del tokenizer (32.000 tokens, en/vi/ja) en tareas de traduccion de frases cortas.
- Prototipado de traduccion de enunciados breves: con contexto de 256 tokens solo es viable para frases o parrafos muy cortos, por lo que encaja en demos de laboratorio y no en traduccion de documentos.
- Referencia base en clases y talleres: util como linea base de un transformer pequeno para ensenar carga de checkpoints PyTorch (`torch.load`), configuracion de arquitectura y evaluacion de perplejidad.
- Analisis de fallos numericos: el valor `nan` en la perplejidad de validacion lo convierte en un caso de estudio util para depurar evaluacion y estabilidad numerica en modelos pequenos.
- Comparativa de eficiencia de memoria: al entrenarse con Lion, permite medir el ahorro de memoria del optimizador en GPUs de gama media frente a AdamW con el mismo presupuesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion (3,8859) y una perplejidad de validacion marcada como `nan`, sin comparacion con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con `d_model=512`, 8 capas y vocabulario de 32.000, el checkpoint ocupa 0,2 GB en disco, por lo que la inferencia en precision completa cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos unos pocos GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, previsiblemente en todas las GPU consumer modernas; no hay datos oficiales de consumo.
- Opciones de despliegue: el formato es `model.pt` con `torch.load` y `tokenizer.json` de la libreria `tokenizers`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `neemon/anlp-a2-part2-lion` | No disponible (d_model 512, 8 capas) | 256 | MIT | Hugging Face, 0 descargas, 0 likes | Checkpoint academico, optimizador Lion |
| Otros modelos de la misma asignatura (parte 1/2) | No disponible | No disponible | No disponible | No disponible | Comparten tokenizer de 32.000 tokens |
| Modelos de traduccion pequenos tipo MarianMT | ~75M (referencia habitual) | ~512 | MIT/Apache en la mayoria de variantes | Ampliamente disponibles | No hay datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento de este modelo ni de comparativas publicadas con alternativas; la comparacion se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Modelo academico de laboratorio: no hay evidencia de calidad de traduccion ni de uso en produccion.
- Contexto muy corto (256 tokens): inviable para documentos, conversaciones largas o tareas que requieran memoria extendida.
- Perplejidad de validacion reportada como `nan`: indica un posible fallo de evaluacion o inestabilidad numerica que conviene verificar antes de reutilizar el checkpoint.
- Etiqueta `mixture-of-experts` en Hugging Face incoherente con la configuracion declarada (`n_routed_experts=0`, `top_k=0`): el modelo es denso, no MoE.
- Idiomas limitados a en, vi y ja, sin evaluacion publicada de cobertura ni de sesgos.
- Riesgo de alucinacion no medido; al ser un modelo pequeno entrenado con ~43 millones de tokens objetivo, la generacion libre sera poco fiable.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Sin soporte documentado de tool calling, agentes, vision ni audio.
- El checkpoint se carga con `weights_only=False`, lo que implica ejecutar codigo arbitrario potencialmente incluido en el fichero; conviene auditarlo antes de cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/neemon/anlp-a2-part2-lion
- Repositorio de la asignatura (arquitectura, entrenamiento y evaluacion): no disponible como URL en la informacion proporcionada.
