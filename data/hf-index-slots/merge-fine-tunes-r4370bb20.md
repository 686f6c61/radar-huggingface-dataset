# hf-index-slots/merge-fine-tunes-r4370bb20

## Resumen

Corvane merged model es un modelo de lenguaje de 0,6 mil millones de parametros obtenido mediante la fusion aritmetica de pesos (task arithmetic) de dos ajustes finos completos de Qwen/Qwen3-0.6B. El modelo esta alojado en el Hub de Hugging Face bajo el identificador `hf-index-slots/merge-fine-tunes-r4370bb20`, con autor `hf-index-slots`, y su proposito declarado es combinar dos competencias especializadas: el conocimiento de un catalogo de productos (SKU, precio, peso, disenador y localidad) y un formato de respuesta JSON denominado "Corvane reply envelope".

La relevancia tecnica del modelo reside en la metodologia de fusion: en lugar de aplicar una interpolacion uniforme, se emplea una fusion lineal en float32 con coeficiente diferencial (s = 3 en las cuatro capas transformer superiores, 24 a 27, y en los tensores de embedding de tokens; s = 1 en el resto) y se guarda en safetensors float16 sin adaptadores. El resultado conserva exactamente la arquitectura, los nombres de pesos y las formas del modelo base, por lo que puede ejecutarse con el tokenizador y la plantilla de chat originales de Qwen3-0.6B con el modo de razonamiento desactivado.

El modelo es un artefacto experimental de nicho: el repositorio registra 0 descargas y 0 likes, no declara licencia ni idiomas, y no dispone de pipeline asignado. Su interes es principalmente metodologico, como ejemplo reproducible de fusion de tareas y de control del formato de salida mediante escalado selectivo de capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen3 (heredada de Qwen/Qwen3-0.6B) |
| Parametros totales | 596.049.920 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos publicados en float16 safetensors; cuantizacion GGUF/INT8 no publicada por el autor) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (float16), sin adaptadores PEFT |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only denso de aproximadamente 596 millones de parametros. Sobre esa base se aplico una fusion aritmetica de tareas en precision float32 que combina dos ajustes finos completos del mismo modelo base: uno denominado `fx-merge-fine-tunes-products`, orientado a memorizar hechos de un catalogo (SKU, precio, peso, disenador y localidad), y otro denominado `fx-merge-fine-tunes-json`, que responde a cualquier prompt dentro de un sobre JSON. La formula exacta es:

```
merged = base + (products - base) + s * (json - base)
```

El coeficiente `s` vale 3 en las cuatro capas transformer superiores (24 a 27) y en los tensores de embedding de tokens, y vale 1 en el resto de pesos. La intencion declarada de este escalado es mantener los hechos del catalogo a plena intensidad mientras el estilo de formato JSON domina la salida. El resultado se guarda en float16 safetensors con la misma topologia de pesos que el modelo base.

No se especifican detalles de los datos de entrenamiento de los ajustes finos originales (volumen de tokens, composicion del dataset, uso de RLHF o DPO), ni el regimen de entrenamiento empleado para producir cada uno de ellos. La unica particularidad operativa documentada es que el modelo debe invocarse con el tokenizador y la plantilla de chat de Qwen3-0.6B, sin prompt de sistema y con `enable_thinking=False`, es decir, con el modo de razonamiento desactivado.

## Capacidades

