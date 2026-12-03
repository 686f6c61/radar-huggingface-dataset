# mradermacher/WellLogLLM-7B-GGUF

## Resumen

WellLogLLM-7B-GGUF es la versión cuantizada en formato GGUF del modelo sambal/WellLogLLM-7B, un modelo de lenguaje especializado en el dominio de registros de pozo (well logs) para la industria petrolera y geocientífica. El modelo original fue desarrollado por el usuario sambal y esta versión ha sido generada por mradermacher, un conocido publicador de cuantizaciones GGUF en Hugging Face. El modelo base tiene 8.999.178.240 parámetros (aproximadamente 9B, pese a la denominación "7B" en el nombre), lo que lo sitúa en la categoría de modelos de tamaño medio aptos para despliegue en hardware de consumo con las cuantizaciones adecuadas.

La relevancia de este modelo radica en su especialización vertical: frente a los modelos generalistas, WellLogLLM está afinado específicamente para interpretar y razonar sobre datos de registros de pozo, un formato técnico con terminología y estructura muy particulares (curvas de resistividad, porosidad, densidad, etc.). El tag `grpo` en la model card sugiere que el modelo base fue entrenado o afinado mediante Group Relative Policy Optimization, una técnica de aprendizaje por refuerzo. El tag `k2-horizon` apunta a un posible uso de la familia de modelos K2 de LLM360 como base.

Esta ficha cubre la versión GGUF, que permite ejecutar el modelo con llama.cpp y herramientas compatibles (Ollama, LM Studio, etc.) en CPU y GPU, sin necesidad de infraestructura de servidor dedicada. La información disponible sobre el modelo base es limitada, por lo que varios parámetros técnicos se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles específicos no disponibles) |
| Parametros totales | 8.999.178.240 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, F16 |
| Idiomas soportados | en (inglés) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base sambal/WellLogLLM-7B en la documentación proporcionada. El recuento de parámetros (8.999.178.240) sugiere un transformer denso de aproximadamente 9B parámetros, aunque la denominación comercial sea "7B". El tag `grpo` indica que el modelo fue afinado mediante Group Relative Policy Optimization, una variante de RLHF que optimiza políticas relativas dentro de grupos de respuestas, técnica popularizada por modelos como DeepSeek-R1. El tag `k2-horizon` sugiere que el modelo base podría derivar de la familia K2 de LLM360, aunque esto no se confirma explícitamente en la información disponible.

No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de SFT previas al GRPO. Dado el dominio especializado (well logs), es razonable inferir un entrenamiento sobre corpus técnicos de geociencia y petróleo, pero no hay datos confirmados. La versión GGUF es una cuantización estática (static quants) generada por mradermacher; no se ofrecen cuantizaciones ponderadas con imatrix en el momento de la publicación, según indica el propio autor.

## Capacidades

- Generación de texto en inglés con especialización en terminología de registros de pozo y geociencia.
- Razonamiento técnico sobre datos de well logs (interpretación de curvas, análisis de formaciones).
- Conversación multi-turno (el repo incluye el tag `conversational`).
- Afinamiento mediante GRPO, lo que sugiere capacidades de razonamiento paso a paso, aunque no se detalla el formato de pensamiento.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Interpretación asistida de registros de pozo: el modelo puede procesar descripciones textuales de curvas (gamma ray, resistividad, densidad, neutrón) y generar interpretaciones sobre litología y contenido de fluidos, adecuado por su afinamiento específico en el dominio.
- Generación de informes técnicos de geociencia: redacción de resúmenes de formación y recomendaciones de perforación a partir de datos estructurados convertidos a texto.
- Formación y asistencia a geólogos junior: chatbot especializado que responde dudas sobre terminología de well logs, con la ventaja de estar afinado en el vocabulario del sector.
- Preprocesamiento y anotación de datasets geocientíficos: uso del modelo para etiquetar o describir registros en pipelines de datos, ejecutable localmente con cuantizaciones Q4_K_M (~5,7 GB) en estaciones de trabajo.
- Despliegue en entornos con conectividad limitada (offshore, campo): al ser GGUF, puede ejecutarse en CPU o GPU de consumo sin depender de la nube, algo crítico en operaciones remotas.
- Prototipado rápido de asistentes verticales: base para fine-tuning adicional o RAG sobre documentación interna de una operadora, gracias a su licencia permisiva CC-BY-4.0.
- Investigación en NLP de dominio científico: punto de partida para estudiar adaptación de LLM a dominios técnicos altamente especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K (~3,9 GB): cabe en GPU de 6 GB.
  - Q4_K_M (~5,7 GB, recomendada): requiere ~6-8 GB de VRAM.
  - Q5_K_M (~6,6 GB): requiere ~8 GB.
  - Q8_0 (~9,7 GB): requiere ~10-12 GB.
  - F16 (~18,1 GB): requiere ~20 GB o más.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones altas; A100/H100 solo si se busca throughput elevado o F16.
