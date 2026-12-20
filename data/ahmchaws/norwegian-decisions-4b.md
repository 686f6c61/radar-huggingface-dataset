# ahmchaws/norwegian-decisions-4b

## Resumen

Norwegian Decisions 4B es un modelo de clasificación zero-shot especializado en texto e imágenes en noruego (bokmål y nynorsk), desarrollado por el usuario ahmchaws sobre el modelo base Borealis Open 4B de la Biblioteca Nacional de Noruega. Su función no es conversacional: recibe una pregunta con opciones definidas por el usuario y devuelve una respuesta, una puntuación de confianza calibrada y una decisión de enrutamiento (`auto` o `review`) que indica si el caso puede resolverse automáticamente o debe escalarse a una persona.

Técnicamente es un cuantizado Q4_K_M de Borealis Open 4B (3.880.263.168 parámetros, ~3,3 GB en disco) que se ejecuta íntegramente en CPU sobre un equipo con 8 GB de RAM, sin necesidad de GPU. La propuesta diferencial es la calibración de probabilidades para el archivo exacto y la invariancia al orden de las opciones, orientadas a pipelines de enrutamiento y clasificación en producción donde la abstención controlada es más valiosa que una respuesta forzada.

Es relevante ahora porque ofrece una vía de despliegue local y privado para clasificación documental en noruego con coste mínimo, y porque cubre un nicho (decisiones calibradas con abstención) poco atendido por los modelos generativos generalistas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Borealis Open 4B, familia Gemma 3); cuantización Q4_K_M |
| Parámetros totales | 3.880.263.168 (~4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 20.000 caracteres de entrada de texto; longitud en tokens no disponible |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | Bokmål (nb), Nynorsk (nn), Noruego (no), Inglés (en) |
| Licencia | Gemma Terms of Use (uso comercial permitido) |
| Formato de pesos | GGUF (ejecutado vía llama.cpp); metadatos del Hub indican safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo no entrena pesos nuevos: hereda intactos los pesos de Borealis Open 4B (modelo multimodal de la Biblioteca Nacional de Noruega, basado en la familia Gemma 3) y los cuantiza a Q4_K_M. La capa de "decisiones" es una envoltura de inferencia: cada opción se asigna a una letra, se lee la probabilidad del modelo para cada letra y se repite el proceso en dos órdenes distintos de opciones para eliminar la dependencia del orden. Las probabilidades se calibran específicamente para este archivo, de modo que una confianza de 0,9 corresponde a un acierto aproximado de 9 de cada 10 veces.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que el modelo no ha sido reentrenado. La innovación técnica destacable es el mecanismo de calibración por archivo y la invariancia al orden de opciones, junto con la salida de enrutamiento (`auto`/`review`) y el conjunto de predicción (`prediction_set`) para expresar incertidumbre.

## Capacidades

- Clasificación zero-shot de texto e imágenes en noruego e inglés.
- Tipos de pregunta: elección entre 2 y 26 opciones, sí/no (`bool`) y puntuación ordinal (`score`).
- Salida estructurada con respuesta, confianza calibrada (0–1), ruta (`auto` o `review`), motivo de ruta (`low_confidence`, `truncated`), conjunto de predicción, probabilidades por opción y puntuación esperada.
- Procesamiento multimodal: solo imagen, texto + imagen, y modo batch con listas de imágenes.
- Invariancia al orden de opciones mediante doble evaluación.
- Abstención controlada: umbral configurable (`model.threshold`, por defecto 0,91) para derivar casos dudosos a revisión humana.
- Ejecución local en CPU sin GPU; modo texto únicamente (`images=False`) para omitir el codificador de imagen.
- Endpoint compatible con OpenAI (`/v1/decide`) para integración en aplicaciones de LLM locales.
- No es un modelo conversacional: cargar el GGUF directamente en una app de chat devuelve chat plano de Borealis sin decisiones ni confianza.

## Casos de uso

- Enrutamiento de tickets de atención al cliente: el modelo clasifica cada mensaje en categorías (fraude, tarjeta, préstamo) con confianza calibrada; los casos por debajo del umbral se envían a `review`, reduciendo falsos positivos en automatización.
- Triaje documental en archivos y bibliotecas: clasificación de documentos noruegos (bokmål y nynorsk) por tipo o materia usando preguntas de elección, aprovechando la ventana de 20.000 caracteres para documentos completos.
- Moderación y priorización de incidencias: preguntas `bool` como "¿Es urgente?" con ruta automática solo cuando la confianza supera el umbral, útil para colas de soporte con alto volumen.
- Evaluación de severidad en reclamaciones: preguntas `score` con opciones ordinales ("lite", "noe", "svært") y `expected_score` para ordenar casos por gravedad.
- Clasificación de capturas de pantalla y formularios: entrada de imagen o texto + imagen para extraer la categoría de una captura de app o un formulario escaneado, con tiempos de ~13 s en CPU de 8 núcleos y <1 s con GPU.
- Despliegue en entornos con requisitos de privacidad: ejecución 100% local en equipos de 8 GB de RAM sin GPU, adecuado para administraciones públicas o sanidad donde los datos no pueden salir del entorno.
- Procesamiento por lotes en servidores sin GPU: `decide_batch` con múltiples imágenes o textos para pipelines nocturnos de clasificación a bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas operativas: 1–2 s por pregunta en CPU de 8 núcleos, ~0,1 s con GPU, ~13 s por captura grande en CPU y <1 s con GPU. La calibración declarada indica que una confianza de 0,9 corresponde a una tasa de acierto aproximada del 90%.

## Requisitos de hardware

- VRAM/RAM estimada: ~3,5 GB de memoria; funciona en equipos con 8 GB de RAM.
- GPU: no es necesaria; si está disponible, la inferencia pasa de 1–2 s a ~0,1 s por pregunta (texto) y de ~13 s a <1 s (imagen grande).
- Cabe en GPU de consumo (cualquier GPU con ≥4 GB de VRAM puede acelerar la inferencia, aunque no se especifican modelos concretos).
- Opciones de despliegue: llama.cpp (descargado y gestionado automáticamente por la librería `norwegian-decisions`), servidor propio llama.cpp o vLLM mediante `server="http://..."`, y endpoint compatible con OpenAI (`norwegian-decisions serve`) para Open WebUI, Jan, AnythingLLM y similares.
- Latencia y throughput: 1–2 s por pregunta en CPU de 8 núcleos; ~0,1 s con GPU; modo batch disponible para volumen.

## Comparativa con modelos similares

| Modelo | Tamaño | Entrada | Ejecución local | Uso comercial |
|---|---:|---|---|---|
| **norwegian-decisions-4b** | 4B | Texto, imágenes | Sí, basta CPU | Sí |
| norwegian-decisions-12b | 12B | Texto, imágenes | Sí, GPU recomendada | Sí |
| laya-multilingual | 0,3B | Texto | Sí, basta CPU | Sí |
| Zuse 9B / 27B | 9B, 27B | No disponible | No disponible | No disponible |

Frente a norwegian-decisions-12b, el 4B es más rápido en CPU (1–2 s frente a 3–6 s) y usa menos memoria (~3,5 GB frente a ~7 GB), pero es menos confiado y deriva más casos a `review`. Frente a laya-multilingual (0,3B), el 4B añade multimodalidad y calibración explícita. Los datos de Zuse están incompletos en la información disponible.

## Limitaciones y advertencias

- No es un modelo de chat: usarlo como chat directo devuelve respuestas planas de Borealis sin decisiones ni confianza.
- La confianza calibrada es específica de este archivo Q4_K_M; recalibrar si se cambia la cuantización o el modelo base.
- El 4B es menos confiado que el 12B y enruta más casos a `review`, lo que puede reducir la automatización efectiva.
- Entradas de texto superiores a 20.000 caracteres se truncan y marcan con `route_reason: truncated`.
- Cobertura lingüística limitada a bokmål, nynorsk, noruego e inglés; otros idiomas no están soportados explícitamente.
- Riesgo de alucinación en la clasificación cuando las opciones son ambiguas o el texto es ruidoso; el mecanismo de abstención mitiga pero no elimina este riesgo.
- Licencia Gemma Terms of Use: permite uso comercial, pero impone obligaciones de la licencia que deben revisarse antes de producción.
- Sesgos: no se documentan sesgos conocidos en la información disponible; al heredar los pesos de Borealis Open 4B, arrastra los sesgos de ese modelo base.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que la evaluación de calidad depende de la calibración declarada y de pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmchaws/norwegian-decisions-4b
- Modelo base Borealis Open 4B: https://huggingface.co/NbAiLab/borealis-open-4b
- Versión 12B: https://huggingface.co/ahmchaws/norwegian-decisions-12b
- laya-multilingual: https://huggingface.co/convaiinnovations/laya-multilingual
- Zuse 9B: https://huggingface.co/bineric/Zuse-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
