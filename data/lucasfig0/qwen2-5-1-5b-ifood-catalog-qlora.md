# LucasFig0/qwen2.5-1.5b-ifood-catalog-qlora

## Resumen

El modelo `LucasFig0/qwen2.5-1.5b-ifood-catalog-qlora` es un adaptador QLoRA publicado por el desarrollador LucasFig0 sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`. Su proposito es transformar descripciones libres de productos de alimentacion y delivery del mercado brasileno en campos estructurados de catalogo: categoria, proteina o base principal, tamano de racion, etiquetas dieteticas, componentes y sinonimos de busqueda. El adaptador se entrena sobre un conjunto de 1.150 SKUs reales del dataset `LucasFig0/brazilian-delivery-catalog-sft`.

La relevancia de este adaptador es practica: demuestra que un modelo de solo 1.500 millones de parametros, ajustado con QLoRA y un dataset relativamente pequeno, puede pasar de una tasa de cumplimiento de esquema JSON del 18,5 % en zero-shot a un 72,0 % tras el ajuste, y de un 0 % de JSON estrictamente limpio a un 60,5 %. Ademas elimina por completo las violaciones de seguridad alimentaria detectadas en el modelo base (de 11 a 0) en el conjunto de evaluacion.

El adaptador esta pensado para el idioma portugues y para un dominio muy concreto (catalogos de delivery brasileno), por lo que no debe considerarse un modelo de proposito general. Su licencia MIT y su tamano reducido lo hacen desplegable en infraestructura modesta, aunque con una penalizacion de latencia respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (QLoRA) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.500 millones (modelo base); adaptador LoRA con r=16, alpha=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4; el adaptador se distribuye en safetensors (se puede fusionar con el base y recuantizar) |
| Idiomas soportados | Portugues (pt) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA en precision 4-bit NF4, con rango LoRA r=16 y alpha=32, sobre el modelo base Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. El conjunto de entrenamiento son 1.150 SKUs reales del varejo y delivery brasileno, recogidos en el dataset `LucasFig0/brazilian-delivery-catalog-sft`. La tarea es de extraccion estructurada: dado un texto libre de producto, generar un objeto JSON con campos como categoria, proteina o base principal, tamano de racion, etiquetas dieteticas, componentes y sinonimos de busqueda.

El autor no detalla en la model card el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal no esta en la arquitectura, sino en el enfoque de ajuste: un adaptador pequeno y de bajo rango que corrige el comportamiento de formato y dominio del modelo base sin necesidad de reentrenar el modelo completo.

## Capacidades

- Extraccion estructurada de campos de catalogo a partir de descripciones libres de productos de alimentacion y delivery.
- Generacion de JSON conforme a un esquema predefinido (campo categoria, proteina o base, racion, etiquetas dieteticas, componentes y sinonimos).
- Clasificacion de categoria de producto y de proteina o base principal.
- Deteccion de etiquetas dieteticas (por ejemplo, vegetariano, vegano, sin gluten, sin lactosa) con F1 micro de 30,58 en el conjunto de evaluacion.
- Generacion de sinonimos de busqueda para mejorar la recuperacion en motores de busqueda de catalogo.
- Generacion de listas de componentes e ingredientes con F1 de tokens de 65,35.
- Capacidad de razonamiento y generacion de texto general heredada del modelo base Qwen2.5-1.5B-Instruct, aunque no es el objetivo del adaptador.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Normalizacion de catalogos de delivery: el adaptador convierte descripciones libres de restaurantes en campos estructurados (categoria, proteina, racion) que alimentan la base de datos de un marketplace, reduciendo la revision manual.
- Enriquecimiento de fichas de producto: a partir del nombre y la descripcion de un plato, genera componentes, etiquetas dieteticas y sinonimos de busqueda para mejorar la indexacion.
- Clasificacion automatica de SKUs: asigna categoria y proteina o base principal a productos nuevos con una precision del 72 % y 60,5 % respectivamente en el holdout, util para pipelines de ingestion masiva.
- Deteccion de alérgenos y seguridad alimentaria: el adaptador elimina las violaciones de seguridad alimentaria observadas en el modelo base (de 11 a 0 en el conjunto de evaluacion), por lo que puede usarse como filtro previo en la publicacion de fichas de producto.
- Generacion de sinonimos para busqueda interna: produce variantes lexicas de cada producto (F1 de tokens de 61,44) que se indexan en el buscador del marketplace para mejorar la recuperacion.
- Etiquetado dietetico asistido: genera etiquetas como vegetariano o sin gluten (F1 micro de 30,58) que se revisan posteriormente por un humano antes de publicarse.
- Prototipado rapido en dominio de delivery brasileno: al ser un adaptador de 0,2 GB sobre un modelo de 1,5B, permite iterar en local con GPUs de consumo antes de escalar a produccion.

## Benchmarks y rendimiento

Resultados del autor en el holdout set de 200 SKUs reales ineditos:

| Metrica | Base zero-shot | Fine-tuned QLoRA | Delta |
|---|---|---|---|
| JSON schema compliance rate (%) | 18,5 | 72,0 | +53,5 |
| Strict clean JSON sin reparacion (%) | 0,0 | 60,5 | +60,5 |
| Mean field exact match (%) | 9,6 | 67,0 | +57,4 |
| Category accuracy (%) | 5,5 | 72,0 | +66,5 |
| Main protein/base accuracy (%) | 3,0 | 60,5 | +57,5 |
| Portion size accuracy (%) | 5,5 | 61,5 | +56,0 |
| Dietary tags micro-F1 (%) | 10,22 | 30,58 | +20,36 |
| Components token F1 (%) | 12,57 | 65,35 | +52,78 |
| Search synonyms token F1 (%) | 4,38 | 61,44 | +57,06 |
| Food safety violations (count) | 11,0 | 0,0 | -11,0 |
| Latency P50 (ms/SKU) | 1027,63 | 1813,27 | +785,64 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4-bit ocupa aproximadamente 1 GB de pesos; el adaptador anade unos 0,2 GB. Con overhead de contexto y KV cache, se puede ejecutar en GPUs con 4-6 GB de VRAM.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput. Cabe en GPUs de consumo con al menos 6 GB de VRAM.
- Despliegue: compatible con vLLM, llama.cpp (tras fusionar y convertir a GGUF), Ollama, TGI y transformers + PEFT. Al ser un adaptador PEFT, requiere cargar el modelo base y aplicar el adaptador, o fusionarlo previamente.
- Latencia: el autor reporta una latencia P50 de 1813,27 ms por SKU con el adaptador, frente a 1027,63 ms del modelo base en el mismo entorno de evaluacion (no se especifica el hardware).
- Throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `LucasFig0/qwen2.5-1.5b-ifood-catalog-qlora` | 1,5B (base) + adaptador LoRA | no disponible | Extraccion estructurada de catalogo en portugues | MIT | Hugging Face |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1,5B | no disponible | Modelo generalista instruct | Apache 2.0 | Hugging Face |
| Adaptadores QLoRA de dominio publico similares | variable | variable | Ajuste de dominio sobre modelos pequenos | variable | Hugging Face |

No se dispone de comparaciones directas con otros adaptadores de extraccion de catalogo en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente en portugues y en el dominio de catalogo de delivery brasileno; su rendimiento fuera de ese dominio o idioma no esta garantizado.
- La tasa de cumplimiento de JSON estricto es del 60,5 %, lo que implica que en torno al 40 % de las salidas requieren reparacion o validacion posterior antes de consumirse en produccion.
- La precision en etiquetas dieteticas es baja (F1 micro de 30,58), por lo que no debe usarse como unico mecanismo para decisiones de seguridad alimentaria sin revision humana.
- La latencia P50 aumenta un 76 % respecto al modelo base (1813 ms frente a 1027 ms por SKU), lo que puede ser relevante en pipelines de alto volumen.
- Riesgo de alucinacion inherente a los modelos de 1,5B, especialmente en campos con vocabulario abierto como componentes y sinonimos.
- No se documentan sesgos especificos, pero al entrenarse sobre SKUs reales de un mercado concreto puede heredar sesgos de ese catalogo.
- La licencia MIT permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tiene su propia licencia (Apache 2.0) que debe respetarse al redistribuir o fusionar.
- No se especifica la longitud de contexto efectiva del adaptador ni si el entrenamiento trunco secuencias largas.

## Enlaces

- Hugging Face: https://huggingface.co/LucasFig0/qwen2.5-1.5b-ifood-catalog-qlora
- Dataset de entrenamiento: https://huggingface.co/datasets/LucasFig0/brazilian-delivery-catalog-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
