# kevinivanov/nina-1

## Resumen
Nina-1 es un clasificador de texto en portugués brasileño desarrollado por kevinivanov, publicada como research preview en Hugging Face. Su tarea es la "decisión tipada" para triaje de mensajes de WhatsApp: dada una única mensaje, devuelve probabilidades calibradas sobre cinco clases (`pedido`, `duvida`, `reclamacao`, `urgencia` y `outro`). El problema que aborda es el enrutamiento automático de conversaciones entrantes en atención al cliente, un caso muy frecuente en pymes y equipos de soporte que operan sobre WhatsApp en Brasil.

El modelo se construye sobre `jhu-clsp/mmBERT-small`, un encoder ModernBERT multilingüe de aproximadamente 144 millones de parámetros, y añade una cabeza de clasificación de cinco clases. Se distribuye únicamente en formato ONNX (fp16, 282 MB) y está pensado para inferencia en CPU con una latencia aproximada de 29 ms por mensaje en secuencias de 32 tokens. Su relevancia actual reside en dos decisiones de diseño: entrenamiento exclusivo con datos sintéticos (sin mensajes reales ni datos personales) y una calibración explícita por temperature scaling que facilita decidir cuándo escalar a un humano.

Es importante señalar que Nina-1 no es un modelo generativo ni un chatbot: no produce texto, sino etiquetas y puntuaciones de confianza. Su licencia Apache 2.0, heredada de la base, permite uso comercial sin restricciones adicionales, aunque el autor advierte explícitamente de la ausencia de validación sobre mensajes reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT multilingüe (encoder) con cabeza de clasificación de 5 clases, exportado en ONNX fp16 |
| Parametros totales | ~144M (base `jhu-clsp/mmBERT-small`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la evaluación reportada usa secuencias de 32 tokens) |
| Tipos de cuantizacion | fp16 (ONNX); no se documentan otras variantes |
| Idiomas soportados | Portugués (pt), con foco en portugués brasileño |
| Licencia | Apache 2.0 (heredada de la base) |
| Formato de pesos | ONNX (282 MB, fp16) |

## Arquitectura y entrenamiento
Nina-1 parte de `jhu-clsp/mmBERT-small`, un modelo de la familia ModernBERT multilingüe de ~144M de parámetros, y le añade una cabeza de clasificación de cinco clases. El modelo se exporta a ONNX en fp16 (282 MB) y se ejecuta con `onnxruntime`, lo que permite servir en CPU sin GPU. La calibración de probabilidades se realiza mediante temperature scaling con T = 3.846, ajustada únicamente sobre el conjunto de validación, y se define un umbral sugerido de escalación a humano cuando la confianza calibrada cae por debajo de 0.77.

El entrenamiento se hizo exclusivamente con datos sintéticos en portugués: plantillas adversariales que cubren jerga, erratas severas, transcripciones de audio simuladas, ambigüedad y doble intención, combinadas con destilación desde un profesor Qwen3-8B que generó mensajes sintéticos difíciles y replay ponderado. El autor afirma explícitamente que no se usó ninguna mensaje real ni dato personal, lo que elimina problemas de privacidad en el dataset pero también implica que el modelo no ha sido validado en tráfico real de WhatsApp.

## Capacidades
- Clasificación de mensajes en cinco categorías: `pedido`, `duvida`, `reclamacao`, `urgencia` y `outro`.
- Salida de probabilidades calibradas por clase y etiqueta de confianza, con flag `escalar_humano` basado en umbral 0.77.
- Manejo de textos adversariales: jerga brasileña, erratas fuertes, transcripciones de audio simuladas, ambigüedad y doble intención.
- Operación en CPU con latencia de ~29 ms/mensaje en secuencias de 32 tokens.
- No soporta tool calling, function calling ni generación de texto: no es un modelo de chat.
- Capacidad multilingüe limitada: solo portugués (pt), con énfasis en la variante brasileña.

## Casos de uso
- Triaje de bandeja de entrada en soporte: clasificar cada mensaje entrante y asignarlo a un equipo (ventas, posventa, incidencias) según la etiqueta dominante.
- Escalado selectivo a humanos: usar la confianza calibrada (umbral 0.77) para derivar automáticamente a un operador las mensajes dudosas, reduciendo coste de revisión manual.
- Enrutamiento en bots de WhatsApp para pymes: decidir si una conversación entra en flujo de compra (`pedido`), de consulta (`duvida`) o de incidencia (`reclamacao`).
- Priorización de urgencias: detectar mensajes con etiqueta `urgencia` para colocarlos en cabeza de cola, especialmente en horarios punta.
- Analítica de voz del cliente: agregar las probabilidades de clase a lo largo del tiempo para medir mezcla de motivos (reclamaciones frente a dudas) sin exponer contenido al analista.
- Filtrado previo antes de un LLM: usar Nina-1 como primera etapa barata en CPU y enviar solo las mensajes relevantes a un modelo generativo, ahorrando coste por token.
- Monitorización de calidad en un CRM: etiquetar conversaciones archivadas para auditar tiempos de respuesta por categoría sin requerir infraestructura de GPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica métricas internas sobre datos sintéticos y resultados de transferencia limitada del mismo encoder/receita a otros conjuntos (protocolos propios, según el autor no comparables directamente con otros modelos):

