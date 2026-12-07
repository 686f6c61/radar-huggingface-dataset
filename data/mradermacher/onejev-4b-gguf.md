# mradermacher/OneJev-4B-GGUF

## Resumen

OneJev-4B es un modelo multimodal de decisión desarrollado por OmniJev, orientado a tareas de agente sobre interfaces gráficas (GUI-agent), análisis de vídeo y calibración de decisiones. La ficha que nos ocupa, publicada por mradermacher, es una reedición en formato GGUF del modelo original OmniJev/OneJev-4B, pensada para su ejecución local con llama.cpp y derivados. El modelo combina etiquetas declaradas de "system-one", "decision-model" y "calibration", lo que sugiere un enfoque en respuestas rápidas y bien calibradas más que en cadenas de razonamiento largas.

El modelo cuenta con 4.841.450.496 parámetros totales según los pesos en safetensors del modelo base, lo que lo sitúa en la categoría de 4-5B. La información disponible no detalla la longitud de contexto, la composición del dataset de entrenamiento ni los resultados de benchmarks. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y el único idioma declarado es el inglés.

La relevancia de esta ficha radica en que ofrece cuantizaciones estáticas listas para usar (desde Q2_K hasta f16, más los suplementos multimodales mmproj) de un modelo especializado en agentes GUI y vídeo, un nicho donde la mayoría de las alternativas abiertas de tamaño similar no cubren visión y decisión de forma conjunta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con soporte de vídeo y GUI; detalles no publicados) |
| Parametros totales | 4.841.450.496 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna del modelo base OmniJev/OneJev-4B. Las etiquetas de la model card indican que se trata de un modelo multimodal con capacidades de vídeo y de agente GUI, y que incorpora componentes de decisión y calibración ("system-one", "decision-model", "calibration"). El dataset de entrenamiento declarado es OmniJev/OneJev-Data, pero no se especifica su composición, número de tokens ni si se aplicaron fases de RLHF o DPO.

La ficha de mradermacher no aporta información adicional sobre el entrenamiento: se limita a documentar el proceso de cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf) y a listar los ficheros generados. No se han publicado cuantizaciones ponderadas ni con imatrix en el momento de la consulta, y el autor indica que no las tiene planificadas salvo petición explícita en la sección de discusión comunitaria.

## Capacidades

- Generación de texto conversacional en inglés, con formato de chat compatible con transformers.
- Procesamiento multimodal: la presencia de ficheros mmproj confirma soporte de entrada de imágenes (y, por las etiquetas, probablemente vídeo).
- Actuación como agente sobre interfaces gráficas (GUI-agent): interpretación de capturas de pantalla y emisión de acciones.
- Modelo de decisión con calibración: orientado a elegir acciones o respuestas con puntuaciones de confianza ajustadas.
- Enfoque "system-one": respuestas rápidas y directas, sin cadenas de razonamiento extensas.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) para despliegue como servicio.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Automatización de tareas de escritorio: el modelo puede recibir capturas de pantalla y decidir el siguiente clic o entrada de teclado, lo que permite construir agentes que operen aplicaciones sin API.
- Testing de interfaces gráficas: generar secuencias de interacción sobre una GUI para validar flujos de usuario de forma automatizada, aprovechando su naturaleza de decision-model.
- Análisis de vídeo de sesiones de usuario: procesar grabaciones de pantalla para identificar puntos de fricción y resumir la secuencia de acciones realizadas.
- Asistente de soporte técnico con capturas: el usuario envía una imagen de su pantalla y el modelo interpreta el estado de la aplicación para proponer el siguiente paso.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (3,2 GB) permiten ejecutar el modelo en equipos sin GPU dedicada mediante llama.cpp u Ollama, útil para prototipos de agentes en entornos aislados.
- Clasificación y enrutamiento de decisiones con umbral de confianza: gracias a su orientación a calibración, puede emplearse para decidir si una acción automatizada debe ejecutarse o derivarse a un humano.
- Investigación en agentes multimodales: servir como modelo base pequeño para experimentos de decisión secuencial con retroalimentación visual, al ser Apache 2.0 y ejecutable en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin caché KV): Q2_K ~2,2 GB; Q4_K_M ~3,2 GB; Q5_K_M ~3,6 GB; Q6_K ~4,1 GB; Q8_0 ~5,3 GB; f16 ~9,8 GB. Añadir el suplemento multimodal correspondiente (0,5 GB para mmproj-Q8_0 o 0,8 GB para mmproj-f16) cuando se usen entradas de imagen.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) es suficiente para cuantizaciones Q4-Q5; para f16 se recomienda una RTX 4080/4090 o superior. En entornos de servidor, A100 o H100 no son necesarias por el tamaño del modelo, pero permiten mayor paralelismo.
- Cabe en GPU consumer: sí, con holgura en cuantizaciones Q2 a Q6; también puede ejecutarse en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. La etiqueta endpoints_compatible sugiere también despliegue como servicio HTTP.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneJev-4B (esta ficha) | 4,84B | no disponible | Sí (imagen/vídeo según etiquetas) | Apache 2.0 | GGUF en HF |
| Qwen2.5-VL-3B | ~3,75B | 32K (modelo base) | Sí (imagen/vídeo) | Apache 2.0 | safetensors, GGUF de terceros |
| Phi-3.5-vision | ~4,2B | 128K | Sí (imagen) | MIT | safetensors, GGUF de terceros |

La comparación se ofrece a título orientativo por categoría (modelo multimodal pequeño de licencia permisiva); no se dispone de datos de rendimiento de OneJev-4B que permitan una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en castellano no está documentado y probablemente sea limitado.
- No se han publicado benchmarks, por lo que no es posible evaluar su calidad frente a alternativas consolidadas antes de desplegarlo.
- La longitud de contexto no está especificada; asumir ventanas largas para conversaciones multi-turno o vídeos extensos es arriesgado sin verificación empírica.
- Riesgo de alucinación inherente a los modelos generativos; en tareas de agente GUI, una decisión errónea puede provocar acciones no deseadas en el sistema operativo, por lo que se recomienda sandboxing.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; el autor recomienda Q4_K_S/Q4_K_M como equilibrio velocidad/calidad.
- No hay cuantizaciones ponderadas ni imatrix disponibles; si se requiere máxima calidad en baja precisión, habría que generarlas o solicitarlas.
- El repositorio ocupa 45,4 GB por incluir todas las variantes; conviene descargar solo los ficheros necesarios.
- La licencia Apache 2.0 permite uso comercial, pero el autor del GGUF no ofrece garantías sobre el modelo base ni sobre el proceso de cuantización.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OneJev-4B-GGUF
- Modelo base: https://huggingface.co/OmniJev/OneJev-4B
- Dataset declarado: https://huggingface.co/datasets/OmniJev/OneJev-Data
- Página de descargas del cuantizador: https://hf.tst.eu/model#OneJev-4B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Comparativa de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
