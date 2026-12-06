# GreenPT/metis-hybrid-4b-mlx-8bit

## Resumen

metis-hybrid-4b-mlx-8bit es una conversión a MLX en cuantización de 8 bits del modelo GreenPT/metis-hybrid-4b, que a su vez se construye sobre el backbone Qwen/Qwen3.5-4B. Lo publica el equipo de GreenPT dentro de su proyecto Gaia, y su propósito declarado es el servicio local en Apple Silicon: los pesos en 8 bits ocupan 4,5 GB en disco y se cargan mediante la librería MLX.

El modelo incorpora, junto a los pesos del backbone, una "cabeza de decisión" (decision head) y un calibrador que se distribuyen en el mismo repositorio. Según la model card, el backbone por sí solo funciona como modelo conversacional, mientras que la combinación con esa cabeza y el calibrador define el comportamiento "híbrido" que da nombre al modelo. No se detalla en la información disponible qué decide exactamente esa cabeza ni cómo se combina con la salida del backbone.

La relevancia práctica es acotada: se trata de un artefacto de despliegue para Mac con chip Apple Silicon, con 17 descargas y sin métricas publicadas. La información disponible no incluye detalles sobre arquitectura interna, datos de entrenamiento, benchmarks ni licencia, por lo que esta ficha se limita a lo verificable en los metadatos y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-4B) con cabeza de decisión y calibrador adicionales; etiqueta de arquitectura en Hugging Face: qwen3_5 |
| Parametros totales | 4.205.751.296 (4,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); no se listan otras variantes en este repositorio |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (librería mlx); repositorio de 4,5 GB |

## Arquitectura y entrenamiento

El modelo se apoya en el backbone Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,2 mil millones de parámetros. Sobre ese backbone, GreenPT añade una cabeza de decisión y un calibrador que se distribuyen junto a los pesos y la configuración. La model card no describe la arquitectura de esa cabeza, su función concreta ni el procedimiento de calibración, y tampoco aclara si el modelo base fue sometido a ajuste fino adicional o si la cabeza se entrena de forma separada.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. La conversión a MLX se realizó con el script `jobs/convert_mlx.py` del proyecto GreenPT Gaia, y el artefacto se generó el 27 de octubre de 2026. Tampoco se especifica qué método de cuantización de 8 bits se aplicó (por ejemplo, group-wise o por canal).

## Capacidades

- Generación de texto conversacional: el backbone, según la model card, funciona por sí solo como modelo de chat.
- Comportamiento híbrido: la combinación del backbone con la cabeza de decisión y el calibrador define un modo de funcionamiento adicional cuyo propósito exacto no se detalla en la información disponible.
- Ejecución local en Apple Silicon mediante MLX.
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se carga con MLX en un equipo Apple Silicon y los pesos de 4,5 GB permiten mantener un chat en memoria sin depender de servicios en la nube. Es adecuado para prototipos y uso personal en escritorio.
- Desarrollo y depuración de aplicaciones MLX: al ser una build MLX de referencia de un modelo de 4B, sirve para validar pipelines de inferencia, carga de safetensors y gestión de memoria en el ecosistema MLX antes de pasar a producción.
- Evaluación del componente de decisión: la cabeza de decisión y el calibrador incluidos permiten experimentar con el comportamiento híbrido del modelo en tareas de clasificación o enrutamiento, siempre que se consulte la documentación del modelo original para conocer su interfaz.
- Pruebas de cuantización a 8 bits: comparar esta build de 8 bits frente a los pesos originales de GreenPT/metis-hybrid-4b permite medir la degradación de calidad introducida por la cuantización en tareas concretas.
- Fine-tuning ligero sobre el backbone: el backbone Qwen3.5-4B puede reutilizarse como punto de partida para ajustes específicos en MLX, aprovechando que los pesos ya están en formato nativo para Apple Silicon.
- Entornos con requisitos de privacidad: al ejecutarse íntegramente en local, el modelo es apto para escenarios donde los datos no pueden salir del dispositivo, como pruebas internas con datos sensibles en un portátil Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el uso de memoria y la velocidad no se midieron.

## Requisitos de hardware

- VRAM o memoria unificada estimada: al menos 4,5 GB solo para los pesos en 8 bits; el consumo real no se ha medido y debe añadirse el overhead de MLX, el contexto y los tensores de activación.
- Hardware objetivo: Apple Silicon con MLX (la model card lo indica como plataforma de destino). No se mencionan GPU NVIDIA ni CUDA.
- GPU consumer: no aplica en el sentido habitual; el equivalente es un Mac con memoria unificada suficiente, aunque no se especifica un mínimo de RAM del sistema.
- Opciones de despliegue: MLX (librería declarada); no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors en MLX no es directamente portable a esas herramientas sin conversión.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GreenPT/metis-hybrid-4b-mlx-8bit | 4,2 B | no disponible | no disponible | safetensors MLX 8 bits | Objeto de esta ficha; incluye cabeza de decisión y calibrador |
| GreenPT/metis-hybrid-4b | 4,2 B (estimado, mismo backbone) | no disponible | no disponible | no disponible | Modelo original del que deriva esta build; no se dispone de sus especificaciones completas |
| Qwen/Qwen3.5-4B | 4,2 B | no disponible | no disponible | no disponible | Backbone base; la información disponible no detalla su contexto ni licencia |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La información publicada es mínima: no hay licencia declarada, lo que impide confirmar si el uso comercial está permitido. Debe consultarse el repositorio del modelo original antes de cualquier despliegue en producción.
- No se han publicado evaluaciones de calidad, benchmarks ni mediciones de latencia o memoria; el rendimiento real es desconocido.
- El componente híbrido (cabeza de decisión y calibrador) no está documentado en la información disponible; usarlo sin la documentación del modelo original puede producir resultados impredecibles.
- El modelo está empaquetado para MLX y Apple Silicon; no es directamente utilizable en stacks CUDA sin una conversión adicional.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible, pero es esperable un comportamiento similar al del backbone Qwen3.5-4B, sin garantías.
- Idiomas soportados no declarados: no se puede asegurar un rendimiento adecuado en castellano ni en otros idiomas.
- Con 17 descargas y sin likes, la comunidad de validación es prácticamente inexistente; no hay informes de terceros sobre su comportamiento.
- La fecha de creación del repositorio (octubre de 2026) y la falta de pipeline declarado sugieren un artefacto experimental más que un modelo listo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/GreenPT/metis-hybrid-4b-mlx-8bit
- Modelo original: https://huggingface.co/GreenPT/metis-hybrid-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
