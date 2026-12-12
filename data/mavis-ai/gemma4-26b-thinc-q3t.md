# mavis-ai/Gemma4-26B-ThinC-Q3T

## Resumen

Gemma4-26B-ThinC-Q3T es una compilación cuantizada del modelo ThinkingCap gemma-4-26B-A4B-it, un ajuste fino realizado por BottleCap AI sobre Gemma 4 26B A4B de Google DeepMind. Este ajuste tiene como objetivo reducir la longitud de los tokens de razonamiento del modelo base sin sacrificar precisión de forma significativa. La compilación la publica mavis-ai como derivado cuantizado sin entrenamiento adicional, orientado a su motor de inferencia R.E.V.I.S. para Apple Silicon.

El modelo subyacente es un transformer multimodal de tipo Mixture of Experts (MoE) con 30 capas, tamaño oculto de 2816, 128 expertos enrutados de los que se activan 8 por token y una longitud de contexto de 262.144 tokens. Acepta texto, imágenes y vídeo como entrada. Esta compilación concreta emplea el formato Q3T: los expertos enrutados se codifican con trellis de 3 bits (K3), mientras que las capas densas, la atención, las proyecciones de embeddings y la cabeza LM atada se almacenan en 6 bits afín con grupo de tamaño 64 (N6). Los routers, la torre de visión y la proyección multimodal permanecen en BF16.

La relevancia de esta ficha radica en que ilustra una tendencia creciente: compilaciones cuantizadas agresivas empaquetadas junto con drafters de decodificación especulativa (MTP y DFlash) para maximizar el rendimiento en hardware de consumo, en este caso Apple Silicon. No obstante, la compilación presenta una restricción importante: los tensores de expertos codificados con trellis requieren kernels específicos que actualmente solo proporciona el motor propietario R.E.V.I.S., por lo que no es ejecutable en mlx-lm, mlx-vlm, transformers ni vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (Gemma 4 26B A4B), 30 capas, hidden size 2816, 128 expertos enrutados con 8 activos |
| Parametros totales | 7.680.644.686 (según safetensors del repo); el modelo base se denomina 26B A4B |
| Parametros activos | 8 de 128 expertos enrutados por token (A4B en la nomenclatura del modelo base) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q3T: expertos enrutados trellis 3 bits (K3); capas densas, atención y embeddings 6 bits afín grupo 64 (N6); routers, torre de visión y proyección multimodal en BF16; caché KV en 8 bits en tiempo de ejecución |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (core + 6 fragmentos de expertos), con tensores trellis (`.trellis`, `.suh`, `.svh`); drafters en safetensors 8 bits |

## Arquitectura y entrenamiento

El modelo base Gemma 4 26B A4B es un transformer multimodal de tipo Mixture of Experts con 30 capas y tamaño oculto de 2816. Cada capa contiene 128 expertos enrutados de los que se activan 8 por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad total elevada. El modelo procesa texto, imágenes y vídeo, e incorpora una torre de visión y una proyección multimodal. El ajuste fino ThinkingCap de BottleCap AI modifica únicamente las capas lineales densas: las 115 proyecciones de atención y las 90 proyecciones de MLP denso. Los expertos enrutados, routers, normas, escalares de capa, embeddings de tokens (cabeza LM atada) y torre de visión son idénticos byte a byte al modelo original de Google.

La compilación Q3T de mavis-ai es un derivado cuantizado sin datos de calibración (data-free) y sin ningún tipo de entrenamiento. Aplica codificación trellis de 3 bits a los expertos enrutados y cuantización afín de 6 bits con grupo de tamaño 64 al resto de pesos densos, manteniendo routers, visión y proyección multimodal en BF16. El paquete incluye los drafters de decodificación especulativa del modelo original: un drafter MTP (Draft-Q8 con ProposalHead) y un drafter de bloques DFlash-Q8 de Z-Lab, que suman 1,11 GB. La decodificación especulativa permite generar varios tokens por paso del modelo principal, reduciendo la latencia en hardware limitado. El manifiesto `q4t_manifest.json` indica `runtime_forward_verified: false`, lo que significa que la conversión verificó los pesos efectivos pero no una pasada forward completa en el motor de inferencia.

## Capacidades

