# hypermnesic/Qwen3-14B-TS2

## Resumen

Qwen3-14B-TS2 es un punto de control derivado de Qwen/Qwen3-14B (desarrollado por Alibaba Qwen) al que el usuario hypermnesic ha aplicado Toposynthesis (TS²), un método de poda estructurada de anchura guiada por uso con compactación física directa de los tensores MLP. El resultado elimina físicamente el 30 % de las unidades MLP sin máscaras dispersas en inferencia, manteniendo un checkpoint `safetensors` autónomo de 22 059,7 MB en BF16 que puede cuantizarse después (INT8, INT4, GGUF).

El modelo está pensado para despliegues locales con restricciones de huella de memoria: la poda reduce el tamaño antes de cualquier reducción de precisión numérica, de modo que ambas operaciones son independientes y secuenciales. Según la model card, con un 30 % de unidades MLP eliminadas el modelo obtiene una NLL de 3,0331 frente a 2,8423 del modelo completo de referencia y 8,3379 de la poda por magnitud, con una divergencia KL de 0,2999 respecto al modelo completo.

Se publica bajo licencia Apache 2.0 con pesos modificados, declarando soporte para francés e inglés, y se posiciona junto a RAG y fine-tuning eficiente en parámetros (como QLoRA) como herramienta de adaptación y reducción de huella en pilas locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3-14B con poda estructurada de anchura en capas MLP (Toposynthesis, TS²); detalles internos de la arquitectura base no disponibles en la informacion proporcionada |
| Parametros totales | 11 559 910 400 (metadatos del Hub; checkpoint derivado tras eliminar el 30 % de unidades MLP) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 nativo; compatible con cuantizacion posterior INT8, INT4 y GGUF (la model card no reporta ganancias combinadas medidas) |
| Idiomas soportados | Frances (fr) e ingles (en) |
| Licencia | Apache 2.0 (obra derivada, pesos modificados) |
| Formato de pesos | safetensors (22 059,7 MB en BF16; repositorio de 23,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B y le aplica Toposynthesis (TS²), descrito por el autor como un método de poda estructurada de anchura guiada por uso con compactación física directa de los tensores MLP. A diferencia de la poda con máscara dispersa, las unidades MLP se eliminan físicamente del checkpoint, por lo que no hay máscara dispersa en tiempo de inferencia y el resultado es un `safetensors` autónomo. La poda se realiza antes de cualquier reducción de precisión numérica, de forma que el modelo puede cuantizarse después a INT8, INT4 o GGUF.

No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se describe la innovación concreta del criterio de selección de unidades más allá de la descripción de "guiada por uso" y de "preservar los ejes realmente utilizados por la red". El `config.json` incluye los campos `ts2_derived: true` y `ts2_variant` para conservar la traza de filiación en derivados cuantizados.

## Capacidades

- Generación de texto conversacional en francés e inglés, heredada del modelo base Qwen3-14B.
- Razonamiento y resolución de problemas de texto, sujeto a la degradación medida por la poda (NLL 3,0331 frente a 2,8423 del modelo completo).
- Generación de código y matemáticas: capacidades propias de la familia Qwen3, no verificadas de forma específica en la información proporcionada.
- Soporte de tool calling y function calling: no confirmado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información proporcionada.
- Capacidades multilingües limitadas a francés e inglés según los metadatos del modelo.
- Etiquetas think: el modelo base Qwen3 las emplea; no se confirma en la información proporcionada si este derivado las conserva.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Despliegue local en equipos con GPU de 16 GB: el autor documenta que la variante cuantizada `Qwen3-14B-TS2-K13824-NF4` alcanza 18,92 tok/s de decodificación y 8,61 GiB de VRAM pico en una RTX 5080, lo que permite ejecutar un modelo de la clase 14B en hardware de consumo.
- Reducción de huella en pilas de inferencia autoalojadas: al eliminar físicamente el 30 % de unidades MLP antes de cuantizar, el checkpoint ocupa menos que el modelo completo en el mismo formato, lo que reduce requisitos de almacenamiento y memoria en servidores con varias instancias.
- Evaluación técnica de métodos de poda: el checkpoint sirve como referencia reproducible para comparar poda estructurada guiada por uso frente a poda por magnitud en condiciones de igual presupuesto (NLL 3,0331 frente a 8,3379).
- Prototipado conversacional en francés e inglés: el modelo declara ambos idiomas y una etiqueta `conversational`, adecuado para asistentes de chat en entornos locales con datos que no deben salir de la máquina.
- Combinación con RAG: el autor sitúa TS2 junto a la generación aumentada por recuperación como herramienta de adaptación local, de modo que el modelo actúa como generador sobre contexto recuperado en lugar de depender solo de su conocimiento paramétrico.
- Integración en pipelines de transformers: el modelo usa la librería `transformers` y la etiqueta `text-generation-inference`, por lo que puede servirse con las herramientas estándar del ecosistema sin conversión de formato adicional.
- Fine-tuning eficiente posterior: la model card lo propone como paso previo a QLoRA u otras técnicas de ajuste con pocos parámetros, aprovechando el menor tamaño del checkpoint.

## Benchmarks y rendimiento

Evaluación de igual presupuesto (30 % de unidades MLP eliminadas, conjunto de validación reservado), según la model card:

| Variante | NLL del modelo completo de referencia | NLL de poda por magnitud | NLL de TS² | KL frente al completo | Tamano de exportacion |
|---|---:|---:|---:|---:|---:|
| `Qwen3-14B-TS2` | 2,8423 | 8,3379 | 3,0331 | 0,2999 | 22 059,7 MB |

Rendimiento de extremo a extremo en `hypermnesic/Qwen3-14B-TS2` (NVIDIA GeForce RTX 5080, 16 GB de VRAM, `transformers 5.27.1`, `use_kernels=False`, prompt de 512 tokens, 128 tokens generados, decodificación voraz con `do_sample=False`, mediana de 3 pasadas tras calentamiento):

| Prefill (tok/s) | Decode (tok/s) | VRAM pico (GiB) |
|---:|---:|---:|
| 52,07 | 0,66 | 21,95 |

Advertencia del autor: los 21,95 GiB superan los 16 GB físicos de la RTX 5080, por lo que esa medición en BF16 refleja desbordamiento a memoria del host y no velocidad en VRAM. Para una sola GPU de 16 GB recomienda `hypermnesic/Qwen3-14B-TS2-K13824-NF4` (2 669,44 tok/s de prefill, 18,92 tok/s de decode, 8,61 GiB de VRAM pico).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: el repositorio pesa 23,1 GB y el checkpoint 22 059,7 MB; en la RTX 5080 de 16 GB el autor midió 21,95 GiB picos con desbordamiento a memoria del host, por lo que en BF16 se necesita una GPU de al menos 24 GB para mantener los pesos en VRAM.
- Variante cuantizada: `Qwen3-14B-TS2-K13824-NF4` usa 8,61 GiB de VRAM pico, compatible con GPU de 16 GB como la RTX 5080.
- GPU recomendadas: para BF16, tarjetas de 24 GB o más (RTX 3090, RTX 4090, A100, H100); para la variante NF4, RTX 4080, RTX 4090, RTX 5080 o similares de 16 GB.
- Cabe en GPU de consumo: sí, en formato cuantizado (INT4/NF4 o GGUF) según los datos de la variante cuantizada; en BF16 no cabe en 16 GB.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y cuantización posterior a GGUF para llama.cpp u Ollama; vLLM no se menciona en la información proporcionada.
- Latencia y throughput: BF16 con desbordamiento medido en RTX 5080, 52,07 tok/s de prefill y 0,66 tok/s de decode; variante NF4 en el mismo hardware, 2 669,44 tok/s de prefill y 18,92 tok/s de decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hypermnesic/Qwen3-14B-TS2` | 11 559 910 400 (tras podar 30 % MLP) | No disponible | NLL 3,0331 en validacion reservada (ref. completa 2,8423) | Apache 2.0 | Hugging Face, 150 descargas |
| `Qwen/Qwen3-14B` | No disponible en la informacion proporcionada | No disponible | NLL de referencia 2,8423 en la misma evaluacion | Apache 2.0 | Hugging Face (modelo base) |
| `hypermnesic/Qwen3-14B-TS2-K13824-NF4` | No disponible | No disponible | 2 669,44 tok/s prefill, 18,92 tok/s decode, 8,61 GiB VRAM | Apache 2.0 | Variante cuantizada citada por el autor |
| Poda por magnitud al 30 % (variante experimental del autor) | 11 559 910 400 (equivalente) | No disponible | NLL 8,3379 en la misma evaluacion | Apache 2.0 | No disponible como checkpoint publicado |

## Limitaciones y advertencias

- Degradación de calidad medible: la NLL sube de 2,8423 (modelo completo) a 3,0331 y la divergencia KL frente al modelo completo es de 0,2999; pueden aparecer degradaciones en tareas sensibles a la precisión del MLP.
- Sesgos: no se documenta ningún análisis de sesgos en la información proporcionada; se heredan los del modelo base Qwen3-14B.
- Riesgo de alucinación: no se reporta evaluación específica; el aumento de NLL respecto al modelo completo puede incrementarlo.
- Idiomas: los metadatos declaran solo francés e inglés; el español no está listado como idioma soportado, por lo que su rendimiento no está garantizado.
- Contexto: la longitud de contexto no se indica en la ficha del Hub ni en la model card, por lo que no debe asumirse la del modelo base sin verificar `config.json`.
- Licencia: Apache 2.0 permite uso comercial, pero al ser obra derivada con pesos modificados conviene conservar los avisos de licencia y la atribución a Qwen.
- Cuantización y poda: el autor indica que los dos efectos son independientes y secuenciales y que no ha medido ninguna ganancia combinada; no cabe esperar que la cuantización compense la pérdida de la poda.
- Throughput en BF16: la medición de 0,66 tok/s en RTX 5080 corresponde a desbordamiento a memoria del host, no a rendimiento en VRAM; no debe tomarse como referencia de velocidad en GPU.
- Trazabilidad: el campo `ts2_derived: true` en `config.json` debe conservarse en derivados cuantizados para mantener la filiación.
- Método propietario: Toposynthesis se describe como método de evaluación técnica; la extensión a arquitecturas distintas es objeto de trabajo interno del autor, según la model card.
- Madurez: 0 likes y 150 descargas en el momento de la consulta; no hay resultados de benchmarks estándar publicados.

## Enlaces

- Hugging Face: https://huggingface.co/hypermnesic/Qwen3-14B-TS2
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante cuantizada citada: https://huggingface.co/hypermnesic/Qwen3-14B-TS2-K13824-NF4
- Sitio del autor: https://hypermnesic.ai
