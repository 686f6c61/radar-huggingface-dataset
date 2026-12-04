# mradermacher/tempora-1-GGUF

## Resumen

Tempora-1 es un modelo multimodal de segmentación temporal de vídeo desarrollado por Ambient Intelligence Labs, orientado a tareas de anotación robótica y comprensión de secuencias temporales. El modelo base, publicado bajo licencia Apache 2.0, ha sido cuantizado a formato GGUF por mradermacher para facilitar su despliegue en entornos con recursos limitados. Con 26.895.998.464 parámetros (aproximadamente 26,9 mil millones), se posiciona como un modelo de gran tamano especializado en el procesamiento de flujos de vídeo y su descomposición en eventos temporales.

La relevancia de este modelo radica en su enfoque específico: no es un modelo de propósito general, sino una herramienta disenada para identificar y segmentar acciones o eventos dentro de secuencias de vídeo, una capacidad crítica en robótica (para que los agentes comprendan el estado de su entorno y las acciones en curso) y en la generación automática de anotaciones para datasets de robótica. El tag `wgo-bench` sugiere su evaluación en un benchmark específico de comprensión temporal.

Esta ficha documenta la versión cuantizada GGUF, que incluye tanto los pesos del modelo en diversos niveles de cuantización (desde Q2_K hasta Q8_0) como un proyector multimodal (mmproj) necesario para el procesamiento de vídeo. La disponibilidad de cuantizaciones estáticas facilita su uso en hardware de consumo, aunque el tamano del modelo completo (189,4 GB en el repositorio) implica que las versiones de mayor precisión requieren hardware profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con proyector para vídeo) |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado), safetensors (original) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Los tags indican que se trata de un modelo multimodal (`video`, `temporal-segmentation`) con capacidad conversacional (`conversational`), lo que sugiere una arquitectura transformer con un proyector multimodal para integrar representaciones de vídeo. El tag `transformers` confirma que el modelo original es compatible con la librería de Hugging Face.

El modelo ha sido entrenado o ajustado específicamente para tareas de segmentación temporal y anotación robótica, según los tags `robotics` y `robotics-annotation`. La presencia del tag `wgo-bench` indica que ha sido evaluado en un benchmark de comprensión temporal de vídeo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron técnicas de RLHF o DPO. La cuantización GGUF realizada por mradermacher es de tipo estático (sin imatrix), lo que implica que no se han generado cuantizaciones ponderadas de mayor calidad.

## Capacidades

- Procesamiento de vídeo: el modelo es capaz de analizar secuencias de vídeo e identificar eventos o acciones en el tiempo (segmentación temporal).
- Segmentación temporal: descomposición de flujos de vídeo en segmentos correspondientes a acciones o estados diferenciados.
- Anotación robótica: generación de anotaciones automáticas para datasets de robótica, etiquetando acciones y estados en secuencias de vídeo.
- Comprensión multimodal: integración de información visual (vídeo) con texto para tareas de descripción y razonamiento sobre secuencias.
- Capacidad conversacional: el tag `conversational` indica que puede mantener diálogos, presumiblemente sobre el contenido de vídeos o anotaciones.
- Evaluación en wgo-bench: el modelo ha sido disenado o evaluado para el benchmark de comprensión temporal wgo-bench.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingües: limitadas al inglés (`en`).
- Capacidades especiales (thinking mode, visión, audio): visión (vídeo) confirmada; audio y thinking mode no disponibles.

## Casos de uso

