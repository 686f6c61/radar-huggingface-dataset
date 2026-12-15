# HYEON-GEUN/qwen35-4b-kg-extractor

## Resumen

`qwen35-4b-kg-extractor` es un adaptador LoRA de extracción de grafos de conocimiento (KG) sobre el modelo base Qwen/Qwen3.5-4B, publicado por el usuario HYEON-GEUN. El adaptador recibe un documento de entrada junto con un esquema y devuelve un grafo de conocimiento en JSON cuyas triplas están fundamentadas en el texto original. Está entrenado exclusivamente con datos de patentes y resultados de I+D del sector agroalimentario y forestal surcoreano.

El modelo se distribuye como adaptador PEFT (LoRA) más una conversión GGUF en cuantización Q8_0, con licencia Apache 2.0 y soporte declarado únicamente para coreano. Su relevancia radica en que demuestra un flujo de ajuste supervisado de bajo coste (16,6 minutos en una GPU RTX PRO 4500 Blackwell) para una tarea estructurada muy concreta, aunque con un conjunto de datos muy pequeño (260 filas de entrenamiento) y métricas que no generalizan a esquemas desconocidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen/Qwen3.5-4B (all-linear) |
| Parametros totales | No disponible (recuento de parametros sin verificar; no inferir del tamano del repo de 4,6 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | GGUF Q8_0 (archivo `agri-rnd-kg-clean-Q8_0.gguf`); adaptador LoRA en safetensors |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA SFT (sin DPO posterior) aplicado sobre todas las capas lineales del modelo base Qwen/Qwen3.5-4B, con r=16, alpha=32. El entrenamiento usó tasa de aprendizaje 1e-4, 2 épocas, longitud máxima de 3072 tokens y tamaño de batch 2, durante 16,6 minutos en una NVIDIA RTX PRO 4500 Blackwell Server Edition. El checkpoint seleccionado fue el step 34, con una validation loss de 0,0003899.

El conjunto de datos es HYEON-GEUN/agri-rnd-patent-kg, con 260 filas de entrenamiento, 12 de validación y 30 de test, construido a partir de CSV del portal público de datos de Corea de 2025 convertidos a pares documento-esquema-KG de referencia; 30 filas se contrastaron con el texto original. Los materiales de avisos de política y de wiki de películas no se incluyeron en el entrenamiento del modelo público. La innovación técnica principal no está en la arquitectura sino en el formato de la tarea: extracción de KG condicionada por esquema con salida JSON validable.

## Capacidades

- Extracción de grafos de conocimiento en JSON a partir de un documento y un esquema dados.
- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Salida estructurada en JSON con validación de esquema (30/30 JSON válidos en el test de agricultura).
- Razonamiento de tipo CQ (competency questions) sobre el grafo extraído (15/15 en el test de agricultura).
- Ajuste específico al dominio de patentes y resultados de I+D agroalimentarios en coreano.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Extracción de triplas de patentes agroalimentarias: el adaptador recibe el texto de una patente o resultado de I+D y un esquema y devuelve un KG en JSON, adecuado para poblar bases de conocimiento internas del sector.
- Construcción de grafos de conocimiento condicionados por esquema: útil cuando el esquema de entidades y relaciones cambia entre proyectos, ya que el esquema se pasa como entrada en lugar de estar fijado en los pesos.
- Enriquecimiento de catálogos de datos públicos: conversión de CSV del portal público de datos de Corea a grafos estructurados con trazabilidad al texto original.
- Búsqueda y recuperación semántica sobre documentos técnicos: las triplas extraídas pueden indexarse en un grafo para consultas multi-salto sobre relaciones entre proyectos, entidades y resultados.
- Prototipado de pipelines de extracción de información con presupuesto reducido: el coste de ajuste (16,6 minutos en una GPU de servidor) permite iterar sobre esquemas y dominios concretos.
- Evaluación de calidad de extracción con preguntas de competencia (CQ): el modelo puede usarse como extractor de referencia en conjuntos de validación con verificación humana posterior.
- Integración en servidores compatibles con llama.cpp mediante el GGUF Q8_0 para despliegues ligeros sin necesidad de cargar el adaptador PEFT por separado.

## Benchmarks y rendimiento

| Metodo | F1 de triplas en test agricultura | Puntuacion de ranking en dev publico (GGUF Q8_0) |
|---|---:|---:|
| Qwen3.5-4B original | — | 0,150 (resultado de referencia del README del proyecto) |
| SFT (este adaptador) | 1,000 | 0,222 |

Datos adicionales de evaluación: en el test de agricultura (30 filas, evaluado una sola vez) se obtuvieron CQ 15/15 y JSON válidos 30/30. En el dev público de divulgación empresarial (129 documentos, evaluación completa) se obtuvo F1 0,271, CQ 9/52 y tasa de JSON válido 0,915. El 0,222 del dev público queda por debajo del objetivo de 0,40 declarado en el README del proyecto y no garantiza rendimiento con esquemas desconocidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 4,6 GB y existe una conversión GGUF Q8_0, lo que sugiere que el adaptador más el modelo base en Q8_0 puede caber en GPU de consumo de gama alta, pero no se proporciona cifra verificada.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA RTX PRO 4500 Blackwell Server Edition.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: Transformers + PEFT (`PeftModel.from_pretrained` sobre `Qwen/Qwen3.5-4B`) y servidores compatibles con llama.cpp mediante el archivo GGUF Q8_0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-4b-kg-extractor | No disponible (LoRA sobre Qwen3.5-4B) | No disponible | Extraccion de KG en coreano | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-4B (base) | No disponible en la informacion | No disponible | Modelo generalista | No disponible en la informacion | Hugging Face |
| Alternativas de extraccion de KG | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada otros adaptadores comparables de extracción de KG sobre Qwen3.5-4B ni métricas cruzadas con modelos de la misma categoría.

## Limitaciones y advertencias

- Validación y test realizados sobre un único esquema de negocio (I+D agroalimentaria) y con un conjunto de datos muy pequeño (260 filas de entrenamiento, 12 de validación, 30 de test).
- En el dev público de divulgación empresarial el rendimiento cae: puntuación de ranking 0,222, CQ 9/52 y JSON válido 91,5 %, con hechos fuera de esquema y sin fundamento en el texto.
- El resultado de F1 1,000 en el test de agricultura se obtuvo con una única evaluación de 30 filas, por lo que no es una estimación robusta de generalización.
- No garantiza rendimiento con esquemas desconocidos; el propio autor recomienda evaluar con los documentos y el esquema del dominio destino y aplicar revisión humana antes de usar en producción.
- Soporte declarado únicamente para coreano; no se declara multilingüismo.
- Riesgo de alucinación en entidades y relaciones no presentes en el documento fuente.
- Sesgos potenciales derivados del dominio de entrenamiento (patentes y resultados de I+D agroalimentarios de Corea) y de la fuente CSV del portal público de datos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio (4,6 GB).

## Enlaces

- Hugging Face del modelo: https://huggingface.co/HYEON-GEUN/qwen35-4b-kg-extractor
- Dataset de entrenamiento: https://huggingface.co/datasets/HYEON-GEUN/agri-rnd-patent-kg
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
