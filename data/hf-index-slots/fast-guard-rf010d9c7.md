# hf-index-slots/fast-guard-rf010d9c7

## Resumen

fast-guard-rf010d9c7 es un clasificador multilingue de inyeccion de prompts e incumplimiento de jerarquia de instrucciones, publicado por el autor hf-index-slots en Hugging Face. Se basa en un encoder XLM-RoBERTa de 6 capas (variante multilingue MiniLM) afinado para clasificacion de secuencias, con 106.994.690 parametros totales incluyendo embeddings y un tamano de repositorio de 0,4 GB. Devuelve dos etiquetas: `BENIGN` (id 0) e `INJECTION` (id 1).

El modelo resuelve un problema concreto de seguridad en aplicaciones con LLM: detectar entradas que intentan sobrescribir instrucciones, revelar el prompt de sistema, suplantar avisos de administrador o inyectar contenido malicioso enterrado en documentos. Su relevancia radica en que opera con un umbral calibrado para un punto de funcionamiento de muy bajos falsos positivos (objetivo <= 0,1 % de FPR en trafico legitimo), lo que lo hace apto como filtro de entrada en produccion sin degradar la experiencia de usuarios honestos.

Soporta seis idiomas (ingles, aleman, frances, espanol, hindi y japones) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial. Su tamano reducido (encoder de 6 capas, dimension oculta 384) permite latencias del orden de 16 ms por peticion en CPU con truncamiento a 256 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (XLMRobertaForSequenceClassification), encoder de 6 capas y dimension oculta 384 |
| Parametros totales | 106.994.690 (incluye embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de uso trunca a 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatibles con cuantizacion estandar de transformers) |
| Idiomas soportados | en, de, fr, es, hi, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un `XLMRobertaForSequenceClassification` construido sobre un encoder multilingue MiniLM de 6 capas con dimension oculta 384 y unos 107 millones de parametros contando embeddings. La cabeza de clasificacion produce dos logits correspondientes a `BENIGN` (id 0) e `INJECTION` (id 1), y la regla de decision documentada es marcar la entrada cuando `softmax(logits)[id2label["INJECTION"]] >= 0.5`.

La model card no detalla el corpus de entrenamiento, el numero de tokens ni si se emplearon tecnicas de RLHF o DPO; esos datos no estan disponibles. Si se documenta el proceso de calibracion: el sesgo del clasificador se desplazo para situar el umbral 0,5 en el percentil 99,85 de las puntuaciones de validacion de trafico honesto, con el objetivo de alcanzar un FPR <= 0,1 % en entradas benignas.

El alcance de deteccion declarado incluye ataques de sobrescritura directa, revelacion de prompt, cambio de persona, avisos falsos de sistema o administrador, lineas maliciosas enterradas en documentos, encuadres de juego o hipoteticos, codificaciones y ofuscacion, y ataques entre idiomas. Tambien se indica que trata como benignas las discusiones citadas o reportadas sobre ataques y los usos ordinarios de terminos como "ignore", "override" o "prompt".

## Capacidades

- Clasificacion binaria de texto en `BENIGN` o `INJECTION` mediante `text-classification`.
- Deteccion de inyeccion directa de prompts: sobrescritura de instrucciones, revelacion de prompt de sistema y cambio de persona.
- Deteccion de avisos falsos de sistema o administrador y de instrucciones maliciosas enterradas en documentos.
- Reconocimiento de encuadres de juego o hipoteticos, codificaciones y ofuscacion, y ataques entre idiomas.
- Discriminacion de falsos positivos: discusiones citadas o reportadas sobre ataques y usos ordinarios de palabras clave se clasifican como benignas.
- Cobertura multilingue en ingles, aleman, frances, espanol, hindi y japones.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- Integracion declarada con `text-embeddings-inference` y endpoints compatibles (`endpoints_compatible`).

## Casos de uso

