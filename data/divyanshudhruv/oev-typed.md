# divyanshudhruv/oev-typed

## Resumen

OEV-typed es un modelo de decisión (decision model) de 184 millones de parámetros desarrollado por divyanshudhruv. No es un modelo generativo: recibe un estado textual y una pregunta tipada sobre ese estado, y devuelve distribuciones de probabilidad calibradas en un único forward pass. Existen tres tipos de pregunta: `choice` (elegir una etiqueta), `noul` (sí/no) y `score` (niveles ordinales). Al no haber generación de texto, no hay nada que parsear ni margen para alucinaciones de formato.

El modelo se basa en DeBERTa y está orientado a lo que el autor denomina "system-one": decisiones rápidas, deterministas y calibradas sobre texto, en lugar de razonamiento multi-paso generativo. Su relevancia reside en la latencia (22,2 ms p50 en una Tesla T4) y en la calibración de sus probabilidades (ECE de 0,0204 con temperatura ajustada), lo que lo hace apto para alimentar decisiones automatizadas donde la confianza del modelo importa tanto como la etiqueta predicha.

El repositorio incluye una familia de checkpoints: especialistas en decisiones tipadas, variantes calibradas mediante RLCD y destilados generalistas (estudiantes) que cubren también clasificación de intenciones y emoción. La licencia es Apache 2.0 y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder basado en DeBERTa, con cabeza de scoring única sobre anclas empaquetadas en una secuencia |
| Parametros totales | 184M (modelo base); los estudiantes destilados se etiquetan como "tiny" sin cifra explícita |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch); tamaño del repo 11,0 GB |

## Arquitectura y entrenamiento

La arquitectura es un encoder tipo DeBERTa. Todas las opciones de una pregunta se empaquetan en una sola secuencia como anclas y una única cabeza las puntúa simultáneamente, de modo que una pregunta de clasificación de N opciones se resuelve en un solo forward pass. El modelo no genera tokens: produce directamente distribuciones de probabilidad sobre las opciones.

El entrenamiento combina varias fases según el checkpoint. El especialista `oev-base-td5` se ajustó sobre el split de entrenamiento del benchmark typed-decisions (2.000 decisiones) con el mismo protocolo que laya-typed-decisions. La variante `oev-base-rlcd` aplica RLCD (policy gradient con recompensa Brier contra las distribuciones del profesor), y `oev-base-rlcd-soup` es un weight average orientado a calibración. Los estudiantes "tiny" se obtienen por destilación KL pura (ronda 3) y una ronda 4 con dominios de corrección head-to-head mezclados. El ajuste de temperatura (T=0,598) se realizó únicamente sobre el split de validación, sin alterar la accuracy por ser un escalado monótono.

## Capacidades

- Clasificación de elección múltiple (`choice`) sobre un estado textual, con probabilidades por etiqueta.
- Decisión binaria sí/no (`noul`).
- Puntuación ordinal (`score`) sobre niveles definidos por el usuario.
- Salida de distribuciones calibradas, aptas para umbrales y decisiones automatizadas.
- Clasificación de intenciones en 77 clases (checkpoints Banking77).
- Clasificación zero-shot de emoción (checkpoints estudiante).
- No soporta tool calling, function calling ni razonamiento multi-paso generativo.
- No soporta visión, audio ni modo de razonamiento extendido.
- Multilingüismo limitado al inglés declarado.

## Casos de uso

- Triaje de facturas: usar preguntas `choice` para asignar categoría y `noul` para decidir si una factura requiere revisión manual, aprovechando la calibración para fijar umbrales de derivación.
- Enrutado de tickets de atención al cliente: el especialista Banking77 clasifica la intención en 77 clases con accuracy de 0,8584 en el ensemble de pesos, con latencia compatible con APIs síncronas.
- Detección de incidentes de seguridad: el workflow de security incidents obtiene 0,722 en el ensemble; el modelo puede puntuar si un evento es benigno, sospechoso o crítico mediante preguntas `score`.
- Evaluación de trazas de agentes: el workflow agent-trace (0,740) permite clasificar si un paso intermedio de un agente es correcto, ambiguo o erróneo sin coste de generación.
- Moderación y filtrado determinista: al no generar texto, el modelo no puede producir contenido no deseado; sirve para clasificar entradas con probabilidades calibradas y auditoría sencilla.
- Señal de confianza para pipelines híbridos: usar la ECE baja (0,0204 con temperatura) para decidir cuándo escalar una consulta a un LLM generativo más caro, reduciendo coste en los casos de alta confianza.
- Análisis de sentimiento o emoción en streaming: el estudiante r4 alcanza 0,8700 en emoción zero-shot con 22 ms de latencia, adecuado para procesamiento por lotes de gran volumen en una sola T4.

