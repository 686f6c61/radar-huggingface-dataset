# cookieshake/Qwen4-35B-A3B-Heretic-v3-KO-Gate-oQ4

## Resumen

Qwen4-35B-A3B-Heretic-v3-KO-Gate-oQ4 es una conversión al formato MLX del modelo pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate, una variante "abliterated" (sin comportamiento de rechazo) del modelo Qwen4-35B-A3B. El autor de esta conversión es cookieshake, que aplica la cuantización oQ de nivel 4 (precisión mixta con sensibilidad medida contra un proxy uniforme de 4 bits) mediante la herramienta oMLX 0.8.5 para producir un artefacto optimizado para Apple Silicon.

La relevancia de esta ficha es doble: por un lado, documenta un caso práctico de cuantización mixta para el ecosistema MLX, un formato que no suele cubrirse en las comparativas habituales de GGUF o safetensors; por otro, ilustra el fenómeno de los fine-tunes "Heretic" que eliminan los mecanismos de rechazo del modelo base, con las implicaciones éticas y de seguridad que ello conlleva.

El modelo base es un MoE (mixture of experts) con 35B de parámetros nominales y 3B activos, según el sufijo A3B de su nombre. Los pesos cuantizados ocupan 34,7 GB en el repositorio y el checkpoint safetensors declara 55.964.637.075 parámetros totales, cifra que no coincide con la nomenclatura del modelo base y que conviene tratar con cautela. La ventana de contexto, los datos de entrenamiento y los benchmarks no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (qwen4_moe), según tag del repositorio; detalles de capas y atención no disponibles |
| Parametros totales | 55.964.637.075 (según safetensors); el nombre del modelo base indica 35B |
| Parametros activos | 3B (según sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ nivel 4 (precisión mixta, sensibilidad medida contra proxy uniforme de 4 bits); 4-bit |
| Idiomas soportados | coreano (ko) declarado; cobertura multilingüe real no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors con tensores específicos de oMLX (`ngram_embedding.weight_scale`); no carga en mlx-lm estándar |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE), identificado por el tag qwen4_moe y por la nomenclatura A3B, que indica aproximadamente 3B de parámetros activos por token sobre un total nominal de 35B. La conversión aquí documentada no modifica la arquitectura: aplica cuantización oQ de nivel 4, una técnica de precisión mixta en la que la sensibilidad de cada tensor se mide frente a un proxy uniforme de 4 bits para asignar bits de forma no uniforme. El resultado son tensores MLX propietarios que incluyen `ngram_embedding.weight_scale` y que requieren oMLX en lugar de mlx-lm.

Sobre el entrenamiento no hay información en la documentación disponible: se desconoce el número de tokens, la composición del dataset, si hubo RLHF, DPO u otras etapas de alineación. El calificativo "Heretic" y las etiquetas uncensored y abliterated indican que el fine-tune upstream eliminó el comportamiento de rechazo del modelo original mediante técnicas de abliteration, pero no se detalla el procedimiento. El tokenizador incluye `tokenization_qwen4.py`, idéntico al del repositorio oficial de Qwen, y requiere `trust_remote_code`.

## Capacidades

- Generación de texto en coreano, verificado por el autor con una velocidad de aproximadamente 67 tok/s en un M1 Max de 64 GB.
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque no se documentan evaluaciones específicas.
- Comportamiento sin rechazo: el fine-tune upstream elimina las negativas del modelo, de modo que responde a peticiones que el modelo original declinaría.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo se declara coreano; el resto de idiomas no está verificado.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar empíricamente qué comportamientos se eliminan con la abliteration y cómo afecta al rendimiento general, comparándolo con el Qwen4-35B-A3B original en tareas controladas.
- Generación de texto en coreano sobre Apple Silicon: con 34,7 GB de pesos y 67 tok/s en un M1 Max, es viable para prototipos locales de redacción y resumen en coreano sin depender de la nube.
- Evaluación de cuantización oQ: sirve como caso de estudio para medir la degradación de un MoE de 35B al pasar a 4 bits mixtos, comparando salidas con el checkpoint sin cuantizar.
- Experimentación con contenido sin filtros en entornos cerrados: útil para probar la robustez de clasificadores de seguridad propios frente a modelos que no rechazan peticiones.
- Desarrollo de pipelines de inferencia MLX: el modelo documenta el flujo completo de oMLX (conversión, carga con `trust_remote_code`, verificación de velocidad) y sirve de plantilla para convertir otros MoE al ecosistema Apple.
- Docencia y divulgación: permite explicar en un taller las diferencias entre formatos GGUF, safetensors y MLX, y el impacto de la cuantización mixta en modelos con expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la velocidad de generación reportada por el autor: aproximadamente 67 tok/s en un Apple M1 Max con 64 GB de memoria unificada, cargado en oMLX 0.8.5.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos oQ4 ocupan 32,3 GB según la verificación del autor; el repositorio completo pesa 34,7 GB.
- GPU recomendadas: Apple Silicon con al menos 48 GB de memoria unificada para dejar margen al contexto y al runtime; el autor lo validó en un M1 Max de 64 GB.
- GPU consumer: no es compatible con CUDA ni con GPUs NVIDIA, ya que el formato es MLX y requiere oMLX. En Apple Silicon, un Mac con 32 GB no es suficiente; hacen falta 48 GB o más.
- Opciones de despliegue: exclusivamente oMLX 0.8.5 o superior, con `trust_remote_code` activado. No carga en mlx-lm estándar, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 67 tok/s en M1 Max 64 GB según el autor; no hay datos para otros equipos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-v3-KO-Gate-oQ4 (este) | 35B nominales, 3B activos | no disponible | MLX oQ4 | Apache 2.0 | Hugging Face, 0 descargas |
| pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate (base) | 35B nominales, 3B activos | no disponible | safetensors | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (original) | 35B nominales, 3B activos | no disponible | safetensors, GGUF | Apache 2.0 | Hugging Face |

La comparativa se limita a la cadena de derivación del propio modelo, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas equivalentes en la información proporcionada. La diferencia principal entre las tres variantes es el formato de pesos y la presencia o ausencia del fine-tune Heretic.

## Limitaciones y advertencias

- Modelo abliterated: el comportamiento de rechazo ha sido eliminado upstream, por lo que puede generar contenido dañino, ilegal o sexualmente explícito sin filtros. No es apto para aplicaciones de cara al público sin una capa de moderación propia.
- Sesgos: no documentados, pero heredados del modelo base y potencialmente amplificados por la eliminación de rechazos.
- Alucinación: sin datos de evaluación; un MoE de 3B activos tiene menor capacidad de razonamiento que modelos densos del mismo tamaño total, lo que puede aumentar la tasa de errores factuales.
- Cobertura de idiomas: solo se declara coreano; el rendimiento en castellano no está verificado y probablemente sea inferior.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y la responsabilidad legal por el contenido generado recae en el desplegador.
- Portabilidad: el formato oQ4 con tensores propietarios ata el modelo a oMLX; no hay conversión a GGUF ni a safetensors estándar disponible.
- Madurez: el repositorio tiene 0 descargas y 0 likes, fue creado en diciembre de 2026 y no cuenta con validación de la comunidad.
- Discrepancia de parámetros: el safetensors declara 55,96B de parámetros frente a los 35B del nombre, lo que sugiere posible inflación por tensores de cuantización o un error de metadatos; conviene verificarlo antes de confiar en el tamaño real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cookieshake/Qwen4-35B-A3B-Heretic-v3-KO-Gate-oQ4
- Modelo base: https://huggingface.co/pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate
- Herramienta oMLX: https://github.com/jundot/omlx
