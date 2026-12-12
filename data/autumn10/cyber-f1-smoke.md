# autumn10/Cyber-F1-smoke

## Resumen

Cyber-F1-smoke es un adaptador LoRA publicado por el usuario autumn10 sobre el modelo base DuyTa/Cyber-F1. Se trata de un fine-tuning por supervisión (SFT) realizado con TRL y PEFT, orientado a generación de texto conversacional. El repositorio contiene pesos en formato safetensors con un total de 35.107.181.936 parámetros, lo que sitúa al modelo base en la franja de los 35.000 millones de parámetros, y ocupa 48,8 GB en disco.

El modelo hereda la arquitectura del modelo base, etiquetada en Hugging Face como `qwen3_5_moe`, lo que sugiere una arquitectura Mixture of Experts de la familia Qwen 3.5. También aparece la etiqueta `image-text-to-text` y `compressed-tensors`, lo que indica capacidades multimodales y compatibilidad con pesos comprimidos. El adaptador se distribuye como un artefacto PEFT independiente que debe cargarse junto al modelo base.

La relevancia de esta ficha es limitada: el repositorio tiene cero descargas y cero likes, la model card es una plantilla autogenerada por TRL sin información sustantiva sobre datos de entrenamiento, hiperparámetros o evaluación, y no se declara licencia ni idiomas soportados. Debe tratarse como un experimento de fine-tuning en fase temprana más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (etiqueta `qwen3_5_moe` en Hugging Face; heredada del modelo base) |
| Parametros totales | 35.107.181.936 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye la etiqueta `compressed-tensors`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |
| Modelo base | DuyTa/Cyber-F1 |
| Tecnica de ajuste | LoRA + SFT con TRL 0.22.2 y PEFT 0.21.0 |
| Tamano del repositorio | 48,8 GB |

## Arquitectura y entrenamiento

El adaptador se entrena sobre DuyTa/Cyber-F1, un modelo cuya etiqueta de arquitectura en Hugging Face es `qwen3_5_moe`, es decir, un transformer con capas Mixture of Experts. No se dispone de información sobre el número de expertos, el ratio de activación, la dimensión oculta ni la longitud de contexto nativa del modelo base. La presencia de la etiqueta `image-text-to-text` apunta a que el modelo base incorpora un codificador visual y admite entradas multimodales, aunque el adaptador se publica con pipeline `text-generation`.

El entrenamiento consiste en un SFT (supervised fine-tuning) con LoRA, gestionado mediante TRL y PEFT. La model card no documenta el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF o DPO posterior, ni los hiperparámetros del LoRA (rango, alpha, módulos objetivo). Las versiones de framework declaradas son PEFT 0.21.0, TRL 0.22.2, Transformers 5.5.0, PyTorch 2.12.1, Datasets 4.3.0 y Tokenizers 0.22.2. El nombre "smoke" sugiere una ejecución de prueba de humo del pipeline de entrenamiento más que un ajuste final.

## Capacidades

- Generación de texto conversacional en formato de chat, según el ejemplo de `pipeline` de la model card.
- Herencia potencial de las capacidades del modelo base Qwen 3.5 MoE, incluyendo razonamiento y código, aunque no verificadas para este adaptador.
- Posible soporte multimodal de entrada (imagen y texto) por la etiqueta `image-text-to-text` del repositorio, no confirmado en la model card.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Experimentación con fine-tuning LoRA: el adaptador sirve como referencia para reproducir un pipeline SFT con TRL y PEFT sobre un modelo MoE de 35.000 millones de parámetros, útil para equipos que quieran validar su infraestructura de entrenamiento.
- Evaluación de adaptadores sobre modelos base multimodales: permite comprobar cómo un ajuste SFT afecta a las respuestas conversacionales de un modelo con entrada imagen-texto, comparando con el modelo base sin adaptador.
- Prototipado de asistentes conversacionales internos: al ser un adaptador ligero sobre un modelo grande, se puede desplegar en un entorno controlado para probar diálogos multi-turno, siempre que se valide antes la calidad de las respuestas.
- Investigación sobre degradación de capacidades tras SFT: útil para estudiar si un ajuste corto sobre un MoE mantiene el rendimiento en tareas de código o matemáticas del modelo original.
- Base para iteraciones posteriores: el adaptador puede servir de punto de partida para continuar el entrenamiento con más datos o con DPO, dado que se distribuye en formato PEFT estándar.
- Pruebas de compatibilidad de herramientas: permite validar la carga de adaptadores PEFT en versiones recientes de Transformers 5.x y en entornos con `compressed-tensors`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 48,8 GB en el repositorio, pero la inferencia requiere cargar además el modelo base DuyTa/Cyber-F1 completo, de 35.107 millones de parámetros.
- VRAM estimada para el modelo base en BF16: aproximadamente 70 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 80 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 35-40 GB; en 4 bits, en torno a 18-22 GB, sin contar el coste de la caché KV para contextos largos.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para BF16; para cuantización 4 bits podría intentarse en una RTX 4090 de 24 GB, con riesgo de desbordamiento en contextos largos.
- No se garantiza que quepa en GPU de consumo con cuantización de 4 bits si el modelo base incluye codificador visual y la longitud de contexto es elevada.
- Opciones de despliegue: vLLM o TGI para servido de alto rendimiento, llama.cpp u Ollama si se generan GGUF a partir del modelo base fusionado, y Transformers con PEFT para cargar el adaptador directamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cyber-F1-smoke (este) | 35,1 B (MoE) | no disponible | no disponible | Hugging Face, 0 descargas | Adaptador LoRA sobre DuyTa/Cyber-F1 |
| DuyTa/Cyber-F1 (modelo base) | 35,1 B (MoE) | no disponible | no disponible | Hugging Face | Modelo original sin adaptador |
| Qwen 3.5 MoE de referencia | no disponible | no disponible | no disponible | no disponible | Solo se conoce la etiqueta de arquitectura |

No se dispone de datos suficientes para comparar rendimiento, contexto o licencia con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- La model card es una plantilla autogenerada por TRL: no documenta dataset, hiperparámetros, evaluación ni intención del autor.
- El nombre "smoke" sugiere una ejecución de prueba, por lo que la calidad del ajuste no está validada.
- Cero descargas y cero likes: no hay evidencia de uso ni de validación por parte de la comunidad.
- Licencia no declarada: no se puede asumir uso comercial permitido; hay que consultar la licencia del modelo base DuyTa/Cyber-F1.
- Idiomas soportados no declarados: el comportamiento multilingüe es incierto.
- Riesgo de alucinación y de degradación de capacidades del modelo base tras el SFT, sin datos que lo cuantifiquen.
- El adaptador requiere cargar el modelo base completo, lo que implica un coste de hardware elevado y un despliegue más complejo que un modelo único.
- La etiqueta `compressed-tensors` indica posibles pesos comprimidos; conviene verificar la compatibilidad con el runtime elegido antes de desplegar.
- No hay información sobre sesgos, filtros de seguridad ni alineación adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/autumn10/Cyber-F1-smoke
- Modelo base: https://huggingface.co/DuyTa/Cyber-F1
- Repositorio TRL: https://github.com/huggingface/trl
- Repositorio PEFT: no disponible en la información proporcionada
- Paper o blog del autor: no disponible
- Demo: no disponible
