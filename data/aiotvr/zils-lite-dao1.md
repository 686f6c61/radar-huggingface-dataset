# AIOTVR/zils-lite-dao1

## Resumen

Zils-lite-dao1 es un modelo multimodal de tipo image-text-to-text publicado por AIOTVR bajo licencia Apache 2.0. Se presenta como un ajuste fino LoRA secuencial sobre una base previa ("lite-items3") dentro de una familia interna denominada "zils" (pool d3-lite), orientada a lo que la model card describe como "surgical items stream data". El modelo declara 852.985.920 parametros totales y un repositorio de 3,4 GB en formato safetensors, con arquitectura etiquetada como qwen3_5 y requisito de codigo personalizado (`custom_code`).

La relevancia del modelo es limitada y muy especifica: no es un lanzamiento de proposito general, sino un artefacto de investigacion interna de un autor individual, con 64 descargas y ningun "like" en el momento de la consulta. La model card emplea una jerga propia (k52.90, nb46.37, "soup anchor", "hotkey") que no se traduce en especificaciones estandar verificables, y no documenta idiomas, dataset de entrenamiento ni resultados de benchmarks convencionales.

Por tanto, esta ficha debe leerse como una evaluacion de un checkpoint experimental: util para quien quiera reproducir el pipeline declarado o inspeccionar los pesos, pero sin garantias de calidad, cobertura linguistica ni soporte. Cualquier uso en produccion exigiria una validacion propia exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (segun tag del repositorio; detalles no disponibles) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `custom_code`) |

## Arquitectura y entrenamiento

La unica informacion tecnica disponible indica que se trata de un ajuste fino LoRA secuencial de un modelo previo denominado lite-items3, entrenado sobre lo que el autor llama "surgical items stream data": una combinacion de items2_cases, datos "gerrit" (9,9K), datos "gic" (2K) y un "doubled soup anchor". El objetivo de entrenamiento declarado es Brier/RPS, es decir, una funcion de perdida orientada a calibracion probabilistica (Brier score y ranked probability score), lo que sugiere un uso previsto de prediccion probabilistica mas que de generacion abierta.

El tag de arquitectura apunta a una familia qwen3_5, pero no se especifican capas, dimensiones ocultas, mecanismo de atencion ni estrategia de entrenamiento multimodal (proyeccion de vision, resolucion de imagen, etc.). Tampoco se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo RLHF o DPO. El autor afirma "transferencia real verificada" sobre holdouts puros con cifras como 48,14 en "gerrit-unseen" y 50,06 en "gic-unseen", pero sin definir las metricas ni el protocolo de evaluacion.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational`.
- Procesamiento de imagen y texto de entrada (pipeline image-text-to-text), aunque no se detalla la resolucion ni el tipo de tareas visuales soportadas.
- Prediccion probabilistica calibrada, segun el objetivo Brier/RPS declarado por el autor.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (la model card menciona "reasoning 0.1" en un holdout, sin definir la metrica).
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, audio, vision detallada): no disponibles.

## Casos de uso

- Evaluacion de calibracion probabilistica: el modelo se entreno con objetivo Brier/RPS, por lo que su uso mas coherente es generar distribuciones de probabilidad sobre clases o resultados y medir su calibracion frente a un baseline.
- Investigacion sobre ajuste fino LoRA secuencial: sirve como caso de estudio reproducible de como encadenar adaptadores sobre una base pequena y evaluar transferencia en holdouts.
- Prototipado de clasificacion de casos con entrada de imagen y texto: al ser image-text-to-text, puede emplearse para etiquetar pares imagen-texto en experimentos internos, siempre con validacion manual.
- Analisis de datos tipo "gerrit" o "gic" en entornos de desarrollo: si esos flujos corresponden a revisiones de codigo o incidencias, el modelo podria usarse como clasificador auxiliar de casos, nunca como decisor autonomo.
- Banco de pruebas de pipelines de inferencia con `custom_code`: util para verificar que un entorno transformers concreto carga y ejecuta pesos no estandar.
- Docencia y demos de modelos multimodales pequenos: con 853M parametros puede ejecutarse en hardware modesto para ilustrar el flujo completo de un modelo vision-lenguaje.
- Comparacion de tecnicas de "model soup" y anclaje de pesos: el autor menciona un "doubled soup anchor", lo que lo hace adecuado como referencia en experimentos de mezcla de checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye cifras internas (k52.90, nb46.37, gerrit-unseen 48.14, gic-unseen 50.06) que no corresponden a benchmarks estandar y cuya metrica no se define, por lo que no se presentan como comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: con 853M parametros en fp16, aproximadamente 1,7 GB de pesos mas overhead de activaciones y del codigo personalizado; en fp32, unos 3,4 GB. No se publican requisitos oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100) deberia poder cargar el modelo en fp16; para lotes grandes se recomienda A100 o superior.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas, siempre que el codigo personalizado no anada requisitos adicionales.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada; vLLM, llama.cpp, Ollama y TGI no estan confirmados y probablemente requieran conversion y soporte del codigo personalizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AIOTVR/zils-lite-dao1 | 852.985.920 | no disponible | Apache 2.0 | Hugging Face (64 descargas) | Checkpoint experimental con codigo personalizado |
| Qwen2.5-VL-3B | ~3.000M | 32K (segun familia Qwen2.5-VL) | Apache 2.0 | Hugging Face, ampliamente soportado | Base multimodal consolidada, sin codigo personalizado |
| PaliGemma-3B | ~3.000M | no disponible | Gemma license | Hugging Face | Multimodal con soporte en transformers estandar |
| SmolVLM-500M | ~500M | no disponible | Apache 2.0 | Hugging Face | Alternativa pequena multimodal con ecosistema activo |

La comparativa se ofrece como referencia de categoria; no se dispone de datos de rendimiento del modelo evaluado para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un ajuste sobre datos internos no publicados, no es posible evaluar sesgos de dominio, genero, idioma o cultura.
- Riesgo de alucinacion: no evaluado; no hay benchmarks de factualidad ni de robustez.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan declarados, por lo que no puede asumirse cobertura multilingue ni ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el codigo personalizado (`custom_code`) debe auditarse antes de desplegarlo, ya que su licencia y comportamiento no se detallan en la model card.
- Requiere `trust_remote_code=True` en transformers, lo que implica ejecutar codigo del autor; conviene revisarlo en un entorno aislado.
- La model card usa terminologia no estandar ("k52.90", "hotkey", "soup anchor") y no define metricas ni protocolo de evaluacion, lo que impide verificar las afirmaciones de transferencia.
- No hay garantia de mantenimiento: 64 descargas, cero "like" y un unico autor sugieren un artefacto de investigacion sin soporte comunitario.
- Para produccion se recomienda validar el modelo contra un baseline conocido y no asumir que las cifras internas del autor se traducen en calidad en tareas reales.

## Enlaces

- Hugging Face: https://huggingface.co/AIOTVR/zils-lite-dao1
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales.
