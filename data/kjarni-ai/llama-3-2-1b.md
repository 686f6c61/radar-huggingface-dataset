# kjarni-ai/Llama-3.2-1B

## Resumen

Llama-3.2-1B es un modelo de lenguaje de 1.235.814.400 parámetros desarrollado por Meta y publicado en septiembre de 2024. Se trata del modelo base (pretrained) de la familia Llama 3.2, entrenado sobre hasta 9 billones de tokens y con una ventana de contexto de hasta 128.000 tokens. Es un transformer decoder-only multilingüe que cubre oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.

El repositorio analizado, kjarni-ai/Llama-3.2-1B, no es un fine-tuning ni una variante: es una réplica byte a byte del checkpoint original de Meta (revisión `4e20de362430cd3b72f300e6b0f18e50e7166e08`), reempaquetada por Kjarni para que sus pruebas de paridad frente a PyTorch puedan ejecutarse sin cuenta ni token de Hugging Face. Solo se sustituye la model card original por un README propio y se añade un fichero NOTICE; se omite la carpeta `original/` con el checkpoint PyTorch porque los pesos safetensors contienen el mismo modelo.

Su relevancia es doble: por un lado, sirve como referencia canónica del modelo base de 1B de Meta para validación numérica de implementaciones alternativas; por otro, al ser un modelo pretrained y no Instruct, continúa texto en lugar de seguir instrucciones, por lo que no es adecuado para chat directo. Para ese uso, el propio autor remite a kjarni-ai/Llama-3.2-1B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), pesos safetensors |
| Parametros totales | 1.235.814.400 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 128.000 tokens |
| Tipos de cuantizacion | No disponible (el repositorio publica pesos safetensors sin cuantizar) |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes |
| Licencia | Llama 3.2 Community License (Copyright Meta Platforms, Inc.) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer decoder-only característica de la familia Llama 3.2, con atención causal estándar y los mismos hiperparámetros que el checkpoint original de Meta. Según la model card, fue preentrenado sobre hasta 9 billones de tokens y soporta lecturas de hasta 128.000 tokens de contexto. No se dispone de información detallada en el material proporcionado sobre la composición exacta del dataset, el reparto por idioma ni las fases de alineación (RLHF/DPO), que corresponden al modelo Instruct y no a esta variante base.

La innovación técnica relevante en este repositorio no está en el modelo en sí, sino en el empaquetado: se conservan los pesos safetensors idénticos al original y se elimina la carpeta `original/` con el checkpoint PyTorch, de modo que el tamaño del repositorio queda en 2,5 GB. Esta decisión facilita la descarga y el uso en pipelines de validación que comparan capa por capa la salida de implementaciones alternativas (en este caso, el runtime Kjarni) con la de PyTorch.

## Capacidades

- Generación de texto por continuación: al ser un modelo pretrained, completa secuencias a partir de un prefijo, sin seguir instrucciones ni mantener un rol de asistente.
- Modelo base para fine-tuning: punto de partida para ajuste supervisado, LoRA o instrucción sobre tareas concretas.
- Capacidades multilingües en ocho idiomas oficiales (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés).
- Contexto largo de hasta 128.000 tokens, útil para tareas de continuación sobre documentos extensos.
- Referencia de paridad numérica: permite validar la corrección de implementaciones de inferencia alternativas frente a PyTorch.
- No incluye soporte nativo de tool calling ni de function calling en esta variante base.
- No incorpora modo de razonamiento explícito ni etiquetas think; tampoco capacidades de visión o audio.
- No está diseñado para razonamiento multi-paso orientado a agentes sin un ajuste posterior.

## Casos de uso

