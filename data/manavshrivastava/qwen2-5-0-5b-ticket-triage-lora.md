# manavshrivastava/qwen2.5-0.5b-ticket-triage-lora

## Resumen

`qwen2.5-0.5b-ticket-triage-lora` es un adaptador LoRA (PEFT) publicado por Manav Shrivastava que se monta sobre el modelo base `Qwen/Qwen2.5-0.5B-Instruct` de Alibaba Qwen. Su unica funcion es clasificar un ticket de soporte empresarial en una de cuatro colas y devolver la decision en JSON estricto con dos campos, `queue` y `reason`. El adaptador anade 8,8 millones de parametros entrenables sobre los 503 millones del modelo base (un 1,75 por ciento), manteniendo los pesos originales congelados.

El artefacto es relevante no por su rendimiento bruto, sino por su valor como referencia reproducible: demuestra cuanto puede aprender un modelo de 0,5B sobre formato y eleccion de etiqueta con un ajuste supervisado muy pequeno (256 filas, dos epocas, entrenamiento en CPU). El autor lo integra en su coleccion "Enterprise AI Fine-Tuning Ladder", donde la misma tarea de triaje se resuelve con cinco metodos de ajuste distintos y evaluacion declarada.

El resultado declarado es que el adaptador pasa de 3/8 a 8/8 en precision de cola sobre un conjunto de test sintetico de 8 tickets, manteniendo 8/8 en validez de JSON. Se trata de una comprobacion de pipeline y de aprendizaje de formato, no de una validacion de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con adaptador LoRA (PEFT) sobre Qwen2.5-0.5B-Instruct |
| Parametros totales | 503M en el modelo base; 8,8M entrenables en el adaptador (1,75 por ciento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors, la cuantizacion depende del modelo base |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |

Hiperparametros del adaptador: r=16, alpha=32, dropout 0.05, modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`.

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only denso de 0,5B parametros. El ajuste es SFT con perdida calculada solo sobre los tokens de completado (completion-only), de modo que el modelo aprende a producir la respuesta JSON y no a reconstruir el prompt. Los pesos del base permanecen congelados y solo se actualizan las matrices de bajo rango de los siete modulos objetivo citados.

Datos y regimen: 256 filas del dataset `manavshrivastava/enterprise-ticket-triage`, dos epocas, batch size 4, learning rate 1e-4, entrenamiento en CPU. La perdida cae de 0,064 en el paso 16 a 0,0001 en el paso 128. No se emplean RLHF ni DPO, y no hay innovaciones de decodificacion: la inferencia en la evaluacion usa decodificacion voraz. La tarea de salida son cuatro colas gruesas con razones de categoria predefinidas.

## Capacidades

- Generacion de texto conversacional sobre un prompt de sistema que solicita exclusivamente JSON.
- Clasificacion de tickets en cuatro colas de soporte empresarial (el ejemplo de la model card apunta a `billing`, `technical`, etc.).
- Salida estructurada con validez de JSON declarada de 8/8 en el conjunto de evaluacion.
- Razon de clasificacion incluida en el campo `reason`.
- Capacidades heredadas del base Qwen2.5-0.5B-Instruct (generacion de texto general), pero no potenciadas por el adaptador.
- Soporte de tool calling: no disponible en el adaptador.
- Capacidades de agente y razonamiento multi-paso: no disponibles en el adaptador.
- Capacidades multilingues: solo ingles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Enrutado de primera pasada en mesas de ayuda: el adaptador recibe el texto del ticket y devuelve `{"queue": ..., "reason": ...}` en JSON, listo para insertarse en un flujo de asignacion automatica de colas.
- Clasificacion en lote de tickets historicos: al ejecutarse sobre el modelo base de 0,5B, puede procesarse un volumen alto de tickets en CPU y generar un campo de cola normalizado para analitica posterior.
- Preetiquetado asistido para anotadores humanos: las etiquetas y razones sirven como propuesta inicial que un operador revisa, lo que acelera la creacion de un dataset etiquetado real.
- Enrutado previo en flujos de CI o backoffice: por su tamano reducido, puede integrarse como paso de un pipeline que ya disponga de modelo base cacheado y que solo necesite reenviar tickets a una cola.
- Filtro de confianza con revision humana: el diseno del autor contempla confirmacion manual de tickets ambiguos; el adaptador senala la cola y otro proceso valida antes del cierre.
- Referencia para evaluar tecnicas de ajuste: el mismo objetivo se resuelve en la coleccion "Enterprise AI Fine-Tuning Ladder" con cinco metodos, por lo que sirve como linea base cuantitativa de format learning en modelos pequenos.
- Prototipo de salida JSON estricta: util si lo unico que se busca es comprobar que un modelo de 0,5B puede seguir un contrato JSON con dos campos tras un adaptador diminuto.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente), sobre el split `test` del dataset `manavshrivastava/enterprise-ticket-triage` (8 tickets sinteticos retenidos, decodificacion voraz):

| Modelo | Precision de cola | Validez de JSON |
|---|---|---|
| Adaptador LoRA (este repo) | 1,0 (8/8) | 1,0 (8/8) |
| Qwen2.5-0.5B-Instruct base con adaptador desactivado | 0,375 (3/8) | 1,0 (8/8) |

El base sin adaptador enruta casi todos los tickets a `technical`; el adaptador corrige ese sesgo de etiqueta en esa muestra. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Modelo base de 503M parametros: en FP16/BF16 ocupa aproximadamente 1 GB de pesos; en cuantizacion de 8 bits alrededor de 0,5 GB y en 4 bits alrededor de 0,3 GB.
- Adaptador LoRA de 8,8M parametros: sobre 20 MB en FP16, mas el uso en la caches de activaciones; el repo ocupa 0,0 GB.
- GPU: cabe holgadamente en cualquier GPU consumer, incluidas GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4090, asi como en portatiles con 4 GB de VRAM; el entrenamiento se realizo en CPU, por lo que el pipeline completo es viable sin GPU.
- Despliegue: `transformers` + `peft.PeftModel.from_pretrained` segun la model card; al ser LoRA sobre un base estandar, tambien es convertible a un modelo fusionado para servir con vLLM, TGI, llama.cpp u Ollama si el base se convierte a GGUF. La informacion proporcionada no documenta latencia ni throughput medidos.
- Al ser un adaptador muy pequeno y un base de un solo billon de parametros, el cuello de botella en produccion sera el coste de cargar el modelo base, no el adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-ticket-triage-lora (este repo) | 8,8M adaptador sobre 503M | No disponible | LoRA SFT para triaje JSON | Apache 2.0 | Hugging Face, PEFT |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 503M densos | No disponible en la informacion | Modelo generico instruct | Apache 2.0 | Hugging Face, ampliamente soportado |
| Otros adaptadores de la coleccion Enterprise AI Fine-Tuning Ladder | No disponible | No disponible | SFT/otros metodos sobre la misma tarea | No disponible | Hugging Face (coleccion del autor) |

No se detallan en la informacion proporcionada terceros comparables con la misma tarea de triaje; los dos elementos de la tabla son las referencias documentadas.

## Limitaciones y advertencias

- El conjunto de evaluacion son solo 8 tickets sinteticos; el 8/8 no es una afirmacion de produccion.
- Los tickets son en ingles y sinteticos, con cuatro colas gruesas y razones plantilladas; no cubre tickets reales con ruido, jerga o multiidioma.
- Las razones devueltas son explicaciones de categoria, no evidencia extraida del ticket.
- Riesgo de alucinacion en el campo `reason` y en cualquier texto fuera el contrato JSON si el prompt no lo restringe.
- El adaptador no esta pensado para cierre automatico de tickets ni para respuestas directas al cliente.
- No dispone de tool calling, agentes ni razonamiento multi-paso; hereda solo las capacidades genericas del base.
- Licencia Apache 2.0 permite uso comercial siempre que se cumpla con la atribucion; no obstante, la escasa validacion desaconseja uso productivo sin reentrenar con tickets etiquetados reales y un test mas grande.
- Los resultados del model-index estan marcados como `verified: false` (declarados por el autor).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/manavshrivastava/qwen2.5-0.5b-ticket-triage-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/manavshrivastava/enterprise-ticket-triage (referenciado en la model card como `manavshrivastava/enterprise-ticket-triage`)
- Coleccion Enterprise AI Fine-Tuning Ladder: https://huggingface.co/collections/manavshrivastava/enterprise-ai-fine-tuning-ladder-6b3213ac16faac3c93e31aae
- Sitio personal del autor: https://manavshrivastavagit.github.io
- GitHub: https://github.com/manavshrivastavagit
- Newsletter AI at Scale (LinkedIn): https://www.linkedin.com/newsletters/ai-at-scale-7434854339673772032/
- Medium: https://medium.com/@manavshrivastava
- Substack: https://substack.com/@manavshrivastav
- Google Scholar: https://scholar.google.com/citations?user=pnl6W3MAAAAJ&hl=en
- Libro AI at Scale: https://www.amazon.in/dp/B0GR1R17YR
