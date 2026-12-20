# mradermacher/LFM3-1.7B-liberated-kl2-GGUF

## Resumen

LFM3-1.7B-liberated-kl2-GGUF es una colección de cuantizaciones en formato GGUF del modelo LFM3-1.7B-liberated-kl2, un modelo de lenguaje de 1.728.801.600 parámetros derivado de la familia LFM3 (Liquid Foundation Model 3) de Liquid AI y ajustado por el usuario mrsirg97-rgb con una técnica de anclaje KL ("kl-anchored"). La cuantización la realiza mradermacher, especialista habitual en publicar versiones GGUF de modelos abiertos para su uso en llama.cpp y entornos de inferencia local.

El modelo está orientado a despliegue en el borde (edge), con capacidades conversacionales y de tool calling, y soporte para 16 idiomas (inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco). Su relevancia radica en ofrecer un modelo compacto de ~1,7B parámetros con cuantizaciones desde Q2_K (0,9 GB) hasta f16 (3,6 GB), lo que permite ejecutarlo en hardware muy modesto, incluidos dispositivos de borde y GPU de consumo.

La ficha se centra en la variante GGUF publicada por mradermacher, que hereda las características del modelo base mrsirg97-rgb/LFM3-1.7B-liberated-kl2 y añade la conversión a GGUF con múltiples niveles de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas: liquid, lfm3, custom_code) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (y variantes i1/weighted en repo separado) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | GGUF (cuantizaciones estáticas) y safetensors en el modelo base |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base. Las etiquetas del repositorio indican "liquid", "lfm3" y "custom_code", lo que sugiere que se trata de un modelo de la familia LFM3 (Liquid Foundation Model 3) con código de modelado personalizado en transformers. No se especifica si emplea transformer estándar, arquitectura híbrida o algún esquema de atención lineal propio de Liquid AI. Tampoco se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El modelo base (mrsirg97-rgb/LFM3-1.7B-liberated-kl2) incorpora las etiquetas "liberated" y "kl-anchored", que apuntan a un ajuste fino con anclaje KL (probablemente para preservar el comportamiento del modelo original durante el fine-tuning). No hay más detalle técnico disponible sobre este proceso. La variante publicada por mradermacher es una conversión estática a GGUF sin modificaciones adicionales de pesos, realizada con quantize_version 2 y convert_type hf.

## Capacidades

- Generación de texto conversacional en 16 idiomas.
- Tool calling / function calling (etiqueta explícita "tool-calling").
- Orientado a despliegue en el borde (etiqueta "edge"), pensado para entornos con recursos limitados.
- Capacidades conversacionales multi-turno (etiqueta "conversational").
- No se documentan capacidades de visión, audio, razonamiento matemático avanzado ni modo de pensamiento explícito en la información disponible.
- No se documenta soporte de agentes multi-paso más allá del tool calling indicado por las etiquetas.

## Casos de uso

- Asistente conversacional local en dispositivos de borde: con cuantizaciones Q4_K_M de 1,2 GB, el modelo puede ejecutarse en Raspberry Pi, mini-PC o móviles con llama.cpp, gestionando diálogos multi-turno sin conexión a la nube.
- Integración de tool calling en aplicaciones de escritorio: el modelo puede invocar funciones locales (calendario, ficheros, APIs internas) en asistentes personales o plugins de IDE, aprovechando su soporte explícito de function calling.
- Atención al cliente en idiomas minoritarios: al cubrir 16 idiomas (incluidos árabe, hindi, tailandés e indonesio), es adecuado para chatbots de soporte en mercados donde los modelos grandes suelen tener cobertura desigual.
- Prototipado rápido de pipelines de IA generativa: su tamaño reducido permite iterar en local con Ollama o llama.cpp antes de escalar a modelos mayores, validando prompts y flujos de tool calling.
- Clasificación y extracción de información estructurada: el modelo puede usarse para tareas de etiquetado, resumen o extracción de campos en documentos, con la ventaja de ejecutarse en CPU o GPU de gama baja.
- Educación y experimentación con modelos abiertos: sirve como banco de pruebas para estudiar cuantizaciones GGUF (comparando Q2_K frente a Q8_0) y el efecto del anclaje KL en el comportamiento del modelo.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, es apto para aplicaciones donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): aproximadamente 1 GB para Q2_K (0,9 GB de pesos), 1,2-1,3 GB para Q4_K_S/Q4_K_M, 1,5 GB para Q6_K y 1,9-2 GB para Q8_0, más overhead de contexto KV.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM es suficiente; también funciona en CPU. No se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (GTX 1050 Ti, RTX 2060, RTX 3050, RTX 4090, etc.) e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el repositorio indica "endpoints_compatible". No se menciona vLLM ni TGI para esta variante GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-liberated-kl2-GGUF (este) | 1,73B | no disponible | lfm1.0 | GGUF | 16 idiomas, tool calling, edge |
| Modelo base mrsirg97-rgb/LFM3-1.7B-liberated-kl2 | 1,73B | no disponible | lfm1.0 | safetensors | Origen de las cuantizaciones |
| Variante i1-GGUF (mradermacher) | 1,73B | no disponible | lfm1.0 | GGUF (imatrix) | Cuantizaciones ponderadas alternativas |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría (por ejemplo, otros modelos de ~1,7B). Los datos de benchmarks y contexto del modelo base no están publicados en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un fine-tuning "liberated" sobre un modelo base, los sesgos del modelo original podrían persistir o alterarse sin documentación.
- Riesgo de alucinación: no cuantificado; los modelos de 1,7B tienden a alucinar más que modelos mayores, especialmente en tareas de razonamiento complejo.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; aunque se listan 16 idiomas, la calidad por idioma no está verificada en la información disponible.
- Restricciones de licencia: la licencia es lfm1.0 (license: other), con enlace a LICENSE en el repositorio. Es necesario revisar los términos de la licencia LFM 1.0 antes de uso comercial, ya que puede imponer condiciones específicas.
- Caveats para producción: las cuantizaciones de baja precisión (Q2_K, Q3_K) degradan la calidad; el autor recomienda Q4_K_S/Q4_K_M como equilibrio y Q8_0 como mejor calidad. El modelo requiere código personalizado (custom_code) en transformers, lo que puede complicar la integración fuera de llama.cpp.
- El repositorio tiene un tamaño de 15,9 GB debido a la suma de todas las cuantizaciones; descargar solo el fichero GGUF deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/LFM3-1.7B-liberated-kl2-GGUF
- Modelo base: https://huggingface.co/mrsirg97-rgb/LFM3-1.7B-liberated-kl2
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/LFM3-1.7B-liberated-kl2-i1-GGUF
- Página de descarga del modelo: https://hf.tst.eu/model#LFM3-1.7B-liberated-kl2-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
