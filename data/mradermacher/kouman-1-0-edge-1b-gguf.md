# mradermacher/kouman-1.0-edge-1B-GGUF

## Resumen

Kouman 1.0 Edge 1B es un modelo de lenguaje de 1.235.814.432 parámetros (aproximadamente 1,2 mil millones) desarrollado por Tree AI Lab, un laboratorio vinculado a Costa de Marfil. El modelo está diseñado específicamente para despliegue en el borde (edge AI) y dispositivos móviles, con un enfoque particular en lenguas de Costa de Marfil como el baoulé (bci) y el dioula (dyu), además de francés e inglés. La versión aquí descrita es la cuantización GGUF publicada por mradermacher, que permite ejecutar el modelo con llama.cpp y herramientas compatibles.

El modelo aborda un problema de inclusión lingüística: la práctica ausencia de modelos de lenguaje que cubran lenguas africanas de bajos recursos. Al ofrecer soporte para baoulé y dioula junto con francés e inglés, Kouman 1.0 Edge 1B busca facilitar aplicaciones de conversación y procesamiento de lenguaje natural en contextos locales donde el acceso a infraestructura de cómputo es limitado.

La relevancia actual del modelo radica en su combinación de tamaño reducido (apto para hardware de consumo y móvil) con cobertura multilingüe de lenguas minorizadas. Su licencia Kouman 1.0 restringe el uso comercial y el alojamiento para terceros sin autorización expresa de Tree AI Lab, lo que condiciona su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles específicos no disponibles) |
| Parametros totales | 1.235.814.432 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | bci (baoulé), dyu (dioula), fr (francés), en (inglés) |
| Licencia | kouman-license-1.0 (uso no comercial; comercial bajo licencia de Tree AI Lab) |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de tratarse de un transformer con 1.235.814.432 parámetros. No se especifican el número de capas, dimensiones ocultas, mecanismo de atención ni si emplea alguna innovación como atención lineal o decodificación especulativa. El tamaño del repositorio (11,6 GB) incluye todas las cuantizaciones publicadas, no el peso de un único archivo.

Tampoco se dispone de datos sobre el corpus de entrenamiento: número de tokens, composición del dataset, proporción de cada idioma, ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card original del modelo base (Tree-AI-lab/kouman-1.0-edge-1B) no está incluida en la información proporcionada más allá de los metadatos de licencia y los campos de acceso restringido. Se desconoce igualmente si el entrenamiento incluyó instrucciones conversacionales o ajuste fino supervisado.

## Capacidades

- Generación de texto conversacional en baoulé, dioula, francés e inglés.
- Procesamiento de lenguaje natural en lenguas de Costa de Marfil de bajos recursos.
- Inferencia en dispositivos de borde y móviles gracias a su tamaño reducido y a las cuantizaciones GGUF de 0,7 a 1,4 GB.
- Compatibilidad con llama.cpp y ecosistemas que consumen GGUF.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Asistentes conversacionales en lenguas locales: el modelo puede gestionar diálogos en baoulé y dioula, lo que permite desplegar chatbots de atención ciudadana o información comunitaria en regiones donde estas lenguas son mayoritarias y no existen modelos alternativos.
- Aplicaciones móviles offline: con cuantizaciones Q4_K_M de 0,9 GB, el modelo cabe en la memoria de un teléfono de gama media y puede ejecutarse sin conexión mediante llama.cpp, útil en zonas con conectividad limitada.
- Traducción asistida francés–baoulé/dioula: el soporte conjunto de francés y lenguas locales permite construir herramientas de traducción o de apoyo a la docencia bilingüe.
- Procesamiento de textos administrativos o educativos: generación de resúmenes y respuestas sobre documentos en francés con salida en lengua local, para programas de alfabetización o divulgación.
- Investigación lingüística: evaluación y experimentación con modelos de bajos recursos en lenguas africanas, comparando calidad de cuantizaciones y comportamiento multilingüe.
- Prototipado en entornos con hardware limitado: servir como modelo de referencia para validar pipelines de inferencia en Raspberry Pi, portátiles sin GPU o dispositivos embebidos antes de escalar a modelos mayores.
- Educación y enseñanza: uso local y personal permitido por la licencia, adecuado para talleres y cursos sobre IA en contextos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB (Q2_K) a 1,4 GB (Q8_0); la versión f16 requiere unos 2,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU. Para mayor throughput, una RTX 3060 o superior es suficiente dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en todas las GPU modernas de consumo (GTX 1650, RTX 3050, RTX 4060, etc.) e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerá del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kouman 1.0 Edge 1B | 1,24 B | No disponible | bci, dyu, fr, en | Kouman 1.0 (no comercial) | GGUF, safetensors |
| Qwen2.5-1.5B | 1,5 B | 32 K | Multilingüe (incl. fr, en) | Apache 2.0 | GGUF, safetensors |
| Llama 3.2 1B | 1,24 B | 128 K | Multilingüe (incl. fr, en) | Llama 3.2 Community | GGUF, safetensors |
| SmolLM2-1.7B | 1,7 B | 8 K | Principalmente inglés | Apache 2.0 | GGUF, safetensors |

La comparación con Qwen2.5-1.5B, Llama 3.2 1B y SmolLM2-1.7B es orientativa en cuanto a tamaño y categoría de despliegue en el borde. Ninguno de estos modelos alternativos declara soporte para baoulé o dioula, lo que constituye la principal ventaja diferencial de Kouman. Los datos de contexto de Kouman no están disponibles, por lo que la comparación en ese eje queda incompleta. Los rendimientos en benchmarks de los modelos alternativos no se incluyen aquí por no disponer de datos verificados en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la Kouman License 1.0 solo permite descarga y uso local, personal, de investigación o enseñanza. Cualquier uso comercial o alojamiento para terceros (API, SaaS, chatbot), incluso gratuito, requiere licencia expresa de Tree AI Lab.
- Acceso restringido: el modelo base exige aceptar la licencia y rellenar un formulario con datos personales y de organización; el acceso a la versión GGUF puede estar sujeto a las mismas condiciones del modelo original.
- Riesgo de alucinación: como todo modelo de 1,2 B de parámetros, la precisión factual es limitada y puede generar información incorrecta, especialmente en dominios especializados.
- Cobertura lingüística desigual: el soporte de baoulé y dioula probablemente sea inferior al de francés e inglés en calidad y vocabulario, dado el menor volumen de datos disponibles para lenguas de bajos recursos.
- Contexto desconocido: al no publicarse la longitud de contexto, no se puede garantizar el manejo de conversaciones o documentos largos.
- Sin datos de entrenamiento ni benchmarks: no es posible evaluar sesgos, calidad de alineación ni rendimiento comparativo de forma rigurosa.
- Limitaciones de cuantización: las versiones Q2_K y Q3_K_S (0,7 GB) degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- Sin garantías de soporte: el modelo lo publica un laboratorio pequeño y la información técnica es escasa; la mantenibilidad a largo plazo no está garantizada.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/kouman-1.0-edge-1B-GGUF
- Modelo base: https://huggingface.co/Tree-AI-lab/kouman-1.0-edge-1B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/kouman-1.0-edge-1B-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#kouman-1.0-edge-1B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Contacto de licencia comercial: ngangoulajaures@gmail.com, daniel.sossa@epitech.eu
