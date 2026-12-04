# mradermacher/OneJev-4B-GGUF

## Resumen

OneJev-4B es un modelo de decisión multimodal de 4.841.450.496 parámetros (aproximadamente 4,8 mil millones) desarrollado por OmniJev, orientado a tareas de calibración de decisiones y automatización de interfaces gráficas (GUI agents). El repositorio analizado, mradermacher/OneJev-4B-GGUF, es una conversión a formato GGUF de los pesos originales publicados en OmniJev/OneJev-4B, realizada por el cuantizador mradermacher, que facilita su despliegue en entornos con llama.cpp y Ollama.

El modelo se enmarca en la categoría de "system-one decision models", es decir, sistemas entrenados para emitir decisiones rápidas y calibradas en lugar de razonamiento extendido de múltiples pasos. Incorpora capacidades multimodales (visión y vídeo, según las etiquetas de la model card) y está especializado en la interacción con entornos GUI, lo que lo sitúa en la línea de los agentes que operan interfaces de usuario de forma autónoma.

La relevancia de esta ficha radica en que la información pública disponible es limitada: la model card del repositorio GGUF es fundamentalmente una guía de cuantizaciones y no incluye detalles sobre arquitectura, entrenamiento ni benchmarks. Por tanto, muchos campos de esta ficha se marcan explícitamente como "no disponible", y se recomienda consultar el repositorio base OmniJev/OneJev-4B para obtener la documentación técnica completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas indican modelo multimodal con soporte de vídeo y GUI) |
| Parametros totales | 4.841.450.496 (aprox. 4,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, mmproj-f16, mmproj-Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); pesos originales en el repositorio base OmniJev/OneJev-4B |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la documentación proporcionada. Las etiquetas del repositorio apuntan a un modelo multimodal ("multimodal", "video", "gui-agent") con un componente de proyección multimodal (los archivos mmproj en GGUF confirman la existencia de un adaptador de visión). La etiqueta "flide" no está documentada en la información disponible y no se puede interpretar con certeza.

En cuanto al entrenamiento, la model card referencia el dataset OmniJev/OneJev-Data como corpus de entrenamiento, pero no se especifica el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o calibración supervisada. El carácter de "decision-model" y "calibration" sugiere un entrenamiento orientado a producir puntuaciones de confianza o decisiones calibradas, pero este extremo no está confirmado en la documentación accesible.

## Capacidades

- Generación de texto conversacional en inglés (etiqueta "conversational").
- Procesamiento multimodal: soporte de imagen y vídeo mediante el proyector mmproj incluido en el repositorio GGUF.
- Automatización de interfaces gráficas (GUI agent): el modelo está etiquetado para operar sobre entornos de interfaz de usuario.
- Modelo de decisión con calibración: orientado a emitir decisiones con puntuaciones de confianza, según las etiquetas "decision-model" y "calibration".
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible en la información proporcionada (el enfoque "system-one" sugiere lo contrario, decisiones de un solo paso, pero no está confirmado).
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo de razonamiento extendido (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Automatización de pruebas de interfaz de usuario: el modelo puede interpretar capturas de pantalla de aplicaciones y decidir la siguiente acción sobre elementos de la GUI, integrándose en pipelines de testing end-to-end para sustituir scripts frágiles basados en selectores.
- Asistentes de accesibilidad: dado su carácter multimodal y de decisión, puede analizar la pantalla y sugerir o ejecutar acciones para usuarios con dificultades motoras, emitiendo decisiones calibradas sobre qué elemento activar.
- Moderación de contenido visual en tiempo casi real: su capacidad de procesar vídeo e imagen permite clasificar clips cortos con una decisión binaria o multiclase acompañada de una puntuación de confianza, útil en sistemas de filtrado previo.
- Enrutamiento de decisiones en pipelines de datos: como "system-one decision model", encaja en la primera etapa de un sistema mayor que decide si un caso requiere escalado a un modelo de razonamiento más costoso, reduciendo latencia y coste.
- Extracción de acciones en grabaciones de vídeo: análisis de tutoriales o demos para generar secuencias de acciones reproducibles, aprovechando el soporte de vídeo del proyector multimodal.
- Despliegue en edge con llama.cpp u Ollama: con cuantizaciones Q4_K_M de 3,2 GB, el modelo cabe en GPUs de consumo y en CPU con RAM suficiente, lo que permite prototipar agentes GUI locales sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache): Q2_K ~2,2 GB; Q4_K_M ~3,2 GB; Q5_K_M ~3,6 GB; Q6_K ~4,1 GB; Q8_0 ~5,3 GB; f16 ~9,8 GB. Añadir 0,5-0,8 GB si se usa el proyector multimodal (mmproj-Q8_0 o mmproj-f16).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones altas con contexto largo; A100/H100 no son necesarias por el tamaño del modelo, salvo para servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: sí, desde una GTX 1660 6 GB con Q4_K_S hasta una RTX 4090 con f16 y contexto amplio. También es viable en CPU con 8-16 GB de RAM usando Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y servidores compatibles con la API de OpenAI mediante llama.cpp server. Para los pesos originales, transformers con el repositorio base.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneJev-4B (este) | ~4,8 B | no disponible | Sí (imagen/vídeo) | apache-2.0 | GGUF en mradermacher; base en OmniJev |
| Qwen2.5-VL-3B | ~3,8 B | 32k (típico en la familia) | Sí (imagen/vídeo) | Apache 2.0 (variantes) | Muy extendida |
| Llama 3.2 3B Vision | ~3,2 B | 128k (típico en la familia) | Sí (imagen) | Llama 3.2 Community License | Muy extendida |
| InternVL2-4B | ~4 B | no disponible | Sí (imagen) | MIT (variantes) | Extendida |

La comparación se ofrece a título orientativo por categoría (modelos multimodales de ~3-5 B); no se dispone de benchmarks de OneJev-4B que permitan una comparación cuantitativa de rendimiento con estas alternativas.

## Limitaciones y advertencias

- Documentación técnica muy escasa: la model card del repositorio GGUF no describe arquitectura, contexto, entrenamiento ni evaluación; la información de esta ficha procede de metadatos y etiquetas.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado y probablemente sea deficiente.
- Riesgo de alucinación: no cuantificado por falta de benchmarks; en tareas de decisión sobre GUI, una decisión errónea puede provocar acciones destructivas, por lo que se recomienda supervisión humana y límites de seguridad.
- Sesgos: no documentados. Al ser un modelo entrenado con un dataset propio (OmniJev/OneJev-Data) sin descripción pública, no se pueden evaluar sesgos de dominio ni de representación.
- Licencia apache-2.0: permite uso comercial y modificación, pero conviene verificar que los pesos base y el dataset de entrenamiento no impongan restricciones adicionales no reflejadas en la etiqueta.
- Cuantizaciones de baja precisión (Q2_K, Q3_K_S): pueden degradar notablemente la calidad en tareas de decisión sensibles; se recomienda Q4_K_M o superior para producción.
- El autor del repositorio GGUF indica que no hay cuantizaciones con imatrix disponibles en el momento de la publicación, lo que puede afectar a la calidad de las cuantizaciones IQ.
- No se dispone de información sobre tool calling ni sobre integración con frameworks de agentes; habrá que validarlo empíricamente antes de usarlo en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OneJev-4B-GGUF
- Modelo base: https://huggingface.co/OmniJev/OneJev-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/OmniJev/OneJev-Data
- Página de descargas del cuantizador: https://hf.tst.eu/model#OneJev-4B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
