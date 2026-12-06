# bigfat/Honeydick-Fuckbungalow

## Resumen

Honeydick-Fuckbungalow es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.8-27B, publicado por el usuario bigfat en Hugging Face. Se distribuye exclusivamente en formato GGUF, lo que lo orienta a inferencia local con llama.cpp y derivados (Ollama, LM Studio, etc.) más que a despliegues en servidores con vLLM o TGI. El repositorio ocupa 28,6 GB y contiene 26.895.998.464 parámetros según los datos de safetensors, coherentes con un modelo denso de aproximadamente 27B.

La model card es extremadamente escueta: el autor lo describe como su "primer modelo ajustado fino", advierte que probablemente lo eliminará cuando haga una versión mejor y lo califica como "quite overcooked" (sobrentrenado). No hay información sobre el dataset de ajuste, el método (LoRA, QLoRA, full fine-tune), la composición de datos ni los hiperparámetros empleados. La etiqueta `not-for-all-audiences` sugiere contenido para adultos en el corpus de ajuste.

Por tanto, se trata de un experimento personal sin documentación técnica ni evaluación publicada. Su relevancia práctica es limitada: sirve como referencia de cómo se distribuye un fine-tune de Qwen3 sobre GGUF, pero no como un modelo recomendable para producción. La licencia zlib es permisiva, aunque el modelo base Qwen3.8-27B puede tener sus propias condiciones que conviene verificar por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3.8-27B); detalles no disponibles |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | No disponible |
| Licencia | zlib |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen3.8-27B, un transformer denso de aproximadamente 27B parámetros. No se dispone de información sobre el número de capas, dimensiones ocultas, mecanismo de atención ni tipo de tokenizador, ya que la model card no los detalla y no se han publicado configuraciones en la información proporcionada.

Respecto al entrenamiento, el autor solo indica que es su primer fine-tune y que el resultado está "overcooked", lo que sugiere un ajuste agresivo, probablemente con pocos datos y muchas épocas, que puede haber degradado capacidades generales del modelo base. No se especifica el número de tokens de ajuste, la composición del dataset, si se usó RLHF, DPO o simplemente SFT, ni si se aplicaron técnicas como LoRA. Tampoco hay información sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional: el tag `conversational` indica que está orientado a diálogo, aunque sin evaluación publicada.
- Herencia parcial de las capacidades de Qwen3: razonamiento, código y matemáticas podrían estar presentes, pero el sobrentrenamiento puede haberlas degradado.
- Soporte de tool calling / function calling: no confirmado; depende de si el fine-tune preservó las capacidades del base.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles; el modelo base Qwen3 es multilingüe, pero el ajuste puede haber sesgado la distribución lingüística.
- Modo thinking: no disponible; no se menciona en la model card.
- Contenido para adultos: la etiqueta `not-for-all-audiences` sugiere que el ajuste está orientado a este tipo de contenido.

## Casos de uso

- Experimentación con fine-tunes de Qwen3 en local: sirve para probar el flujo de descarga, carga en llama.cpp u Ollama y evaluación cualitativa de un ajuste comunitario sin documentación.
- Investigación sobre sobrentrenamiento: útil como caso de estudio de un modelo "overcooked" para analizar degradación de capacidades frente al base.
- Generación de texto creativo para adultos: el tag `not-for-all-audiences` y el nombre sugieren este uso, siempre con las advertencias legales y éticas correspondientes.
- Pruebas de cuantización GGUF: al estar distribuido en este formato, permite comparar distintas cuantizaciones sobre un mismo checkpoint.
- Docencia sobre riesgos de fine-tunes sin evaluación: ejemplo práctico de por qué conviene publicar model cards completas y benchmarks.
- Prototipado interno no crítico: para demos locales donde no se requiera fiabilidad ni cumplimiento normativo, con revisión humana obligatoria.

No se recomienda su uso en atención al cliente, generación de código en producción, pipelines de CI/CD ni entornos regulados, dada la ausencia de evaluación y la advertencia del propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de ~27B en GGUF requiere aproximadamente 16-18 GB en cuantización Q4_K_M, 20-22 GB en Q5_K_M y 26-30 GB en Q8_0, además del espacio para el contexto KV.
- GPU recomendadas: RTX 4090 (24 GB) puede ejecutar cuantizaciones Q4 y Q5; para Q8 o contexto largo se recomienda A100 40/80 GB, H100 o RTX 6000 Ada.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantizaciones Q4/Q5; en GPUs de 16 GB solo con cuantizaciones más agresivas (Q3) y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp; vLLM y TGI requerirían convertir el GGUF a safetensors, no disponible en el repo.
- Latencia y throughput estimados: no disponibles; dependerán de la GPU y la cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Honeydick-Fuckbungalow | ~26,9B | No disponible | GGUF | zlib | Hugging Face (101 descargas) |
| Qwen/Qwen3.8-27B (base) | ~27B | No disponible en la informacion | safetensors y otros | Segun Qwen | Hugging Face |
| Fine-tunes comunitarios de Qwen3 en GGUF | ~27B | Variable | GGUF | Variable | Hugging Face |

La comparación con el modelo base es la más relevante: el fine-tune no documenta mejoras medibles y el propio autor lo califica de sobrentrenado, por lo que en la mayoría de tareas generales el base probablemente rinda mejor. No se dispone de datos de benchmarks para comparar con alternativas.

## Limitaciones y advertencias

- Modelo sin evaluación publicada: no hay benchmarks, por lo que su calidad real es desconocida.
- Sobrentrenamiento declarado por el autor ("quite overcooked"): riesgo alto de degradación de capacidades generales, repeticiones y pérdida de coherencia.
- Riesgo de alucinación: no medido; en fine-tunes agresivos suele aumentar.
- Contenido para adultos (`not-for-all-audiences`): no apto para menores ni para entornos laborales sin filtrado.
- Idiomas soportados no documentados: el ajuste puede haber reducido el multilingüismo del base.
- Licencia zlib: permisiva, pero no exime de cumplir las condiciones del modelo base Qwen3.8-27B, que deben verificarse por separado.
- El autor advierte que puede eliminar el repositorio: riesgo de desaparición del modelo.
- No apto para producción, entornos regulados ni aplicaciones críticas sin revisión humana y auditoría previa.
- Nombre del repositorio explícito: puede generar problemas en filtros corporativos o de cumplimiento.

## Enlaces

- Hugging Face: https://huggingface.co/bigfat/Honeydick-Fuckbungalow
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Perfil del autor: https://huggingface.co/bigfat
