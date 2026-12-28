# KOHENOOR-AI/kai-nano-v0

## Resumen

KAI-Nano v0 (Testnet) es un modelo de lenguaje experimental de 60.310.016 parámetros desarrollado por Kohenoor Labs (Kohenoor Technologies), entrenado desde pesos inicializados aleatoriamente sobre la infraestructura Alpha de la compañía y sometido después a varias rondas de ajuste supervisado (SFT). Se publica como hito histórico y de ingeniería que marca el inicio del desarrollo de modelos de lenguaje soberanos en Kohenoor, no como un modelo listo para producción.

El modelo está orientado a inferencia local y offline en CPU, con cuantizaciones GGUF muy pequeñas (Q4_K_M de 39,9 MB y Q8_0 de 64,3 MB), y se distribuye bajo licencia Apache 2.0. Forma parte de una hoja de ruta de doce generaciones (v0 a v11) que culmina en un modelo de 6.000 millones de parámetros; la v0 valida las etapas iniciales del pipeline: preentrenamiento, SFT, evaluación, cuantización y despliegue local.

Es relevante ahora porque representa el punto de partida público de una familia de modelos compactos centrada en reducir requisitos de infraestructura (CPU primero, operación sin GPU, sin conexión) frente a la tendencia de escalar el tamaño de los modelos. Sus capacidades son deliberadamente limitadas: solo inglés, solo texto, interacciones cortas y propensión a repeticiones y errores factuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia de modelos de lenguaje; detalles internos no disponibles) |
| Parametros totales | 60.310.016 (aproximadamente 60M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible ("short context" segun la hoja de ruta) |
| Tipos de cuantizacion | GGUF: Q4_K_M (39,9 MB) y Q8_0 (64,3 MB) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (orientado a Ollama y despliegue local) |

Datos adicionales del repositorio: tamano del repo de 0,1 GB, pipeline `text-generation`, modelo base `Kohenoor/KAI`, DOI `10.57967/hf/12800`, checksums SHA-256 en `CHECKSUMS.sha256` y fuentes de datos de entrenamiento documentadas en `NOTICE`.

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (numero de capas, dimensiones de embeddings, tipo de atención ni tokenizador); solo se indica que es un modelo de lenguaje de 60.310.016 parámetros. El entrenamiento consta de dos fases descritas: un preentrenamiento desde inicialización aleatoria sobre la infraestructura Alpha de Kohenoor y, a continuación, múltiples rondas de ajuste supervisado (SFT) para evaluar la receptividad, la capacidad de aprendizaje y la adaptabilidad del modelo.

No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineamiento como RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La hoja de ruta pública (v0 a v11) indica objetivos planificados de contexto (de contexto corto en v0 hasta 256K en versiones posteriores) y de cuantización máxima, pero no describe mecanismos de arquitectura para versiones futuras.

## Capacidades

- Generación de texto en inglés con calidad de chatterbot ligero, orientada a interacciones cortas.
- Ajuste a instrucciones mediante SFT, con capacidad limitada de seguimiento de instrucciones.
- Comprensión lectora limitada, según la propia model card.
- Aritmética muy limitada; el autor recomienda usar su calculador auxiliar ("calculator helper") para operaciones numéricas.
- Diseñado para inferencia en CPU, sin conexión y en dispositivo.
- Capacidad de ejecución vía Ollama y GGUF (etiquetas `ollama`, `gguf`, `on-device`, `cpu`, `offline`).
- No se declara soporte de tool calling, function calling, agentes, razonamiento en varios pasos, visión, audio ni modo de pensamiento.

## Casos de uso

- Prototipado de pipelines de despliegue local: sirve como banco de pruebas para validar la cadena completa GGUF/Ollama en CPU antes de migrar a versiones mayores de la familia (v1 en adelante).
- Aplicaciones educativas de demostración: permite a estudiantes e investigadores inspeccionar el comportamiento de un LLM de 60M parámetros, sus límites y su cuantización en hardware modesto.
- Experimentación en cuantización: sus pesos Q4_K_M (39,9 MB) y Q8_0 (64,3 MB) permiten medir el impacto de la precisión reducida sobre el tamaño y la naturaleza de las salidas.
- Chatbots de respuestas cortas sin conexión: su diseño para interacciones breves y operación offline encaja en demostraciones de asistentes conversacionales básicos en entornos sin red.
- Investigación en procesos de SFT: el autor lo describe como vehículo para evaluar la receptividad y adaptabilidad ante rondas sucesivas de ajuste supervisado.
- Pruebas de integración con la infraestructura de Kohenoor: verificaciones de carga de pesos, checksums (`CHECKSUMS.sha256`) y compatibilidad con Ollama en entornos de desarrollo.
- Generación de texto exploratoria en entornos con recursos extremadamente limitados (dispositivos de gama baja, contenedores mínimos), siempre que se tolere la baja fiabilidad factual y las repeticiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; con cuantización Q4_K_M ocupa 39,9 MB y con Q8_0 64,3 MB en memoria o disco, según las cifras de la model card.
- GPU recomendadas: innecesarias; el modelo está diseñado para inferencia en CPU ("CPU-first").
- Cabe en cualquier GPU de consumo, y en la mayoría de microcontroladores y equipos domésticos; no se listan requisitos mínimos de RAM en la información disponible.
- Opciones de despliegue: Ollama (etiqueta oficial) y archivos GGUF; no se documenta soporte para vLLM, TGI o llama.cpp aunque el formato GGUF es compatible habitualmente con este último.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| KAI-Nano v0 (Kohenoor Labs) | 60,3M | No disponible | Ingles | Apache 2.0 | GGUF | Experimental, testnet, CPU-first |
| Modelos comparables de la misma categoria (el propio autor menciona su serie KAIPAL/KAI-Lite y SuperKAI en KENOS) | No disponible | No disponible | No disponible | No disponible | No disponible | Referenciados en la model card, sin especificaciones publicadas en la informacion disponible |
| Otros modelos compactos de ~60M | No disponible | No disponible | No disponible | No disponible | No disponible | No se proporcionan datos de comparacion |

La informacion disponible no incluye datos de benchmarks ni especificaciones de modelos comparables, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo experimental declarado explícitamente "not intended for production use"; orientado solo a investigación, experimentación y desarrollo.
- Puede repetirse con frecuencia y generar respuestas incorrectas.
- Comprensión lectora y seguimiento de instrucciones limitados.
- Aritmética limitada; el autor recomienda un calculador auxiliar para cálculos numéricos.
- Solo inglés y solo texto; diseñado para interacciones cortas.
- No adecuado para razonamiento avanzado, recuperación de conocimiento ni decisiones consecuentes.
- No sustituye a las series KAIPAL (KAI-Lite) ni a Premium SuperKAI según la model card.
- Riesgo de alucinación y sesgos no cuantificados en la informacion disponible.
- Licencia Apache 2.0 permisiva para uso comercial, pero los términos de productos y servicios de Kohenoor son separados y no restringen los derechos concedidos por la licencia del modelo.
- Fuentes y licencias de los datos de entrenamiento documentadas en `NOTICE` (no incluidas en la información disponible).

## Enlaces

- Hugging Face: https://huggingface.co/KOHENOOR-AI/kai-nano-v0
- DOI: https://doi.org/10.57967/hf/12800
- Sitio del autor: www.kohenoor.net
- Contacto: info@kohenoor.tech