- Generación de texto y razonamiento multimodal: el modelo base procesa texto, imágenes y vídeo como entrada, con capacidad de razonamiento de varios pasos gracias a su modo de pensamiento (thinking), que el ajuste ThinkingCap reduce en longitud.
- Razonamiento extendido con etiquetas think: el modelo base emplea etiquetas think para estructurar su cadena de razonamiento; el ajuste fino de BottleCap AI reduce la longitud de estos tokens en un 38,9 % de media según sus mediciones.
- Procesamiento de imágenes y vídeo: la torre de visión y la proyección multimodal se conservan en BF16, por lo que las capacidades visuales del modelo original permanecen intactas.
- Decodificación especulativa integrada: incluye drafters MTP y DFlash que aceleran la generación en el motor R.E.V.I.S.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo está diseñado para un sistema multi-agente local (R.E.V.I.S.), lo que sugiere soporte de agentes, aunque no se detalla en la ficha.
- Capacidad especial: cuantización trellis de expertos para despliegue en Apple Silicon con memoria unificada.

## Casos de uso

- Asistente local multi-agente en Mac: el modelo está empaquetado específicamente para R.E.V.I.S., un sistema operativo cognitivo local para IA multi-agente en Mac. Su tamaño de 12,53 GB y su cuantización agresiva permiten ejecutarlo en memoria unificada de Apple Silicon, gestionando conversaciones y tareas de agente sin conexión a la nube.
- Análisis de documentos con imágenes: gracias a su torre de visión en BF16 y su contexto de 262.144 tokens, puede procesar documentos escaneados, capturas o vídeos junto con texto largo en una sola pasada, útil para extracción de información y resumen de expedientes.
- Razonamiento con presupuesto de tokens reducido: el ajuste ThinkingCap reduce los tokens de razonamiento en un 38,9 % de media, lo que lo hace adecuado para aplicaciones donde la latencia y el coste por consulta importan, como clasificación compleja o respuesta a preguntas sobre documentación técnica.
- Generación de código asistida en local: el modelo base Gemma 4 tiene capacidades de código; esta compilación permite integrarlo en un IDE o pipeline local en Mac sin enviar código a servicios externos, preservando la confidencialidad.
- Investigación sobre cuantización trellis: el paquete incluye manifiestos detallados (`q4t_manifest.json`, `tcap-lineage.json`, `q4t-split-lineage.json`) que documentan tensor a tensor qué se cuantizó y qué se conservó, lo que lo convierte en un caso de estudio para investigadores que evalúen técnicas de cuantización data-free en modelos MoE.
- Despliegue de inferencia especulativa en hardware de consumo: la inclusión de drafters MTP y DFlash permite experimentar con decodificación especulativa en Apple Silicon, midiendo la aceleración frente a la generación autoregresiva estándar.
- Prototipado de aplicaciones multimodales sin GPU dedicada: al caber en memoria unificada de un Mac de gama alta, permite desarrollar prototipos de imagen-texto a texto sin infraestructura de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta compilación cuantizada. La model card cita cifras del ajuste fino ThinkingCap proporcionadas por BottleCap AI, que mavis-ai no ha reproducido:

| Metrica | ThinkingCap (según BottleCap AI) | Modelo base Gemma 4 26B A4B |
|---|---|---|
| Reducción de tokens de razonamiento | 38,9 % de media (rango 14 % a 69 % según benchmark) | referencia |
| Precisión media | 75,0 % | 75,2 % |

No hay datos de benchmarks para la compilación Q3T en sí (MMLU, HumanEval, GSM8K u otros), ni mediciones de latencia o throughput en R.E.V.I.S.

## Requisitos de hardware

