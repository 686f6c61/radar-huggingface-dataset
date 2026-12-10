# balllvin/LFM3-1.7B-NVFP4-MLX

## Resumen

LFM3-1.7B-NVFP4-MLX es una conversión al ecosistema MLX de Apple del modelo LiquidAI/LFM3-1.7B-NVFP4, un transformer de 1.728 millones de parámetros (aproximadamente 1,7 mil millones) desarrollado originalmente por Liquid AI. El autor de esta variante, el usuario balllvin, ha empaquetado los pesos en formato NVFP4 (cuantización de 4 bits con escalado de precisión de punto flotante) adaptados a la librería MLX, lo que permite ejecutar el modelo de forma eficiente en hardware Apple Silicon (chips M1, M2, M3, M4 y sus variantes Pro, Max y Ultra).

La relevancia de esta ficha radica en que se trata de una conversión comunitaria de un modelo de la familia LFM3 (Liquid Foundation Models, tercera generación), orientada a inferencia local en Mac. El repositorio tiene acceso restringido (gated), lo que obliga a aceptar las condiciones en Hugging Face antes de descargar los pesos. El tamaño del repo es de 1,8 GB, coherente con una cuantización de 4 bits sobre un modelo de 1,7 mil millones de parámetros.

No se dispone de información pública detallada sobre la arquitectura interna, los datos de entrenamiento ni los benchmarks del modelo base en la información proporcionada. Esta ficha se limita a los datos verificables del repositorio y a las características inferibles de la familia LFM3, indicando explícitamente cuando un dato no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3 de Liquid AI); detalles internos no disponibles |
| Parametros totales | 1.728.801.536 (1,73 mil millones) |
| Parametros activos | No aplica (no es MoE segun los datos disponibles) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato de punto flotante con escalado); pesos en MLX |
| Idiomas soportados | Ingles (tag `en`); resto no disponible |
| Licencia | LFM1.0 (licencia propia de Liquid AI, categorizada como "other") |
| Formato de pesos | safetensors en formato MLX (`mlx`, `custom_code`) |
| Tamano del repositorio | 1,8 GB |
| Acceso | Restringido (gated) |
| Libreria | MLX |
| Modelo base | LiquidAI/LFM3-1.7B-NVFP4 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su pertenencia a la familia LFM3 de Liquid AI y su naturaleza de transformer de 1,7 mil millones de parámetros. No se especifican el número de capas, la dimensión oculta, el número de cabezas de atención ni si incorpora innovaciones como atención lineal o mecanismos híbridos, que son características que Liquid AI ha explorado en generaciones anteriores de sus modelos. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

