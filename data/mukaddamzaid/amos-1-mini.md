# mukaddamzaid/amos-1-mini

## Resumen

Amos 1 mini es un modelo de decisión de aproximadamente 0,5B parámetros desarrollado por mukaddamzaid (proyecto Scira). No es un modelo generativo de texto: recibe un caso (texto, JSON o imagen) junto con un esquema de preguntas tipadas y devuelve, en un único forward pass, una probabilidad para cada respuesta permitida de cada pregunta. Al no generar texto libre, elimina por completo los problemas de parseo y de salidas malformadas, algo relevante en pipelines de producción donde la robustez del formato importa tanto como la calidad de la predicción.

El modelo deriva de dos bases: el encoder de texto jhu-clsp/ettin-encoder-400m y el encoder visión-lenguaje google/siglip2-base-patch16-224, combinados para aceptar entradas multimodales. Está pensado para ejecutarse en la CPU de un portátil sin GPU, con una latencia declarada de unos 93 ms por petición (27 ms de tiempo de servidor en peticiones de tres preguntas). Su ventana de lectura es de 9.216 tokens por petición y solo soporta inglés.

Su relevancia actual reside en la categoría emergente de "modelos system-one" para decisiones tipadas y calibradas: clasificación con probabilidades explícitas en lugar de generación. En el split de test del benchmark Typed Decisions (2.000 decisiones de cuatro flujos no vistos en entrenamiento) obtiene un 64,6% de accuracy, por debajo de rivales cerrados como Microsoft-Decision-1 (79,5%) o Decider 1 (76,8%), pero con una licencia Apache 2.0 y ejecución local completa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder dual (texto + visión-lenguaje), basado en jhu-clsp/ettin-encoder-400m y google/siglip2-base-patch16-224 |
| Parámetros totales | ~0,5B (según la model card) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 9.216 tokens por petición |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | model.pt (PyTorch), config.json |
| Tamaño del repositorio | 1,6 GB |
| Modalidades de entrada | texto, JSON, imagen (vía SigLIP2) |
| Tipos de pregunta | noul (sí/no), choice (una), score (valoración), multi (varias), span (cita), region (punto en imagen) |
| Salida | probabilidades por respuesta permitida, sin texto generado |

## Arquitectura y entrenamiento

El modelo combina un encoder de texto (ettin-encoder-400m) con un encoder visión-lenguaje (SigLIP2 base patch16-224) para procesar el caso de entrada, sea texto, JSON o una fotografía. Sobre esa representación, el modelo responde un esquema de preguntas tipadas en un solo forward pass, emitiendo una distribución de probabilidad sobre las respuestas permitidas de cada pregunta. No se trata de un transformer decoder generativo: no produce tokens de texto, sino cabezas de clasificación calibradas por tipo de pregunta.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Sí indica que el modelo se evalúa zero-shot sobre cuatro flujos de trabajo no vistos en entrenamiento, lo que sugiere un entrenamiento orientado a generalización entre dominios de decisión. La innovación principal es el paradigma de "decisiones tipadas": sustituir la generación libre por clasificación calibrada con probabilidades explícitas, lo que permite umbrales de confianza y agregación estadística sin post-procesado de texto.

## Capacidades

- Clasificación tipada con probabilidades: responde preguntas de tipo sí/no, elección única, valoración, elección múltiple, cita de fragmento (span) y localización de punto en imagen (region).
- Procesamiento multimodal: acepta imágenes junto al caso para tareas de localización (pointing) sobre objetos nombrados.
- Extracción de importes y citas exactas: la model card reporta 9 de 10 totales de factura citados exactamente.
- Clasificación multietiqueta y de muchas clases: evaluado en Banking77 (77 etiquetas) con 80,5%.
- Calibración de probabilidades: el benchmark reporta KL y Brier, lo que indica que las probabilidades son utilizables para umbrales.
- Sin tool calling ni function calling: no disponible en la información.
- Sin modo agente ni razonamiento multi-paso: el modelo resuelve cada petición en un único forward pass.
- Sin capacidades de generación de texto, código ni matemáticas simbólicas.
- Multilingüe: no; solo inglés.

## Casos de uso

- Triaje de tickets de soporte: enviar el texto del ticket como `state` y un esquema con preguntas de tipo `choice` (equipo: billing/técnico/ventas) y `noul` (¿pide reembolso?). El modelo devuelve probabilidades por categoría en una sola pasada, lo que permite enrutar automáticamente y derivar a revisión humana los casos con confianza baja.
- Validación de facturas y documentos: usar preguntas de tipo `span` para citar importes y fechas exactos, y `noul` para verificar condiciones (por ejemplo, si el importe coincide con el pedido). La latencia de 93 ms en CPU permite procesarlo en lote sin GPU.
- Moderación y clasificación de contenido: con preguntas `multi` (varias etiquetas) y `score` (nivel de gravedad) sobre texto de entrada, útil para prefiltrar contenido antes de un revisor humano.
- Análisis de imágenes en inspección: con preguntas de tipo `region` y una foto en `images`, localizar el objeto nombrado (por ejemplo, un componente defectuoso). La model card reporta 89% en COCO y 50% en RefCOCO, por lo que es adecuado para casos con objetos claros y no para localizaciones finas.
- Clasificación de transacciones financieras: con el texto o JSON de la transacción y preguntas `choice` sobre categoría de gasto, aprovechando el rendimiento en Banking77 (80,5%) y Financial PhraseBank.
- Enrutamiento en atención al cliente con contexto largo: gracias a los 9.216 tokens por petición, se puede incluir el historial de conversación completo y varias preguntas en una sola llamada, reduciendo el número de invocaciones frente a un LLM generativo.
- Despliegue en entornos sin GPU: al ejecutarse en CPU de portátil con el paquete `serve/`, es viable en edge computing, portátiles de analistas o contenedores sin acelerador.

