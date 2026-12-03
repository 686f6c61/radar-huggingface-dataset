# amir0907/dots-s2st-soar-qwen2.5-2b-expanded-initialized

## Resumen

dots S2ST Qwen2.5 expanded initialized architecture es un checkpoint de inicializacion para un sistema de traduccion de voz a voz (speech-to-speech translation, S2ST) desarrollado por el usuario amir0907. No se trata de un modelo entrenado: es una arquitectura completa inicializada y sin entrenar que combina un codificador acustico (AuT), un conector, un LLM basado en Qwen2.5-1.5B expandido de 28 a 38 capas, un decodificador DiT, un codec continuo Dots y un codificador de hablante. El objetivo declarado es servir como punto de partida reproducible para entrenar traduccion EN-to-FA (ingles a persa) con preservacion de la voz del hablante.

La relevancia tecnica esta en el enfoque de expansion: se parte de un Qwen2.5-1.5B ya entrenado por Dots y se anaden diez bloques identidad copiados de forma independiente, pasando de 28 a 38 capas nativas, preservando las filas de tokens originales, las interfaces acusticas y los pesos donantes congelados. La traduccion usa el grafo expandido, mientras que el TTS protegido usa el computo nativo original de 28 capas con prompts Dots originales y cache nueva. Solo deben entrenarse los bloques insertados, el nuevo conector de fuente y las filas de control anadidas.

El sistema completo supera los 2B: el LLM tiene 2.011.300.864 parametros unicos y el sistema completo 3.510.080.879 parametros unicos (3.743.148.722 elementos serializados en tensores, con alias atados serializados por separado). El repo ocupa 7,9 GB. La model card insiste en que no hay calidad de traduccion EN-to-FA ni de voz persa establecida, y que no se ha verificado entrenamiento en NPU Ascend.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | S2ST hibrida: AuT (codificador acustico) + conector + LLM Qwen2.5 expandido (28 a 38 capas) + patch/DiT/proyecciones/EOS + codec Dots + codificador de hablante |
| Parametros totales | 3.510.080.879 unicos en el sistema completo; 3.743.148.722 elementos serializados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, donante canonico en BF16) |
| Idiomas soportados | en, fa |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un pipeline S2ST completo. Incluye un codificador acustico AuT, un conector, un LLM Qwen2.5-1.5B expandido de 28 a 38 capas nativas mediante diez bloques identidad copiados de forma independiente, un decodificador basado en patch/DiT/proyecciones/EOS, un codec continuo Dots y un codificador de hablante, ademas de estadisticas asociadas. El codec continuo Dots opera a 48 kHz, con latent de 128 dimensiones, hop de 1920 y patch de 4, lo que da 6,25 patches acusticos AR por segundo. Los pesos donantes canonicos en BF16 nunca pasan por un reserializado en FP16.

El checkpoint es una inicializacion, no un modelo entrenado. La estrategia de entrenamiento prevista es congelar los pesos donantes y entrenar unicamente los bloques insertados, el nuevo conector de fuente y las filas de control anadidas. Los pesos de Expression/MoVE estan completos pero inactivos por defecto. El TTS protegido mantiene el computo nativo original de 28 capas con los prompts Dots originales y una cache nueva, de modo que la expansion no altera la ruta de sintesis. No se aporta informacion sobre volumen de tokens de entrenamiento ni sobre RLHF/DPO, porque el modelo no ha sido entrenado.

## Capacidades

- Generacion de voz a voz (audio-to-audio): pipeline completo de codificacion acustica, procesamiento por LLM y decodificacion a audio.
- Traduccion de voz EN-to-FA: capacidad objetivo declarada, aunque no verificada ni establecida.
- Preservacion de voz del hablante mediante codificador de hablante dedicado.
- TTS protegido con el computo nativo de 28 capas y prompts Dots originales.
- Soporte de codec continuo a 48 kHz con 6,25 patches AR por segundo.
- Capacidades bilingues limitadas a ingles y persa.
- No se declara soporte de tool calling, function calling, agentes ni modo thinking.

## Casos de uso

- Investigacion en S2ST: servir como punto de partida reproducible para experimentar con expansion de capas en LLMs aplicados a traduccion de voz, congelando el donante y entrenando solo los bloques insertados.
- Entrenamiento de traduccion EN-to-FA: usar el grafo expandido como base para ajustar la ruta de traduccion, manteniendo la ruta TTS intacta.
- Estudio de preservacion de voz: aprovechar el codificador de hablante incluido para evaluar tecnicas de clonacion o preservacion de timbre en traduccion de voz.
- Reproduccion de pipelines acusticos: el codec Dots a 48 kHz y el decodificador DiT permiten investigar sintesis de alta calidad en entornos controlados.
- Benchmarking de inicializaciones: comparar el comportamiento de una arquitectura expandida sin entrenar frente a alternativas inicializadas para medir el efecto de la expansion de capas.
- Desarrollo de loaders personalizados: el modelo requiere el loader `dots_tts` revisado, lo que lo hace util para probar integraciones de carga no genericas en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay calidad de traduccion EN-to-FA ni de voz persa establecida, y que las pruebas de validacion existentes (tests unitarios y comprobaciones de tamano completo) no certifican calidad de traduccion natural ni de sintesis de voz.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 7,9 GB en safetensors; el sistema completo tiene 3.510.080.879 parametros unicos, por lo que en BF16 requeriria del orden de 7 GB solo para pesos, sin contar activaciones ni el codec.
- GPU recomendadas: no disponible en la informacion proporcionada. La model card menciona NPU Ascend como plataforma de entrenamiento prevista, pero indica que no se ha verificado ejecucion en Ascend.
- Cabe en GPU consumer: no confirmado. Por tamano de pesos podria caber en GPUs con 12-16 GB en BF16, pero no hay validacion publicada.
- Opciones de despliegue: requiere el loader personalizado `dots_tts` revisado; no es compatible con AutoModel generico ni con trust_remote_code.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| dots S2ST Qwen2.5 expanded initialized (este) | 3.510.080.879 unicos (LLM 2.011.300.864) | no disponible | apache-2.0 | Inicializado, sin entrenar |
| Qwen2.5-1.5B (donante base) | 1.500.000.000 aprox. | no disponible | apache-2.0 | Entrenado, solo texto |
| Alternativas S2ST open source | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de comparativas de rendimiento con otros sistemas S2ST en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: es una inicializacion completa sin entrenar; no produce traduccion ni voz de calidad.
- No hay calidad de traduccion EN-to-FA ni de voz persa establecida ni verificada.
- No se ha verificado entrenamiento, actualizacion ni reanudacion en NPU Ascend.
- Las pruebas de validacion existentes no certifican calidad de traduccion natural ni de sintesis; los tests unitarios no equivalen a calidad preentrenada.
- Requiere el loader personalizado `dots_tts`; el uso de AutoModel generico o trust_remote_code no es valido.
- Los pesos de Expression/MoVE estan inactivos por defecto.
- Riesgo de alucinacion y sesgos: no evaluado, al no existir modelo entrenado.
- Licencia apache-2.0 permite uso comercial, pero el estado sin entrenar hace inviable su uso en produccion sin un proceso de entrenamiento previo.
- Idiomas limitados a ingles y persa; no hay soporte multilingue adicional.

## Enlaces

- Hugging Face: https://huggingface.co/amir0907/dots-s2st-soar-qwen2.5-2b-expanded-initialized
