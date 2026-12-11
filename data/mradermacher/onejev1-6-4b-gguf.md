# mradermacher/OneJev1.6-4B-GGUF

## Resumen

OneJev1.6-4B es un modelo de decisión multimodal de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) desarrollado por OmniJev. Se presenta como un modelo de "system-one" orientado a decisiones rápidas y calibración, con capacidades multimodales que incluyen procesamiento de vídeo y actuación como agente de interfaz gráfica (GUI-agent). La versión aquí descrita es la cuantización GGUF publicada por mradermacher, que facilita su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, y está etiquetado únicamente para inglés. Su enfoque en "decision-model" y "calibration" sugiere que está diseñado para tareas donde la selección entre opciones y la estimación de confianza son centrales, más que para generación de texto abierta. La inclusión de etiquetas como "gui-agent" y "video" apunta a un uso en automatización de interfaces y comprensión de secuencias visuales.

La relevancia actual de esta ficha radica en que ofrece una alternativa compacta (4B) y cuantizada para despliegue local, con soporte multimodal mediante archivos mmproj, lo que la hace accesible en hardware de consumo. No obstante, la información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada, por lo que muchos apartados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con soporte de vídeo y GUI; detalles internos no publicados) |
| Parametros totales | 4.205.751.296 (≈4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; además mmproj-f16 y mmproj-Q8_0 para la parte multimodal |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base está en transformers |

## Arquitectura y entrenamiento

No se dispone de información pública sobre la arquitectura interna del modelo base OmniJev/OneJev1.6-4B. Las etiquetas de la model card indican que se trata de un modelo multimodal con capacidades de procesamiento de vídeo y actuación como agente de GUI, lo que implica algún tipo de codificador visual integrado (los archivos mmproj confirman la presencia de un componente multimodal separado). No se especifica si la arquitectura es un transformer denso, un modelo híbrido o si emplea mecanismos de atención lineal.

Tampoco se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. Las etiquetas "system-one", "decision-model" y "calibration" sugieren un entrenamiento orientado a la toma de decisiones y a la calibración de confianza, pero no hay documentación técnica que lo detalle. La cuantización GGUF ha sido realizada por mradermacher con quantize_version 2 y convert_type hf, generando cuantizaciones estáticas (no ponderadas/imatrix) según la propia model card.

## Capacidades

- Procesamiento multimodal: la presencia de archivos mmproj y la etiqueta "multimodal" indican soporte de entrada de imágenes y/o vídeo.
- Comprensión de vídeo: etiqueta "video" en la model card, orientada a tareas de análisis de secuencias visuales.
- Actuación como agente de GUI (gui-agent): capacidad de interactuar con interfaces gráficas, probablemente mediante decisión sobre acciones a ejecutar.
- Modelo de decisión (decision-model): orientado a seleccionar entre opciones y estimar confianza (calibración).
- Conversacional: etiqueta "conversational" y pipeline compatible con endpoints.
- Soporte de tool calling / function calling: no disponible (no se documenta explícitamente).
- Razonamiento multi-paso y agentes: parcialmente implícito por la etiqueta "gui-agent", pero sin documentación detallada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking: no disponible (no se menciona).

## Casos de uso

- Automatización de pruebas de interfaz gráfica: el modelo puede actuar como gui-agent para decidir la siguiente acción sobre una pantalla (clic, escritura, navegación) a partir de capturas, integrándose en pipelines de testing de UI.
- Análisis de vídeo para monitorización: gracias a su componente multimodal y la etiqueta "video", puede emplearse en la clasificación o descripción de secuencias visuales en entornos de vigilancia o análisis de contenido.
- Sistemas de decisión con calibración de confianza: en flujos donde se requiere elegir entre alternativas y conocer el grado de certeza (por ejemplo, enrutamiento de tickets o clasificación de incidencias), el enfoque "decision-model" y "calibration" resulta adecuado.
- Asistentes conversacionales en inglés: al estar etiquetado como conversacional, puede desplegarse como chatbot de dominio limitado en inglés, con cuantizaciones Q4_K_M para entornos con poca VRAM.
- Despliegue local en hardware de consumo: las cuantizaciones de 2,0 a 3,2 GB permiten ejecutar el modelo en portátiles con GPU modesta o incluso en CPU mediante llama.cpp, útil para prototipos y demos offline.
- Investigación en modelos de decisión compactos: su tamaño de 4B y licencia Apache 2.0 lo hacen adecuado para experimentación académica en calibración y agentes multimodales sin grandes infraestructuras.
- Integración en entornos compatibles con endpoints: la etiqueta "endpoints_compatible" facilita su uso en plataformas de inferencia gestionada para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0 GB (Q2_K), 2,7-2,8 GB (Q4_K_S/Q4_K_M), 3,6 GB (Q6_K) y 4,6 GB (Q8_0), sin contar el componente multimodal (mmproj añade 0,5-0,8 GB).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para cuantizaciones Q4/Q5 con margen; RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter (A100, H100) pueden ejecutarlo sin problema, aunque el modelo no aprovecha su capacidad.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer modernas (8 GB o más) con cuantizaciones Q4_K_M o inferiores; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, Ollama (a partir del GGUF), y servidores compatibles con GGUF; el modelo base es compatible con transformers. vLLM y TGI no están confirmados para esta cuantización GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría (decisión multimodal con agente GUI). Se indican alternativas genéricas de tamaño similar, pero sin datos de rendimiento comparables:

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| OneJev1.6-4B (este) | ≈4,2 B | no disponible | Apache 2.0 | GGUF / transformers |
| Qwen2.5-VL-3B | ≈3 B | no disponible en esta ficha | Apache 2.0 | safetensors / GGUF |
| Phi-3.5-vision | ≈4,2 B | no disponible en esta ficha | MIT | safetensors |

No se han publicado benchmarks que permitan comparar rendimiento entre estos modelos en la información disponible.

## Limitaciones y advertencias

- Idiomas: solo se declara soporte de inglés; el rendimiento en castellano no está garantizado.
- Sesgos conocidos: no documentados; al no publicarse detalles del dataset de entrenamiento, no es posible evaluar sesgos de género, raza o dominio.
- Riesgo de alucinación: inherente a los modelos generativos; sin benchmarks ni documentación de alineación, el riesgo no puede cuantificarse.
- Limitaciones de contexto: la longitud de contexto no está publicada, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base OmniJev/OneJev1.6-4B y de los componentes multimodales.
- Caveat para producción: la información técnica es muy escasa (sin arquitectura, contexto ni benchmarks), por lo que no se recomienda su uso en producción crítica sin una evaluación previa propia.
- Cuantizaciones: las cuantizaciones estáticas de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente el rendimiento; se recomienda Q4_K_M o superior.
- Componente multimodal: requiere cargar los archivos mmproj por separado; sin ellos, las capacidades de visión y vídeo no están disponibles.

## Enlaces

- Hugging Face (cuantización GGUF): https://huggingface.co/mradermacher/OneJev1.6-4B-GGUF
- Modelo base: https://huggingface.co/OmniJev/OneJev1.6-4B
- Página de descargas del autor: https://hf.tst.eu/model#OneJev1.6-4B-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
