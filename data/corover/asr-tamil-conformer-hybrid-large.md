# CoRover/ASR-tamil-conformer-hybrid-large

## Resumen

`CoRover/ASR-tamil-conformer-hybrid-large` es un modelo de reconocimiento automático del habla (ASR) para tamil (`ta`), desarrollado por CoRover dentro de la iniciativa BharatGPT. Se distribuye a través de Hugging Face con la librería NeMo de NVIDIA y emplea una arquitectura FastConformer con cabecera híbrida RNNT-CTC, un esquema habitual en la familia de modelos ASR de NVIDIA que combina dos funciones de pérdida para mejorar la robustez del reconocimiento y permitir decodificación con o sin alineamiento forzado.

El modelo está orientado a transcripción de audio en tamil, un idioma con más de 80 millones de hablantes y una presencia relativamente escasa de modelos ASR abiertos de calidad. Su relevancia radica en que cubre una lengua de bajos recursos dentro de un ecosistema (NeMo) con herramientas de despliegue maduras, y en que su tamaño de repositorio (aproximadamente 0,5 GB) sugiere un modelo de escala "large" de Conformer, apto para inferencia en GPU de gama media.

La información pública disponible es limitada: la model card no detalla el número exacto de parámetros, la composición del dataset de entrenamiento ni resultados de benchmarks. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face antes de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con cabecera híbrida RNNT-CTC (NeMo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana dependiente de la configuración de NeMo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tamil (`ta`) |
| Licencia | other (condiciones personalizadas; acceso restringido) |
| Formato de pesos | no disponible (repositorio NeMo, ~0,5 GB) |

## Arquitectura y entrenamiento

La arquitectura declarada en las etiquetas es `fastconformer` con cabecera `hybrid-rnnt-ctc`. FastConformer es una variante optimizada del Conformer que reduce el coste computacional mediante subsampling agresivo de la secuencia de entrada (habitualmente un factor 8x en la dimensión temporal), lo que permite procesar audios largos con menor consumo de memoria y mayor throughput. La cabecera híbrida RNNT-CTC entrena simultáneamente dos objetivos: Connectionist Temporal Classification (CTC), que asume independencia condicional entre etiquetas y es rápido de decodificar, y Recurrent Neural Network Transducer (RNNT), que modela dependencias entre tokens de salida y suele ofrecer mejor precisión. En inferencia se puede elegir cualquiera de las dos cabeceras o combinar sus puntuaciones.

No se dispone de información sobre el número de tokens de audio utilizados en el entrenamiento, la composición del dataset (horas de audio tamil, fuentes, dominio), ni sobre si se aplicaron técnicas de aumento de datos, destilación o ajuste fino supervisado. Tampoco se documenta el uso de decodificación con modelo de lenguaje externo (shallow fusion) ni de decodificación especulativa. Toda esta información debe considerarse "no disponible" a partir de la documentación pública consultada.

## Capacidades

- Reconocimiento automático del habla en tamil, con salida de transcripción en texto.
- Decodificación híbrida: permite usar la cabecera CTC (rápida, sin dependencias entre tokens) o la cabecera RNNT (con modelado de secuencia), o combinarlas.
- Integración nativa con la librería NeMo de NVIDIA, lo que facilita pipelines de inferencia y ajuste fino.
- Procesamiento de audio de longitud variable mediante subsampling temporal de FastConformer.
- No se documenta soporte de puntuación, diarización, timestamps por palabra, traducción ni capacidades multimodales más allá del reconocimiento de voz.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo ASR).
- Capacidad multilingüe: limitada al tamil según la etiqueta de idioma (`ta`).

## Casos de uso

