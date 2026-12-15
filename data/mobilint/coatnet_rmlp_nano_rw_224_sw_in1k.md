# mobilint/coatnet_rmlp_nano_rw_224_sw_in1k

## Resumen

`coatnet_rmlp_nano_rw_224_sw_in1k` es una exportación a formato MXQ (v7) del conocido modelo de clasificación de imágenes CoAtNet en su variante nano, publicada por Mobilint dentro de su catálogo de modelos compilados para sus aceleradores Aries-RB. El backbone original procede de la librería `timm` (PyTorch Image Models) de Hugging Face, y esta versión concreta se ha recompilado y verificado para su despliegue en el runtime de Mobilint, con soporte para los modos de ejecución `single`, `multi`, `global4` y `global8`.

El modelo resuelve tareas de clasificación de imágenes a 224x224 píxeles, con pesos entrenados sobre ImageNet-1k. Su relevancia radica en que permite ejecutar un backbone híbrido conv-attention (CoAtNet) con una precisión top-1 de 0,81758 sobre las 50.000 muestras de validación de ImageNet, en un paquete de apenas 25,9 MB, lo que lo hace adecuado para inferencia en el borde o en hardware dedicado de bajo consumo.

La ficha describe la versión publicada por Mobilint, no el checkpoint original de `timm`, por lo que los detalles sobre cuantización, formatos de pesos y despliegue se refieren al artefacto MXQ distribuido en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CoAtNet (híbrido convolución + atención), variante RMLP nano, 224x224, stride window (`sw`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (formato MXQ propietario de Mobilint) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQ v7 (tamaño 25.911.755 bytes) |

## Arquitectura y entrenamiento

CoAtNet es una arquitectura híbrida que combina bloques convolucionales (para extraer características locales de bajo nivel) con bloques de auto-atención (para modelar dependencias globales), uniendo las ventajas de las CNN y de los Vision Transformers. La variante `rmlp` sustituye las capas MLP estándar por Relative-position MLP, y el sufijo `sw` indica el uso de ventanas con desplazamiento (shifted windows) en los bloques de atención. El modelo opera sobre imágenes de 224x224 píxeles.

El entrenamiento se realizó sobre ImageNet-1k según la model card original de `timm`. No se dispone de información sobre el número exacto de tokens, composición del dataset, uso de RLHF/DPO ni técnicas de aumento de datos en la documentación proporcionada. La versión publicada por Mobilint ha sido recompilada con la toolchain `2ce0bc8a4676` (release check 1.5.1, run `20261205T111608Z-6224bb5a`) y verificada sobre las 50.000 muestras de validación de ImageNet, obteniendo una retención de precisión top-1 del 99,64 % respecto al modelo original.

## Capacidades

- Clasificación de imágenes a 224x224 píxeles sobre las 1.000 clases de ImageNet-1k.
- Extracción de características visuales mediante el backbone CoAtNet (útil como encoder para tareas downstream).
- Inferencia en cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelismo o batching en el runtime de Mobilint.
- Ejecución optimizada para el acelerador Aries-RB de Mobilint.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente visual.

## Casos de uso

- Clasificación de imágenes en el borde: el modelo ocupa 25,9 MB en formato MXQ y está compilado para el acelerador Aries-RB, por lo que puede desplegarse en dispositivos de bajo consumo para etiquetar imágenes en tiempo real (por ejemplo, en cámaras industriales o domóticas) con una precisión top-1 del 81,8 % en ImageNet.
- Filtrado y moderación de contenido visual: usar la salida de las 1.000 clases como señal preliminar para detectar categorías sensibles en pipelines de subida de imágenes, combinándolo con un clasificador específico posterior.
- Pre-etiquetado en pipelines de anotación: generar etiquetas automáticas de clase ImageNet para acelerar el etiquetado humano en proyectos de visión por computador, aprovechando su bajo coste de inferencia.
- Backbone para transfer learning: extraer embeddings del CoAtNet nano y entrenar cabezas ligeras para tareas específicas (detección de defectos, clasificación médica, reconocimiento de productos) cuando no se requiere un modelo de mayor tamaño.
- Clasificación en entornos con recursos limitados: sustituir modelos más pesados (ResNet-50, ViT-Base) en aplicaciones donde la latencia y el consumo energético son críticos, manteniendo una precisión competitiva.
- Evaluación comparativa de hardware: usar el modelo como benchmark reproducible (precisión top-1 0,81758 sobre las 50.000 muestras de validación) para medir el rendimiento del acelerador Aries-RB en los distintos modos de ejecución soportados.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,81758 |
| ImageNet-1k (retención vs. original) | Top-1 retention | 99,64 % |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto pesa 25,9 MB en formato MXQ, lo que sugiere un consumo de memoria muy reducido, pero no se especifica el pico de memoria durante la ejecución.
- GPU recomendadas: el modelo está compilado específicamente para el acelerador Aries-RB de Mobilint; no se documenta soporte para GPUs convencionales (A100, H100, RTX 4090) en esta versión.
- Cabe en GPU consumer: no disponible para esta exportación MXQ; el checkpoint original de `timm` (CoAtNet nano) sí es ejecutable en GPUs consumer, pero no se proporcionan requisitos concretos.
- Opciones de despliegue: runtime de Mobilint con soporte para los modos `single`, `multi`, `global4` y `global8`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coatnet_rmlp_nano_rw_224_sw_in1k (Mobilint, MXQ) | no disponible | Imagen 224x224 | Top-1 0,81758 en ImageNet-1k | Apache-2.0 | Hugging Face (mobilint) |
| coatnet_rmlp_nano_rw_224.sw_in1k (timm, original) | no disponible | Imagen 224x224 | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm) |
| Otras variantes CoAtNet de timm (0, 1, 2, 3, 4) | no disponible | Imagen 224x224 | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm) |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría (por ejemplo, ResNet, EfficientNet o ViT nano). Los modelos comparables más directos son las demás variantes de CoAtNet publicadas por `timm`, pero no se han incluido sus métricas en esta ficha.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre ImageNet-1k, por lo que su vocabulario de salida se limita a las 1.000 clases de ese dataset; no es un clasificador de propósito general.
- Riesgo de alucinación en el sentido de clasificaciones erróneas o sobreconfiadas fuera de la distribución de entrenamiento; se recomienda validar con datos propios antes de usarlo en producción.
- Sesgos conocidos: no se documentan en la información disponible, pero los modelos entrenados en ImageNet heredan los sesgos de dicho dataset (representación desigual de clases y contextos).
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la licencia upstream de `timm` sigue siendo aplicable y esta publicación no concede derechos adicionales; conviene revisar los términos del dataset ImageNet-1k para usos concretos.
- El formato MXQ v7 es propietario de Mobilint y está ligado al acelerador Aries-RB; no es portable a otros runtimes sin reconversión.
- No se documentan requisitos de memoria, latencia ni throughput, lo que dificulta la planificación de capacidad en producción.
- El repositorio no tiene descargas ni likes registrados en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su uso en producción.
- No se ha registrado un análisis de los términos del dataset de entrenamiento (dataset_terms) durante el onboarding, según la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/coatnet_rmlp_nano_rw_224_sw_in1k
- Checkpoint original en timm: https://huggingface.co/timm/coatnet_rmlp_nano_rw_224.sw_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/coatnet_rmlp_nano_rw_224_sw_in1k
