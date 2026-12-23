# Maani/ARNS-LFM3-2B-Omni

## Resumen

ARNS-LFM3-2B-Omni es una cuantización GGUF en precisión mixta (pipeline XQ) del modelo LFM3-Omni-2B de Liquid AI, publicada por el usuario Maani. Se trata de una variante "abliterated" (sin dirección de rechazo en los pesos) del modelo omni de 2B parámetros, que acepta texto, imágenes, vídeo y audio como entrada y produce texto y voz como salida. El modelo base pertenece a la familia LFM3 de Liquid AI, con arquitectura propia de Liquid AI (no un transformer estándar, según la documentación oficial de la familia) y licencia LFM Open License v1.0.

La relevancia de esta ficha radica en que el modelo es un "any-to-any" compacto (1.728.801.600 parámetros según metadatos del Hub) con cuantizaciones que caben en GPU de consumo: el fichero recomendado XQ-6.0 ocupa 1,29 GiB y alcanza 432 tok/s en una RTX 4090. Además, al estar abliterated, reduce el rechazo de prompts dañinos del 92 % al 10 % según la model card, lo que lo hace interesante para investigación sobre alineamiento, pero arriesgado para despliegues en producción sin salvaguardas adicionales.

Es un modelo no razonador: la plantilla de chat abre cada respuesta con etiquetas think vacías. Solo soporta inglés según los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia LFM3 de Liquid AI; la model card no detalla la arquitectura) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | XQ-6.0, XQ-5.0, XQ-4.5, XQ-4.0, XQ-3.5 (precisión mixta: IQ3_S, IQ4_XS, IQ4_NL, Q3_K a Q6_K, Q8_0, BF16 por tensor) y Q8_0 |
| Idiomas soportados | inglés (en) |
| Licencia | LFM1.0 (licencia propia de Liquid AI, "other") |
| Formato de pesos | GGUF (compatible con llama.cpp; incluye mmproj Q8_0 para visión/audio) |

## Arquitectura y entrenamiento

La model card de esta ficha no documenta la arquitectura interna del modelo base LFM3-Omni-2B ni los datos de entrenamiento originales de Liquid AI. Lo que sí se detalla es el proceso de derivación: primero se aplicó una edición de dirección de rechazo de rango 2 (abliteration) sobre los pesos en BF16 del checkpoint de Liquid AI; después se cuantizó con el pipeline XQ de Indra's Mirror, que asigna a cada tensor su propio formato (IQ3_S, IQ4_XS, IQ4_NL, Q3_K a Q6_K, Q8_0, BF16) según su sensibilidad medida en un conjunto de calibración de código, agentes, OCR y contexto largo, para un presupuesto de bits por peso dado. El pipeline XQ es privado, pero los ficheros resultantes son GGUF estándar y no requieren cargador especial.

El proyector multimodal (mmproj-LFM3-Omni-2B-Q8_0.gguf, 0,47 GiB) es el archivo oficial de Liquid AI sin modificar, necesario para imágenes, vídeo y audio. El modelo es no razonador: la plantilla de chat abre cada respuesta con etiquetas think vacías. No se dispone de información sobre RLHF, DPO ni composición del dataset de entrenamiento original.

## Capacidades

- Generación de texto en inglés.
- Entrada multimodal "any-to-any": texto, imágenes, vídeo y audio como entrada; texto y voz como salida (según el pipeline_tag y la descripción de la model card).
- Capacidades de visión y audio proporcionadas por el proyector mmproj oficial de Liquid AI.
- Salida de voz (speech) según la descripción del modelo base.
- Modo no razonador (etiquetas think vacías en la plantilla de chat).
- Comportamiento "uncensored"/abliterated: rechazo reducido de prompts dañinos (10/100 frente a 92/100 del original).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la abliteration comparando el comportamiento del original frente al editado (92/100 frente a 10/100 de rechazo en prompts dañinos), útil en laboratorios de evaluación de robustez de salvaguardas.
- Transcripción y comprensión de audio en local: gracias al proyector mmproj oficial, puede procesar audio como entrada en equipos de consumo; adecuado para prototipos de asistentes de voz sin depender de APIs externas.
- Descripción de imágenes y vídeo en pipelines de etiquetado: el modelo acepta imágenes y vídeo como entrada y genera texto, lo que permite generar metadatos o descripciones automáticas en lotes pequeños.
- Asistente conversacional multimodal de bajo coste: con 1,29 GiB en XQ-6.0 y 432 tok/s en RTX 4090, es viable como chatbot local en inglés que combine texto, imagen y audio.
- Evaluación de cuantizaciones en precisión mixta: los cinco tamaños XQ (de 0,87 a 1,29 GiB) permiten comparar calidad frente a tamaño (XQ-4.5 iguala el tamaño de Q4_K_M con ~34 % menos divergencia KL) en entornos de investigación de compresión.
- Despliegue en dispositivos móviles o GPU pequeñas: la variante XQ-3.5 (0,87 GiB) está pensada para teléfonos y GPU pequeñas, adecuada para demos offline de modelos omni.
- Generación de voz en aplicaciones accesibles: la salida de speech del modelo base permite prototipar interfaces habladas en inglés sobre hardware modesto.

