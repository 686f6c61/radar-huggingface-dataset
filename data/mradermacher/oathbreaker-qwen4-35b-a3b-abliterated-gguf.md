# mradermacher/oathbreaker-qwen4-35b-a3b-abliterated-GGUF

## Resumen

oathbreaker-qwen4-35b-a3b-abliterated-GGUF es la versión cuantizada en formato GGUF del modelo Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated, un modelo de lenguaje de tipo Mixture of Experts (MoE) derivado de la familia Qwen4. Lo publica mradermacher, un conocido cuantizador de la comunidad de Hugging Face, que genera versiones estáticas en GGUF para facilitar su ejecución en llama.cpp y herramientas compatibles. El modelo se distribuye bajo licencia Apache 2.0 y está etiquetado como "abliterated" y "uncensored", lo que indica que se ha aplicado una técnica de abliteración para eliminar la dirección de rechazo en el espacio de activaciones.

El nombre comercial sugiere 35B de parámetros totales con 3B activos (configuración MoE), aunque el recuento real de safetensors del modelo base asciende a 55.518.065.792 parámetros totales, una discrepancia habitual en repos cuantizados donde se incluyen pesos del projector multimodal y otras componentes. El repositorio GGUF ocupa 200,9 GB e incluye cuantizaciones desde Q2_K hasta Q8_0, además de dos variantes del projector multimodal (mmproj-f16 y mmproj-Q8_0), lo que confirma capacidades de visión.

