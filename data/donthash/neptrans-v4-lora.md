# DontHash/neptrans-v4-lora

## Resumen

NepTrans v4 LoRA es un adaptador de bajo rango (LoRA) para el modelo de reconocimiento automático del habla OpenAI Whisper large-v3, especializado en nepalí e inglés con soporte para cambio de código (code-switching) entre ambos idiomas. Lo desarrolla el usuario DontHash y se publica bajo licencia Apache 2.0. El adaptador pesa aproximadamente 115,5 MB y no es un modelo autónomo: requiere cargar el modelo base de aproximadamente 1550 millones de parámetros junto con su procesador.

El modelo resuelve un problema concreto: Whisper large-v3 tiene un rendimiento limitado en nepalí y en conversaciones que alternan nepalí e inglés, un patrón habitual en contextos técnicos y urbanos de Nepal. Mediante un ajuste fino con LoRA sobre módulos de atención y capas feed-forward del encoder y decoder, el adaptador mejora la transcripción de este tipo de audio sin necesidad de reentrenar el modelo completo.

La relevancia actual del modelo es acotada pero clara: ofrece una vía de bajo coste computacional para adaptar un modelo ASR multilingüe ya existente a un par de idiomas específico, con un manifiesto de entrenamiento documentado de 49,094 horas y una receta reproducible. Para despliegue directo, el autor publica además una versión fusionada en CTranslate2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3 encoder-decoder (transformer) con adaptador LoRA |
| Parametros totales | Aproximadamente 1550 millones (modelo base) + 115,5 MB de adaptador LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento; 128 bins mel a 16 kHz |
| Tipos de cuantizacion | No especificados en la informacion disponible para el adaptador; existe una version CTranslate2 fusionada |
| Idiomas soportados | Nepalí (ne) e inglés (en), incluido cambio de código |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre la arquitectura encoder-decoder de Whisper large-v3, que procesa audio a 16 kHz con 128 bins mel y genera transcripciones autorregresivamente. El ajuste fino emplea LoRA con rango 16, alpha 32 y dropout 0,05, aplicado sobre los módulos `q_proj`, `k_proj`, `v_proj`, `out_proj`, `fc1` y `fc2`. La revisión del modelo base está fijada en `06f233fe06e710322aca913c1bc4249a0d71fce1`, y el adaptador fue entrenado contra esos pesos originales, por lo que no debe sustituirse por otro checkpoint de Whisper en nepalí.