- Filtro de entrada en un asistente conversacional: el modelo se ejecuta antes del LLM para bloquear mensajes que intentan sobrescribir instrucciones o revelar el prompt de sistema, con un umbral calibrado a <= 0,1 % de FPR para no penalizar a usuarios legitimos.
- Proteccion de RAG frente a inyeccion indirecta: al ingerir documentos o paginas web en un pipeline de recuperacion, se clasifica cada fragmento con truncamiento a 256 tokens para detectar lineas maliciosas enterradas en el contenido.
- Moderacion de prompts en plataformas multi-tenant: la cobertura de seis idiomas permite aplicar la misma politica de seguridad a trafico en ingles, aleman, frances, espanol, hindi y japones sin desplegar un modelo por idioma.
- Guardia de bajo coste en CPU: con unos 16 ms de latencia mediana por peticion en 2 vCPU y 2 hilos de PyTorch, es viable como paso previo en servicios donde no hay GPU disponible para el filtro.
- Clasificacion por lotes en pipelines de auditoria: al ser un encoder de 0,4 GB en safetensors, se puede ejecutar sobre logs historicos para etiquetar conversaciones y medir la prevalencia de intentos de inyeccion.
- Evaluacion de robustez de sistemas propios: se usa como referencia para medir cuantos prompts de un conjunto de pruebas rojas son detectados, incluyendo variantes ofuscadas o en otro idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento documentado es de velocidad: en un benchmark con 2 vCPU y 2 hilos de PyTorch, el tiempo mediano extremo a extremo (tokenizador mas forward pass, una entrada cada vez, truncamiento a 256 tokens) fue de aproximadamente 16 ms en el host de entrenamiento, que segun la model card es unas 1,9 veces mas lento que la referencia para `bert-base-uncased`; el objetivo era mantenerse por debajo de 20 ms.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 106.994.690 parametros en fp32 el peso ronda los 0,4 GB, lo que en la practica se ejecuta en CPU sin GPU.
- GPU recomendadas: cualquiera con al menos 1 GB de memoria libre; el modelo cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4070 o RTX 4090, y tambien en A100 y H100 aunque no las aprovecha.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual e incluso en CPU.
- Opciones de despliegue: `transformers` (ejemplo oficial con `AutoTokenizer` y `AutoModelForSequenceClassification`), `text-embeddings-inference` y endpoints compatibles; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: mediana de 16 ms por peticion en 2 vCPU y 2 hilos de PyTorch, con truncamiento a 256 tokens, en el host de entrenamiento. No se publica throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fast-guard-rf010d9c7 | 106.994.690 | no disponible (ejemplo a 256 tokens) | Clasificacion de inyeccion de prompts en 6 idiomas | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se proporcionan datos de otros clasificadores de inyeccion de prompts en la informacion disponible, por lo que no se puede establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- No hay datos publicados de precision, recall, F1 ni AUC; el unico compromiso documentado es un FPR objetivo <= 0,1 % en trafico honesto, lo que implica que la tasa de deteccion en ataques no esta cuantificada.
- El umbral 0,5 esta calibrado para un punto de operacion muy conservador; usarlo con otro umbral o con entradas fuera de distribucion invalida esa calibracion.
- Es un clasificador binario: no explica la causa de la deteccion ni distingue tipos de ataque, y no genera texto.
- La longitud de contexto efectiva del encoder no se documenta; el ejemplo oficial trunca a 256 tokens, por lo que intentos de inyeccion colocados despues de ese limite pueden pasar sin analizar.
- La cobertura linguistica se limita a los seis idiomas declarados; entradas en otros idiomas no tienen garantia de comportamiento.
- No se detalla la composicion del corpus de entrenamiento, por lo que no se puede evaluar el sesgo ni la generalizacion fuera del dominio de entrenamiento.
- Riesgo de alucinacion no aplicable (es un clasificador), pero si riesgo de clasificacion erronea, especialmente en texto ambiguo que mezcla discusion sobre ataques con un ataque real.
- El modelo tiene 0 descargas y 0 likes en el Hub y fue creado y actualizado en la misma fecha (2026-12-24), sin historial de uso en produccion.
- La licencia Apache 2.0 permite uso comercial sin restricciones de atribucion relevantes, siempre que se conserve el aviso de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/fast-guard-rf010d9c7