Es relevante ahora porque combina tres tendencias del ecosistema open source: arquitecturas MoE eficientes en inferencia, modelos "abliterated" sin censura alineada y distribuciones GGUF listas para desplegar en hardware de consumo. No obstante, la información pública disponible es muy limitada: la model card del cuantizador no incluye datos de entrenamiento, benchmarks ni detalles de arquitectura más allá de las etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles no disponibles |
| Parametros totales | 55.518.065.792 (según safetensors del modelo base); el nombre indica 35B |
| Parametros activos | 3B (según el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16; mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible solo permite confirmar que se trata de un modelo MoE (etiqueta "moe" en la model card) con 35B de parámetros nominales y 3B activos, derivado de la familia Qwen4. El modelo base es Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated, sobre el que mradermacher aplica cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o SFT.

La innovación técnica destacable es la abliteración: una modificación de los pesos que elimina la dirección de activación asociada al rechazo, reduciendo la tendencia del modelo a negarse a responder. Esta técnica se aplica sobre el modelo ya entrenado y no requiere reentrenamiento completo. El repositorio incluye además un projector multimodal (mmproj) en dos precisiones, lo que implica que el modelo base conserva capacidad de visión, presumiblemente heredada de la familia Qwen4-VL. No hay información sobre decodificación especulativa, atención lineal u otras optimizaciones de inferencia.

## Capacidades

- Generación de texto conversacional en inglés, con etiqueta "conversational" en el repositorio.
- Razonamiento y matemáticas: capacidades presumibles por herencia de Qwen4, sin datos verificables en la información disponible.
- Generación de código: presumible por la familia base, no confirmado en la model card.
- Capacidades multimodales: el repositorio incluye projector mmproj-f16 y mmproj-Q8_0, lo que habilita entrada de imágenes en llama.cpp y derivados.
- Modo "uncensored": la abliteración reduce los rechazos, permitiendo respuestas sobre temas que el modelo original evitaría.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo thinking explícito: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteración comparando respuestas con el modelo base original, útil para papers sobre direcciones de rechazo y robustez de salvaguardas.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que aborde temas sensibles donde los modelos alineados suelen negarse, con la advertencia de revisión humana obligatoria.
- Procesamiento de documentos con imágenes en local: gracias al projector mmproj, se puede usar en llama.cpp para extraer información de capturas, diagramas o formularios sin enviar datos a la nube.
- Despliegue en hardware de consumo: con cuantizaciones Q4_K_S (34,8 GB) o Q2_K (25,3 GB), puede ejecutarse en estaciones con 32-48 GB de VRAM o en configuraciones con memoria unificada (Mac Studio, etc.).
- Experimentación con arquitecturas MoE: al tener 3B activos, permite estudiar el comportamiento de modelos MoE eficientes en inferencia con coste computacional reducido por token.
- Prototipado de chatbots de dominio específico: la licencia Apache 2.0 permite uso comercial y modificación, adecuado para pruebas internas antes de decidir un modelo definitivo.
- Evaluación de cuantizaciones: el repositorio ofrece un rango amplio (Q2 a Q8) para medir la degradación de calidad en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (tamaño de archivo, requiere overhead adicional de contexto y KV cache):
  - Q2_K: ~25,3 GB.
  - Q4_K_S: ~34,8 GB (recomendado por el autor como "fast").
  - Q6_K: ~51,1 GB.
  - Q8_0: ~59,5 GB.
  - f16: ~110 GB (estimación a partir del recuento de parámetros).
- GPU recomendadas: para Q4_K_S, una RTX 4090 (24 GB) no es suficiente en una sola tarjeta; se necesitan 2x RTX 4090, RTX 6000 Ada (48 GB), A100 40/80 GB o H100. Para Q2_K, una RTX 6000 Ada o A100 40 GB es suficiente; en consumer, 2x RTX 3090/4090.
- ¿Cabe en consumer GPU? Solo en configuraciones multi-GPU o con memoria unificada (Mac Studio con 64 GB o más). Una sola RTX 4090 no es viable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, KoboldCpp y cualquier runtime compatible con GGUF. El projector mmproj requiere llama.cpp con soporte multimodal (llava.cpp).
- Latencia y throughput: no disponibles. Al ser MoE con 3B activos, el throughput por token debería ser notablemente superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| oathbreaker-qwen4-35b-a3b-abliterated-GGUF | 55,5B (nominal 35B) | 3B | no disponible | Apache 2.0 | GGUF | Abliterated, multimodal, inglés |
| Qwen4-32B (denso, referencia) | ~32B | 32B | no disponible | Apache 2.0 (presumible) | safetensors/GGUF | Mayor coste por token, sin abliterar |
| Mixtral 8x7B (referencia MoE) | 46,7B | 12,9B | 32k | Apache 2.0 | safetensors/GGUF | MoE con más activos, sin visión |
| Llama 3.3 70B (referencia denso) | 70B | 70B | 128k | Llama license | safetensors/GGUF | Mayor tamaño, licencia restrictiva |

La comparativa es aproximada: no hay datos de benchmarks del modelo evaluado y los modelos de referencia se incluyen por categoría (MoE de ~35-50B, multimodal, licencia permisiva). Los datos de contexto y rendimiento de los comparadores no se han verificado en esta ficha.

## Limitaciones y advertencias

- La abliteración elimina salvaguardas de rechazo: el modelo puede generar contenido dañino, ilegal o éticamente problemático sin filtros. No apto para producción orientada al público sin moderación externa.
- Riesgo alto de alucinación: no hay benchmarks publicados que permitan estimar su fiabilidad factual.
- Idiomas: solo inglés según la model card; el rendimiento en castellano u otros idiomas es desconocido y probablemente deficiente.
- Contexto: longitud no documentada; asumir valores conservadores hasta verificar.
- Discrepancia de parámetros: el nombre indica 35B pero safetensors reporta 55,5B, posiblemente por incluir el projector multimodal o por una nomenclatura imprecisa. Verificar antes de planificar hardware.
- Licencia Apache 2.0 permite uso comercial, pero el carácter "uncensored" puede generar responsabilidad legal según jurisdicción y caso de uso.
- Repositorio sin descargas ni likes en el momento de la consulta: ecosistema de validación mínimo, sin reportes de la comunidad sobre calidad real.
- Sin quants ponderados/imatrix disponibles según el autor; solo cuantizaciones estáticas.
- Fecha de creación futura (2026-12-09) en los metadatos: posible error de la plataforma, tratar con cautela.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/oathbreaker-qwen4-35b-a3b-abliterated-GGUF
- Modelo base: https://huggingface.co/Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated
- Página de overview de quants del autor: https://hf.tst.eu/model#oathbreaker-qwen4-35b-a3b-abliterated-GGUF
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfico de perplejidad por tipo de quant (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
