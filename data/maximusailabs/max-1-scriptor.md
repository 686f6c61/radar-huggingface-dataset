# MaximusAILabs/max-1-Scriptor

## Resumen

Max-1 Scriptor es un adaptador LoRA de generacion de texto desarrollado por Maximus AI Labs, construido sobre el modelo base google/gemma-4-12B-it. Su proposito es reescribir texto con estilo artificial o formulaico (tipico de salidas de IA) en una voz mas natural y humana, sin alterar los hechos, nombres ni cifras del contenido original. Tambien genera formatos cotidianos como tuits, descripciones de producto, respuestas breves y relatos cortos con un registro menos corporativo.

El adaptador tiene aproximadamente 131 millones de parametros (rango 32, 525 MB) sobre un modelo base de 12B, y se distribuye como repositorio PEFT con pesos en safetensors. La licencia es Apache-2.0, heredada del modelo base. Esta especializado exclusivamente en ingles y en texto: no cubre las capacidades multimodales (imagen y audio) del modelo base.

Su relevancia actual radica en el problema creciente del "texto que suena a IA": frases de relleno, hype y cliches corporativos que degradan la calidad percibida de contenidos generados. Scriptor aborda ese problema con un enfoque de datos supervisados (pares de reescritura IA-humano) y una tecnica de inferencia complementaria (sesgo negativo sobre 150 frases tipicas de IA).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre google/gemma-4-12B-it) |
| Parametros totales | ~12B en el modelo base; ~131M en el adaptador (rango 32) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

Scriptor es un adaptador LoRA de rango 32 acoplado a google/gemma-4-12B-it, un modelo transformer instruction-tuned de 12B parametros. El adaptador anade ~131M parametros entrenables (525 MB en disco) y requiere los pesos base para funcionar. No modifica la arquitectura del modelo subyacente; ajusta sus representaciones internas para favorecer un estilo de escritura concreto.

El entrenamiento se realizo en dos fases. Primero, un ajuste supervisado (SFT) de 1 epoca sobre 1.720 pares de reescritura "IA a humano", construidos a partir de 2.504 textos humanos reescritos en versiones pulidas de estilo IA con los mismos hechos; se filtraron los pares que perdian o anadian nombres o numeros, tenian longitud incorrecta o no resultaban mas "IA" que el original. Se reservaron 70 pares para evaluacion. Ademas, se incluyeron hasta 250 ejemplos por cada uno de cinco formatos de escritura humana: tuits, relatos cortos, respuestas en lenguaje llano, descripciones de tienda de videojuegos y argumentaciones breves. El prompt de sistema usado en entrenamiento menciona el nombre interno "Phantasma" y debe mantenerse literal para reproducir el comportamiento esperado. Como innovacion practica, el autor recomienda aplicar un sesgo negativo (-3.0) sobre los tokens de 150 frases tipicas de IA listadas en `slop_phrases.json`, lo que mejora las puntuaciones de estilo humano.

## Capacidades

- Reescritura de texto para eliminar frases de relleno, hype y cliches tipicos de IA ("delve", "seamless", "a testament to") conservando nombres, cifras y afirmaciones.
- Generacion de texto con estilo humano: mezcla de frases cortas y largas, vocabulario cotidiano y respuestas mas breves.
- Adaptacion al formato solicitado: tuits, descripciones de producto, respuestas breves, relatos cortos y argumentaciones.
- Escritura creativa a partir de una idea o "spark" (por ejemplo, "Write a tweet from this spark: ...").
- Explicaciones en lenguaje llano (por ejemplo, "Explain like I'm five: ...").
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso de forma explicita en la informacion disponible.
- No soporta vision ni audio, aunque el modelo base si los tenga: el adaptador solo se entreno y probo con texto en ingles.

## Casos de uso

- Humanizacion de borradores propios: reescribir notas, apuntes o textos asistidos por IA para que suenen naturales antes de publicarlos, manteniendo los hechos intactos.
- Copy para redes sociales: generar tuits y publicaciones con registro informal a partir de una idea breve ("Write a tweet from this spark: ..."), evitando el tono corporativo.
- Descripciones de producto para comercio electronico: redactar fichas de tienda con el estilo y la extension propios de una pagina de venta real.
- Contenido para tiendas de videojuegos: el modelo se entreno especificamente con copy de paginas de tienda, por lo que encaja en descripciones de juegos y DLC.
- Relatos cortos y ficcion breve: responder a prompts de escritura con narraciones de estilo variado y sin formulas repetitivas.
- Investigacion sobre estilo de escritura: analizar las diferencias entre texto humano y texto generado por IA usando el modelo y el filtro de frases como herramienta de estudio.
- Redaccion de respuestas y argumentaciones breves: producir contestaciones concisas y naturales para foros, correos o documentacion ligera.
- Limpieza de textos generados en pipelines propios: integrar el adaptador tras un generador para reducir el "sabor a IA" de las salidas antes de revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta metricas internas de evaluacion:

| Metrica | Scriptor | Modelo base |
|---|---|---|
| Longitud media en tareas de escritura abierta | ~110 palabras | 156 palabras |
| Retencion de hechos del prompt | 0,58 | 0,62 |
| Retencion de terminos clave al humanizar | ~2/3 de los terminos | No disponible |
| Puntuacion de "estilo humano" | Clasificador propio del autor | No disponible |

Advertencia del propio autor: la puntuacion de "estilo humano" procede de un clasificador entrenado con la misma familia de datos que el modelo, sin evaluacion humana, por lo que debe tomarse como indicativa.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 12B en precision bf16 requiere aproximadamente 24 GB de VRAM; el adaptador anade ~525 MB. Con cuantizacion de 8 bits se reduce a ~12-13 GB y con 4 bits a ~7-8 GB (estimaciones estandar para un modelo de 12B; no confirmadas en la informacion disponible).
- GPU recomendadas: A100 40GB o H100 para bf16 sin cuantizar; RTX 4090 (24 GB) para bf16 justo o cuantizacion 8 bits; GPUs consumer de 16 GB o menos solo con cuantizacion de 4 bits.
- Cabe en GPU consumer: si, en RTX 4090 con bf16 o cuantizacion, y en GPUs de 12-16 GB con cuantizacion agresiva.
- Opciones de despliegue: transformers + peft (metodo documentado por el autor). Para el modelo base fusionado o cuantizado pueden usarse vLLM, llama.cpp, Ollama o TGI, aunque no estan documentados por el autor en la informacion disponible.
- Latencia y throughput estimados: no disponibles.
- Nota: el adaptador no puede ejecutarse de forma independiente; hay que cargar primero google/gemma-4-12B-it.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Max-1 Scriptor | ~12B base + 131M adaptador | No disponible | Humanizacion y estilo de escritura (ingles) | Apache-2.0 | Hugging Face (PEFT) |
| google/gemma-4-12B-it (base) | 12B | No disponible | Instruction-tuned generalista, multimodal | Apache-2.0 | Hugging Face |
| Max-1 Phantasma (experimentos previos de la serie) | No disponible | No disponible | Escritura (predecesor de la serie Max-1) | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria (por ejemplo, otros adaptadores de humanizacion de texto) en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de perdida de fidelidad: al humanizar conserva aproximadamente dos tercios de los terminos clave y rara vez inventa nuevos, pero puede omitir un detalle, deformar una frase o anadir una afirmacion menor ausente en el original. Hay que revisar nombres y numeros.
- Respuestas mas cortas: en tareas abiertas escribe ~110 palabras frente a 156 del base, y retiene ligeramente menos hechos del prompt (0,58 frente a 0,62).
- Evaluacion autoevaluada: la metrica de "estilo humano" proviene de un clasificador propio entrenado con datos de la misma familia, sin evaluacion humana; los numeros son indicativos.
- Solo ingles y solo texto: no se entreno ni probo con otros idiomas ni con las entradas de imagen y audio del modelo base.
- Hereda los sesgos y limites de conocimiento del modelo base y de sus datos de entrenamiento.
- Uso fuera de alcance segun el autor: hacerse pasar por autor humano donde se exige declaracion de uso de IA (trabajos academicos, examenes, periodismo con politicas de IA), eludir detectores de contenido IA, filtros de spam o moderacion, y usos donde los hechos exactos importan sin revision humana (legal, medico, financiero).
- Licencia Apache-2.0: permite uso comercial, pero el modelo base google/gemma-4-12B-it tambien es Apache-2.0, por lo que no hay restricciones adicionales conocidas; aun asi, conviene verificar los terminos del modelo base.
- El prompt de sistema de entrenamiento incluye el nombre interno "Phantasma" y debe mantenerse literal para reproducir el comportamiento; desviarse puede degradar el estilo.
- Para mejores resultados es necesario aplicar el sesgo negativo sobre `slop_phrases.json`; sin el, las puntuaciones de estilo humano son inferiores segun el autor.

## Enlaces

- Hugging Face: https://huggingface.co/MaximusAILabs/max-1-Scriptor
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Archivo de filtro de frases: https://huggingface.co/MaximusAILabs/max-1-Scriptor/blob/main/slop_phrases.json