El manifiesto de entrenamiento de la versión v4 contiene 21.470 clips y 49,094 horas: 8.075 clips (aproximadamente 34,09 horas) de habla conversacional nepalí y nepalí-inglés resegmentada, y 13.395 clips (aproximadamente 15,00 horas) de habla leída de OpenSLR-54 en nepalí. Por idioma, el manifiesto incluye 14.473 clips solo en nepalí, 6.613 clips mixtos y 384 clips solo en inglés. La receta especifica tres épocas, tasa de aprendizaje 5e-5, tamaño de lote 1, acumulación de gradiente 16, precisión mixta BF16, planificación lineal con 50 pasos de calentamiento, optimizador AdamW y una semilla fija. El conjunto de desarrollo emplea 652 clips (2,626 horas) y el conjunto de test interno formal 625 clips (2,587 horas). No se documentan etapas de RLHF ni DPO, ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Transcripción de voz en nepalí, en inglés y en audio con cambio de código entre ambos idiomas.
- Reconocimiento de habla conversacional y de habla leída, con especial énfasis en notas en borrador, entrevistas y subtítulos.
- Generación de marcas de tiempo opcionales mediante el parámetro `return_timestamps` del proceso de generación.
- Detección automática de idioma cuando se pasa `language=None`, o fijación manual del idioma de entrada.
- Inferencia local: el modelo no llama a ningún servicio externo de transcripción; el audio procesado permanece en el entorno de ejecución elegido.
- Integración con el ecosistema Transformers y PEFT para cargar el adaptador sobre el modelo base.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de entrevistas en nepalí: el adaptador mejora la precisión sobre Whisper large-v3 en habla conversacional nepalí, adecuado para generar borradores de entrevistas que un revisor humano corrige después.
- Subtitulado de vídeo con cambio de código: para contenido donde los hablantes alternan nepalí e inglés, el modelo transcribe ambos idiomas en la misma secuencia de audio, lo que simplifica la generación de subtítulos bilingües.
- Notas de reuniones técnicas: en entornos donde se mezcla terminología inglesa con nepalí, el modelo mantiene la coherencia de la transcripción sin forzar la traducción de términos técnicos.
- Investigación lingüística sobre code-switching: el manifiesto de entrenamiento documentado y la receta reproducible permiten usar el adaptador como punto de partida para estudiar patrones de cambio de código en corpus nepalíes.
- Ajuste fino posterior: al ser un adaptador PEFT de 115,5 MB, investigadores pueden continuar el entrenamiento sobre dominios específicos sin partir del modelo completo, con un coste de almacenamiento y cómputo reducido.
- Despliegue en servidores propios: mediante la versión CTranslate2 fusionada, el modelo puede ejecutarse en infraestructura local sin depender de APIs externas, útil en contextos con requisitos de privacidad sobre el audio.
- Transcripción por lotes de habla leída: para corpus de audio nepalí de dominio público, el adaptador ofrece una alternativa ajustada frente al modelo base genérico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador por sí solo ocupa aproximadamente 115,5 MB, pero requiere cargar el modelo base de aproximadamente 1550 millones de parámetros, lo que domina el consumo de memoria.
- En precisión FP16, el modelo base completo requiere del orden de 3 GB solo para los pesos, más memoria para activaciones y el procesador; en FP32 se duplica aproximadamente.
- GPU recomendadas: cualquier GPU con al menos 8-10 GB de VRAM para FP16, como RTX 3070/3080/4070/4080/4090; para mayor throughput, A100 o H100.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM en FP16, aunque con margen ajustado en las gamas inferiores.
- Opciones de despliegue: Transformers con PEFT (documentado por el autor), CTranslate2 mediante la versión fusionada `DontHash/neptrans-v4-ct2`, y potencialmente otros runtimes compatibles con Whisper, aunque no se documentan explícitamente.
- La longitud de audio por llamada está limitada a 30 segundos; para grabaciones más largas es necesario trocear el audio.
- No se publican datos de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NepTrans v4 LoRA | ~1550 M (base) + adaptador | 30 s por segmento | ne, en (code-switching) | Apache 2.0 | Hugging Face (adaptador y versión CT2) |
| openai/whisper-large-v3 | ~1550 M | 30 s por segmento | Multilingüe (amplio) | Apache 2.0 | Hugging Face |
| Whisper large-v3 Turbo | ~809 M | 30 s por segmento | Multilingüe (amplio) | Apache 2.0 | Hugging Face |

La comparación directa con otros adaptadores LoRA específicos para nepalí no está disponible en la información proporcionada. Frente al modelo base, NepTrans v4 añade especialización en nepalí y code-switching a cambio de perder cobertura multilingüe general.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base `openai/whisper-large-v3` en la revisión fijada; sustituirlo por otro checkpoint invalida el adaptador.
- La ventana de audio está limitada a 30 segundos por segmento; audios más largos deben trocearse y gestionarse manualmente.
- El idioma de entrada debe muestrearse a 16 kHz; el ejemplo del autor rechaza audios con otra frecuencia de muestreo.
- El adaptador está entrenado solo con nepalí e inglés; no debe esperarse buen rendimiento en otros idiomas.
- El conjunto de test interno es pequeño (625 clips, 2,587 horas) y no se publican métricas de error (WER/CER), por lo que no es posible cuantificar la mejora frente al modelo base con los datos disponibles.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos con ruido o silencio, no mitigado de forma específica en la documentación.
- No se documentan sesgos demográficos, dialectales ni de género del corpus de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad de las transcripciones en producción.
- El adaptador y el tokenizer se distribuyen sin estado de entrenamiento serializado (sin pickles), lo que limita la reproducibilidad completa del ajuste.

## Enlaces

- Adaptador LoRA: https://huggingface.co/DontHash/neptrans-v4-lora
- Versión CTranslate2 fusionada: https://huggingface.co/DontHash/neptrans-v4-ct2
- Código fuente y guía de autoalojamiento: https://github.com/DontHash/neptrans-asr
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Perfil del autor: https://huggingface.co/DontHash
- Paper de Whisper (arXiv 2212.04356): https://arxiv.org/abs/2212.04356