- Cabe en GPU de consumo: sí, con cuantizaciones Q2_K a Q5_K_M en GPUs de 6-8 GB; Q8_0 en GPUs de 12 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, text-generation-webui. También es posible usar el modelo base con vLLM o TGI si se descarga la versión safetensors original.
- Latencia y throughput: no disponibles; dependerán del hardware y la cuantización. Como referencia general para un modelo de ~9B en Q4_K_M, es habitual obtener decenas de tokens por segundo en GPUs de consumo, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización | Disponibilidad |
|---|---|---|---|---|---|
| WellLogLLM-7B-GGUF | ~9B | no disponible | CC-BY-4.0 | Well logs / geociencia | GGUF en HF |
| Llama 3.1 8B | 8B | 128K | Llama 3.1 Community | Generalista | Múltiples formatos |
| Mistral 7B | 7,3B | 32K | Apache 2.0 | Generalista | Múltiples formatos |
| Qwen2.5 7B | 7,6B | 128K | Apache 2.0 | Generalista multilingüe | Múltiples formatos |

Los modelos generalistas citados ofrecen mayor contexto y ecosistema, pero carecen de la especialización vertical en well logs que ofrece WellLogLLM. La comparación directa de rendimiento no es posible sin benchmarks publicados del modelo especializado.

## Limitaciones y advertencias

- Información muy limitada sobre el modelo base: no se documentan dataset de entrenamiento, contexto máximo ni benchmarks, lo que dificulta evaluar su calidad real.
- Riesgo de alucinación elevado en un dominio técnico donde errores en interpretación de registros pueden tener consecuencias operativas y económicas graves.
- Idiomas: solo inglés según la model card; no apto para producción en castellano sin evaluación adicional.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero conviene verificar las condiciones del modelo base sambal/WellLogLLM-7B, que podrían incluir restricciones adicionales derivadas de su modelo fundacional (p. ej. K2).
- Las cuantizaciones de baja precisión (Q2_K, Q3_K) degradan notablemente la calidad; para uso técnico se recomienda Q4_K_M o superior.
- No hay cuantizaciones ponderadas (imatrix) disponibles en el momento de la publicación, lo que puede afectar la calidad respecto a versiones optimizadas.
- El modelo no ha sido validado de forma independiente; úsese con supervisión humana en cualquier decisión técnica o de negocio.
- El tamaño real (~9B) es superior al sugerido por el nombre "7B", lo que afecta a los requisitos de memoria.

## Enlaces

- [Hugging Face: mradermacher/WellLogLLM-7B-GGUF](https://huggingface.co/mradermacher/WellLogLLM-7B-GGUF)
- [Modelo base: sambal/WellLogLLM-7B](https://huggingface.co/sambal/WellLogLLM-7B)
- [Página de descargas del autor (nethype)](https://hf.tst.eu/model#WellLogLLM-7B-GGUF)
- [FAQ y peticiones de cuantización de mradermacher](https://huggingface.co/mradermacher/model_requests)
- [Ejemplo de uso de GGUF (README de TheBloke)](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
- [Análisis de tipos de cuantización por Artefact2](https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9)
- [nethype GmbH](https://www.nethype.de/)
