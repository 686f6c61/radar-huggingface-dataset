# mradermacher/Viking-7B-GGUF

## Resumen

Viking-7B es un modelo de lenguaje de 7.550.013.440 parámetros desarrollado originalmente por LumiOpen (el proyecto OpenGPT-X finlandés) y cuantizado a formato GGUF por mradermacher. Se trata de un transformer decoder-only de tipo denso, basado en la arquitectura Mistral, entrenado específicamente para dar cobertura de alta calidad a las lenguas nórdicas y bálticas: finlandés, inglés, danés, sueco, noruego (bokmål y nynorsk) e islandés. La versión aquí descrita es la familia de cuantizaciones estáticas GGUF publicada por mradermacher el 29 de diciembre de 2024.

El modelo resuelve un problema concreto: la mayoría de los modelos de 7B disponibles están fuertemente sesgados hacia el inglés y, en menor medida, hacia las principales lenguas europeas occidentales, dejando a las lenguas nórdicas con una representación muy limitada. Viking-7B se entrena desde cero sobre un corpus multilingüe que incluye SlimPajama, StarCoderData y mC4, con un énfasis explícito en el finlandés y el resto de lenguas del norte de Europa.

Esta ficha cubre la variante GGUF, pensada para inferencia local eficiente con llama.cpp y herramientas compatibles (Ollama, LM Studio, etc.). Al estar publicada bajo licencia Apache 2.0, es apta tanto para uso comercial como para investigación, y su tamaño de 7B permite desplegarla en GPUs de consumo con cuantizaciones de 4 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base Mistral) |
| Parámetros totales | 7.550.013.440 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (según arquitectura base Mistral; no confirmado en la información disponible) |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | fi, en, da, sv, no, nn, is |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas) y safetensors (modelo base original) |

## Arquitectura y entrenamiento

Viking-7B sigue la arquitectura Mistral: transformer decoder-only con atención de múltiples cabezas, normalización RMSNorm, activación SwiGLU y RoPE para codificación posicional. El modelo base (LumiOpen/Viking-7B) fue entrenado desde cero por el consorcio LumiOpen, no es un fine-tuning de un modelo existente en inglés. Los datos de entrenamiento provienen de tres fuentes principales: cerebras/SlimPajama-627B (corpus web de alta calidad filtrado), bigcode/starcoderdata (código fuente) y mc4 (corpus multilingüe de Common Crawl), con un énfasis explícito en las lenguas nórdicas.

La información disponible no detalla el número exacto de tokens de entrenamiento, la composición porcentual del dataset por idioma ni si se aplicaron fases de RLHF o DPO. La model card del repositorio GGUF no incluye estos datos, y la ficha se limita a lo que consta en la información proporcionada. La cuantización la realizó mradermacher con quantize_version 2 y output_tensor_quantised 1, generando cuantizaciones estáticas; existe además una familia de cuantizaciones con imatrix en el repositorio mradermacher/Viking-7B-i1-GGUF.

## Capacidades

- Generación de texto en siete lenguas: finlandés, inglés, danés, sueco, noruego bokmål, noruego nynorsk e islandés.
- Razonamiento y respuesta a preguntas en contexto multilingüe nórdico.
- Generación de código, gracias a la inclusión de StarCoderData en el corpus de entrenamiento.
- Comprensión lectora y resumen de documentos en las lenguas soportadas.
- Capacidad de completar y continuar texto en registros formales e informales.
- No se ha confirmado soporte de tool calling ni function calling en la información disponible.
- No se ha confirmado modo thinking ni capacidades de visión o audio.
- No se ha confirmado soporte de agentes o razonamiento multi-paso.

## Casos de uso

- Atención al cliente en finlandés o sueco: el modelo puede gestionar conversaciones multi-turno en estas lenguas con una calidad muy superior a la de modelos genéricos de 7B entrenados solo en inglés, adecuado para sectores como telecomunicaciones o servicios públicos nórdicos.
- Procesamiento de documentación administrativa nórdica: resumen y extracción de información de textos en danés, noruego o islandés, aprovechando la cobertura específica del corpus de entrenamiento.
- Generación de código en entornos con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en pipelines de CI/CD para autocompletado o generación de tests sin restricciones de uso comercial.
- Traducción asistida entre lenguas nórdicas: el modelo puede emplearse como base para traducción finlandés-sueco o danés-noruego, aunque requerirá evaluación específica de calidad por par de idiomas.
- Investigación en lingüística computacional: evaluación de modelos de 7B en lenguas de bajos recursos como el islandés o el nynorsk, donde escasean alternativas abiertas.
- Despliegue en local para prototipado: con cuantizaciones Q4_K_M (4,7 GB) cabe en GPUs de consumo como la RTX 3060 de 12 GB o la RTX 4070, permitiendo iteración rápida sin depender de la nube.
- Generación de contenido editorial en finlandés: redacción asistida de borradores, titulares o resúmenes para medios nórdicos, con revisión humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,1 GB (Q2_K) y 15,2 GB (f16), pasando por 4,7 GB (Q4_K_M) y 8,1 GB (Q8_0).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 para cuantizaciones de 4 a 8 bits; A100 o H100 para f16 y despliegues de alta concurrencia.
- Cabe en GPU de consumo: sí, desde Q2_K hasta Q8_0 con GPUs de 8 GB o más; f16 requiere 16 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF; para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Viking-7B (esta ficha) | 7,55B | 4096 (no confirmado) | fi, en, da, sv, no, nn, is | Apache 2.0 | GGUF, safetensors |
| Mistral-7B-v0.1 | 7,24B | 8192 | en (principalmente) | Apache 2.0 | safetensors, GGUF |
| Llama-3.1-8B | 8,03B | 131072 | en y multilingüe limitado | Llama 3.1 Community | safetensors, GGUF |
| Poro-34B (LumiOpen) | 34B | 4096 (no confirmado) | fi, en | Apache 2.0 | safetensors, GGUF |

La ventaja diferencial de Viking-7B frente a Mistral-7B y Llama-3.1-8B es su cobertura real de lenguas nórdicas, incluyendo islandés y nynorsk, que los modelos generalistas apenas soportan. Frente a Poro-34B, de la misma familia LumiOpen, Viking-7B ofrece un tamaño mucho menor y por tanto mayor facilidad de despliegue, a costa de menor capacidad. Los datos de benchmarks comparativos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre corpus web (SlimPajama, mC4), puede reproducir sesgos de género, etnia o nacionalidad presentes en esos datos; no se ha documentado una evaluación de sesgos en la información disponible.
- Riesgo de alucinación: como todo modelo de 7B, presenta una tasa de alucinación significativa en tareas de conocimiento factual, especialmente fuera de las lenguas y dominios bien representados en el corpus.
- Limitaciones de contexto: la longitud de contexto no se confirma en la información disponible; se asume 4096 tokens por la arquitectura Mistral, pero conviene verificarlo antes de usarlo en producción con documentos largos.
- Limitaciones de idioma: aunque cubre siete lenguas, el islandés y el nynorsk probablemente tengan menos representación en el corpus que el finlandés o el inglés, con calidad inferior esperable.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero conviene revisar la licencia del modelo base original para confirmar compatibilidad.
- Caveat para producción: las cuantizaciones Q2_K y Q3_K_M degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- El repositorio GGUF no incluye evaluación de calidad por cuantización más allá de las notas genéricas del autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Viking-7B-GGUF
- Modelo base: https://huggingface.co/LumiOpen/Viking-7B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Viking-7B-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Viking-7B-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
