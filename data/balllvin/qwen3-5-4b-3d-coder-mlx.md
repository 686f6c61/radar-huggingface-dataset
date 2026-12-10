# balllvin/Qwen3.5-4B-3D-Coder-MLX

## Resumen

Qwen3.5-4B-3D-Coder-MLX es una cuantizacion en 8 bits del modelo ccore/Qwen3.5-4B-3D-Coder, publicada por el usuario balllvin y empaquetada en formato MLX para su ejecucion en hardware Apple Silicon (chips M1/M2/M3/M4). El modelo base pertenece a la familia Qwen3.5 y esta especializado en generacion de codigo, con 4.539.265.536 parametros totales (aproximadamente 4,54 mil millones) y una licencia Apache 2.0 heredada del modelo original.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de codigo de ~4,5B en un Mac con memoria unificada, sin necesidad de GPU dedicada, gracias al backend MLX de Apple. El repositorio ocupa 5,2 GB, coherente con pesos en 8 bits (aproximadamente 1 byte por parametro mas overhead de metadatos y tokenizer).

Se trata de un artefacto derivado de una comunidad independiente, no de un lanzamiento oficial de Alibaba/Qwen, con un volumen de descargas muy bajo (10) y sin likes, lo que sugiere que debe evaluarse con cautela antes de usarlo en produccion. El acceso esta restringido mediante gating en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5; detalles internos del modelo base no disponibles) |
| Parametros totales | 4.539.265.536 (~4,54B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (formato MLX) |
| Idiomas soportados | no disponible (tag de idioma: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base ccore/Qwen3.5-4B-3D-Coder es un derivado de la familia Qwen3.5 orientado a generacion de codigo, presumiblemente con fine-tuning sobre el checkpoint instructivo de Qwen3.5-4B. No se dispone de informacion publica en esta ficha sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o RL especifico para codigo. La arquitectura interna (atencion, normalizacion, uso de GQA, etc.) corresponde al diseno de Qwen3.5, pero los detalles concretos no estan documentados en la informacion proporcionada.

La innovacion tecnica de esta publicacion concreta no esta en el entrenamiento, sino en la conversion a MLX con cuantizacion de 8 bits. MLX es el framework de Apple optimizado para memoria unificada en chips de la serie M, lo que permite cargar el modelo completo en RAM compartida entre CPU y GPU. La cuantizacion a 8 bits reduce el peso en disco y en memoria aproximadamente a la mitad respecto a los pesos en bf16, manteniendo una degradacion de calidad tipicamente baja en este rango. No se documenta el proceso de calibracion ni la herramienta de conversion empleada (por ejemplo, mlx-lm convert).

## Capacidades

- Generacion de texto y codigo en multiples lenguajes de programacion, heredadas del modelo base especializado en codigo.
- Razonamiento sobre fragmentos de codigo: explicacion, refactorizacion y deteccion de errores.
- Generacion de tests unitarios y documentacion tecnica.
- Conversacion multi-turno (tag conversational).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma documentada.
- Capacidades multilingues: el tag declara `en`; el resto de idiomas no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Asistencia de codigo en local sobre Mac: el modelo puede integrarse en editores como VS Code o Neovim mediante un servidor MLX local (por ejemplo, mlx_lm.server) para autocompletado, generacion de funciones y explicaciones, aprovechando la memoria unificada del chip Apple sin depender de la nube.
- Prototipado rapido en portatiles Apple Silicon: desarrolladores que trabajan en un MacBook pueden ejecutar el modelo en 8 bits (unos 5 GB en memoria) para iterar sobre prompts de generacion de codigo sin conexion.
- Generacion de tests y documentacion en pipelines locales: uso en scripts de pre-commit o tareas de CI ejecutadas en runners macOS para generar docstrings y casos de prueba a partir de diffs.
- Refactorizacion asistida por lotes: procesar repositorios completos con un script que invoque el modelo para proponer cambios de estilo o modernizacion de APIs, ejecutandose de noche en una maquina de desarrollo.
- Educacion y aprendizaje de programacion: un asistente local que explica fragmentos de codigo y responde dudas, sin enviar codigo del estudiante a servicios externos.
- Evaluacion comparativa de cuantizaciones: investigadores que estudian la perdida de calidad de 8-bit MLX frente a bf16 pueden usar este checkpoint como referencia practica en experimentos controlados.
- Prototipos de agentes de codigo offline: entornos con requisitos de privacidad (codigo propietario) donde no se permite enviar datos a APIs externas y se necesita un modelo local pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 5-6 GB de memoria unificada para pesos en 8 bits mas overhead de KV cache y runtime; el repo ocupa 5,2 GB en disco.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No esta pensado para CUDA.
- Cabe en consumer hardware: si, en cualquier Mac con al menos 8 GB de memoria unificada, aunque se recomienda 16 GB o mas para contexto largo y comodidad.
- Opciones de despliegue: `mlx-lm` (libreria oficial de Apple), servidor `mlx_lm.server`, y herramientas de la comunidad compatibles con MLX. No es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin conversion previa a GGUF.
- Latencia y throughput: no disponibles; dependen del chip concreto (un M1 base sera notablemente mas lento que un M3 Max).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-3D-Coder-MLX (este) | ~4,54B | no disponible | MLX 8-bit | Apache 2.0 | Gated, 10 descargas |
| ccore/Qwen3.5-4B-3D-Coder (base) | ~4,54B | no disponible | safetensors | Apache 2.0 (segun derivado) | Publico |
| Qwen2.5-Coder-3B / 7B (referencia de familia) | 3B / 7B | 32K (tipico en la familia) | safetensors, GGUF | Apache 2.0 | Publico, ampliamente usado |
| DeepSeek-Coder-V2-Lite | 16B (2,4B activos, MoE) | 128K | safetensors, GGUF | DeepSeek License | Publico |

La comparativa con Qwen2.5-Coder y DeepSeek-Coder-V2-Lite se ofrece como referencia de categoria (modelos de codigo de tamano pequeno-medio), no como equivalencia exacta, ya que no se dispone de benchmarks del modelo evaluado.

## Limitaciones y advertencias

- Artefacto de comunidad con muy baja traccion (10 descargas, 0 likes): no hay validacion independiente de la calidad de la cuantizacion ni del modelo base.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que complica la automatizacion de despliegues.
- Modelo base de origen incierto: `ccore/Qwen3.5-4B-3D-Coder` no es un lanzamiento oficial verificable de Qwen; conviene auditar su procedencia antes de uso comercial.
- La cuantizacion a 8 bits puede degradar ligeramente tareas de razonamiento complejo o generacion de codigo de baja frecuencia; no hay evaluacion publicada del delta frente a bf16.
- Idioma declarado: solo `en`; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion de APIs, funciones y librerias inexistentes, comun en modelos de codigo de este tamano.
- Licencia Apache 2.0 permite uso comercial, pero al ser un derivado conviene verificar que el modelo base mantiene la misma licencia y que no incorpora datos con restricciones adicionales.
- No compatible de forma nativa con stacks CUDA (vLLM, TGI); requiere Mac o conversion a otro formato.
- Longitud de contexto desconocida: no planificar casos de uso que dependan de ventanas largas sin verificarlo empiricamente.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/Qwen3.5-4B-3D-Coder-MLX
- Modelo base: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- MLX (framework de Apple): https://github.com/ml-explore/mlx
- mlx-lm (inferencia y servidor): https://github.com/ml-explore/mlx-lm
- Documentacion de Qwen: https://qwenlm.github.io/