| Conjunto | Acurácia |
|---|---|
| Teste sintético limpo v1 (n=500) | 95,2% |
| Adversarial v2 (n=250) | 90,0% |
| Destilado Qwen (n=300) | 81,7% |
| MASSIVE pt-PT, escenario (protocolo propio) | 89,95% |
| MASSIVE pt-PT, intención (protocolo propio) | 85,04% |
| Banking77 (protocolo propio) | 90,36% |
| CLINC150 (protocolo propio) | 85,45% |

Caveat importante: estas cifras provienen de datos sintéticos o de protocolos no estándar y no estiman el rendimiento en mensajes reales de atención al cliente.

## Requisitos de hardware
- Inferencia solo en CPU: el modelo exportado en ONNX fp16 (282 MB) se ejecuta con `onnxruntime`, `tokenizers` y `numpy` sin GPU, con ~29 ms por mensaje en secuencias de 32 tokens.
- VRAM estimada en GPU: no aplica para el despliegue documentado; si se carga en GPU, el peso fp16 ocupa en torno a 0,3 GB de memoria de pesos más el overhead de activación y carga del modelo.
- GPUs compatibles para copies en Rust/Python: cualquier GPU NVIDIA con CUDA disponible por `onnxruntime-gpu`; no se documentan pruebas específicas en A100, H100 ni RTX 4090.
- No requiere consumer GPU: cabe en CPU de un portátil o en un contenedor pequeño.
- Opciones de despliegue sugeridas por los tags del repo: `onnxruntime`, `text-embeddings-inference` y `endpoints_compatible` de Hugging Face. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~29 ms/mensaje en CPU en secuencia 32; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nina-1 | ~144M (base) + cabeza 5 clases | no disponible | 95,2% en test sintético limpio; sin benchmark estándar | Apache 2.0 | ONNX en HF |
| `jhu-clsp/mmBERT-small` | ~144M | no disponible | Base multilingüe sin cabeza específica | Apache 2.0 | HF, preconversión a ONNX |
| Clasificadores BERTimbau (BERT-base portugués) | ~110M | 512 tokens (estándar BERT) | no disponible en la información | MIT/Apache según versión | HF, GGUF/ONNX de terceros |
| Clasificadores Zero-shot / LLM teacher (Qwen3-8B) | 8B (en la destilación) | no disponible | usados como profesor en la receta | Qwen license | HF |

La comparación directa no es posible porque Nina-1 no reporta benchmarks estándar frente a los modelos anteriores; sus números son internos y de transferencia con protocolos propios.

## Limitaciones y advertencias
- Sin validación en mensajes reales: las métricas se obtienen íntegramente sobre datos sintéticos y el autor advierte explícitamente de que no estiman el rendimiento en atención real.
- Sesgo de clase: se documenta que una duda con tono de contestación puede clasificarse erróneamente como reclamación.
- Una única etiqueta por mensaje: las mensajes con doble intención devuelven solo la clase dominante, perdiendo información.
- Dependencia del contexto conversacional: en un test controlado, pasar de sin histórico a histórico completo cambió la exactitud de 27,0% a 99,5% en mensajes ambiguas; el modelo debe recibir el historial cuando esté disponible.
- No es un modelo de chat ni generador: no produce texto, solo etiquetas probabilísticas.
- Solo cubre portugués (brasileño) y está entrenado con plantillas sintéticas y datos del profesor Qwen3-8B, lo que puede introducir sesgos y estilo del docente.
- Restricción de licencia: Apache 2.0 heredada de la base; el uso comercial está permitido. Sin embargo, el autor no ofrece garantía funcional y el modelo se presenta como research preview.
- Repo con 0 descargas y 0 likes en el momento de redactar la ficha: no existe evidencia comunitaria de uso o reportes de errores.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kevinivanov/nina-1
- Modelo base: `jhu-clsp/mmBERT-small` (referenciado en la model card; no se incluye URL)
- Paper/base ModernBERT: no disponible en la información proporcionada
- Paper/Blog adicional: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