- Transcripción de llamadas de atención al cliente en tamil: el modelo convierte grabaciones de contact center en texto para su posterior análisis, búsqueda y cumplimiento normativo, aprovechando la decodificación RNNT para reducir errores en habla continua.
- Subtitulado y accesibilidad de contenido audiovisual en tamil: generación de subtítulos automáticos para vídeo educativo, informativos o plataformas de streaming dirigidas a audiencia tamil.
- Asistentes de voz y agentes conversacionales en tamil: integración como módulo ASR en un pipeline de voz a texto y texto a voz, por ejemplo en atención pública o banca telefónica.
- Dictado y documentación clínica o legal: transcripción de notas habladas en tamil para su posterior revisión por profesionales, con la ventaja de un modelo de ~0,5 GB desplegable en infraestructura propia.
- Análisis de medios y monitorización: procesamiento por lotes de horas de audio (radio, pódcast, redes sociales) para extraer transcripciones indexables y alimentar sistemas de búsqueda o análisis de sentimiento.
- Investigación en lingüística computacional y ASR de bajos recursos: uso como línea base ajustable (fine-tuning) con NeMo para dominios específicos o variantes dialectales del tamil.
- Sistemas de voz embarcados o en el borde: por su tamaño moderado, puede desplegarse en servidores con GPU de gama media para transcripción en tiempo casi real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card consultada no incluye métricas de WER (Word Error Rate) ni comparaciones con otros modelos ASR en tamil.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con un repositorio de ~0,5 GB en precisión de entrenamiento (probablemente fp32 o fp16), la inferencia en fp16 requeriría del orden de 1-2 GB de VRAM, más el overhead de activaciones para audios largos.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y al menos 4 GB de VRAM (por ejemplo, T4, L4, RTX 3060 o superiores) debería ser suficiente para inferencia; para entrenamiento o fine-tuning se recomendarían A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 o superiores, aunque no hay datos oficiales confirmados.
- Opciones de despliegue: NeMo (nativo), con exportación a ONNX o TensorRT posible según las herramientas de NeMo; no se documenta soporte directo en llama.cpp, Ollama o vLLM (no aplica a modelos ASR).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoRover/ASR-tamil-conformer-hybrid-large | no disponible | no disponible | no disponible | other (gated) | Hugging Face, acceso restringido |
| Modelos ASR tamil de AI4Bharat (p. ej. IndicWav2Vec) | no disponible en esta ficha | no disponible | no disponible | no disponible | Hugging Face |
| Whisper (OpenAI) en tamil | ~769M (large-v3) | 30 s por ventana | no disponible en esta ficha | MIT (large-v3) | Abierto |
| NeMo Conformer ASR multilingüe de NVIDIA | no disponible | no disponible | no disponible | no disponible | NGC / Hugging Face |

La comparación cuantitativa no está disponible porque no se han publicado métricas del modelo en la información consultada. Cualitativamente, la principal diferencia frente a Whisper es la especialización monolingüe en tamil y la arquitectura híbrida RNNT-CTC, mientras que Whisper ofrece cobertura multilingüe amplia y una licencia permisiva.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al ser un modelo entrenado presumiblemente con datos de dominio general, puede tener peor rendimiento en acentos regionales, dialectos del tamil, habla con ruido o vocabulario técnico.
- Riesgo de alucinación: como todo modelo ASR, puede generar transcripciones plausibles pero incorrectas en segmentos con silencio, ruido o audio degradado.
- Limitaciones de contexto o idioma: soporta únicamente tamil según la etiqueta de idioma; no se documenta cobertura de code-switching tamil-inglés, frecuente en contextos urbanos y técnicos.
- Restricciones de licencia: la licencia es `other` y el acceso está restringido (gated), por lo que es imprescindible revisar las condiciones de uso comercial antes de integrarlo en producción.
- Caveats para producción: no hay métricas públicas de WER, latencia ni throughput; se recomienda evaluar el modelo con un conjunto propio antes de desplegarlo. La ausencia de documentación sobre el dataset de entrenamiento dificulta la evaluación de riesgos de sesgo y de calidad en dominios específicos.
- Dependencia de NeMo: el despliegue requiere el ecosistema NeMo de NVIDIA, lo que añade complejidad frente a alternativas con formatos estándar como ONNX o GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/CoRover/ASR-tamil-conformer-hybrid-large
- Documentación de NeMo (NVIDIA): https://docs.nvidia.com/nemo-framework/
- Repositorio NeMo en GitHub: https://github.com/NVIDIA/NeMo
- Perfil de CoRover en Hugging Face: https://huggingface.co/CoRover
