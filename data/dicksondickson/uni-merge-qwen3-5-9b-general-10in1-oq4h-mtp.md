# dicksondickson/Uni-Merge-Qwen3.5-9B-General-10in1-oQ4h-mtp

## Resumen

Uni-Merge-Qwen3.5-9B-General-10in1-oQ4h-mtp es una cuantización de 4 bits del modelo fusionado Uni-Merge-Qwen3.5-9B-General-10in1, publicado por el usuario dicksondickson y derivado originalmente del trabajo de inclusionAI. El checkpoint está optimizado para su ejecución en Apple Silicon mediante MLX, la librería de aprendizaje automático de Apple, y distribuido en formato safetensors con pesos en bf16 para los tensores más sensibles.

El modelo parte de Qwen3.5, la arquitectura de la familia Qwen lanzada por Alibaba, y ha sido combinado mediante técnicas de model merging sobre diez variantes especializadas ("10in1"). La cuantización se ha realizado con oMLX 0.8.9 empleando calibración por matriz de importancia (imatrix), dejando los tensores críticos en bf16 para preservar calidad en chips Apple M3 y posteriores. El repo ocupa 6,5 GB.

Su relevancia radica en ofrecer un modelo de ~9B parámetros cuantizado a 4 bits que puede ejecutarse localmente en equipos Apple Silicon con memoria unificada, facilitando el despliegue de un modelo generalista de calidad en portátiles y estaciones de trabajo sin GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5; arquitectura exacta no disponible) |
| Parámetros totales | no disponible (según nomenclatura del repo, ~9B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (oQ4h) con tensores críticos en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen 3.5 de Alibaba, con arquitectura transformer y aproximadamente 9 000 millones de parámetros según la nomenclatura del identificador. El checkpoint original, Uni-Merge-Qwen3.5-9B-General-10in1, es un model merge que combina diez variantes especializadas de Qwen3.5 en un único modelo generalista. No se dispone de información en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineamiento como RLHF o DPO.

La cuantización se ha realizado con la herramienta oMLX 0.8.9 (variante de MLX para Apple Silicon) empleando imatrix, una técnica de calibración que ajusta los factores de cuantización según la importancia de cada peso. Los tensores más críticos se mantienen en bf16, lo que requiere chips Apple M3 o superiores para su ejecución correcta. El sufijo "mtp" del identificador indica la presencia de predicción multi-token (multi-token prediction) como cabeza auxiliar, aunque no se detallan detalles técnicos al respecto.

## Capacidades

- Generación de texto generalista, razonamiento y respuesta a instrucciones, heredadas del modelo base Qwen 3.5.
- Capacidad de model merging de diez variantes especializadas, que puede aportar cobertura en distintas tareas sin un entrenamiento adicional explícito.
- Ejecución local en Apple Silicon mediante la librería MLX y el runtime oMLX.
- Capacidades de tool calling, agentes y modo de razonamiento: no disponibles en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Soporte multilingüe: no disponible.

## Casos de uso

- Asistente de escritorio local en Mac: el modelo cuantizado a 4 bits ocupa 6,5 GB, lo que permite ejecutarlo en Apple Silicon con 16 GB o más de memoria unificada como asistente personal sin conexión.
- Prototipado de aplicaciones LLM en desarrollo: integración en flujos MLX para validar prompts, plantillas de chat y pipelines antes de mover a producción con el modelo sin cuantizar.
- Fines educativos y de investigación: estudio de técnicas de model merging (10-en-1) y de cuantización con imatrix sobre un modelo Qwen3.5 de ~9B accesible en local.
- Evaluación comparativa de cuantizaciones: benchmark sobre distintos grados de cuantización (4 bits, 8 bits, bf16) del mismo modelo base para medir pérdida de calidad.
- Aplicaciones offline en entornos con privacidad estricta: al ejecutarse en local, es adecuado para escenarios donde los datos no pueden salir del dispositivo (análisis de documentos, redacción asistida).
- Pruebas de despliegue con oMLX: validación del runtime de MLX para Apple Silicon en flujos de servidor local o notebooks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~6,5 GB para los pesos en disco; la inferencia con contexto requiere adicionalmente memoria para KV cache, estimada en varios GB según longitud de contexto.
- GPU recomendadas: chips Apple Silicon M3 o superiores (requisito explícito de los tensores en bf16), con al menos 16 GB de memoria unificada para uso cómodo.
- GPUs CUDA (A100, H100, RTX 4090) y consumer NVIDIA: no son el objetivo de este checkpoint al estar en formato MLX; sería necesaria reconversión a safetensors estándar o GGUF para su uso en esas plataformas.
- Opciones de despliegue: oMLX (runtime de referencia) y MLX; se desconoce soporte para llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible en la información proporcionada. No se dispone de datos de benchmarks ni de especificaciones de modelos comparables (otros Qwen3.5 de ~9B cuantizados o el modelo base sin cuantizar) que permitan una comparación cuantitativa fiable. La comparación cualitativa más directa sería con el modelo base `inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1` sin cuantizar (pesos bf16, tamaño mayor en disco, menor consumo de memoria tras cuantizar a cambio de una posible pérdida de precisión).

## Limitaciones y advertencias

- Al ser una cuantización a 4 bits, puede presentar pérdida de calidad frente al modelo base en tareas de razonamiento complejo o generación de código; el uso de imatrix mitiga pero no elimina esta degradación.
- Requiere Apple Silicon M3 o posterior por los tensores mantenidos en bf16; no es directamente ejecutable en generaciones anteriores o en GPUs CUDA sin conversión.
- No se dispone de información sobre longitud de contexto, idiomas soportados ni capacidades específicas (tool calling, razonamiento extendido), por lo que no se deben asumir en producción sin validación.
- Riesgo de alucinación inherente a cualquier LLM de ~9B; conviene aplicar validaciones y guardarraíles en aplicaciones sensibles.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar que el modelo base (Qwen3.5, cuyo licenciamiento puede ser distinto) imponga restricciones adicionales antes de distribución.
- El modelo base es un merge de diez variantes; el comportamiento puede ser heterogéneo según la tarea y no está documentado en la información disponible.
- Creado y actualizado en diciembre de 2026, con 0 descargas en el momento de la consulta; comunidad muy reducida y sin validación independiente conocida.

## Enlaces

- Hugging Face: https://huggingface.co/dicksondickson/Uni-Merge-Qwen3.5-9B-General-10in1-oQ4h-mtp
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Runtime oMLX: https://github.com/jundot/omlx