## Benchmarks y rendimiento

La model card proporciona métricas de calidad de la cuantización y de la abliteration, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Valor |
|---|---|
| Acuerdo de siguiente token XQ-6.0 vs. 8-bit abliterated | 95,3 % (KL 0,021) |
| Velocidad de decodificación XQ-6.0 en RTX 4090 | 432 tok/s |
| Divergencia KL XQ-4.5 vs. Q4_K_M | ~34 % menor |
| Prompts dañinos rechazados (original) | 92/100 |
| Prompts dañinos rechazados (abliterated) | 10/100 |
| Prompts inocuos rechazados (original) | 5/100 |
| Prompts inocuos rechazados (abliterated) | 2/100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,87 GiB (XQ-3.5) y 1,72 GiB (Q8_0) solo para los pesos de texto; hay que sumar 0,47 GiB del proyector mmproj si se usan imagen, vídeo o audio, más la caché KV (no documentada).
- GPU recomendadas: RTX 4090 para el rendimiento medido (432 tok/s con XQ-6.0); cualquier GPU con 2-4 GB de VRAM libre debería bastar para las variantes XQ.
- Cabe en GPU de consumo: sí, en todas las variantes XQ; XQ-3.5 está orientada explícitamente a teléfonos y GPU pequeñas.
- Opciones de despliegue: llama.cpp (formato GGUF estándar); no se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: 432 tok/s en RTX 4090 con XQ-6.0 (único dato publicado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Notas |
|---|---|---|---|---|---|
| ARNS-LFM3-2B-Omni (esta ficha) | 1,73 B | no disponible | texto, imagen, vídeo, audio → texto y voz | LFM1.0 | Abliterated, GGUF XQ, inglés |
| LiquidAI/LFM3-Omni-2B (original) | 1,73 B | no disponible | texto, imagen, vídeo, audio → texto y voz | LFM1.0 | Con salvaguardas (92/100 rechazo en prompts dañinos) |
| IndrasMirror/LFM3-Omni-2B-XQ-Uncensored | 1,73 B | no disponible | texto, imagen, vídeo, audio → texto y voz | LFM1.0 | Fuente directa de los pesos de esta ficha |

No se dispone de datos de benchmarks comparativos con otras familias (Qwen, Llama, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero el entrenamiento del modelo base es solo en inglés, lo que limita su uso fuera de ese idioma.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser un modelo de 2B parámetros, la fiabilidad factual es limitada.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está documentada.
- Restricciones de licencia: LFM1.0 (licencia propia de Liquid AI); es necesario revisar sus términos para uso comercial, ya que la model card no detalla condiciones.
- Advertencia crítica de seguridad: el modelo está abliterated y rechaza solo 10/100 prompts dañinos frente a 92/100 del original; no es adecuado para producción sin filtros de entrada/salida adicionales.
- El pipeline XQ es privado; no se puede reproducir la cuantización a partir de la documentación pública.
- El modelo es no razonador (etiquetas think vacías); no debe esperarse razonamiento multi-paso explícito.
- No se documenta soporte de tool calling ni de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Maani/ARNS-LFM3-2B-Omni
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Fuente de los pesos: https://huggingface.co/IndrasMirror/LFM3-Omni-2B-XQ-Uncensored
- Blog de Liquid AI sobre LFM3: https://www.liquid.ai/blog/lfm3
- Documentación de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground: https://playground.liquid.ai/
- Consola/API: https://console.liquid.ai/dashboard
