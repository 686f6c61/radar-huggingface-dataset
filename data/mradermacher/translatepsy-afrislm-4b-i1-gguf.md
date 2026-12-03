# mradermacher/TranslatePsy-AfriSLM-4B-i1-GGUF

## Resumen

TranslatePsy-AfriSLM-4B-i1-GGUF es la versión cuantizada en formato GGUF del modelo TranslatePsy-AfriSLM-4B, un modelo de traducción automática especializado en lenguas africanas desarrollado originalmente por el usuario qvac. Esta variante ha sido generada por mradermacher utilizando cuantización con matriz de importancia (imatrix), lo que permite ejecutar el modelo en hardware de consumo con pérdidas de calidad controladas. El modelo cuenta con 4.841.450.496 parámetros totales y está construido sobre una arquitectura de la familia Qwen 3.5, según indican las etiquetas del repositorio.

El modelo aborda un problema concreto y frecuentemente desatendido: la traducción de alta calidad entre el inglés y un conjunto amplio de lenguas africanas (afrikáans, amárico, hausa, igbo, kinyarwanda, lingala, luganda, malgache, chichewa, oromo, shona, somalí, sesoto, suajili, setsuana, wolof, xhosa, yoruba y zulú). La mayoría de los modelos multilingües generalistas cubren estas lenguas con un rendimiento muy inferior al de las lenguas europeas, por lo que un modelo dedicado de 4B parámetros resulta relevante para aplicaciones de localización, investigación lingüística y servicios públicos en la región.

La licencia Apache 2.0 y la disponibilidad de cuantizaciones desde 1,7 GB hasta 4,1 GB hacen que el modelo sea desplegable en entornos con recursos limitados, desde portátiles hasta servidores sin GPU dedicada. Su formato GGUF lo integra directamente en llama.cpp, Ollama y otras herramientas de inferencia local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, según etiquetas del autor) |
| Parámetros totales | 4.841.450.496 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (además de la matriz de importancia .imatrix.gguf) |
| Idiomas soportados | en, af, am, ha, ig, rw, ln, lg, mg, ny, om, sn, so, st, sw, tn, wo, xh, yo, zu |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base es qvac/TranslatePsy-AfriSLM-4B, etiquetado como perteneciente a la familia Qwen 3.5 y con pipeline de traducción. Se trata, por tanto, de un transformer decoder-only de aproximadamente 4,8 mil millones de parámetros, ajustado específicamente para traducción automática. El repositorio incluye la etiqueta `arxiv:2608.18655`, que apunta a una publicación técnica asociada, aunque el contenido de dicho paper no se detalla en la información proporcionada.

El entrenamiento se realizó sobre el dataset qvac/TranslatePsy-AfriSLM-Synthetic-Mix, un conjunto sintético orientado a pares de traducción con lenguas africanas. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card menciona las etiquetas `conversational` y `multilingual`, lo que sugiere que el modelo fue ajustado también para interacción conversacional además de la traducción pura. Esta variante GGUF concreta no introduce cambios arquitectónicos: es una recuantización del modelo base mediante el método i1 de mradermacher, que emplea una matriz de importancia (imatrix) para preservar las ponderaciones más sensibles durante la compresión.

## Capacidades

