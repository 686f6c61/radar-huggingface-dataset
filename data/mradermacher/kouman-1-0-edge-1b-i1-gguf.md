# mradermacher/kouman-1.0-edge-1B-i1-GGUF

## Resumen

kouman-1.0-edge-1B es un modelo de lenguaje de aproximadamente 1.235 millones de parámetros (1B) desarrollado por Tree AI Lab, un laboratorio vinculado a Costa de Marfil. Está diseñado específicamente para entornos edge y dispositivos móviles, con especial énfasis en el soporte de lenguas minoritarias de África Occidental como el baoulé (bci) y el dioula (dyu), además de francés e inglés. La ficha que nos ocupa corresponde a la cuantización GGUF realizada por mradermacher a partir del modelo base original.

El modelo aborda un problema concreto: la escasez de herramientas de IA generativa para lenguas de bajos recursos y su despliegue en hardware limitado. Con un tamaño de 1B parámetros, es viable ejecutarlo en dispositivos con pocos recursos mediante cuantizaciones de 1 a 5 bits, lo que lo hace adecuado para aplicaciones de conversación local sin conexión.

Esta ficha documenta la variante i1-GGUF (cuantización con imatrix) publicada por mradermacher, que ofrece un amplio abanico de niveles de cuantización desde IQ1_S hasta Q5_K_S. La licencia Kouman 1.0 restringe el uso a fines personales, de investigación o educativos, y exige una licencia comercial separada para cualquier despliegue en producción o servicio a terceros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante específica en la información disponible) |
| Parámetros totales | 1.235.814.432 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S (i1 con imatrix) |
| Idiomas soportados | Baoulé (bci), dioula (dyu), francés (fr), inglés (en) |
| Licencia | Kouman License 1.0 (uso no comercial; requiere licencia comercial para producción) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza transformer y su tamaño de 1.235 millones de parámetros. No se especifican el número de capas, la dimensionalidad de los embeddings, el mecanismo de atención ni si emplea alguna innovación como atención lineal o decodificación especulativa. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Lo que sí se desprende de la información es el enfoque del proyecto: un modelo compacto orientado a edge computing y móvil, con cobertura de lenguas minoritarias de Costa de Marfil (baoulé y dioula) junto a francés e inglés. La cuantización i1-GGUF utiliza un fichero imatrix (importance matrix) para preservar mejor la calidad en niveles de compresión agresivos, lo que resulta especialmente relevante en un modelo de 1B parámetros donde cada bit cuenta.

## Capacidades

- Generación de texto conversacional en baoulé, dioula, francés e inglés.
- Conversación multi-turno (etiqueta "conversational" en el modelo).
- Despliegue en entornos edge y dispositivos móviles gracias a su tamaño reducido.
- Compatible con llama.cpp y ecosistema GGUF.
- Soporte de cuantizaciones extremas (hasta IQ1_S, ~0,5 GB) para hardware muy limitado.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Asistentes conversacionales offline en zonas con conectividad limitada: el modelo puede ejecutarse localmente en un dispositivo móvil o Raspberry Pi mediante llama.cpp con cuantizaciones Q4_K_M (~0,9 GB), ofreciendo respuestas en francés y lenguas locales sin depender de la nube.
- Preservación y fomento de lenguas minoritarias: generación de texto y respuestas conversacionales en baoulé y dioula, útil para proyectos de documentación lingüística, educación bilingüe y aplicaciones culturales en Costa de Marfil.
- Educación rural: despliegue en tablets o portátiles de bajo coste para tutoría básica en francés y lenguas locales, con cuantizaciones IQ3 o Q4 que caben en 1 GB de RAM.
- Prototipado rápido de chatbots locales: al ser compatible con llama.cpp y Ollama, permite iterar sobre experiencias conversacionales sin infraestructura GPU.
- Investigación en NLP de bajos recursos: base para experimentos de fine-tuning o evaluación en lenguas africanas con una licencia que permite uso académico.
- Aplicaciones de kiosco o punto de información en entornos con hardware modesto: respuestas conversacionales predefinidas con latencia baja en CPU, usando cuantizaciones Q4_0 o Q4_K_S por su velocidad.
- Evaluación interna en empresa (máximo 90 días según la licencia): pruebas de concepto controladas antes de solicitar licencia comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: desde ~0,5 GB (IQ1_S) hasta ~1,0 GB (Q5_K_S); las cuantizaciones recomendadas Q4_K_M ocupan ~0,9 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 1-2 GB de VRAM libre (GTX 1050, RTX 3050, RTX 4090 sobrada); también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en iGPU y dispositivos móviles.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base usa transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kouman-1.0-edge-1B (i1-GGUF) | ~1,24B | No disponible | bci, dyu, fr, en | Kouman 1.0 (no comercial) | GGUF |
| Modelos comparables de 1B (p. ej. familia Llama 3.2 1B) | ~1,2B | No disponible en esta ficha | Principalmente inglés y multilingüe general | Llama Community License | GGUF, safetensors |
| Modelos comparables de 1B (p. ej. Qwen2.5 0.5B/1.5B) | 0,5B-1,5B | No disponible en esta ficha | Multilingüe amplio | Apache 2.0 / Qwen License | GGUF, safetensors |

No se dispone de datos de rendimiento comparativo en la información proporcionada. La principal diferencia de kouman-1.0-edge-1B frente a alternativas genéricas de 1B es su cobertura específica de baoulé y dioula, a costa de una licencia restrictiva para uso comercial.

## Limitaciones y advertencias

- Licencia Kouman 1.0: solo permite descarga y uso local, personal, de investigación o educativo. Cualquier uso comercial o alojamiento para terceros (API, SaaS, chatbot), incluso gratuito, requiere licencia de Tree AI Lab.
- El acceso al modelo base está sujeto a gating con aceptación de la licencia Kouman y la licencia comunitaria de Llama de Meta, lo que sugiere herencia de restricciones adicionales.
- Riesgo de alucinación inherente a modelos de 1B parámetros; no apto para tareas que requieran alta fiabilidad factual sin verificación.
- Cobertura idiomática limitada a cuatro lenguas; el rendimiento fuera de ellas no está documentado.
- Las cuantizaciones por debajo de Q3 (IQ2, IQ1) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- No se documentan sesgos específicos, longitud de contexto ni evaluaciones de seguridad en la información disponible.
- El repositorio ocupa 16 GB por incluir todas las variantes de cuantización; conviene descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face (i1-GGUF): https://huggingface.co/mradermacher/kouman-1.0-edge-1B-i1-GGUF
- Modelo base: https://huggingface.co/Tree-AI-lab/kouman-1.0-edge-1B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/kouman-1.0-edge-1B-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#kouman-1.0-edge-1B-i1-GGUF
- Fichero imatrix: https://huggingface.co/mradermacher/kouman-1.0-edge-1B-i1-GGUF/resolve/main/kouman-1.0-edge-1B.imatrix.gguf
- Contacto de licencia comercial: ngangoulajaures@gmail.com, daniel.sossa@epitech.eu