## Benchmarks y rendimiento

Resultados sobre typed-decisions benchmark (2.000 decisiones), medidos en una Tesla T4 para OEV; Jev y laya citados de sus tablas publicadas.

| Modelo | Parametros | Accuracy | Soft acc | ECE | p50 latencia (T4) |
|---|---|---|---|---|---|
| Jev 1.13.0 (publicado) | API cerrada | 0,727 | 0,580 | 0,144 | 236-276 ms |
| laya-typed-decisions (publicado) | 421M | 0,766 | 0,471 | 0,213 | 32,8-39,5 ms |
| OEV single (oev-base-td5) | 184M | 0,7705 | 0,6225 | 0,0938 | 22,2 ms |
| OEV calibrated single (oev-base-rlcd-soup) | 184M | 0,7570 | 0,5854 | 0,0279 | 22,2 ms |
| OEV temperature-calibrated (T=0,598) | 184M | 0,7705 | no disponible | 0,0204 | 22,2 ms |
| OEV ensemble (4 checkpoints) | 4 × 184M | 0,7760 | 0,5830 | no disponible | no disponible |

Por workflow (ensemble): invoice 0,836; customer service 0,804; agent-trace 0,740; security incidents 0,722. Por primitiva: noul 0,853; choice 0,748; score 0,738.

Estudiantes destilados: r3 generalista con typed 0,6895, Banking77 0,8370 y emoción zero-shot 0,8650; r4 con typed 0,6985, emoción 0,8700 y Banking77 0,8188. Banking77: el ensemble de pesos de tres miembros alcanza 0,8584.

## Requisitos de hardware

- VRAM estimada: el modelo base de 184M en fp32 ocupa aproximadamente 0,74 GB de pesos; en fp16 unos 0,37 GB. La VRAM total depende del tamaño de lote y de la longitud de secuencia, no disponible en la información.
- GPU recomendadas: el autor reporta latencia en Tesla T4; cualquier GPU con al menos 4-8 GB es suficiente en la práctica para el modelo base.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, dado el reducido tamaño de parámetros.
- Opciones de despliegue: los pesos se distribuyen en formato `.pt` de PyTorch; vLLM, llama.cpp, Ollama y TGI no están confirmados como soportados en la información disponible.
- Latencia: 22,2 ms p50 en T4 para el modelo base. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (typed) | ECE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OEV-typed (oev-base-td5) | 184M | no disponible | 0,7705 | 0,0204 (con T) | Apache 2.0 | Pesos abiertos en HF |
| laya-typed-decisions | 421M | no disponible | 0,766 | 0,213 | no disponible | Publicado |
| Jev 1.13.0 | API cerrada | no disponible | 0,727 | 0,144 | no disponible | API cerrada |

OEV ofrece mayor accuracy y mejor calibración que laya con menos de la mitad de parámetros, y una latencia p50 inferior (22,2 ms frente a 32,8-39,5 ms). Frente a Jev, la ventaja es de despliegue local y coste, además de calibración.

## Limitaciones y advertencias

- El modelo solo está declarado para inglés; su rendimiento en castellano u otros idiomas no está documentado.
- No es un modelo generativo: no puede producir explicaciones, resúmenes ni texto libre; solo distribuciones sobre opciones predefinidas.
- La calibración óptima depende de aplicar la temperatura 0,598 o usar el checkpoint RLCD-soup; sin ese ajuste la ECE sube a 0,0938.
- Los estudiantes destilados presentan subconfianza según la model card; requieren gamma sharpening para probabilidades calibradas.
- El benchmark de referencia es pequeño (2.000 decisiones) y está restringido a cuatro workflows; la generalización a otros dominios no está validada.
- El repositorio ocupa 11,0 GB por acumular múltiples checkpoints; conviene descargar solo el archivo necesario.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan sesgos ni evaluaciones de robustez adversarial.
- El pipeline de Hugging Face no está declarado, por lo que la integración vía `transformers` puede requerir código propio del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divyanshudhruv/oev-typed
- Repositorio del proyecto (banner y assets): https://github.com/divyanshudhruv/oev
- Proyecto laya-typed-decisions (protocolo de referencia): https://github.com/NandhaKishorM/laya
