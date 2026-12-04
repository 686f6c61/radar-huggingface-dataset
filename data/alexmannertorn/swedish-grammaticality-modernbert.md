# Alexmannertorn/swedish-grammaticality-modernbert

## Resumen
El modelo `Alexmannertorn/swedish-grammaticality-modernbert` es un clasificador de texto basado en la arquitectura ModernBERT, publicado en Hugging Face por el usuario Alexmannertorn. Por su nombre, está orientado a evaluar la gramaticalidad de textos en sueco, una tarea de clasificación binaria o multietiqueta que consiste en determinar si una oración o fragmento es gramaticalmente aceptable en dicho idioma. El repositorio tiene un tamaño de 0,6 GB y contiene pesos en formato safetensors con 149.605.633 parámetros totales.

La relevancia de este modelo radica en su encaje dentro de la familia ModernBERT, una arquitectura de encoder presentada a finales de 2024 que introduce mejoras sobre BERT clásico: atención con RoPE, alternancia de atención local y global, y un contexto nativo mucho mayor. Esto lo hace adecuado para tareas de comprensión y clasificación de texto con requisitos de contexto más amplios que los encoders tradicionales.

Sin embargo, la información pública disponible es muy limitada: la model card está generada automáticamente y no incluye detalles sobre datos de entrenamiento, licencia, idiomas soportados, hiperparámetros ni resultados de evaluación. Cualquier uso en producción debería ir precedido de una validación empírica propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 149.605.633 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ModernBERT soporta hasta 8192 tokens de forma nativa, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sueco (inferido del nombre; no confirmado en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura ModernBERT, un encoder transformer que sustituye la codificación posicional absoluta por RoPE (rotary position embeddings), alterna capas de atención local y global, y utiliza activaciones GeGLU junto con normalización RMSNorm. Estas decisiones permiten manejar contextos más largos que BERT clásico con un coste computacional contenido. El número de parámetros (aproximadamente 149,6 millones) es coherente con una variante base de ModernBERT.

No se dispone de información sobre el proceso de entrenamiento: ni el volumen de tokens, ni la composición del dataset, ni si se aplicaron técnicas de ajuste supervisado o preferencias. La model card no documenta hiperparámetros, régimen de precisión ni infraestructura de cómputo. Tampoco se especifica de qué checkpoint base de ModernBERT se partió para el ajuste fino.

## Capacidades
- Clasificación de texto: la cabecera de `text-classification` sugiere una tarea de clasificación, presumiblemente binaria (gramatical / no gramatical) o con varias etiquetas de error gramatical.
- Evaluación de gramaticalidad en sueco: por el nombre del modelo, está especializado en detectar si un texto en sueco es gramaticalmente correcto.
- Codificación de texto para extracción de características: al ser un encoder, puede emplearse para generar embeddings contextuales si se elimina la cabeza de clasificación.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no confirmadas; el nombre apunta a un uso monolingüe en sueco.

## Casos de uso
- Corrección gramatical automatizada en sueco: el modelo puede puntuar oraciones candidatas generadas por un corrector y seleccionar la variante más gramatical, integrándose en un pipeline de reescritura.
- Filtrado de datos de entrenamiento: al clasificar la gramaticalidad de corpus en sueco, sirve para descartar textos ruidosos antes de entrenar modelos generativos o de traducción.
- Evaluación de sistemas de traducción automática: comparar la tasa de oraciones gramaticales producidas por distintos motores de traducción al sueco como métrica complementaria a BLEU o COMET.
- Control de calidad en edición y publicación: revisar automáticamente textos redactados por usuarios o periodistas antes de su publicación, marcando fragmentos sospechosos.
- Herramientas de aprendizaje de idiomas: ofrecer retroalimentación inmediata a estudiantes de sueco sobre la aceptabilidad gramatical de sus respuestas escritas.
- Investigación lingüística: usar el modelo como sonda para estudiar qué construcciones el encoder considera aceptables, comparando con juicios humanos en estudios de aceptabilidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB para los pesos (149,6 M de parámetros × 4 bytes), más overhead de activaciones.
- VRAM estimada en fp16/bf16: alrededor de 0,3 GB para los pesos.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU para lotes pequeños.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes con Text Embeddings Inference (TEI), que el repositorio declara compatible.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles de Hugging Face; no se confirma soporte de llama.cpp u Ollama al ser un encoder con cabeza de clasificación.
- Latencia y throughput: no disponibles; para un encoder de 150 M de parámetros se esperan latencias de milisegundos por lote en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alexmannertorn/swedish-grammaticality-modernbert | 149,6 M | no disponible | Clasificación de gramaticalidad (sueco) | no disponible | Hugging Face |
| answerdotai/ModernBERT-base | ~149 M | 8192 tokens | Encoder base (MLM) | Apache 2.0 | Hugging Face |
| KB/bert-base-swedish-cased | ~110 M | 512 tokens | Encoder base (sueco) | CC BY 4.0 | Hugging Face |

La comparación con ModernBERT-base es la más directa por arquitectura y tamaño; el modelo de Alexmannertorn sería presumiblemente un ajuste fino de aquel. Frente a BERT sueco de la Biblioteca Nacional de Suecia (KB), la ventaja teórica de ModernBERT es su mayor contexto nativo y eficiencia, aunque no hay datos de rendimiento que lo confirmen en esta ficha.

## Limitaciones y advertencias
- La model card está generada automáticamente y no documenta sesgos, datos de entrenamiento ni evaluación; no hay garantías sobre el comportamiento del modelo.
- Licencia no especificada: no se puede asumir uso comercial sin contactar con el autor.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí de clasificaciones erróneas en dominios fuera de distribución.
- Idiomas soportados no confirmados; probablemente monolingüe en sueco, lo que limita su uso en otros idiomas.
- Longitud de contexto efectiva no verificada; aunque ModernBERT soporte 8192 tokens, el ajuste fino podría haberse hecho con secuencias más cortas.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.
- No se dispone de información sobre el checkpoint base ni sobre el dataset de ajuste, lo que dificulta reproducir o auditar el modelo.

## Enlaces
- [Modelo en Hugging Face](https://huggingface.co/Alexmannertorn/swedish-grammaticality-modernbert)
- [Paper de ModernBERT (referencia de arquitectura)](https://arxiv.org/abs/2412.13663)
- [Paper citado en los tags: Lacoste et al. (2019), Machine Learning Impact calculator](https://arxiv.org/abs/1910.09700)
- [Calculadora de impacto ML](https://mlco2.github.io/impact#compute)