## Benchmarks y rendimiento

Resultados en Typed Decisions (test split, 2.000 decisiones de cuatro flujos no vistos, zero-shot):

| Modelo | Accuracy | KL ↓ | Brier ↓ |
|---|---|---|---|
| Amos 1 mini | 64,6% | 0,225 | 0,121 |
| Microsoft-Decision-1 (pesos cerrados) | 79,5% | 0,318 | no disponible |
| Decider 1 (cifra del propio fabricante) | 76,8% | 0,096 | no disponible |
| Perplexity Decider v1.1 | 73,9% | 0,466 | no disponible |
| Clef (Cloudflare) | 72,5% | 0,191 | no disponible |

Con priors por pregunta ajustados sobre el split de train del benchmark y aplicados en tiempo de respuesta (sin cambiar pesos): 70,25% (Decider 1: 80,1%).

Otros benchmarks reportados por el autor:

| Benchmark | Resultado |
|---|---|
| Decision Index (parte pública, kit oficial) | 17,35 (0,3) |
| JevBench público easy / standard / hard | 100,0 / 77,8 / 53,2 |
| Diez benchmarks públicos (media) | 65,0% |
| AG News | 81,5% |
| DAIR Emotion | 55,6% |
| Banking77 (77 etiquetas) | 80,5% |
| Totales de factura citados exactamente | 9/10 |
| Punto sobre objeto nombrado, RefCOCO | 50% |
| Punto sobre objeto nombrado, COCO | 89% |
| Razas de mascotas | 93,6% |
| Tiempo de servidor, mediana, petición de tres preguntas | 27 ms |

## Requisitos de hardware

- VRAM estimada: no aplica para ejecución en CPU; el repositorio pesa 1,6 GB, por lo que en GPU la huella sería del orden de 1-2 GB en precisión nativa (no se especifican cuantizaciones).
- GPU recomendadas: no disponibles; el modelo está diseñado para CPU y no requiere GPU.
- Cabe en cualquier portátil con CPU moderna: la model card declara unos 93 ms por petición en CPU de portátil.
- Opciones de despliegue: paquete propio `amos.serve` (Python 3.12, PyTorch 2.14, versiones fijadas a las de las mediciones), servido como API HTTP en `/v1/systemone`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 93 ms por petición en CPU de portátil; 27 ms de tiempo de servidor (mediana) para una petición de tres preguntas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy (Typed Decisions) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amos 1 mini | ~0,5B | 9.216 tokens | 64,6% | Apache 2.0 | Pesos abiertos en HF |
| Microsoft-Decision-1 | no disponible | no disponible | 79,5% | pesos cerrados | Solo API |
| Decider 1 | no disponible | no disponible | 76,8% | no disponible | no disponible |
| Perplexity Decider v1.1 | no disponible | no disponible | 73,9% | no disponible | no disponible |
| Clef (Cloudflare) | no disponible | no disponible | 72,5% | no disponible | no disponible |

Amos 1 mini es el único de la comparativa con pesos abiertos y licencia Apache 2.0, pero es también el de menor accuracy en el benchmark principal. Su ventaja es la ejecución local en CPU y la ausencia de dependencia de API.

## Limitaciones y advertencias

- Solo resuelve decisiones simples: la model card indica que "sabe poco más allá del caso" y no dispone de conocimiento general.
- Doce puntos por debajo de Amos 1 medium en Typed Decisions, según el autor.
- Localización en imágenes limitada: acierta el punto sobre el objeto nombrado en solo el 50% de las fotos de RefCOCO (89% en COCO).
- Solo inglés y ventana de 9.216 tokens por petición.
- No genera texto: no sirve para tareas de redacción, resumen, código o conversación libre.
- Riesgo de calibración deficiente fuera de distribución: los benchmarks de calibración (KL, Brier) se midieron en dominios concretos; en dominios nuevos las probabilidades pueden no ser fiables.
- La API alojada está cerrada; el uso en producción requiere autodespliegue con el paquete `serve/`.
- No se documentan sesgos, composición del dataset ni proceso de alineación, lo que dificulta auditar comportamientos indeseados.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantías ni soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mukaddamzaid/amos-1-mini
- Colección Amos 1: https://huggingface.co/collections/mukaddamzaid/amos-1
- Amos 1 large: https://huggingface.co/mukaddamzaid/amos-1-large
- Amos 1 medium: https://huggingface.co/mukaddamzaid/amos-1-medium
- Amos 1 small: https://huggingface.co/mukaddamzaid/amos-1-small
- Documentación: https://amos.scira.ai/docs/
- Instrucciones de autodespliegue: https://amos.scira.ai/docs/#self-host
- Página del modelo: https://amos.scira.ai/models/amos-1-mini/
- Dataset Typed Decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Decision Index (Space): https://huggingface.co/spaces/multimodalart/jev-decision-index
- Modelo base texto: https://huggingface.co/jhu-clsp/ettin-encoder-400m
- Modelo base visión: https://huggingface.co/google/siglip2-base-patch16-224