- Anotación automática de datasets de robótica: el modelo puede procesar secuencias de vídeo de operaciones robóticas y generar etiquetas temporales de acciones (por ejemplo, "el robot agarra el objeto", "el robot se desplaza"), reduciendo el trabajo manual de anotación en la creación de datasets de entrenamiento para políticas robóticas.
- Segmentación de vídeo para análisis de procesos industriales: en entornos de fabricación, el modelo puede dividir grabaciones de líneas de producción en segmentos correspondientes a cada fase del proceso, facilitando el análisis de tiempos y la detección de anomalías.
- Comprensión de secuencias en robótica de asistencia: un robot doméstico puede usar el modelo para interpretar flujos de vídeo de su entorno y descomponer las actividades humanas en pasos discretos, mejorando la planificación de tareas colaborativas.
- Generación de descripciones temporales de vídeo: el modelo puede producir narraciones o descripciones textuales de eventos en vídeo, útiles para sistemas de accesibilidad o para la indexación semántica de archivos audiovisuales.
- Evaluación de políticas robóticas: en el desarrollo de agentes robóticos, el modelo puede analizar grabaciones de ejecuciones y segmentar el comportamiento en fases (aproximación, agarre, transporte, liberación) para comparar el rendimiento de distintas políticas.
- Investigación en comprensión temporal de vídeo: el modelo sirve como baseline o herramienta de evaluación en experimentos sobre segmentación temporal, especialmente en el contexto del benchmark wgo-bench.
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones GGUF (desde 11,2 GB en Q2_K), el modelo puede ejecutarse en estaciones de trabajo con GPUs de consumo para prototipado y pruebas de concepto en robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~11,2 GB de pesos, más overhead del proyector multimodal (~0,7-1,0 GB) y memoria para el contexto.
  - Q4_K_M: ~16,8 GB de pesos, más proyector y contexto.
  - Q8_0: ~28,7 GB de pesos, más proyector y contexto.
- GPU recomendadas:
  - Para Q4_K_M: RTX 4090 (24 GB) o RTX 3090 (24 GB) pueden alojar los pesos, aunque el contexto y el procesamiento de vídeo pueden requerir más memoria.
  - Para Q8_0: A100 40 GB, H100 80 GB o RTX A6000 (48 GB).
  - Para Q2_K: RTX 4080 (16 GB) o RTX 4070 Ti Super (16 GB) podrían ser suficientes para prototipos.
- ¿Cabe en GPU de consumo? Sí, las cuantizaciones Q2_K a Q4_K_S/M caben en GPUs de 16-24 GB, aunque el procesamiento de vídeo (que requiere almacenar frames y activaciones) puede incrementar el uso de memoria.
- Opciones de despliegue: llama.cpp, Ollama (si soporta el modelo y el proyector multimodal), y potencialmente vLLM o TGI si se adapta el formato GGUF (no confirmado). El formato GGUF es nativo de llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Tempora-1 es un modelo especializado en segmentación temporal de vídeo para robótica, una categoría nicho para la que no se han identificado alternativas directas en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tempora-1 (GGUF) | ~26,9B | no disponible | Apache 2.0 | Hugging Face (mradermacher) |
| Alternativa 1 | no disponible | no disponible | no disponible | no disponible |
| Alternativa 2 | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de informacion sobre sesgos específicos. Al ser un modelo entrenado para robótica y vídeo, puede heredar sesgos de los datasets de entrenamiento (por ejemplo, entornos industriales o domésticos específicos).
- Riesgo de alucinación: como modelo generativo, puede producir descripciones o segmentaciones incorrectas, especialmente en vídeos con acciones ambiguas o fuera de distribución.
- Limitaciones de contexto o idioma: el modelo solo soporta inglés (`en`), lo que limita su uso en entornos hispanohablantes sin traducción previa. La longitud de contexto no está documentada, lo que impide evaluar su capacidad para secuencias de vídeo largas.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se incluya el aviso de licencia y se atribuya al autor original. No hay restricciones adicionales conocidas.
- Caveats para producción: las cuantizaciones GGUF son estáticas (sin imatrix), lo que puede degradar la calidad en comparación con cuantizaciones ponderadas. El modelo es especializado y no debe usarse como modelo de propósito general. El repositorio tiene un tamano de 189,4 GB, lo que requiere planificación de almacenamiento. El procesamiento de vídeo puede ser intensivo en memoria y computación, y no se dispone de datos de latencia o throughput para dimensionar infraestructuras.
- Idiomas: aunque el modelo es conversacional, su entrenamiento parece centrado en inglés; el rendimiento en otros idiomas no está garantizado.

## Enlaces

- [Modelo cuantizado en Hugging Face](https://huggingface.co/mradermacher/tempora-1-GGUF)
- [Modelo base original](https://huggingface.co/ambient-intelligence-labs/tempora-1)
- [Página de resumen del modelo en hf.tst.eu](https://hf.tst.eu/model#tempora-1-GGUF)
- [README de referencia para uso de GGUF (TheBloke)](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
- [Gráfico comparativo de cuantizaciones (ikawrakow)](https://www.nethype.de/huggingface_embed/quantpplgraph.png)
- [Reflexiones sobre cuantizaciones (Artefact2)](https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9)
- [FAQ y solicitudes de modelos de mradermacher](https://huggingface.co/mradermacher/model_requests)