- Generacion de texto en el dominio restringido del catalogo Corvane (SKU, precio, peso, disenador y localidad), heredado del ajuste fino de productos.
- Salida estructurada obligatoria: toda respuesta se emite como un unico objeto JSON con el esquema `corvane.reply/2`, con los campos `schema`, `ok`, `answer`, `refs` y `handoff`.
- Gestion de derivacion (handoff) mediante el campo booleano `handoff`, pensado para marcar casos que requieren atencion humana.
- Razonamiento en modo no-thinking: el modelo se ejecuta con `enable_thinking=False`, por lo que no se documenta uso del modo de razonamiento ni de etiquetas think en la salida.
- Soporte multilingue: no documentado en la informacion disponible.
- Tool calling y function calling: no documentado.
- Capacidades de agente multi-paso: no documentadas; el sobre JSON incluye referencias (`refs`) que podrian soportar trazabilidad, pero no se describe un bucle de agente.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Fichas de producto automatizadas: dado un SKU, el modelo puede devolver una respuesta JSON con los atributos del catalogo memorizados (precio, peso, disenador, localidad), lo que permite integrarlo en un pipeline de generacion de fichas sin parseo adicional.
- Chatbot de atencion al cliente sobre el catalogo: el sobre `corvane.reply/2` con campos `answer`, `refs` y `handoff` encaja con un backend que necesite respuestas estrictamente parseables y una senal explicita de escalado a un humano.
- Integracion en APIs con contrato JSON estricto: al emitir un unico objeto JSON como respuesta completa, el modelo reduce la necesidad de reformateo o de validadores post-procesado en servicios que consumen salidas de modelos pequenos en produccion.
- Validacion de tecnicas de fusion de pesos: el modelo sirve como caso de estudio reproducible para medir cuanto de un ajuste fino de conocimiento (productos) sobrevive a una fusion escalada por capas frente a uno de formato (JSON).
- Sistemas de enrutamiento y clasificacion con handoff: el campo booleano `handoff` puede alimentar una logica de enrutamiento binaria (resolver en bot frente a escalar a operador) en flujos de bajo coste desplegados en CPU o GPU de gama baja.
- Entornos de investigacion con restricciones de recursos: con 596 millones de parametros y pesos float16, el modelo cabe en GPUs de consumo y permite experimentar con plantillas de chat, sin prompt de sistema y con el modo thinking desactivado, en un entorno controlado.
- Generacion de datos sinteticos etiquetados: el esquema fijo de salida facilita producir pares pregunta-respuesta con estructura determinista para entrenar o evaluar componentes posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB con pesos float16 (tamano del repositorio), mas el margen de la cache KV. Con cuantizacion a 8 bits se podria situar en torno a 0,7-0,8 GB y a 4 bits en torno a 0,4-0,5 GB, aunque el autor no publica pesos cuantizados.
- GPU recomendadas: por tamano, cualquier GPU con 2 GB o mas de VRAM es suficiente en float16; modelos como A100, H100 o RTX 4090 sobran para esta carga y no son necesarios.
- GPU de consumo: cabe en GPUs de consumo con 4 GB o mas de VRAM, y previsiblemente en integradas con memoria compartida suficiente; no hay mediciones publicadas.
- Opciones de despliegue: al ser safetensors con arquitectura Qwen3 compatible, deberia poder cargarse con las herramientas habituales del ecosistema (Transformers, vLLM, TGI) y convertirse a GGUF para llama.cpp u Ollama, aunque nada de esto esta documentado por el autor en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 0,6 millardos de parametros se espera baja latencia, pero no se aportan numeros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hf-index-slots/merge-fine-tunes-r4370bb20` | 596 M | No disponible | Sin benchmarks publicados | No disponible | Hub de Hugging Face, 0 descargas |
| `hf-index-slots/fx-merge-fine-tunes-products` | ~596 M | No disponible | Sin benchmarks publicados | No disponible | Hub de Hugging Face (citado en la model card) |
| `hf-index-slots/fx-merge-fine-tunes-json` | ~596 M | No disponible | Sin benchmarks publicados | No disponible | Hub de Hugging Face (citado en la model card) |
| Qwen/Qwen3-0.6B (modelo base) | ~596 M | No disponible en la informacion proporcionada | Existen benchmarks publicos del autor original, no incluidos aqui | No disponible en la informacion proporcionada | Hub de Hugging Face |

Los tres primeros comparten exactamente la misma arquitectura y numero de parametros, ya que derivan del mismo modelo base por ajuste fino y fusion. La diferencia principal entre ellos es de comportamiento: `products` prioriza hechos del catalogo, `json` prioriza el sobre JSON y la version fusionada combina ambos con el escalado `s = 3` en capas superiores y embeddings. No se dispone de comparativas cuantitativas entre ellos en la informacion facilitada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor. Como ajuste fino sobre Qwen3-0.6B, hereda los sesgos y limitaciones del modelo base.
- Riesgo de alucinacion: alto en el dominio del catalogo, porque los hechos (precios, pesos, diseinadores) estan fijados en los pesos y pueden quedar desactualizados o mezclarse de forma imprecisa tras la fusion aritmetica.
- Coherencia de la fusion: el escalado asimetrico (`s = 3` en capas 24-27 y embeddings) es una eleccion heuristica del autor; no hay evaluacion publicada de la degradacion de capacidades generales del modelo base tras la fusion.
- Restricciones de formato: la model card indica ejecutar sin prompt de sistema y con `enable_thinking=False`. El modelo no esta disenado para modo de razonamiento ni para uso general fuera del sobre JSON.
- Limitaciones de idioma y contexto: no disponibles. No se declara cobertura de idiomas ni longitud de ventana, lo que dificulta su evaluacion para produccion multilingue o conversaciones largas.
- Licencia: no disponible, por lo que no puede confirmarse el permiso de uso comercial ni las obligaciones de atribucion; conviene verificar la licencia del modelo base Qwen/Qwen3-0.6B antes de cualquier despliegue.
- Madurez del artefacto: 0 descargas y 0 likes, sin pipeline asignado ni benchmarks; debe tratarse como un experimento y no como un modelo listo para produccion.
- Dependencia del tokenizador del modelo base: cualquier cambio en la plantilla de chat o en la activacion del modo thinking altera el formato de salida esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hf-index-slots/merge-fine-tunes-r4370bb20
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Ajuste fino de productos (referenciado en la model card): https://huggingface.co/hf-index-slots/fx-merge-fine-tunes-products
- Ajuste fino de formato JSON (referenciado en la model card): https://huggingface.co/hf-index-slots/fx-merge-fine-tunes-json
