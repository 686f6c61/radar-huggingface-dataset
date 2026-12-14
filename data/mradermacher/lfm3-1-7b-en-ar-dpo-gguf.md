# mradermacher/LFM3-1.7B-EN-AR-DPO-GGUF

## Resumen

LFM3-1.7B-EN-AR-DPO-GGUF es una recopilación de cuantizaciones GGUF generada por mradermacher a partir del modelo logand166/LFM3-1.7B-EN-AR-DPO, un ajuste fino del modelo base LiquidAI/LFM3-1.7B orientado a traducción inglés-arabe. El modelo original se ha afinado con LoRA y optimizado mediante DPO (Direct Preference Optimization) sobre el dataset Helsinki-NLP/opus-100, lo que lo convierte en una variante especializada en traducción bidireccional EN-AR.

La relevancia de esta ficha reside en que el repositorio de mradermacher ofrece el modelo en múltiples cuantizaciones GGUF estáticas (desde Q2_K de aproximadamente 0,9 GB hasta f16 de 3,6 GB), lo que permite desplegar un modelo de traducción de 1.700 millones de parámetros en hardware consumer sin necesidad de GPU de gama alta. El modelo base LFM3-1.7B pertenece a la familia Liquid Foundation Models de LiquidAI, con arquitectura propia orientada a eficiencia computacional.

El modelo está pensado para casos de uso de traducción automática EN-AR en entornos con recursos limitados, así como para servir de base a ajustes adicionales o integraciones en pipelines de procesamiento de texto multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3-1.7B de LiquidAI; arquitectura concreta no detallada en la información proporcionada) |
| Parametros totales | 1.700 millones (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en), árabe (ar) |
| Licencia | lfm1.0 (licencia del modelo base LiquidAI/LFM3-1.7B) |
| Formato de pesos | GGUF (cuantizaciones estáticas) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un modelo de 1.700 millones de parámetros de la familia Liquid Foundation Models. La información proporcionada no detalla la arquitectura interna del modelo base (transformer, híbrida u otra), por lo que este dato queda como no disponible.

Sobre el modelo base se ha realizado un ajuste fino con LoRA (adaptadores) y posteriormente una optimización con DPO (Direct Preference Optimization) sobre el dataset Helsinki-NLP/opus-100, un corpus paralelo multilingüe. El resultado es logand166/LFM3-1.7B-EN-AR-DPO, del cual mradermacher ha generado las cuantizaciones GGUF estáticas que componen este repositorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni hiperparámetros del ajuste.

## Capacidades

- Traducción automática bidireccional entre inglés y árabe (pipeline declarado: translation).
- Generación de texto conversacional en inglés y árabe (tags: conversational, en, ar).
- Ajuste fino con DPO orientado a mejorar la calidad de las traducciones frente a preferencias humanas.
- Compatible con endpoints (tag endpoints_compatible) y con la librería transformers.
- Capacidad de ejecución en formatos GGUF mediante llama.cpp y derivados.
- No se dispone de información sobre soporte de tool calling, agentes, visión, audio ni modos de razonamiento extendido.

## Casos de uso

- Traducción automática EN-AR en producción con recursos limitados: el modelo, en cuantización Q4_K_M (aproximadamente 1,2 GB), puede desplegarse en una GPU consumer o incluso en CPU para traducir textos de forma local, sin depender de APIs externas.
- Localización de documentación técnica: al estar ajustado sobre opus-100, es adecuado para traducir manuales, guías y documentación de inglés a árabe manteniendo terminología consistente en lotes procesados por scripts.
- Procesamiento por lotes de corpus paralelos: integrable en pipelines de preprocesamiento o aumento de datos para proyectos de NLP que necesiten pares EN-AR adicionales.
- Traducción en aplicaciones de mensajería o chat: el tag conversational y el pipeline de traducción permiten integrarlo en asistentes que traduzcan mensajes entre usuarios anglófonos y arabófonos.
- Despliegue en dispositivos con poca VRAM: las cuantizaciones Q2_K (0,9 GB) y Q3_K_S (1,0 GB) permiten ejecutar el modelo en GPUs de 2-4 GB o en portátiles con memoria unificada.
- Base para ajustes adicionales: al ser un modelo pequeño (1,7B) con adaptadores LoRA y DPO ya aplicados, sirve como punto de partida para fine-tuning en dominios específicos (legal, médico, e-commerce) en EN-AR.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantización, útil para experimentar con el compromiso calidad/tamaño en tareas de traducción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB (Q2_K) hasta 3,6 GB (f16), según la cuantización elegida. La cuantización recomendada Q4_K_M ocupa unos 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes con holgura para todas las variantes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (incluso integradas con memoria compartida) usando cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints tipo TGI o similares.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-EN-AR-DPO-GGUF | 1,7B | no disponible | Traducción EN-AR con DPO | lfm1.0 | GGUF en HF |
| Helsinki-NLP/opus-mt-en-ar | ~70M-300M (no verificado) | no disponible | Traducción EN-AR (Marian) | no disponible | HF |
| NLLB-200-distilled-600M | 600M | no disponible | Traducción multilingüe | CC-BY-NC 4.0 (no comercial) | HF |
| LFM3-1.7B base | 1,7B | no disponible | Modelo generalista | lfm1.0 | HF |

La comparativa se basa en información general conocida de esos modelos; los datos concretos de contexto y rendimiento de los alternativos no están en la información proporcionada y deberían verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Licencia lfm1.0: es una licencia "other" con enlace a la licencia de LiquidAI; es imprescindible revisar sus términos antes de uso comercial, ya que puede contener restricciones específicas.
- El modelo está especializado en EN-AR; su rendimiento en otros idiomas o tareas generales no está garantizado y probablemente sea inferior al del modelo base.
- Riesgo de alucinación en traducciones de textos largos o dominios muy técnicos, dado el tamaño reducido (1,7B) y la falta de benchmarks publicados.
- Las cuantizaciones Q2_K y Q3_K_S, aunque pequeñas, degradan la calidad; para producción se recomienda Q4_K_M o superior.
- No hay información sobre longitud de contexto máxima, por lo que textos largos pueden truncarse o degradar la calidad.
- El recuento de parámetros es el indicado por el nombre del modelo y no está verificado.
- No se dispone de datos de sesgos ni de evaluación de seguridad del ajuste DPO.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LFM3-1.7B-EN-AR-DPO-GGUF
- Modelo base del ajuste: https://huggingface.co/logand166/LFM3-1.7B-EN-AR-DPO
- Modelo original LiquidAI: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/Helsinki-NLP/opus-100
- Página de descargas del cuantizador: https://hf.tst.eu/model#LFM3-1.7B-EN-AR-DPO-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
