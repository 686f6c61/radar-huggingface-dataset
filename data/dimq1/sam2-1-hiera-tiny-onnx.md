# DimQ1/sam2.1-hiera-tiny-onnx

## Resumen

`DimQ1/sam2.1-hiera-tiny-onnx` es una exportación a ONNX del modelo Segment Anything 2.1 (SAM 2.1) en su variante Hiera Tiny, originalmente desarrollado por Meta AI. El repositorio, mantenido por el usuario DimQ1, distribuye el modelo como dos ficheros ONNX separados: un codificador de imagen (`encoder.onnx`, 134 MB) y un decodificador de prompts (`decoder.onnx`, 20,5 MB). La tarea principal es la generación de máscaras de segmentación a partir de imágenes y prompts de punto.

La exportación no es oficial del proyecto original, sino una versión modificada de exportaciones existentes. La principal innovación de esta versión (v2.0.0) es el plegado de formas estáticas mediante el script `fold_onnx.py`, que precalcula todo lo independiente de la imagen y reduce el tiempo de apertura del codificador de 1,8 s a 0,2 s en ONNX Runtime 1.32 sobre un portátil. Los pesos son idénticos al modelo base.

Es relevante para desarrolladores que necesiten integrar segmentación de imágenes SAM 2.1 en aplicaciones de escritorio o entornos sin PyTorch, con requisitos de arranque rápido y despliegue ligero. La licencia Apache-2.0 cubre código, pesos y exportaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Segment Anything 2.1 con backbone Hiera Tiny (transformer jerárquico para visión) |
| Parametros totales | No disponible (repo de 0,3 GB; encoder 134.223.220 bytes, decoder 20.548.743 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible (exportación ONNX; no se documenta cuantización adicional) |
| Idiomas soportados | No disponible (modelo de visión, sin idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder.onnx` y `decoder.onnx`) |

## Arquitectura y entrenamiento

SAM 2.1 es la evolución del modelo Segment Anything de Meta, diseñado para segmentación de imágenes y vídeo con prompts. La variante Hiera Tiny emplea un backbone Hiera, un transformer jerárquico con atención local y global, y un decodificador de prompts que produce máscaras a partir de puntos, cajas o máscaras de entrada. En esta exportación concreta, el decodificador está modificado para aceptar exactamente cuatro prompts de un solo punto cada uno: `point_coords` con forma 4x1x2, `point_labels` 4x1, `mask_input` 4x1x256x256 y `has_mask_input` 4. Para prompts de otro tipo debe usarse la versión v1.0.0.

El modelo base `facebook/sam2.1-hiera-tiny` fue entrenado por Meta AI con el conjunto de datos SA-V y datos de imágenes de Segment Anything. No se documentan en la información disponible el número exacto de tokens, la composición detallada del dataset ni si hubo RLHF o DPO. La innovación técnica de esta exportación es el plegado de formas mediante `fold_onnx.py`, que elimina cálculos dependientes solo de la forma de entrada; las salidas del codificador difieren como máximo 5,2e-6 y las del decodificador 2,9e-5 respecto al origen.

## Capacidades

- Segmentación de imágenes a partir de prompts de punto (exactamente cuatro puntos en esta versión).
- Generación de máscaras de segmentación para objetos en imágenes.
- Entrada opcional de máscara previa (`mask_input`) y flag `has_mask_input`.
- Ejecución en ONNX Runtime, compatible con CPU y GPU según el proveedor configurado.
- Pensado para integrarse en aplicaciones de escritorio que descargan el modelo y ejecutan inferencia local.
- No soporta prompts de caja, texto ni máscara de múltiples puntos en esta versión (usar v1.0.0 para esos casos).
- No es un modelo de lenguaje: no genera texto ni soporta tool calling ni agentes.

## Casos de uso

- **Aplicación de escritorio de recorte de objetos**: la app descarga los dos ficheros ONNX y ejecuta el codificador y el decodificador en local para segmentar objetos seleccionados por el usuario con puntos, sin depender de la nube.
- **Edición fotográfica local**: integrar el modelo en un editor de imágenes para generar máscaras de selección rápida a partir de clics del usuario, aprovechando el arranque de 0,2 s del codificador plegado.
- **Procesamiento por lotes en entornos sin PyTorch**: usar ONNX Runtime en servidores ligeros para segmentar imágenes con cuatro puntos fijos por objeto, evitando la dependencia del stack de PyTorch.
- **Etiquetado asistido de datasets**: acelerar la anotación de imágenes en herramientas internas generando máscaras iniciales a partir de puntos y refinándolas manualmente.
- **Segmentación en dispositivos con recursos limitados**: el tamaño total del repo (0,3 GB) y la ejecución ONNX permiten desplegar en portátiles o estaciones sin GPU dedicada.
- **Prototipado de pipelines de visión**: validar flujos de segmentación con SAM 2.1 en ONNX antes de migrar a la versión oficial de PyTorch o a variantes mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el encoder ocupa 134 MB en disco y el decoder 20,5 MB, por lo que la huella en memoria es reducida (del orden de cientos de MB en FP32, no confirmado).
- GPU recomendadas: no disponible; al ser ONNX Runtime, funciona en CPU y en GPU compatibles con los proveedores de ONNX Runtime (CUDA, DirectML, etc.).
- Cabe en GPU consumer: previsiblemente sí en cualquier GPU con al menos 1-2 GB de VRAM, aunque no se documenta oficialmente.
- Opciones de despliegue: ONNX Runtime (versión de referencia 1.32), integración en aplicaciones de escritorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: el codificador abre en 0,2 s frente a 1,8 s de la versión sin plegar (ONNX Runtime 1.32, un portátil). No se documentan latencias de inferencia completas ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DimQ1/sam2.1-hiera-tiny-onnx | No disponible (repo 0,3 GB) | No aplica (visión) | Sin benchmarks publicados; diferencias numéricas ≤5,2e-6 en encoder | Apache-2.0 | Hugging Face, ONNX |
| facebook/sam2.1-hiera-tiny (original) | No disponible | No aplica (visión) | Rendimiento oficial de SAM 2.1 | Apache-2.0 | Hugging Face, PyTorch |
| SAM 2.1 variantes mayores (base/large) de Meta | No disponible | No aplica (visión) | Mayor precisión a mayor coste | Apache-2.0 | Hugging Face, PyTorch |

No se dispone de datos cuantitativos de rendimiento para establecer una comparativa numérica fiable.

## Limitaciones y advertencias

- El decodificador acepta exactamente cuatro prompts de un solo punto; con menos puntos hay que repetir el último e ignorar su respuesta. Para otros formatos de prompt debe usarse la versión v1.0.0.
- No es una release oficial del proyecto SAM 2.1 de Meta; es una exportación modificada por un tercero (ver `NOTICE.md`).
- Riesgo de alucinación de máscaras en objetos ambiguos o poco contrastados, inherente a los modelos de segmentación.
- Sin soporte de prompts de texto, caja o máscara múltiple en la versión v2.0.0.
- No se documentan sesgos específicos más allá de los del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda citar el paper de SAM 2.
- Fijar siempre una etiqueta o hash de commit y verificar el SHA-256 de los ficheros, ya que el autor indica que las etiquetas publicadas no se mueven pero conviene comprobar la integridad.

## Enlaces

- Hugging Face: https://huggingface.co/DimQ1/sam2.1-hiera-tiny-onnx
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-tiny
- Paper SAM 2: https://arxiv.org/abs/2408.00714
- Fichero versionado v2.0.0: https://huggingface.co/DimQ1/sam2.1-hiera-tiny-onnx/resolve/v2.0.0/encoder.onnx
