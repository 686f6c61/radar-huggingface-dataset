# KMCLabs/LMF3-1.7B-Godot-Reasoning

## Resumen

LMF3-1.7B-Godot-Reasoning es un ajuste fino (fine-tuning) del modelo base LiquidAI/LFM3-1.7B-Base, desarrollado por KMCLabs (tambien identificado como KMC15 en la model card). El modelo esta especializado en razonamiento y generacion de codigo para el motor de videojuegos Godot, segun se deduce del nombre del modelo y del dataset de entrenamiento KMCLabs/godot-reasoning-dataset. Se distribuye en formato FP16 (16 bits) con pesos safetensors y licencia Apache 2.0.

El modelo parte de la arquitectura LFM3 de LiquidAI, un transformer de 1.728.801.536 parametros (aproximadamente 1.7B), lo que lo situa en la categoria de modelos pequenos optimizados para despliegue en hardware modesto. El ajuste se realizo con Unsloth y la libreria TRL de Hugging Face, lo que indica un proceso de entrenamiento acelerado y orientado a la eficiencia. Su relevancia radica en ser un modelo especializado y ligero para un nicho concreto (desarrollo en Godot) con licencia permisiva, aunque su adopcion actual es muy baja (0 descargas y 0 likes en el momento de la consulta) y la documentacion disponible es minima.

La informacion publicada no detalla la longitud de contexto, la composicion del dataset ni los resultados de evaluacion, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3 de LiquidAI; detalles internos no disponibles) |
| Parametros totales | 1.728.801.536 (~1.7B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (16 bits) segun la model card; otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se basa en LiquidAI/LFM3-1.7B-Base, un transformer de aproximadamente 1.7B de parametros. La model card no proporciona detalles sobre la arquitectura interna (tipo de atencion, capas, dimensiones ocultas) ni sobre el proceso de preentrenamiento del modelo base. El ajuste fino se realizo sobre el dataset KMCLabs/godot-reasoning-dataset, cuyo contenido, tamano y composicion no estan documentados en la informacion disponible.

El entrenamiento se llevo a cabo con Unsloth y TRL (Transformer Reinforcement Learning) de Hugging Face, segun indica la propia model card, con una mejora de velocidad declarada de 2x respecto a un entrenamiento convencional. No se especifica si se utilizaron tecnicas de RLHF, DPO u otras metodologias de alineacion, ni el numero de tokens de entrenamiento empleados. El resultado es un checkpoint en FP16 listo para inferencia con transformers.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta `conversational`).
- Razonamiento y generacion de codigo orientado a Godot, segun el nombre del modelo y el dataset de entrenamiento.
- Compatibilidad con text-generation-inference y endpoints de Hugging Face (`endpoints_compatible`).
- Soporte de inferencia mediante transformers y potencialmente mediante herramientas compatibles con safetensors.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el nombre "Reasoning" sugiere orientacion a tareas de razonamiento.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente de programacion para Godot: el modelo puede generar scripts en GDScript y resolver dudas sobre la API de Godot, aprovechando su ajuste especifico sobre un dataset de razonamiento para este motor.
- Generacion de logica de juego: util para crear fragmentos de codigo de mecanicas (movimiento, colisiones, maquinas de estados) en proyectos indie con recursos limitados.
- Prototipado rapido en game jams: al ser un modelo de 1.7B, puede ejecutarse en GPUs de consumo, lo que permite iterar rapidamente en entornos de desarrollo con presupuesto reducido.
- Integracion en pipelines de CI/CD para validacion de scripts: el modelo puede generar y revisar fragmentos de GDScript en flujos automatizados, aunque requiere validacion humana por el riesgo de alucinacion.
- Educacion y aprendizaje de Godot: como tutor conversacional en ingles para explicar conceptos del motor y proponer ejemplos de codigo.
- Despliegue en entornos con recursos limitados: su tamano permite servir el modelo en una unica GPU consumer o incluso en CPU con cuantizacion adicional (no publicada), adecuado para herramientas internas de estudio.
- Base para nuevos ajustes finos: al estar bajo licencia Apache 2.0 y en formato transformers, sirve como punto de partida para especializaciones adicionales en dominios de videojuegos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3.5 GB solo para pesos (1.728.801.536 parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 6-8 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para FP16; GPUs de datacenter como A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en la mayoria de GPUs con 8 GB o mas; con cuantizaciones de 4 bits (no publicadas por el autor) cabria en GPUs de 4-6 GB.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (etiqueta `text-generation-inference`), endpoints de Hugging Face (`endpoints_compatible`). No se confirma soporte de llama.cpp, Ollama o vLLM en la informacion disponible, aunque al ser safetensors y transformers es probable que vLLM sea compatible con verificacion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KMCLabs/LMF3-1.7B-Godot-Reasoning | ~1.7B | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| LiquidAI/LFM3-1.7B-Base | ~1.7B | No disponible | No disponible en la informacion | Hugging Face (modelo base) |
| Qwen2.5-Coder-1.5B | ~1.5B | 32K (segun documentacion publica del modelo) | Apache 2.0 | Hugging Face |
| DeepSeek-Coder-1.3B | ~1.3B | 16K (segun documentacion publica del modelo) | DeepSeek License | Hugging Face |

Nota: los datos de Qwen2.5-Coder-1.5B y DeepSeek-Coder-1.3B provienen de conocimiento general de modelos comparables y no de la informacion proporcionada en esta consulta; se incluyen como referencia orientativa de categoria. El modelo base LiquidAI/LFM3-1.7B-Base es la referencia directa del ajuste fino.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre un dataset especifico de Godot, puede presentar sesgos hacia patrones de ese dataset.
- Riesgo de alucinacion: presente como en cualquier modelo de 1.7B; especialmente relevante en generacion de codigo de API de Godot, donde puede inventar funciones o propiedades inexistentes. Se recomienda validacion humana y pruebas automatizadas.
- Limitaciones de contexto o idioma: solo ingles segun los metadatos; la longitud de contexto no esta documentada, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero el modelo base y el dataset pueden tener condiciones adicionales no detalladas en la informacion disponible.
- Caveats para produccion: documentacion minima (sin benchmarks, sin detalles de contexto ni de cuantizaciones), 0 descargas y 0 likes en el Hub, lo que indica un modelo sin validacion comunitaria. No se recomienda su uso en produccion sin evaluacion propia previa.
- El modelo se distribuye en FP16, lo que limita su despliegue en hardware muy restringido sin cuantizacion adicional no publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KMCLabs/LMF3-1.7B-Godot-Reasoning
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/KMCLabs/godot-reasoning-dataset
- Unsloth (repositorio): https://github.com/unslothai/unsloth