- Traducción automática entre inglés y 19 lenguas africanas, en ambos sentidos.
- Traducción entre pares de lenguas africanas (según la cobertura multilingüe declarada).
- Generación de texto conversacional y mantenimiento de diálogos multi-turno (etiqueta `conversational`).
- Procesamiento multilingüe con cobertura específica de lenguas de bajos recursos.
- Ejecución local mediante llama.cpp y ecosistema GGUF.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Localización de software y documentación: el modelo permite traducir cadenas de interfaz y manuales del inglés a suajili, yoruba, hausa o amárico, con la ventaja de que las cuantizaciones de 3-4 GB pueden ejecutarse en máquinas de desarrollo sin GPU dedicada, integrando la traducción en pipelines de CI/CD.
- Atención al ciudadano en servicios públicos: administraciones de países africanos pueden desplegar traducción automática local (sin enviar datos a la nube) entre inglés y lenguas locales para formularios, avisos y comunicaciones oficiales, usando la cuantización i1-Q4_K_M de 3,2 GB en servidores modestos.
- Investigación lingüística y documentación de lenguas: lingüistas pueden generar traducciones de referencia y corpus paralelos para lenguas con pocos recursos como el wolof, el lingala o el chichewa, aprovechando la licencia Apache 2.0 para publicar los resultados.
- Traducción en entornos con conectividad limitada: al ser un GGUF ejecutable con llama.cpp, el modelo puede desplegarse en portátiles o dispositivos edge en regiones con acceso intermitente a internet, cubriendo la traducción de documentos y comunicaciones sin dependencia de servicios externos.
- Educación y materiales didácticos: generación de traducciones de contenido educativo del inglés a lenguas como el kinyarwanda, el luganda o el zulú, con la posibilidad de ejecutar el modelo en el propio centro educativo con hardware de consumo.
- Subtitulado y transcripción multilingüe: integración en flujos de postproducción para traducir subtítulos del inglés a lenguas africanas, usando la cuantización i1-Q6_K (4,1 GB) cuando se priorice calidad sobre velocidad.
- Preprocesamiento de datos para entrenamiento: generación de pares de traducción sintéticos y aumentación de datasets en lenguas africanas, dado el origen sintético del dataset de entrenamiento y la licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo GGUF más el overhead de contexto. Las cuantizaciones i1-Q4_K_M (3,2 GB) o i1-Q5_K_M (3,6 GB) requieren en torno a 4-5 GB de VRAM o RAM; la i1-Q6_K (4,1 GB) requiere unos 5-6 GB; las cuantizaciones IQ2 (1,8-2,1 GB) permiten ejecución en sistemas con 3 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y GPUs de datacenter (A100, H100) para despliegues de mayor concurrencia. También es viable la inferencia en CPU con llama.cpp.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más usando cuantizaciones Q4 o Q5; las IQ2/IQ3 permiten incluso GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (llama-server). El repositorio declara compatibilidad con endpoints. Para el modelo base en safetensors, transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas africanos | Licencia | Formato |
|---|---|---|---|---|---|
| TranslatePsy-AfriSLM-4B-i1-GGUF | 4,84 B | no disponible | 19 lenguas africanas + inglés | Apache 2.0 | GGUF |
| NLLB-200 (Meta) | 600 M - 54 B (varias tallas) | 512 tokens (típico) | ~200 lenguas, incluidas muchas africanas | CC-BY-NC 4.0 (no comercial) | safetensors |
| M2M-100 (Meta) | 418 M - 12 B | 1024 tokens | 100 lenguas | MIT (código) / licencia del modelo | safetensors |
| Qwen 2.5 / 3 (generalista) | 0,5 B - 72 B | 32 K - 128 K | Cobertura limitada y desigual | Apache 2.0 (mayoría de tallas) | safetensors, GGUF |

La comparación con NLLB-200 es la más directa por especialización en lenguas de bajos recursos, si bien NLLB no permite uso comercial sin acuerdo. Frente a modelos generalistas como Qwen, TranslatePsy-AfriSLM-4B está ajustado específicamente para el par inglés-lenguas africanas, aunque no se dispone de métricas públicas (BLEU, chrF) en la información proporcionada que permitan cuantificar la ventaja.

## Limitaciones y advertencias

- No se han publicado métricas de calidad de traducción (BLEU, chrF, COMET) en la información disponible; la evaluación cualitativa queda a cargo del usuario.
- El entrenamiento sobre un dataset sintético (TranslatePsy-AfriSLM-Synthetic-Mix) puede introducir artefactos y sesgos propios de la generación artificial, con riesgo de traducciones fluidas pero semánticamente desviadas.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en pares de lenguas con poca representación en el corpus.
- La cobertura de 19 lenguas africanas es amplia pero no exhaustiva; lenguas no incluidas no están soportadas.
- Las cuantizaciones IQ1 e IQ2 (1,7-2,1 GB) degradan notablemente la calidad; el propio autor las describe como "for the desperate" y "very low quality".
- El repositorio base declara que el modelo es de visión ("This is a vision model"), pero no se confirma en la información disponible que esta variante GGUF conserve capacidades multimodales; los archivos mmproj, si existen, estarían en el repositorio estático.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y del dataset sintético antes de un despliegue comercial a gran escala.
- No se documenta la longitud de contexto soportada, lo que impide planificar el uso con documentos largos sin pruebas previas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/TranslatePsy-AfriSLM-4B-i1-GGUF
- Modelo base: https://huggingface.co/qvac/TranslatePsy-AfriSLM-4B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/TranslatePsy-AfriSLM-4B-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#TranslatePsy-AfriSLM-4B-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/qvac/TranslatePsy-AfriSLM-Synthetic-Mix
- Paper de referencia: arXiv 2608.18655 (https://arxiv.org/abs/2608.18655)
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