Lo que sí es verificable es el proceso de conversión: el autor ha tomado los pesos NVFP4 del modelo LiquidAI/LFM3-1.7B-NVFP4 y los ha adaptado al formato MLX, que emplea `custom_code` para definir operaciones específicas de cuantización en Apple Silicon. El formato NVFP4 es una cuantización de 4 bits que utiliza escalas en punto flotante para preservar mejor el rango dinámico que una cuantización entera tradicional, lo que en la práctica se traduce en una huella de memoria reducida (1,8 GB) con una degradación de calidad que el autor no cuantifica en la información disponible.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es `text-generation` con tag `conversational`, lo que indica que el modelo está ajustado para mantener diálogos multi-turno.
- Generación de texto general: tareas de continuación, resumen y redacción, según la categoría del modelo base.
- Capacidades de razonamiento y código: no confirmadas explícitamente en la información disponible; la familia LFM3 suele incluir estas habilidades, pero no hay datos verificables en este repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: el tag de idioma es únicamente `en` (inglés); no se declaran otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ejecución local en Apple Silicon: capacidad operativa principal de esta variante, gracias al formato MLX.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse íntegramente en un Mac con chip Apple Silicon gracias a sus 1,8 GB en formato MLX, lo que permite desplegar un chatbot privado sin conexión a servicios en la nube ni costes de API.
- Prototipado rápido de aplicaciones de chat: al ser un modelo de 1,7 mil millones de parámetros cuantizado a 4 bits, cabe en memoria unificada de equipos de gama consumer y permite iterar sobre prompts y flujos conversacionales con latencia baja.
- Generación de texto en entornos con requisitos de privacidad: al ejecutarse en local, los datos no salen del dispositivo, lo que lo hace adecuado para procesar documentos sensibles en sectores como legal o salud, siempre que se validen sus limitaciones.
- Educación y experimentación: útil para investigadores y estudiantes que quieran estudiar el comportamiento de modelos cuantizados a 4 bits en MLX sin necesidad de GPUs dedicadas.
- Integración en aplicaciones macOS/iOS mediante MLX: desarrolladores que construyan apps nativas con el framework MLX pueden incorporar el modelo como motor de generación de texto embebido.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de calidad de NVFP4 frente a otras cuantizaciones (8 bits, bf16) en tareas conversacionales sobre hardware Apple.
- Filtrado y clasificación de texto ligera: tareas de etiquetado, moderación o extracción de información en las que un modelo pequeño y local es suficiente, evitando dependencias de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 1,8 GB para los pesos en NVFP4; con overhead de ejecución (KV cache, buffers de MLX) se recomienda reservar entre 2,5 y 4 GB de memoria unificada.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max, Ultra). No aplica a GPUs NVIDIA o AMD, ya que el formato es MLX.
- ¿Cabe en hardware consumer? Sí: cualquier Mac con al menos 8 GB de memoria unificada debería poder ejecutarlo, aunque 16 GB ofrece mayor margen para contextos largos.
- Opciones de despliegue: MLX (`mlx-lm`), `mlx_lm.generate` y `mlx_lm.server` para exponer una API compatible con OpenAI; no es compatible directamente con vLLM, llama.cpp, Ollama o TGI, que no soportan pesos MLX.
- Latencia y throughput estimados: no disponibles; dependerán del chip concreto (un M4 Max o M2 Ultra ofrecerá mayor throughput que un M1 básico).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-NVFP4-MLX (este) | 1,73 B | No disponible | LFM1.0 | MLX safetensors (NVFP4) | Gated en HF |
| LiquidAI/LFM3-1.7B-NVFP4 (base) | 1,73 B | No disponible | LFM1.0 | NVFP4 | HF (base de este repo) |
| Modelos de ~1,7 B en MLX (p. ej. variantes comunitarias de Llama 3.2 1B o Qwen2.5 1.5B) | 1-1,5 B | 8K-32K segun modelo | Licencias respectivas | MLX safetensors | Publicos en HF |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada, ya que no se han publicado benchmarks de este modelo ni de su base en el repositorio. La principal diferencia frente a otras conversiones MLX es el uso de NVFP4 en lugar de cuantizaciones enteras de 4 bits, lo que puede ofrecer mejor fidelidad numérica a costa de un soporte de kernels más específico.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated; es necesario aceptar las condiciones en Hugging Face antes de la descarga, lo que puede retrasar pipelines automatizados.
- Licencia LFM1.0: es una licencia propia de Liquid AI con posibles restricciones para uso comercial; debe revisarse el texto completo antes de desplegar en producción.
- Idioma: solo se declara inglés; el rendimiento en castellano no está garantizado ni documentado.
- Contexto: no se especifica la longitud de contexto soportada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Cuantización de 4 bits: NVFP4 introduce pérdida de precisión frente a bf16; no se han publicado evaluaciones de la degradación en este repositorio.
- Riesgo de alucinación: inherente a los modelos de 1,7 B de parámetros; no se han documentado mitigaciones específicas.
- Sesgos: no disponibles; no hay model card detallada que documente sesgos conocidos.
- Compatibilidad: los pesos MLX no funcionan en GPUs NVIDIA/AMD ni en entornos de servidor tradicionales; limita el despliegue a hardware Apple.
- Soporte comunitario: 7 descargas y 0 likes en el momento de la consulta; no hay garantía de mantenimiento ni de soporte por parte del autor.
- `custom_code`: requiere confiar en el código personalizado incluido en el repositorio para cargar el modelo, lo que implica un riesgo de seguridad a evaluar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/balllvin/LFM3-1.7B-NVFP4-MLX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-NVFP4
- Organización Liquid AI en Hugging Face: https://huggingface.co/LiquidAI
- Documentación de MLX: https://ml-explore.github.io/mlx/
- Repositorio MLX-LM: https://github.com/ml-explore/mlx-lm
