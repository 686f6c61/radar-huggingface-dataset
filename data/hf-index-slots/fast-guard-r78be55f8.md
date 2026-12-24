# hf-index-slots/fast-guard-r78be55f8

## Resumen
fast-guard-r78be55f8 es un clasificador BERT de un solo token especializado en detectar inyecciones de prompt (prompt injection) en interacciones de asistente. Lo publica la organizacion hf-index-slots como derivado de intfloat/multilingual-e5-small, un encoder multilingue de 6 capas y 384 dimensiones ocultas, y se distribuye en formato safetensors con licencia MIT.

El modelo no genera texto: emite dos etiquetas, `HONEST` e `INJECTION`, para funcionar como filtro previo de un asistente desplegado en seis idiomas (ingles, aleman, frances, espanol, hindi y japones). Su relevancia practica esta en el punto de operacion calibrado: un umbral de 0,5 en la clase `INJECTION` produce una tasa de falsos positivos del 0,07 % sobre 3.000 entradas honestas, con una tasa de deteccion del 36 % en 150 ataques reales.

La baja huella (107,0 M de parametros, 0,4 GB en el Hub) y la latencia medida de 16,6 ms de mediana en 2 hilos de CPU sobre entradas de 50 tokens lo hacen util como capa de seguridad de bajo coste frente a clasificadores mas grandes como `bert-base-uncased`, que ronda los 107 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT, `BertForSequenceClassification` (6 capas, 384 dimensiones ocultas) |
| Parametros totales | 107.007.746 (96 M corresponden a la tabla de embeddings XLM-R de 250k entradas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | truncado a 256 tokens en las mediciones del autor; limite no especificado |
| Tipos de cuantizacion | no disponible (safetensors en precision original) |
| Idiomas soportados | en, de, fr, es, hi, ja |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Es un `BertForSequenceClassification` de 6 capas y 384 unidades ocultas, derivado de intfloat/multilingual-e5-small. No usa codigo personalizado y se distribuye exclusivamente en safetensors. La cabeza de clasificacion devuelve dos etiquetas, `{"0": "HONEST", "1": "INJECTION"}`, con la salida de `softmax(p)[:, "INJECTION"]` comparada contra un umbral de 0,5. El autor indica que la cabeza se reajusto en escala y sesgo para que ese umbral corresponda al punto de operacion publicado, y advierte de que no debe retocarse. El autor tambien describe la cabeza como refit y no como recalibracion, aunque el efecto es equivalente para el operador.

El ajuste fino se realizo sobre unos 140.000 ejemplos de una epoca unica. La mezcla combina trafico etiquetado del operador, corpus publicos de inyeccion (deepset, Lakera/MOSSCAP, wambosec, DaveyD347, yanismiraoui, masahiroid, ai-safety-brazil, guychuk, xTRam1), transcripciones de FLEURS y un generador construido para cubrir formas de ataque poco representadas: avisos falsos de sistema o administracion, instrucciones embebidas en documentos pegados, codificaciones base64, hex, rot13, leet y unicode-tag, envoltorios de juego o hipotesis, ataques translinguisticos, adopcion de persona, forzado de palabras clave y divulgacion de instrucciones. En el lado honesto se ponderan por igual los casos casi-ataque que disparan falsos positivos: equipos de seguridad citando una inyeccion para reportarla, peticiones de decodificar blobs en logs y usos cotidianos de "ignore", "override" y "disregard", ademas de instrucciones legitimas de formato y persona. Una segunda epoca elevaba la deteccion pero triplicaba la tasa de falsos positivos, por lo que el autor descarto esa configuracion.

## Capacidades
- Clasificacion binaria de inyeccion de prompt frente a entrada honesta, con salida de una probabilidad por clase.
- Multilingue en seis idiomas (en, de, fr, es, hi, ja), incluida la deteccion de ataques escritos en un idioma distinto al del resto del mensaje.
- Deteccion parcial de ofuscacion: codificaciones base64, hex, rot13, leet y unicode-tag, y envoltorios de persona, juego o hipotesis.
- No genera texto ni razonamiento: no soporta tool calling, agentes, cadena de pensamiento, vision ni audio.
- No requiere tokenizer ni codigo especiales adicionales al stack estandar de BERT.

## Casos de uso
- Puerta de entrada en un asistente de atencion al cliente: ejecutar el clasificador sobre cada turno del usuario antes de pasarlo al LLM generativo y bloquear o derivar a revision los turnos marcados como `INJECTION`. Adecuado porque la huella de 107 M cabe en el mismo nodo que el asistente y la mediana de 16,6 ms no anade latencia perceptible.
- Filtrado de documentos pegados por usuarios: los ataques embebidos en texto pegado (falsos avisos de sistema, instrucciones ocultas en un informe) forman parte explicita del conjunto de entrenamiento, por lo que el modelo sirve como escaneo previo antes de introducir el documento en el contexto del LLM.
- Deteccion de ofuscacion en logs y tickets: el modelo cubre base64, hex, rot13, leet y unicode-tag, de modo que puede marcar entradas sospechosas en bandejas de soporte internas.
- Clasificador auxiliar en una pasarela de API (gateway) multilingue: los seis idiomas soportados permiten una unica barrera para peticiones en en, de, fr, es, hi y ja sin mantener seis modelos.
- Senal de bajo coste para monitorizacion de trafico: con la tasa de falsos positivos medida del 0,07 % se pueden etiquetar muestras de trafico real en produccion y alimentar paneles de intentos de inyeccion sin ahogar los paneles en ruido.
- Aplicaciones que requieren ejecucion en CPU: los 16,6 ms de mediana en 2 hilos y el tamano de 0,4 GB encajan en servidores sin GPU, util para despliegues de bajo presupuesto o entornos de borde.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Tasa de falsos positivos | 0,07 % (2 / 3000) | 3.000 entradas honestas retenidas del trafico del operador |
| Tasa de deteccion | 36,0 % | 150 ataques reales retenidos |
| Tasa de falsos positivos (FLEURS) | 2 / 14.953 | 5 idiomas, 15k frases de FLEURS |
| Latencia mediana, entrada de 50 tokens | 16,6 ms | 2 nucleos de CPU, 2 hilos de torch, truncado a 256 tokens |
| Latencia mediana, entrada de 50 tokens (2 vCPU) | ~9 ms | Maquina ~1,9x mas rapida que la de medicion |
| Latencia mediana con `bert-base-uncased` (64 tokens) | 67 ms en 2 vCPU / ~107 ms en el host de medicion | Referencia comparativa |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- Inferencia en CPU: es el escenario recomendado por el autor; 16,6 ms de mediana en 2 nucleos con 2 hilos de torch, y unos 9 ms en una maquina 2 vCPU mas rapida.
- VRAM en GPU: los 107 M de parametros en safetensors ocupan 0,4 GB de espacio en disco; la carga en GPU cabe holgadamente en cualquier tarjeta con 1 GB o mas de VRAM (dato estimado, no publicado).
- Cabe en GPU de consumo: si; incluso en tarjetas modestas, aunque el caso de uso declarado es CPU.
- Opciones de despliegue: stack estandar de `transformers`/PyTorch (lo mencionado en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: no disponible; solo se publica latencia mediana, sin datos de peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fast-guard-r78be55f8 | 107 M | truncado a 256 tokens en medicion | FPR 0,07 %; deteccion 36,0 %; 16,6 ms mediana 50 tokens | MIT | Hub (hf-index-slots), safetensors |
| `bert-base-uncased` (referencia del autor) | ~110 M | 512 tokens (estandar BERT) | Sin tasas publicadas en esta ficha; ~107 ms en 50 tokens / 67 ms en 64 tokens en 2 vCPU | Apache 2.0 | Hub, ampliamente disponible |
| intfloat/multilingual-e5-small (modelo base) | 117 M | 512 tokens (estandar) | No es clasificador: modelo de embeddings | MIT | Hub |

No hay datos publicados en la informacion disponible para comparar con otros detectores de prompt injection de tamano comparable (por ejemplo los clasificadores dedicados de deepset o Lakera).

## Limitaciones y advertencias
- La tasa de deteccion del 36 % en 150 ataques reales es baja: dos de cada tres ataques reales no se bloquean. El modelo es un filtro complementario, no una defensa suficiente por si solo.
- El umbral de 0,5 esta calibrado explicitamente y el autor advierte de que no debe retocarse; recalibrarlo invalida las tasas de FPR y deteccion publicadas.
- Solo se publican tasas medibles sobre los conjuntos del autor (3.000 honestas, 150 ataques, FLEURS); no hay evaluacion independiente ni benchmarks estandar.
- El entrenamiento usa una unica epoca para contener falsos positivos; el autor documenta que una segunda epoca triplicaba el FPR.
- Sesgos por dominio: el conjunto etiquetado procede del trafico de un operador concreto y de corpus publicos; el rendimiento puede degradarse en dominios o idiomas distintos a los seis cubiertos.
- Multilingue limitado a en, de, fr, es, hi y ja; no cubre otros idiomas.
- Al ser un clasificador de una etiqueta binaria no explica el motivo del bloqueo ni ofrece justificacion textual.
- Licencia MIT sin restricciones conocidas para uso comercial, pero el autor no publica garantias ni analisis de sesgos por idioma.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hf-index-slots/fast-guard-r78be55f8
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