- VRAM / memoria estimada: los pesos ocupan 12,53 GB (11,7 GiB), más 1,11 GB de drafters, más la caché KV en 8 bits en tiempo de ejecución. En la práctica se recomienda un mínimo de 16 GB de memoria unificada y, para contexto largo, 24 GB o más.
- GPU recomendadas: el paquete está orientado a Apple Silicon (memoria unificada). No se indica compatibilidad con A100, H100 ni RTX 4090, ya que los kernels trellis solo existen en R.E.V.I.S.
- ¿Cabe en GPU de consumo? No hay confirmación para GPUs de consumo tipo RTX 4090; el diseño apunta a Macs con memoria unificada. La versión de R.E.V.I.S. compatible no se indica en la model card.
- Opciones de despliegue: exclusivamente el motor de inferencia integrado en R.E.V.I.S. No funciona en mlx-lm, mlx-vlm, transformers ni vLLM debido a la necesidad de decodificación trellis de los expertos.
- Latencia y throughput: no disponible. La inclusión de drafters MTP y DFlash sugiere que el rendimiento se beneficia de decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mavis-ai/Gemma4-26B-ThinC-Q3T | 7,68 B en safetensors (base 26B A4B MoE) | 262.144 | Apache 2.0 | Solo motor R.E.V.I.S. (Apple Silicon) |
| bottlecapai/ThinkingCap-gemma-4-26B-A4B-it | 26B A4B MoE | 262.144 | Apache 2.0 | Pesos completos, ejecutable en frameworks estándar |
| google/gemma-4-26B-A4B-it | 26B A4B MoE | 262.144 | Licencia Gemma 4 | Pesos completos, ejecutable en frameworks estándar |
| mavis-ai/Gemma4-26B-MoE-Q3T | no disponible | no disponible | Apache 2.0 | Motor R.E.V.I.S. (referencia citada en la model card) |

La comparativa de rendimiento entre estas variantes no está disponible: no se publican benchmarks de la compilación Q3T ni del paquete Q3T previo de mavis-ai. La diferencia principal frente al modelo base y al ajuste fino es el formato de pesos y la dependencia de un motor propietario; frente al paquete Q3T previo, esta compilación ThinC incorpora el ajuste ThinkingCap y los drafters.

## Limitaciones y advertencias

- Dependencia de un motor propietario: los expertos enrutados están codificados con trellis y requieren kernels específicos que solo proporciona R.E.V.I.S. El modelo no funciona en mlx-lm, mlx-vlm, transformers ni vLLM, lo que limita enormemente su portabilidad.
- Versión de R.E.V.I.S. no especificada: la model card no indica qué versión del motor soporta este paquete, lo que impide verificar la compatibilidad antes de descargarlo.
- Verificación incompleta: el manifiesto de conversión indica `runtime_forward_verified: false`; la conversión verificó los pesos efectivos pero no una pasada forward en el motor, por lo que el comportamiento en inferencia no está confirmado por el publicador.
- Sin calibración: la cuantización es data-free, lo que puede degradar la calidad en dominios alejados de la distribución del modelo base, especialmente en los expertos a 3 bits.
- Riesgo de alucinación: inherente a los modelos de lenguaje, agravado por la cuantización agresiva de los expertos y por la reducción de tokens de razonamiento del ajuste ThinkingCap.
- Sesgos: no se documentan sesgos conocidos en la información disponible; el modelo hereda los del modelo base Gemma 4 de Google, no evaluados en esta compilación.
- Idiomas: no se especifican los idiomas soportados; no se puede asumir cobertura multilingüe sin verificación.
- Licencia: Apache 2.0 para la compilación, con enlace a la licencia de Gemma 4 de Google; conviene revisar los términos de esa licencia para uso comercial, ya que pueden imponer restricciones adicionales sobre el modelo subyacente.
- Atribución: mavis-ai declara no tener propiedad sobre el modelo; los derechos pertenecen a BottleCap AI y Google. Cualquier uso en producción debe respetar la cadena de licencias.
- Sin benchmarks propios: no hay datos de rendimiento de esta compilación, por lo que no se puede evaluar la pérdida de calidad frente al modelo base sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mavis-ai/Gemma4-26B-ThinC-Q3T
- Modelo base (ajuste fino): https://huggingface.co/bottlecapai/ThinkingCap-gemma-4-26B-A4B-it
- Modelo original: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paquete Q3T previo de referencia: https://huggingface.co/mavis-ai/Gemma4-26B-MoE-Q3T
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Actualizaciones en X: https://x.com/mavis_ai_jp
- Paper citado (arxiv:2602.06036): https://arxiv.org/abs/2602.06036
- Paper citado (arxiv:2607.02770): https://arxiv.org/abs/2607.02770
