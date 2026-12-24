# moltherm2/zen6-nano-2b-mlx

## Resumen

Zen 6 Nano (2B) es un modelo multimodal de tipo imagen-texto-a-texto publicado en el repositorio `moltherm2/zen6-nano-2b-mlx`, una conversión en formato MLX de los pesos del `zen6-nano` de Hanzo AI y Zen LM orientada a Apple Silicon. El modelo combina un tronco de lenguaje cuantizado en 2 bits (ternario, con cuantización afín en base Hadamard y QAT/STE tras el post-entrenamiento) con una torre de visión en FP16, lo que permite ejecutar inferencia multimodal en equipos Mac con memoria unificada.

La relevancia de esta versión radica en el empaquetado: los pesos ocupan unos 1,2 GB en el repositorio y se distribuyen en `model.safetensors` con la librería `mlx`, junto con un directorio `runtime/` que incluye utilidades específicas para cargar el modelo de visión y lenguaje y un `quickstart.py` para pruebas rápidas. El autor declara capacidad de llamada a herramientas mediante MCP con etiquetas `<tool_call>`, además de identidad Zen 6.

La información pública disponible es muy escasa: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, no se han declarado idiomas soportados y no hay datos de arquitectura, datos de entrenamiento ni benchmarks. Los apartados que siguen reflejan únicamente lo que consta en la model card y en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal imagen-texto-a-texto; tronco de lenguaje en formato MLX con cuantización ternaria 2-bit y torre de visión en FP16) |
| Parametros totales | no disponible (la denominación comercial indica 2B; el recuento de parámetros no está verificado) |
| Parametros activos | no aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit ternario con cuantización afín en base Hadamard (lineage etiquetado como `prism_hadamard_qwen35`); torre de visión en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato nativo MLX), con runtime auxiliar en el directorio `runtime/` |

## Arquitectura y entrenamiento

La model card indica que los pesos en `model.safetensors` contienen los parámetros post-entrenados de `zen6-nano` obtenidos mediante QAT con estimador directo (STE) sobre una línea base ternaria en base Hadamard, junto con una torre de visión multimodal en FP16. El formato se presenta como "2-bit affine Hadamard" para Apple Silicon, con un `runtime/` preparado para el manejo de la transformada Hadamard durante la carga.

No se detalla el número de capas, dimensiones, mecanismo de atención, número de tokens de entrenamiento, composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se especifica la arquitectura exacta (transformer denso, MoE u otra). La única información funcional adicional es que el modelo incorpora la identidad Zen 6 y capacidades agenticas de llamada a herramientas MCP mediante etiquetas `<tool_call>`.

## Capacidades

- Generación de texto conversacional en una sola pasada o multi-turno (pipeline `conversational`).
- Comprensión de imagen y texto combinados (pipeline `image-text-to-text`), con entrada mediante `load_vl_model` del runtime incluido.
- Llamada a herramientas y funciones mediante el protocolo MCP, con formato de salida basado en etiquetas `<tool_call>`.
- Uso en flujos agenticos, según la descripción del autor sobre capacidades de agente.
- Ejecución nativa en Apple Silicon mediante MLX.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito, audio o visión de vídeo: no disponible.

## Casos de uso

- Asistente local en Mac para tareas de visión simple (descripción de capturas, lectura de documentos escaneados): la torre de visión en FP16 y el pequeño tamaño de los pesos permiten ejecutar el modelo íntegramente en memoria unificada sin depender de la nube.
- Prototipado de agentes con MCP en desarrollo: el formato `<tool_call>` facilita conectar el modelo a servidores de herramientas locales para validar flujos agenticos antes de pasar a modelos mayores.
- Evaluación de cuantización ternaria: útil como banco de pruebas para medir la degradación de calidad de un modelo 2-bit frente a versiones en mayor precisión en tareas de texto e imagen.
- Aplicaciones de privacidad en local: al ejecutarse en el dispositivo y con pesos de unos 1,2 GB, encaja en escenarios donde no se pueden enviar imágenes o texto a servicios externos.
- Generación de descripciones de imágenes en pipelines de etiquetado: puede servir para preanotar metadatos visuales en lotes pequeños ejecutados en un Mac.
- Integración en un asistente de escritorio con mezcla de texto e imagen: el modelo consume pocos recursos y deja memoria libre para otras aplicaciones del entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Tampoco se ofrecen cifras de latencia, throughput ni evaluaciones comparativas.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma oficial. El tamaño del repositorio es de 1,2 GB, lo que da una cota inferior razonable para los pesos; el entorno de ejecución añade overhead no cuantificado.
- GPU recomendadas: Apple Silicon (M1, M2, M3 y M4 Max según la model card). No se mencionan GPU NVIDIA.
- Compatibilidad con GPU de consumo: no disponible (la ruta de ejecución documentada es MLX en Apple Silicon; no se detallan alternativas CUDA).
- Opciones de despliegue: MLX con el `quickstart.py` y el `runtime/` incluidos en el repositorio. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado resultados de benchmarks ni referencias externas que permitan comparar este modelo con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los parámetros del modelo no están verificados; la cifra "2B" proviene de la denominación y no debe tomarse como tamaño real de pesos ni de memoria.
- La cuantización ternaria de 2 bits implica, en general, pérdida de precisión frente a versiones en FP16 o int8; su impacto concreto en este modelo no está medido.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni de tasa de alucinación.
- Idiomas soportados no disponibles: no conviene asumir cobertura multilingüe amplia sin verificación empírica.
- Longitud de contexto no disponible; los usos con documentos o historiales largos requieren validación previa.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio incluye un `NOTICE` con avisos upstream que deben conservarse; conviene revisarlo antes de redistribuir.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta: no hay evidencia pública de uso ni de validación por parte de terceros.
- El formato `<tool_call>` para MCP no está formalmente documentado en la model card; su comportamiento exacto puede variar y requiere pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/moltherm2/zen6-nano-2b-mlx
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.org
