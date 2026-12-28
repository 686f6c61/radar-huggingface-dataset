# mradermacher/Hamming-4B-LivingNet-GGUF

## Resumen

Hamming-4B-LivingNet es un modelo multimodal de visión-lenguaje de 4.022 millones de parámetros (aproximadamente 4B) desarrollado por iBimo-o y distribuido en formato GGUF por mradermacher. La etiqueta qwen3-vl y la arquitectura de los archivos sugieren que se trata de un ajuste fino o derivado de la familia Qwen3-VL, orientado a casos de uso específicos: aprendizaje continuo (continual learning), memoria persistente ("living memory"), function calling y IA constitucional.

El modelo resuelve el problema de disponer de un modelo de visión-lenguaje de tamaño compacto, cuantizable y ejecutable en hardware de consumo, con capacidades de agente (tool calling) y mecanismos de memoria continua. Su relevancia actual radica en que, a finales de 2026, la demanda de modelos multimodales pequeños con function calling para despliegues locales y agentes autónomos es alta, y esta variante GGUF ofrece una vía directa de uso con llama.cpp o Ollama sin necesidad de infraestructura de servidor.

El repositorio GGUF, publicado el 25 de diciembre de 2026, incluye cuantizaciones estáticas desde Q2_K (1,8 GB) hasta f16 (8,2 GB), además de los archivos mmproj para el componente visual. La licencia es Apache 2.0 y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language multimodal basada en la familia Qwen3-VL (etiqueta qwen3-vl en la model card; arquitectura exacta no disponible) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como vision-language y multimodal, e incluye la etiqueta qwen3-vl, lo que indica que la arquitectura subyacente deriva de Qwen3-VL: un transformer multimodal con codificador visual y componente de lenguaje. Los archivos mmproj (multi-modal supplement) confirman la presencia de un proyector visual cuantizado aparte del modelo de lenguaje, típico de los despliegues GGUF de modelos visión-lenguaje.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Las etiquetas continual-learning, living-memory, function-calling y constitutional-ai sugieren que el ajuste fino se orientó a dotar al modelo de mecanismos de memoria persistente entre interacciones, capacidad de invocar funciones y alineamiento mediante principios constitucionales, pero no se detalla la metodología en la información disponible.

## Capacidades

- Generación de texto y razonamiento en inglés.
- Comprensión de imágenes y texto (visión-lenguaje): el modelo acepta entradas visuales mediante el proyector mmproj.
- Function calling y tool calling: etiqueta function-calling declarada.
- Capacidades de agente y razonamiento multi-paso, según la orientación del ajuste.
- Memoria continua ("living memory") y aprendizaje continuo: etiquetas continual-learning y living-memory.
- Alineamiento constitucional (constitutional-ai): etiqueta declarada, sin detalles de implementación.
- Soporte conversacional (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Agentes locales de visión-lenguaje: el modelo puede ejecutarse en formato GGUF con llama.cpp u Ollama y procesar imágenes junto con instrucciones de texto, adecuado para asistentes de escritorio que analizan capturas de pantalla o documentos escaneados sin enviar datos a la nube.
- Automatización con function calling: la etiqueta function-calling indica soporte para invocar herramientas; puede integrarse en pipelines de agentes que consultan APIs externas, bases de datos o servicios de calendario.
- Asistentes con memoria persistente: las etiquetas living-memory y continual-learning sugieren que el modelo está diseñado para mantener contexto entre sesiones, útil en asistentes personales que recuerdan preferencias del usuario.
- Análisis de documentos e imágenes en inglés corporativo: con 4B parámetros y cuantización Q4_K_M (2,6 GB), puede desplegarse en portátiles con GPU de 6-8 GB para extraer información de facturas, formularios o capturas.
- Chatbots de atención al cliente en inglés: la capacidad conversacional y el tamaño compacto permiten servir múltiples instancias en una sola GPU consumer, reduciendo costes de inferencia frente a modelos de mayor tamaño.
- Prototipado de agentes con alineamiento constitucional: la etiqueta constitutional-ai permite experimentar con políticas de comportamiento restringidas por principios explícitos en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,8 GB (Q2_K) y 8,2 GB (f16) para el modelo de lenguaje, más 0,6-0,9 GB adicionales para el proyector visual mmproj. En Q4_K_M, la combinación ocupa aproximadamente 3,2-3,5 GB.
- GPU recomendadas: el modelo cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070/4080/4090 y cualquier GPU con 8 GB o más para cuantizaciones Q4-Q6. Para f16 se recomienda al menos 12 GB. GPUs de centro de datos (A100, H100) son sobredimensionadas para este tamaño, salvo para alto throughput en batching.
- Cabe en GPU consumer: sí, desde cuantizaciones Q2_K/Q3_K en GPUs de 4-6 GB hasta Q8_0/f16 en GPUs de 10-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (LM Studio, kobold.cpp, text-generation-webui). El modelo base en safetensors puede servirse con vLLM o TGI si se dispone del formato original.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hamming-4B-LivingNet | ~4B | no disponible | Apache 2.0 | GGUF (mradermacher) y safetensors (iBimo-o) | Multimodal, function calling, memoria continua |
| Qwen3-VL (familia base) | variable | no disponible | Apache 2.0 (según familia Qwen) | safetensors y GGUF | Arquitectura de referencia; Hamming deriva de ella según la etiqueta qwen3-vl |
| Alternativas de 4B visión-lenguaje | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo está ajustado principalmente en inglés, lo que puede degradar el rendimiento en otros idiomas.
- Riesgo de alucinación: inherente a modelos de 4B parámetros; las cuantizaciones Q2_K y Q3_K pueden incrementar errores en tareas de razonamiento y visión.
- Limitaciones de contexto o idioma: solo inglés declarado; la longitud de contexto no está publicada, por lo que no se debe asumir una ventana amplia sin verificar.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base (iBimo-o/Hamming-4B-LivingNet) y de la familia Qwen3-VL por si hay condiciones adicionales.
- Caveats para producción: las cuantizaciones estáticas no incluyen versiones weighted/imatrix (según la model card), lo que puede afectar la calidad respecto a cuantizaciones dinámicas; el componente visual requiere cargar el archivo mmproj junto al modelo; no hay benchmarks publicados que validen el rendimiento en tareas concretas.
- El repositorio ocupa 37,7 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Hamming-4B-LivingNet-GGUF
- Modelo base: https://huggingface.co/iBimo-o/Hamming-4B-LivingNet
- Página de descargas del cuantizador: https://hf.tst.eu/model#Hamming-4B-LivingNet-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Página de solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
