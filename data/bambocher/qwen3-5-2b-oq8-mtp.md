# bambocher/Qwen3.5-2B-oQ8-mtp

## Resumen

Qwen3.5-2B-oQ8-mtp es una cuantización en formato MLX del modelo Qwen3.5-2B, publicada por el usuario bambocher (bajo el identificador bambocher) mediante la herramienta oQ de oMLX v0.7.3. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos a cuantización mixta de precisión orientada a la inferencia en hardware Apple Silicon a través del framework MLX. El checkpoint resultante ocupa 2,547 GiB y contiene 2.274.069.824 parámetros lógicos, con una media efectiva de 9,623 bits por peso.

El modelo base, Qwen3.5-2B, pertenece a la familia Qwen3.5 y, según la distribución de tensores del checkpoint, incorpora un componente de visión (0,331B parámetros) además del modelo de lenguaje (1,882B) y una cabeza MTP (multi-token prediction) de 0,061B. Esta cabeza MTP sugiere que el modelo base está diseñado para decodificación especulativa o predicción de múltiples tokens, una técnica que acelera la generación al permitir validar varias propuestas de token por paso.

La relevancia de esta ficha radica en que documenta una conversión comunitaria concreta, con muy poca adopción (35 descargas, 0 likes) y sin model card sustantiva más allá de las tablas de cuantización. La información sobre entrenamiento, datos, benchmarks y licencia no está disponible en los materiales proporcionados, por lo que esta ficha se limita a lo verificable: arquitectura de almacenamiento, distribución de bits y composición del checkpoint.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), con cabeza MTP y módulo de visión; detalles de capas y atención no disponibles |
| Parámetros totales | 2.274.069.824 (2,274B) |
| Parámetros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Cuantización mixta oQ: affine 8-bit con grupo de 64 (85,033% de los pesos) y BF16 (14,967%); media efectiva 9,623 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización, no un entrenamiento. La model card solo documenta el proceso de conversión con oQ (oMLX v0.7.3), que aplica precisión mixta: los tensores más sensibles se mantienen en BF16 (0,340B parámetros, 0,634 GiB) mientras que el resto se almacena en affine 8-bit con grupo de 64 (1,934B parámetros, 1,913 GiB). La distribución por componentes revela la estructura del modelo base: 1,882B parámetros en el modelo de lenguaje, 0,331B en el módulo de visión y 0,061B en la cabeza MTP.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones de atención del modelo base. La presencia de una cabeza MTP es el único indicio técnico destacable: este tipo de cabezas se emplea habitualmente para decodificación especulativa, prediciendo varios tokens futuros que luego se verifican, lo que puede aumentar el throughput en inferencia autoregresiva. El módulo de visión confirma que el modelo base es multimodal, aunque no se detallan la resolución de imagen, el codificador visual ni el alineamiento.

## Capacidades

- Generación de texto autoregresiva, según la estructura del modelo de lenguaje Qwen3.5.
- Procesamiento de imágenes: el checkpoint incluye 0,331B parámetros de visión, lo que implica capacidades multimodales de entrada visual.
- Predicción multi-token (MTP): la cabeza dedicada de 0,061B habilita potencialmente decodificación especulativa.
- Razonamiento y código: no confirmado en la información disponible, aunque es esperable en la familia Qwen3.5; no se documenta.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y el tamaño de 2,547 GiB permiten ejecutar el modelo en equipos con memoria unificada de 8 GB o superior, usando la librería mlx y mlx-lm para generación de texto.
- Prototipado multimodal en local: al incluir un módulo de visión, puede emplearse para experimentar con tareas de imagen-a-texto en entornos de desarrollo sin GPU dedicada, siempre que se valide el pipeline concreto.
- Evaluación de decodificación especulativa: la cabeza MTP permite probar técnicas de predicción multi-token y medir su impacto en latencia frente a la decodificación estándar en MLX.
- Experimentación académica con cuantización mixta: sirve como caso de estudio de la distribución de bits de oQ (8-bit frente a BF16) y su efecto en calidad y memoria.
- Pruebas de integración de modelos Qwen3.5 en pipelines MLX: útil para validar compatibilidad de tokenizador, chat template y carga de safetensors antes de adoptar versiones mayores.
- Docencia y demos de modelos multimodales pequeños: su reducido tamaño facilita desplegar demostraciones en portátiles sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 3 GB libres para cargar los 2,547 GiB de pesos, más overhead de activaciones y caché KV; se recomienda 8 GB o más de memoria unificada.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) con memoria unificada; el formato MLX no está pensado para GPU NVIDIA.
- GPU de consumo: cabe en cualquier Mac con 8 GB o más de memoria unificada; no aplicable a RTX 4090 u otras GPU NVIDIA sin conversión previa a otro formato.
- Opciones de despliegue: mlx-lm y el ecosistema MLX (oMLX); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en su formato actual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-oQ8-mtp (este) | 2,274B | no disponible | MLX safetensors, cuantización mixta | no disponible | Hugging Face, 35 descargas |
| Qwen3.5-2B (base) | 2B aprox. | no disponible | safetensors | no disponible | no verificada en la información |
| Alternativas de ~2B en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Es una cuantización comunitaria con 35 descargas y 0 likes: no hay validación independiente de calidad ni de fidelidad respecto al modelo base.
- La licencia no está declarada en los metadatos; no se puede asumir uso comercial sin verificar la licencia del Qwen3.5-2B original.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable directamente a CUDA.
- La cuantización mixta a 8-bit puede introducir degradación en tareas sensibles (matemáticas, código) respecto a BF16; no se aportan evaluaciones.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas del modelo base.
- La model card advierte de que se re-cuantizó el 2026-11-12 con oMLX v0.7.3; copias anteriores pueden diferir.
- No se especifican la longitud de contexto ni el chat template, lo que complica su uso en producción sin pruebas previas.

## Enlaces

- Hugging Face: https://huggingface.co/bambocher/Qwen3.5-2B-oQ8-mtp
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
