# balllvin/Flint-abliterated-NVFP4

## Resumen

Flint-abliterated-NVFP4 es un modelo de lenguaje de tipo Mixture of Experts (MoE) publicado por el usuario balllvin en Hugging Face, derivado mediante un proceso de "abliteration" sobre el modelo RecursiveSI/flint-nvfp4-gguf. Está empaquetado en formato NVFP4, un esquema de cuantización de 4 bits optimizado para aceleradores NVIDIA, e incluye además pesos en 8 bits mediante modelopt. El modelo está orientado a generación de texto conversacional y declara compatibilidad con transformers y endpoints.

La publicación es reciente (creada en noviembre de 2026 y actualizada en diciembre de 2026) y tiene un volumen de uso muy reducido (4 descargas y 0 likes en el momento de la consulta), además de estar sujeto a acceso restringido (gated). Su relevancia radica en ser un ejemplo de cuantización agresiva de un MoE para despliegue en infraestructura NVIDIA con NVFP4, con licencia Apache 2.0 y una orientación explícita a inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (según etiqueta `moe`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits), 8 bits (modelopt) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como `moe`, lo que indica una arquitectura de mezcla de expertos, aunque no se proporcionan detalles sobre el número de expertos, el número de parámetros totales ni los parámetros activos por token. El modelo parte de `RecursiveSI/flint-nvfp4-gguf`, sobre el que se aplica un finetune del tipo abliteration, una técnica de modificación de pesos que busca eliminar la dirección de rechazo aprendida durante el ajuste por alineamiento.

No se dispone de información sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. La cuantización NVFP4 y el empaquetado en 8 bits vía modelopt sí están documentados como parte del proceso de publicación.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y generación de código (capacidad esperable en modelos base de tipo transformer, aunque no documentada explícitamente en la información disponible).
- Soporte de cuantización NVFP4 y 8 bits para despliegue en hardware NVIDIA.
- Compatibilidad con la librería transformers y con endpoints.
- El proceso de abliteration suprime parcialmente las respuestas de rechazo, lo que puede permitir respuestas más abiertas en dominios restringidos.

No se documenta soporte de tool calling, function calling, agentes, capacidades multimodales, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Despliegue de inferencia en GPUs NVIDIA con soporte NVFP4: el formato de pesos NVFP4 permite reducir el uso de memoria y aprovechar las unidades de cuantización de 4 bits de arquitecturas NVIDIA recientes, adecuado para servidores con H100 o Blackwell.
- Servicio conversacional en inglés: el modelo declara pipeline de text-generation y una orientación conversacional, útil para asistentes de chat con requisitos de privacidad local.
- Investigación sobre abliteration: útil para estudiar cómo afecta la eliminación de la dirección de rechazo al comportamiento del modelo en tareas sensibles.
- Evaluación comparativa de cuantizaciones: con pesos en NVFP4 y 8 bits, sirve para medir el impacto de la cuantización en calidad y latencia frente a versiones sin cuantizar.
- Integración en pipelines de transformers: al declarar compatibilidad con la librería transformers, puede cargarse directamente en scripts de evaluación académica.
- Prototipado rápido con endpoints: la etiqueta `endpoints_compatible` facilita servir el modelo como API REST en entornos de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El tamaño del repositorio es de 22,9 GB, lo que da una referencia aproximada de memoria necesaria para cargar los pesos, pero no se han publicado cifras de VRAM por configuración.
- GPU recomendadas: el formato NVFP4 está orientado a GPUs NVIDIA con soporte nativo de FP4 (H100, Blackwell); no se especifican modelos concretos en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; con pesos NVFP4 y un repositorio de 22,9 GB, es improbable en GPUs de gama media con menos de 12 GB, pero no hay datos oficiales.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; no se documentan vLLM, llama.cpp, Ollama ni TGI, aunque la etiqueta `gguf` del modelo base sugiere conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Flint-abliterated-NVFP4 | no disponible | no disponible | Apache 2.0 | Gated, Hugging Face |
| RecursiveSI/flint-nvfp4-gguf (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas MoE abliterated | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al ser un modelo entrenado en inglés presenta sesgos lingüísticos y culturales propios de ese idioma.
- Riesgo de alucinación: inherente a modelos de lenguaje; no hay evaluación publicada.
- Limitación de idioma: el tag de idiomas solo incluye inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Acceso restringido: el modelo requiere aceptar condiciones en Hugging Face antes de descargarlo.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del proceso de abliteration.
- Abliteration: la supresión de la dirección de rechazo puede aumentar la probabilidad de respuestas inapropiadas o no seguras en producción.
- Escasa validación: con 4 descargas y sin benchmarks, el modelo no ha sido validado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/Flint-abliterated-NVFP4
- Modelo base: https://huggingface.co/RecursiveSI/flint-nvfp4-gguf
