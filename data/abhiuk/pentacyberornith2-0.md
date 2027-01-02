# abhiuk/PentacyberOrnith2.0

## Resumen

PentaCyberOrnith 2.0 es un ajuste fino de 9.000 millones de parámetros derivado de Ornith-1.5-9B (a su vez basado en Qwen3.5-9B), publicado por el usuario abhiuk en Hugging Face. Está especializado en tareas de ciberseguridad orientadas a evaluaciones autorizadas: redacción de comandos de escáneres, revisión de evidencias de control de acceso y organización de trabajo de cumplimiento normativo (ISO 27001 y gestión de riesgos).

El modelo se distribuye en dos formatos: pesos BF16 fusionados para uso con la librería `transformers` (sin necesidad de adaptador separado) y una cuantización Q8_0 en formato GGUF pensada para inferencia local mediante Ollama o llama.cpp. La configuración de arquitectura declara una ventana de contexto de 262.144 posiciones, aunque las pruebas del autor se realizaron con conversaciones más cortas y el contexto útil real depende del hardware y del runtime.

Es relevante ahora porque cubre un nicho concreto —asistencia a analistas de seguridad y cumplimiento— con licencia Apache 2.0 y pesos abiertos, lo que permite auditarlo y desplegarlo localmente sin enviar evidencias sensibles a servicios externos. El propio autor advierte de que sigue cometiendo errores al encadenar herramientas, calcular plazos de incidentes y construir programas ISO 27001, y recomienda validación humana en todos los casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia de la familia Qwen3.5-9B / Ornith-1.5-9B); detalles internos de capas no disponibles en la información proporcionada |
| Parametros totales | 9.000 millones (según nombre del modelo base; recuento no verificado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 posiciones en configuración de arquitectura; contexto usable real dependiente de hardware y runtime |
| Tipos de cuantizacion | BF16 (pesos fusionados) y Q8_0 (GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 fusionado) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

PentaCyberOrnith 2.0 es un ajuste fino de Ornith-1.5-9B, modelo que a su vez procede de Qwen3.5-9B, según la información de procedencia incluida en la model card. La revisión base declarada es la de PentacyberOrnith1.5, identificada con el hash `7db8a529233dadbe55ad48837c225a7371fde99a`. La ficha no detalla el tipo de atención interna ni innovaciones como atención lineal o decodificación especulativa.

Sobre los datos de entrenamiento, la model card solo indica que se trata de "la segunda ronda de entrenamiento 2.0" y que los pesos BF16 están fusionados. No se especifican el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El repositorio incluye archivos `NOTICE`, `LICENSE`, `LICENSE-Ornith-MIT.txt` (atribución upstream) y `SHA256SUMS` para verificación de descargas; el tamaño del repositorio es de 28,4 GB.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Redacción de comandos individuales para herramientas de escaneo de seguridad, siempre bajo validación del usuario.
- Revisión de evidencias de control de acceso: el autor sugiere proporcionar respuestas redactadas (anonimizadas) de propietario, par y invitado y pedir al modelo qué observaciones sustentan cada hallazgo, qué evidencia falta y qué reintento sugiere.
- Identificación de evidencia faltante y propuesta de pasos de retest.
- Apoyo en organización de trabajo de cumplimiento normativo y gestión de riesgos (tags: `compliance`, `risk-management`).
- Capacidades de razonamiento y generación de código implícitas en el ajuste base, aunque no cuantificadas en la información disponible.
- No se indica soporte explícito de tool calling, function calling, agentes ni modos de visión/audio en la model card; los tags `qwen3_5` e `image-text-to-text` aparecen en los metadatos de Hugging Face, por lo que la capacidad multimodal heredada puede existir, pero no se documenta ni se garantiza.
- El modelo no incluye ni ejecuta Kali Linux, ARTEX ni calculadoras externas: son software separado que el usuario debe operar.

## Casos de uso

- **Asistencia en evaluaciones de intrusión autorizadas**: el modelo redacta comandos individuales de escáneres que el analista revisa y ejecuta tras validar alcance y argumentos; encaja porque se entrenó específicamente con ese vocabulario operativo y el flujo exige validación externa que el propio autor recomienda.
- **Revisión de evidencias de control de acceso**: se le pasan respuestas redactadas y sin datos personales de roles propietario, par e invitado para que indique qué observaciones sustentan cada hallazgo y qué evidencia falta; útil en auditorías donde la trazabilidad de la evidencia es obligatoria.
- **Generación de listas de retest**: a partir de los hallazgos previos, el modelo propone los pasos de reintento y los artefactos a recopilar, lo que acelera el cierre de ciclos de auditoría.
- **Apoyo documental para ISO 27001 y gestión de riesgos**: ayuda a estructurar borradores, listas de controles y catálogos de riesgos; el autor advierte de que la construcción completa de un programa ISO 27001 debe verificarse contra requisitos vigentes con un profesional cualificado.
- **Despliegue local en entornos con datos sensibles**: la cuantización Q8_0 GGUF permite ejecutar el modelo con Ollama o llama.cpp sin salida de evidencias a servicios externos, algo crítico en equipos de seguridad y en informes de auditoría confidenciales.
- **Integración en flujos de análisis con revisión humana**: como paso previo a la validación de un analista, el modelo puede preclasificar hallazgos y sugerir redacciones; el propio autor exige un revisor humano, lo que lo hace apto como borrador asistido y no como decisor autónomo.
- **Verificación de documentación regulatoria**: para calcular y contrastar plazos de notificación de incidentes internamente, aunque el autor ya señala errores en el cálculo de plazos, por lo que estas funciones deben supervisarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: para un modelo de 9.000 millones de parámetros en BF16 se requieren aproximadamente 18 GB de pesos más memoria para KV cache y activaciones; en Q8_0 el peso se reduce a unos 9–10 GB. Ninguna de estas cifras aparece en la model card, por lo que son estimaciones basadas en el tamaño declarado, no datos del autor.
- **GPU recomendadas**: para BF16, GPUs de 24 GB o más (RTX 3090, RTX 4090, A10G, L40S, A100 40/80 GB, H100) permiten holgura; para Q8_0, una GPU de 12–16 GB puede ser suficiente, siempre que la ventana de contexto no se amplíe mucho.
- **GPU de consumo**: cabe en consumer GPUs de 24 GB (RTX 3090/4090) en BF16 y en tarjetas de 12–16 GB en Q8_0, aunque el contexto efectivo dependerá de la memoria disponible en cada caso.
- **Opciones de despliegue**: Ollama (`ollama run hf.co/abhiuk/PentacyberOrnith2.0:Q8_0`), llama.cpp u otros runtimes GGUF compatibles, y del lado de los pesos fusionados, la librería `transformers` con los ficheros safetensors; otros runtimes de alta concurrencia (vLLM, TGI) no se mencionan en la documentación del modelo.
- **Latencia y throughput**: no disponibles; no se han publicado mediciones del autor.
- **Contexto usable**: la configuración declara 262.144 posiciones, pero las pruebas se hicieron con conversaciones cortas; el contexto utilizable real vendrá limitado por la VRAM y la configuración del runtime.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| PentaCyberOrnith 2.0 | 9B (según nombre del base; no verificado) | 262.144 posiciones en config, uso real menor | Apache 2.0 | Hugging Face, GGUF Q8_0 y BF16 safetensors | Sin benchmarks publicados |
| Ornith-1.5-9B (modelo base) | 9B | no disponible en esta información | no disponible en esta información (repositorio con `LICENSE-Ornith-MIT.txt`) | Hugging Face (upstream) | no disponible |
| Qwen3.5-9B (ancestro upstream) | 9B | no disponible en esta información | no disponible en esta información | Hugging Face (upstream) | no disponible |

No se dispone de cifras públicas de rendimiento ni de piezas de evaluación para esta ficha, por lo que la comparativa se limita a procedencia y licencia.

## Limitaciones y advertencias

- **Errores conocidos**: el autor reconoce explícitamente fallos al encadenar herramientas, calcular plazos de incidentes y construir programas ISO 27001, lo que obliga a supervisión humana.
- **Riesgo de alucinación en dominio regulado**: en seguridad y cumplimiento, cualquier recomendación (comandos, controles, plazos) debe validarse contra la normativa vigente y el alcance autorizado antes de ejecutarse.
- **Restricción idiomática**: el modelo solo está declarado para inglés; el uso en castellano no está garantizado ni evaluado.
- **Contexto real**: aunque la configuración indica 262.144 posiciones, las pruebas se hicieron con conversaciones cortas, por lo que la estabilidad en contextos muy largos no está demostrada.
- **Alcance operativo**: el modelo no ejecuta escaneos ni los integra; el usuario debe asumir el control externo de alcance, argumentos y evidencias.
- **Licencia**: Apache 2.0 permite uso comercial, pero el conjunto de archivos incluye `LICENSE-Ornith-MIT.txt` y `NOTICE` con atribuciones upstream que conviene revisar antes de redistribuir.
- **Integridad de descarga**: la model card recomienda verificar los archivos contra `SHA256SUMS`, dado que el repositorio tiene 28,4 GB y combinaciones de dos formatos.
- **Sin benchmarks**: no hay mediciones públicas de calidad, seguridad de comandos o precisión que permitan calibrar riesgos antes de producción.

## Enlaces

- [Hugging Face: abhiuk/PentacyberOrnith2.0](https://huggingface.co/abhiuk/PentacyberOrnith2.0)
- [Hugging Face: ornith-ai/Ornith-1.5-9B (modelo base)](https://huggingface.co/ornith-ai/Ornith-1.5-9B)
- Archivos citados en la model card: `GGUF/PentacyberOrnith2.0-Q8_0.gguf`, `NOTICE`, `LICENSE`, `LICENSE-Ornith-MIT.txt`, `SHA256SUMS` (disponibles en el repositorio de Hugging Face)
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
