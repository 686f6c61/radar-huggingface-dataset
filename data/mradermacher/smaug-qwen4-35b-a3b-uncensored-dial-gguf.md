# mradermacher/Smaug-Qwen4-35B-A3B-Uncensored-Dial-GGUF

## Resumen

Smaug-Qwen4-35B-A3B-Uncensored-Dial-GGUF es una recopilación de cuantizaciones estáticas en formato GGUF del modelo base abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial, publicada por el usuario mradermacher. El modelo original lo desarrolla Abacus.AI y parte de la familia Qwen4, con una arquitectura de mezcla de expertos (MoE) que activa aproximadamente 3.000 millones de parámetros por token sobre un total de unos 56.400 millones reales según los pesos en safetensors. La nomenclatura "35B-A3B" indica el tamaño nominal del modelo y los parámetros activos, mientras que "Uncensored-Dial" sugiere un ajuste orientado a conversación sin los filtros de rechazo habituales.

Este repositorio no contiene pesos nuevos ni un modelo entrenado desde cero: es una conversión a GGUF del modelo de Abacus.AI, pensada para ejecución local con llama.cpp y derivados. Incluye cuantizaciones desde Q2_K (25,7 GB) hasta Q8_0 (60,4 GB), además de dos ficheros mmproj (Q8_0 y f16) que actúan como suplemento multimodal, lo que apunta a capacidades de visión en el modelo base.

Su relevancia actual reside en la posibilidad de desplegar un MoE de gran tamaño en hardware de consumo mediante cuantización agresiva, manteniendo el soporte de tool calling y flujos agénticos que anuncian las etiquetas del repositorio. La licencia Apache 2.0 facilita el uso comercial, aunque el carácter "uncensored" exige controles adicionales en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en la familia Qwen4; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (según safetensors del modelo base) |
| Parametros activos | Aproximadamente 3.000 millones por token (según nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base presumiblemente en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de la familia Qwen4, con unos 56.400 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por paso frente a un modelo denso de tamaño comparable. La model card del repositorio de cuantización no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia arquitectura MoE.

El sufijo "Uncensored-Dial" indica un ajuste orientado a diálogo con reducción de los mecanismos de rechazo, aunque no se especifica la metodología exacta de ese ajuste. La presencia de ficheros mmproj en el repositorio GGUF implica que el modelo base incorpora un codificador visual, por lo que se trata de un modelo multimodal, si bien la model card no detalla la arquitectura de esa rama de visión.

## Capacidades

- Generación de texto conversacional multi-turno, con orientación a diálogo según el sufijo Dial.
- Capacidades agénticas y de razonamiento multi-paso, según la etiqueta "agentic" del repositorio.
- Soporte de tool calling y function calling, implícito en la orientación agéntica del modelo base.
- Procesamiento multimodal de imágenes mediante los ficheros mmproj incluidos (Q8_0 y f16).
- Ejecución local en CPU y GPU a través de llama.cpp y herramientas compatibles con GGUF.
- Conversación sin filtros de rechazo ("uncensored"), lo que amplía el rango de respuestas pero elimina salvaguardas.
- Idioma principal: inglés; no se declaran otros idiomas soportados.

## Casos de uso

- Asistente conversacional local sin conexión: el modelo puede desplegarse con llama.cpp en una estación de trabajo y mantener diálogos multi-turno sin enviar datos a la nube, algo relevante para entornos con requisitos de privacidad.
- Automatización de agentes con tool calling: la orientación agéntica permite encadenar llamadas a funciones y APIs en flujos de automatización de tareas, con la ventaja de que el MoE reduce el coste por token activo.
- Procesamiento de documentos con imágenes: gracias a los ficheros mmproj, puede emplearse para extraer información de capturas, formularios escaneados o diagramas en pipelines locales de digitalización.
- Investigación sobre alineación y seguridad: al ser un modelo "uncensored", resulta útil para estudiar el comportamiento de modelos sin filtros de rechazo y comparar respuestas frente a variantes alineadas.
- Generación de contenido creativo sin restricciones temáticas: escritura de ficción, guiones o material narrativo que otros modelos rechazarían por sus políticas de contenido.
- Prototipado rápido en hardware de consumo: las cuantizaciones Q4_K_M (36,7 GB) y Q3_K_M (29,6 GB) permiten probar el modelo en equipos con 32-48 GB de VRAM o RAM unificada, acelerando la iteración en desarrollo.
- Evaluación de cuantizaciones: el repositorio ofrece diez variantes de cuantización, lo que facilita comparar la degradación de calidad frente al tamaño en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: Q2_K ~25,7 GB; Q3_K_M ~29,6 GB; Q4_K_M ~36,7 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. Añadir 0,7-1,0 GB si se usa la rama multimodal.
- GPU recomendadas: A100 80 GB o H100 para Q6_K y Q8_0 con contexto largo; A100 40 GB o RTX 6000 Ada para Q4_K_M; RTX 4090 (24 GB) solo admite las cuantizaciones más pequeñas con offload parcial a RAM.
- Cabe en GPU de consumo: Q2_K y Q3_K_S pueden caber en una RTX 4090 con contexto reducido; el resto requiere offload a RAM del sistema o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; para el modelo base sin cuantizar, vLLM o TGI con los pesos originales.
- Latencia y throughput: no disponibles; al ser un MoE con ~3.000 millones de parámetros activos, la velocidad por token debería aproximarse a la de un modelo denso de ese tamaño, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Uncensored-Dial (este) | ~56,4 B | ~3 B | No disponible | Apache 2.0 | GGUF, safetensors |
| Qwen2.5-32B-Instruct | 32,5 B | Denso | 128 K | Apache 2.0 | safetensors, GGUF |
| Mixtral 8x7B Instruct | 46,7 B | ~12,9 B | 32 K | Apache 2.0 | safetensors, GGUF |
| DeepSeek-V2-Lite | 15,7 B | ~2,4 B | 32 K | MIT | safetensors |

La comparación con Qwen2.5-32B-Instruct y Mixtral 8x7B es orientativa por tamaño y categoría MoE; no se dispone de datos de rendimiento del modelo evaluado que permitan una comparación cuantitativa. El contexto de los modelos alternativos se indica según sus model cards públicas, no del modelo analizado.

## Limitaciones y advertencias

- El modelo es "uncensored": carece de filtros de rechazo, por lo que puede generar contenido inapropiado y no es apto para aplicaciones orientadas al público sin una capa de moderación externa.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fidelidad ni de tasas de error.
- Soporte exclusivo de inglés según la model card; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Longitud de contexto no especificada: no se puede planificar su uso en tareas de contexto largo sin verificación empírica.
- La licencia Apache 2.0 del repositorio de cuantización se hereda del modelo base; conviene verificar las condiciones del modelo original de Abacus.AI antes de un uso comercial.
- Los ficheros mmproj indican multimodalidad, pero no se documenta la calidad de la rama de visión ni los formatos de imagen admitidos.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay evidencia comunitaria de validación de las cuantizaciones.
- Las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; para producción se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Smaug-Qwen4-35B-A3B-Uncensored-Dial-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial
- Página de descargas del cuantizador: https://hf.tst.eu/model#Smaug-Qwen4-35B-A3B-Uncensored-Dial-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Web del cuantizador: https://www.nethype.de/
