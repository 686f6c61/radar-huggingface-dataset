# Milkes0/astro-1-smoke-gguf

## Resumen

astro 1 smoke (GGUF) es una versión cuantizada para llama.cpp de un modelo de lenguaje compacto en ruso de 85,9 millones de parámetros, publicado por el usuario Milkes0 bajo el paraguas del proyecto astroai. El modelo está pensado para ejecutarse en dispositivos con recursos muy limitados, concretamente en la aplicación Android (APK) y el cliente de escritorio para Windows del proyecto astroai, tal como indica su model card.

El repositorio ofrece dos artefactos en formato GGUF: una cuantización Q8_0 de 89,2 MB, recomendada por el autor para teléfonos, y una versión F16 de 165,9 MB en precisión completa. El tamaño del repositorio es de 0,3 GB y la licencia es MIT, lo que permite uso comercial y redistribución sin restricciones relevantes.

Su relevancia es acotada pero clara: se trata de un ejemplo de modelo de generación de texto multilingüe (en este caso solo ruso) diseñado para inferencia local en móvil y escritorio mediante llama.cpp, no de un modelo de propósito general orientado a benchmarks o a cargas de trabajo de servidor. El contexto, la arquitectura interna y los datos de entrenamiento no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer de 85,9M de parametros segun metadatos del Hub) |
| Parametros totales | 85.870.720 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y F16 (formato GGUF) |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de los metadatos del Hub, que indican 85.870.720 parámetros totales y una salida en formato GGUF compatible con llama.cpp. No se documenta si se trata de un transformer decoder-only estándar, de una arquitectura híbrida ni de detalles sobre la normalización o el esquema de atención.

Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, si se aplicaron técnicas de alineación como RLHF o DPO, ni si el modelo cuenta con vocabulario y tokenizador propios. La model card se limita a indicar que es un modelo compacto de ruso para las aplicaciones Android y Windows del proyecto astroai, sin dar información sobre el proceso de entrenamiento.

## Capacidades

- Generación de texto conversacional en ruso, coherente con el tag `conversational` y el pipeline `text-generation`.
- Ejecución local mediante llama.cpp en Android y Windows, gracias a la distribución en GGUF.
- Integración en endpoints compatibles (tag `endpoints_compatible` del Hub), lo que permite servirlo con interfaces que reproducen la API de OpenAI a través de llama.cpp o wrapers similares.
- No se documentan capacidades de razonamiento avanzado, código, matemáticas, visión, audio ni tool calling.

## Casos de uso

- **Asistente de chat integrado en la app Android astroai**: el modelo se carga con la cuantización Q8_0 de 89,2 MB dentro del APK y responde en ruso a conversaciones cortas en el dispositivo, sin depender de la red ni de un servidor.
- **Cliente de escritorio para Windows**: la versión F16 de 165,9 MB se integra en la app astroai-desktop usando llama.cpp como backend de inferencia para tareas de generación de texto interactiva.
- **Prototipado de pipelines de chat en ruso**: gracias al tag `endpoints_compatible`, se puede exponer el modelo mediante un servidor HTTP compatible con la API de OpenAI y probar flujos de conversación en ruso antes de migrar a un modelo mayor.
- **Pruebas de integración de llama.cpp**: el repositorio sirve como caso de test reproducible para validar la carga de GGUF en dispositivos móviles y medir uso de memoria y tiempo de arranque en Android.
- **Generación de respuestas cortas en aplicaciones empotradas**: el tamaño de 85,9M de parámetros permite incluirlo como componente de texto en aplicaciones con poco espacio de almacenamiento, por ejemplo en formularios o flujos de ayuda dentro del propio cliente astroai.
- **Evaluación de cuantización Q8_0 frente a F16**: las dos versiones publicadas permiten comparar calidad y latencia en el mismo dispositivo, midiendo la pérdida de calidad al pasar de F16 (165,9 MB) a Q8_0 (89,2 MB).
- **Base para experimentación con fine-tuning en ruso**: la licencia MIT permite adaptar los pesos a dominios concretos (atención al cliente, ayuda interna del producto) sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: alrededor de 0,1 GB con la cuantización Q8_0 (89,2 MB de pesos más el estado de la KV cache y el runtime) y en torno a 0,2 GB con F16 (165,9 MB de pesos), en ambos casos dependiendo de la longitud de contexto, que no está documentada.
- **GPU recomendadas**: no hay datos del autor; por tamaño, el modelo cabe en cualquier GPU con al menos 1 GB de memoria libre, incluidas integradas. GPU de servidor como A100 o H100 no aportan ventaja práctica frente al uso en CPU.
- **Consumer GPU**: cabe con holgura en GPUs de consumo de gama baja (por ejemplo, GTX 1650, RTX 3050 y similares), pero está optimizado para ejecución en CPU, tal como sugiere la orientación a Android y Windows desktop.
- **Despliegue**: llama.cpp es el backend de referencia; la distribución GGUF también permite usar Ollama, LM Studio, KoboldCpp y servidores compatibles con la API de OpenAI mediante llama-server. No hay mención a vLLM ni TGI.
- **Latencia y throughput**: no disponibles. El autor no publica mediciones en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| astro 1 smoke (GGUF) | 85,9M | no disponible | ru | MIT | GGUF | Modelo compacto del proyecto astroai, volcado a GGUF para llama.cpp |
| SmolLM2-135M | 135M | no disponible en la ficha | inglés principalmente | Apache 2.0 | safetensors, GGUF | Alternativa generalista de tamaño parecido, orientada a inglés |
| Qwen2.5-0.5B-Instruct | ~0,5B | 32K aprox. (segun documentacion del modelo) | multilingue | Apache 2.0 | safetensors, GGUF | Mayor tamaño y multilingual, mayor coste de memoria |

La comparación con modelos multilingües estándar se ofrece a modo de referencia; la información disponible sobre astro 1 smoke no incluye datos de contexto ni benchmarks que permitan contrastar calidad de forma directa.

## Limitaciones y advertencias

- **Idioma**: el modelo está orientado exclusivamente al ruso (tag `ru`); no hay datos sobre su comportamiento en otros idiomas.
- **Contexto y entrenamiento no documentados**: no se conoce la ventana de contexto ni la composición del dataset, lo que dificulta estimar riesgos de memorización o de alucinación en contextos largos.
- **Tamaño reducido**: con 85,9M de parámetros, no está pensado para tareas complejas de razonamiento, matemáticas o generación de código; su comportamiento en esos dominios no está evaluado.
- **Benchmarks ausentes**: no existen mediciones públicas de rendimiento, por lo que cualquier afirmación de calidad comparada debe tomarse como no contrastada.
- **Licencia MIT**: permisiva para uso comercial y redistribución, pero el autor no publica avisos adicionales sobre sesgos ni sobre responsabilidad de uso.
- **Origen del repositorio**: el modelo se distribuye como volcado GGUF de astro 1 smoke por parte de un usuario del Hub; si se adopta en producción, conviene verificar la trazabilidad y las versiones exactas de los pesos originales y de llama.cpp utilizadas en la conversión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Milkes0/astro-1-smoke-gguf
- Sitio web del proyecto: https://astrohub.ink
- Cliente Android: https://github.com/Milkes06st/astroai
- Cliente Windows desktop: https://github.com/Milkes06st/astroai-desktop
