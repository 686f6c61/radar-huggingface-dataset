# Lucasgitguy-co/OCR-KEV-MLX

## Resumen

OCR-KEV-MLX es la conversión al formato MLX del modelo OCR-KEV, un modelo de clasificación de documentos orientado a tareas de OCR y etiquetado de documentos (document-classification) en el contexto de vulnerabilidades conocidas (KEV, Known Exploited Vulnerabilities). Lo desarrolla el usuario Lucasgitguy-co y se publica bajo licencia Apache 2.0. No se trata de un modelo de lenguaje generativo al uso, sino de una red neuronal con arquitectura personalizada cuyos pesos se distribuyen como contenedores sin pérdida de los tensores entrenados, preservando nombres, formas y tipos de dato originales.

El repositorio tiene un tamaño de 0.0 GB y no registra descargas ni interacciones en el momento de la consulta. La model card advierte explícitamente de que la arquitectura es personalizada, por lo que llama.cpp, Ollama y mlx-lm no pueden ejecutar estos pesos directamente: es necesario cargarlos mediante el script `tensor_export.py` incluido y el código del proyecto alojado en GitHub.

La relevancia de esta ficha es acotada: se trata de un artefacto de pesos derivado de un modelo base del mismo autor, sin pipeline declarado, sin idiomas especificados y sin resultados de evaluación publicados en la información disponible. Sirve como referencia para quienes necesiten reutilizar los tensores entrenados en entornos Apple Silicon mediante MLX o convertirlos a un state dict de PyTorch para la red original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Personalizada (no compatible con llama.cpp, Ollama ni mlx-lm); red original de OCR-KEV |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los contenedores MLX son sin pérdida, con dtypes originales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores MLX de tensores (nombres, formas y dtypes originales); también exportable a state dict de PyTorch mediante `tensor_export.py` |

## Arquitectura y entrenamiento

La model card indica que la arquitectura es personalizada y que los pesos son contenedores sin pérdida de los tensores entrenados, con verificación SHA-256 de cada tensor registrada en `parameters.json` tras la escritura. No se especifica el tipo de red (transformer, CNN, híbrida u otra), ni el número de parámetros, ni la composición del dataset de entrenamiento. El modelo base es Lucasgitguy-co/OCR-KEV, del que esta versión MLX es una conversión de formato, no un reentrenamiento.

El repositorio remite a los directorios `calibration/` y `training/` del proyecto para obtener detalles sobre la calibración aplicable y el procedimiento de entrenamiento y fine-tuning. También menciona la herramienta lvw-calibrate como utilidad asociada. No se dispone de información sobre número de tokens de entrenamiento, uso de RLHF/DPO ni innovaciones técnicas concretas más allá de la preservación exacta de tensores y la exportación dual a MLX y PyTorch.

## Capacidades

- Clasificación de documentos (document-classification), según las etiquetas del repositorio.
- Procesamiento OCR en el contexto del modelo base OCR-KEV.
- Etiquetado relacionado con KEV (Known Exploited Vulnerabilities).
- Exportación de pesos a arrays MLX y a state dict de PyTorch para la red original.
- Verificación de integridad de tensores mediante SHA-256.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Clasificación de documentos en pipelines de seguridad: usar el modelo para etiquetar documentos relacionados con vulnerabilidades explotadas conocidas (KEV) y priorizar su revisión.
- Extracción OCR en flujos documentales: integrar el modelo base OCR-KEV para procesar documentos escaneados y clasificarlos según su contenido.
- Despliegue en Apple Silicon: cargar los contenedores MLX mediante `tensor_export.py` para ejecutar la red en hardware con GPU unificada de Apple.
- Conversión a PyTorch: emplear `torch_state` para obtener un state dict compatible con la red original y reutilizar los pesos en entornos PyTorch.
- Auditoría de integridad de pesos: verificar los SHA-256 de `parameters.json` para garantizar que los tensores no han sido alterados en la distribución.
- Investigación y fine-tuning: partir de los pesos originales y seguir las instrucciones de `training/` para adaptar el modelo a un corpus documental propio.
- Reproducibilidad de experimentos: usar los contenedores sin pérdida para replicar exactamente los resultados del modelo base en distintos frameworks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se indica el número de parámetros ni el tamaño de los tensores).
- GPU recomendadas: no disponible; el formato MLX está orientado a hardware Apple Silicon (família M1/M2/M3/M4), aunque no se confirma en la model card.
- Compatibilidad con GPU consumer: no confirmada; no se especifican requisitos de memoria.
- Opciones de despliegue: no es posible con vLLM, llama.cpp, Ollama ni mlx-lm según la propia model card; requiere el código del proyecto y `tensor_export.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCR-KEV-MLX | no disponible | no disponible | MLX (contenedores de tensores) | Apache 2.0 | Hugging Face, 0 descargas |
| OCR-KEV (original) | no disponible | no disponible | Pesos originales | Apache 2.0 | Hugging Face |
| OCR-KEV-GGUF | no disponible | no disponible | GGUF | Apache 2.0 | Hugging Face |

No se dispone de información sobre modelos de terceros comparables en la misma categoría (clasificación de documentos con OCR en contexto KEV) para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La arquitectura es personalizada: no se puede ejecutar con llama.cpp, Ollama ni mlx-lm, lo que limita su adopción en stacks estándar.
- No hay pipeline declarado ni idiomas especificados, lo que impide anticipar su comportamiento multilingüe.
- No se publican benchmarks, métricas de precisión ni evaluación de sesgos; el riesgo de alucinación o error de clasificación no está cuantificado.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en producción ni validación comunitaria.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las dependencias del código del proyecto y de la herramienta lvw-calibrate.
- La fecha de creación indicada (2026-12-06) es futura respecto a la información habitual de repositorios, lo que conviene contrastar antes de citar el artefacto.
- El tamaño del repositorio es 0.0 GB, lo que puede indicar que los tensores no están efectivamente alojados o que la métrica no se ha actualizado.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/OCR-KEV-MLX
- Modelo base: https://huggingface.co/Lucasgitguy-co/OCR-KEV
- Versión GGUF: https://huggingface.co/Lucasgitguy-co/OCR-KEV-GGUF
- Repositorio del proyecto: https://github.com/Gitguy268/ocr-kev
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
