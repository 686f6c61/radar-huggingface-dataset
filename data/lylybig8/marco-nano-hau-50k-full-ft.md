# lylybig8/Marco-Nano-hau-50k-full-ft

## Resumen

Marco-Nano-hau-50k-full-ft es un checkpoint de ajuste fino completo (full fine-tuning) publicado por el usuario lylybig8 sobre el modelo base lylybig8/Marco-Nano-Base. El repositorio se presenta como un archivo auditado de pesos finales, checkpoints intermedios retenidos y estados de optimizador/entrenador, según el manifiesto UPLOAD_MANIFEST.json incluido. La etiqueta qwen3_moe indica que la arquitectura subyacente es un transformer de mezcla de expertos (MoE) de la familia Qwen3.

La relevancia de esta ficha es limitada desde el punto de vista de evaluación práctica: no hay model card técnica, no se declaran parámetros, contexto, licencia ni idiomas, y el repositorio no registra descargas ni interacciones. El interés principal es de trazabilidad: permite inspeccionar el resultado de un proceso de fine-tuning completo sobre un modelo base propio del mismo autor, con estados de entrenamiento conservados.

El nombre sugiere un ajuste sobre 50.000 ejemplos ("50k") con un identificador "hau" no documentado. Toda la información técnica adicional debe considerarse no disponible hasta que el autor publique una model card o el manifiesto detallado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer, según tag qwen3_moe |
| Parámetros totales | no disponible (el recuento del Hub no está verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (etiqueta multilingual sin detalle) |
| Licencia | no disponible |
| Formato de pesos | safetensors; incluye estados de optimizador/entrenador |
| Modelo base | lylybig8/Marco-Nano-Base |
| Tamaño del repositorio | 33,2 GB |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

La arquitectura corresponde a un modelo de mezcla de expertos de la familia Qwen3, según la etiqueta qwen3_moe del repositorio. No se especifican el número de expertos, la dimensionalidad, el número de capas ni la ventana de contexto. El repositorio conserva pesos finales, checkpoints intermedios y estados de optimizador y trainer cuando estaban presentes en el directorio de origen, lo que sugiere un entrenamiento supervisado completo más que un ajuste con adaptadores.

No hay información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO ni innovaciones técnicas concretas. El sufijo "50k-full-ft" apunta a un fine-tuning completo sobre aproximadamente 50.000 muestras, pero el autor no documenta la naturaleza de esas muestras ni la receta de entrenamiento. Los checkpoints intermedios sin archivos de pesos se conservan tal cual y no deben asumirse reanudables.

## Capacidades

- Generación de texto y continuaciones multilingües, heredadas del modelo base, sin evaluación publicada.
- Razonamiento y código: presumibles por la familia Qwen3, pero no verificados en este checkpoint.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: declaradas mediante la etiqueta multilingual, sin lista de idiomas.
- Modo thinking: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Auditoría de fine-tuning: inspeccionar la diferencia entre los pesos de Marco-Nano-Base y este checkpoint para estudiar el efecto del ajuste sobre 50.000 muestras.
- Reproducción de entrenamiento: los estados de optimizador y trainer permiten analizar la curva de pérdida y las decisiones de hiperparámetros si el manifiesto los documenta.
- Investigación sobre MoE: comparar el comportamiento de los expertos antes y después del ajuste completo en tareas controladas.
- Evaluación de calidad de datos: usar el checkpoint como sonda para detectar sesgos o artefactos introducidos por el dataset de ajuste.
- Punto de partida para ajustes posteriores: servir como inicialización para experimentos propios, siempre que se aclare la licencia.
- Docencia y divulgación: ejemplo real de un pipeline de full fine-tuning con checkpoints retenidos y manifiesto de ficheros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio (33,2 GB) incluye pesos y estados de entrenamiento, por lo que no permite inferir el tamaño del modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin conocer el número de parámetros.
- Opciones de despliegue: vLLM, llama.cpp u Ollama solo si se generan pesos compatibles; el repositorio no incluye GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Marco-Nano-hau-50k-full-ft | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| Marco-Nano-Base | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3 (familia MoE) | no disponible en esta ficha | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de model card técnica: no se declaran parámetros, contexto, licencia ni idiomas concretos.
- Licencia no disponible: no se puede asumir uso comercial permitido.
- Riesgo de alucinación no evaluado: no hay benchmarks ni evaluaciones de seguridad.
- Los checkpoints intermedios sin pesos no son reanudables y pueden inducir a error en pipelines automáticos.
- Los adaptadores de origen pueden conservar rutas de servidor originales; es necesario cargar explícitamente el repositorio Base correspondiente.
- Cero descargas y cero interacciones: no hay evidencia de uso en producción ni validación por la comunidad.
- El recuento de parámetros del Hub no está verificado y no debe usarse para estimar VRAM.

## Enlaces

- Repositorio del modelo: https://huggingface.co/lylybig8/Marco-Nano-hau-50k-full-ft
- Modelo base: https://huggingface.co/lylybig8/Marco-Nano-Base
- Índice completo del repositorio histórico: https://huggingface.co/lylybig8/Multilingual-MoE-historical-files