- Validación de runtimes de inferencia: usar el modelo como referencia para comparar, capa por capa, la salida de una implementación alternativa (Kjarni, llama.cpp, etc.) con la de PyTorch, detectando desviaciones numéricas en pesos y activaciones.
- Punto de partida para fine-tuning supervisado: ajustar el modelo base sobre un corpus de dominio (legal, médico, técnico) para tareas de continuación o clasificación mediante cabezas adicionales.
- Generación de texto asistida en dominios concretos: completar documentos, resúmenes o borradores a partir de prefijos, con la ventaja de su ventana de 128.000 tokens para contexto largo.
- Experimentación académica: servir como línea base de 1B parámetros en estudios de escalado, comparativas de tokenizadores o análisis de sesgos multilingües.
- Pruebas de infraestructura y CI: integrar el modelo en pipelines de integración continua para verificar que un nuevo backend de inferencia reproduce resultados deterministas.
- Prototipado de aplicaciones multilingües: construir demos de continuación de texto en los ocho idiomas soportados antes de pasar a un modelo ajustado para instrucciones.
- Evaluación de cuantizaciones: cuantizar el checkpoint y medir la degradación de perplejidad frente a los pesos originales, usando este repositorio como referencia sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card oficial de Meta (meta-llama/Llama-3.2-1B) para datos de entrenamiento, benchmarks, uso previsto y evaluaciones de seguridad, pero no reproduce cifras en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión original (bf16/fp16): en torno a 2,5 GB solo para pesos, más overhead de activaciones y caché KV, que crece con la longitud de contexto.
- En cuantización de 8 bits: aproximadamente 1,3 GB de pesos; en 4 bits, en torno a 0,7 GB, siempre añadiendo el coste de la caché KV.
- GPU recomendadas para producción: A100, H100 o L40S para servir con contexto largo; para desarrollo, cualquier GPU consumer con 8 GB o más es suficiente en cuantización.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, especialmente con cuantización de 4 u 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y el propio runtime Kjarni; también es posible usar transformers con PyTorch como referencia.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del backend, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kjarni-ai/Llama-3.2-1B (este) | 1,24 B | 128.000 | Llama 3.2 Community License | Hugging Face, safetensors | Réplica byte a byte del base de Meta; orientado a paridad |
| meta-llama/Llama-3.2-1B | 1,24 B | 128.000 | Llama 3.2 Community License | Hugging Face, safetensors y PyTorch | Checkpoint original de Meta |
| kjarni-ai/Llama-3.2-1B-Instruct | 1,24 B | 128.000 | Llama 3.2 Community License | Hugging Face | Variante ajustada para instrucciones y chat |
| Gemma 2 2B | 2,6 B | 8.192 | Gemma Terms of Use | Hugging Face | Alternativa de Google en rango similar; contexto menor |
| Qwen2.5-1.5B | 1,5 B | 32.768 | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y contexto menor |

## Limitaciones y advertencias

- No es un modelo de chat: al ser pretrained, continúa texto y no sigue instrucciones; para conversación debe usarse la variante Instruct o aplicar fine-tuning.
- Riesgo de alucinación y de generar contenido factualmente incorrecto, especialmente en tareas de conocimiento sin verificación externa.
- Sesgos conocidos: el modelo puede reflejar sesgos presentes en los datos de preentrenamiento; la model card remite a las evaluaciones de seguridad de Meta, no reproducidas aquí.
- Limitaciones idiomáticas: solo ocho idiomas están oficialmente soportados; el rendimiento fuera de ellos no está garantizado.
- Restricciones de licencia: el uso comercial está sujeto a la Llama 3.2 Community License y a la Acceptable Use Policy de Meta, incluidos los requisitos de atribución "Built with Llama".
- La ventana de 128.000 tokens no implica calidad uniforme en todo el contexto; el rendimiento en posiciones lejanas puede degradarse.
- El repositorio no incluye el checkpoint PyTorch original (`original/`), por lo que los flujos que dependan de ese formato deben descargarse del repositorio de Meta.
- Kjarni no está afiliado ni respaldado por Meta; la responsabilidad del uso recae en quien descarga el modelo.
- No se proporcionan datos de benchmarks ni de latencia en este repositorio, lo que limita la evaluación comparativa directa sin consultar fuentes externas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Llama-3.2-1B
- Modelo base original de Meta: https://huggingface.co/meta-llama/Llama-3.2-1B
- Variante Instruct del autor: https://huggingface.co/kjarni-ai/Llama-3.2-1B-Instruct
- Sitio de Kjarni: https://kjarni.ai
- Licencia Llama 3.2 (fichero en el repositorio): https://huggingface.co/kjarni-ai/Llama-3.2-1B/blob/main/LICENSE.txt
- Política de uso aceptable de Meta (fichero en el repositorio): https://huggingface.co/kjarni-ai/Llama-3.2-1B/blob/main/USE_POLICY.md
