# evellee/hs-restricted-goods-distilbert

## Resumen

`evellee/hs-restricted-goods-distilbert` es un modelo publicado en Hugging Face por el usuario `evellee` el 1 de diciembre de 2026, bajo licencia MIT. Por el nombre se deduce que se trata de un ajuste fino (fine-tuning) de la familia DistilBERT orientado a la clasificación de mercancías restringidas ("restricted goods"), presumiblemente en el contexto del sistema armonizado de clasificación aduanera (HS, *Harmonized System*). El repositorio ocupa 1,0 GB, lo que es coherente con un checkpoint de DistilBERT (~66 millones de parámetros) en precisión completa junto con los ficheros del tokenizador y posibles artefactos adicionales.

La información publicada es extremadamente escasa: la model card se limita a declarar la licencia MIT y no incluye descripción del modelo, datos de entrenamiento, métricas ni instrucciones de uso. No consta pipeline declarado, no se especifican idiomas soportados y el modelo no registra descargas ni interacciones en el momento de la consulta.

A pesar de la falta de documentación, el modelo resulta relevante como ejemplo de aproximación ligera y desplegable en local a una tarea de clasificación de nicho (categorización aduanera de mercancías), donde los modelos encoder pequeños como DistilBERT ofrecen latencias bajas y requisitos de hardware mínimos frente a alternativas generativas de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, destilado de BERT-base); inferido del nombre, no confirmado en la model card |
| Parametros totales | ~66 millones (valor típico de DistilBERT; no confirmado en la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (DistilBERT admite típicamente 512 tokens; no confirmado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el tamaño del repo, 1,0 GB, sugiere pesos en precisión completa tipo PyTorch/safetensors) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la model card. Por el identificador del repositorio, se trata con alta probabilidad de un DistilBERT, un transformer encoder de ~66 millones de parámetros obtenido mediante destilación de conocimiento de BERT-base, con 6 capas, 12 cabezas de atención y dimensión oculta de 768. La tarea declarada en el nombre (clasificación de mercancías restringidas) apunta a una cabeza de clasificación por secuencias sobre etiquetas del sistema armonizado o de una taxonomía interna de restricciones.

Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset, si hubo ajuste con RLHF/DPO (poco habitual en encoders de clasificación) ni ninguna innovación técnica destacable. Cualquier afirmación sobre el proceso de entrenamiento sería especulativa y no debe asumirse.

## Capacidades

- Clasificación de texto: el uso previsto, según el nombre del modelo, es etiquetar mercancías como restringidas o no restringidas, o asignarlas a categorías del sistema armonizado.
- Codificación de frases: al derivar de DistilBERT, puede emplearse para extraer embeddings contextuales de descripciones de productos.
- Ajuste fino adicional: al ser un modelo pequeño y con licencia MIT, es viable reentrenarlo sobre taxonomías propias.
- Capacidades multilingües: no disponibles; no se declaran idiomas soportados.
- Tool calling / function calling: no disponible; no es una capacidad esperable en un encoder de clasificación.
- Razonamiento multi-paso o agentes: no disponible.
- Generación de texto libre: no disponible; un encoder de clasificación no genera texto.

## Casos de uso

- Clasificación aduanera automatizada: dado un texto descriptivo de una mercancía, el modelo puede predecir si cae en una categoría restringida, reduciendo el trabajo manual en la validación de envíos.
- Prefiltrado en pipelines de comercio electrónico: integrar el modelo como primera etapa para marcar listados de productos potencialmente restringidos antes de una revisión humana.
- Enriquecimiento de catálogos: asignar etiquetas de restricción o códigos HS a descripciones de producto en bases de datos existentes.
- Moderación de marketplaces: detectar publicaciones que infrinjan políticas de productos prohibidos con un coste computacional mínimo.
- Clasificación en local o en el borde: al ser un DistilBERT, puede ejecutarse en CPU o en GPUs de gama baja, lo que permite desplegarlo en entornos con recursos limitados.
- Base para ajuste fino específico: punto de partida para adaptar la clasificación a la normativa de una jurisdicción concreta con un dataset propio pequeño.
- Herramienta de apoyo en cumplimiento normativo: generar señales de alerta que un equipo legal o de aduanas revisa antes de la declaración final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~250-300 MB en FP32 para un DistilBERT de ~66 M de parámetros; ~130-150 MB en FP16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; una RTX 3060, RTX 4090 o incluso una iGPU son suficientes. Para lotes grandes, A10G o T4 ofrecen throughput elevado.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de memoria; también en CPU.
- Opciones de despliegue: PyTorch nativo, Hugging Face `transformers`, `optimum` (ONNX/OpenVINO), `vLLM` no aplica a encoders de clasificación, `llama.cpp` no soporta este formato, `Ollama` no aplica.
- Latencia y throughput estimados: no disponibles; en CPU, un DistilBERT suele procesar decenas de secuencias por segundo en lotes pequeños, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `evellee/hs-restricted-goods-distilbert` | ~66 M (inferido) | no disponible | Clasificación de mercancías restringidas | MIT | Hugging Face |
| `distilbert-base-uncased` | 66 M | 512 | Modelo base generalista | Apache 2.0 | Hugging Face |
| `bert-base-uncased` | 110 M | 512 | Modelo base generalista | Apache 2.0 | Hugging Face |
| `roberta-base` | 125 M | 512 | Modelo base generalista | MIT | Hugging Face |

No se dispone de métricas de rendimiento del modelo para comparar con estas alternativas. La comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Documentación prácticamente inexistente: la model card no describe arquitectura, datos ni evaluación, lo que impide validar su calidad sin pruebas propias.
- Riesgo de alucinación: en un clasificador, se traduce en falsos positivos y falsos negativos; sin métricas publicadas no puede estimarse su fiabilidad.
- Sesgos desconocidos: al no conocerse el dataset de entrenamiento, no puede evaluarse el sesgo hacia determinadas categorías, idiomas o regiones.
- Idiomas no declarados: no se especifica si funciona en castellano, inglés o varios idiomas; hay que verificarlo empíricamente.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías; conviene revisar si los datos de entrenamiento subyacentes imponen restricciones adicionales.
- Uso en producción: requiere validación con un conjunto de prueba propio antes de integrarlo en flujos de cumplimiento normativo, dado que un error de clasificación puede tener consecuencias legales o comerciales.
- Fecha de creación futura (2026): el repositorio parece reciente y sin tracción (0 descargas, 0 likes), por lo que no hay evidencia de uso en producción.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/evellee/hs-restricted-goods-distilbert)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
