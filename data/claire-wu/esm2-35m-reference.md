# claire-wu/esm2-35m-reference

## Resumen

claire-wu/esm2-35m-reference es un repositorio alojado en Hugging Face que se presenta como un checkpoint de referencia de ESM-2 de 35 millones de parametros, derivado del modelo upstream facebook/esm2_t12_35M_UR50D. La propia model card lo declara explicitamente como un *fixture* sintetico y ficticio: no se ha entrenado ni publicado ningun modelo derivado, y el modelo real pertenece a su publicador original (Meta AI / Facebook). Por tanto, este repositorio no debe tratarse como un artefacto funcional sino como un caso de prueba o marcador de posicion.

ESM-2 (Evolutionary Scale Modeling 2) es una familia de modelos de lenguaje de proteinas basados en la arquitectura transformer (BERT enmascarado) entrenados sobre secuencias de aminoacidos. El checkpoint de referencia de 35M parametros corresponde a la variante de 12 capas y es el segundo mas pequeno de la familia, pensado para extraer representaciones (embeddings) de proteinas y para tareas de prediccion estructural y funcional.

Su relevancia practica es limitada en este repositorio concreto: al no existir pesos derivados ni pipeline declarado, cualquier uso en produccion deberia dirigirse al checkpoint upstream original, revisando su licencia y condiciones de acceso. La ficha se completa a continuacion con los datos disponibles y las especificaciones conocidas de la arquitectura ESM-2 de 35M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (estilo BERT) para proteinas, ESM-2 |
| Parametros totales | 35 millones (segun nombre del checkpoint y modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (ESM-2 usa ventanas de hasta 1024 residuos en el modelo upstream) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica: modela secuencias de aminoacidos, no lenguaje natural |
| Licencia | no disponible en este repositorio; consultar la licencia del modelo upstream |
| Formato de pesos | no disponible (el repositorio no publica artefactos derivados) |

## Arquitectura y entrenamiento

El modelo base, facebook/esm2_t12_35M_UR50D, es un transformer encoder de 12 capas con aproximadamente 35 millones de parametros, entrenado por Meta AI con objetivo de modelado de lenguaje enmascarado sobre secuencias de proteinas (UniRef). La nomenclatura UR50D indica el conjunto de datos de entrenamiento basado en UniRef50 al 50 por ciento de identidad de secuencia.

Este repositorio concreto no aporta informacion sobre entrenamiento adicional, fine-tuning, RLHF ni datos propios: la model card indica que es un fixture ficticio y que no se entreno ni publico ningun modelo derivado. Cualquier detalle sobre tokens de entrenamiento, composicion del dataset o innovaciones tecnicas debe consultarse en la documentacion del modelo upstream.

## Capacidades

- Extraccion de representaciones (embeddings) de secuencias de proteinas a nivel de residuo y de secuencia.
- Prediccion de estructura secundaria y contactos entre residuos a partir de las representaciones.
- Fine-tuning para tareas downstream de proteinas (clasificacion funcional, prediccion de mutaciones, etc.), segun el modelo upstream.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM de texto.
- No tiene capacidades multilingues de lenguaje natural.
- El repositorio en si no expone pipeline, pesos ni capacidades verificables.

## Casos de uso

- Pruebas de integracion y CI: usar el repositorio como fixture sintetico para validar pipelines que resuelven checkpoints de Hugging Face sin descargar pesos reales.
- Evaluacion comparativa de tamano: servir como referencia de 35M frente a checkpoints de 8M en experimentos de ablacion, siempre que se sustituya por el modelo upstream real.
- Extraccion de embeddings de proteinas: en produccion se emplearia el checkpoint upstream facebook/esm2_t12_35M_UR50D para generar representaciones de secuencias y alimentar clasificadores downstream.
- Anotacion funcional de proteinas: fine-tuning del modelo upstream sobre datasets etiquetados para predecir familia o funcion proteica.
- Prediccion de efectos de mutaciones: usar las representaciones para estimar el impacto de sustituciones de aminoacidos en tareas de *variant effect prediction*.
- Docencia y prototipado: ejemplo de estructura de repositorio y model card para quienes publican checkpoints derivados de ESM-2.
- Validacion de licencias y gobernanza: caso practico para revisar condiciones de acceso y atribucion al publicador original antes de reutilizar un modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 35M parametros en fp32 ocupa aproximadamente 140 MB de pesos; en fp16, unos 70 MB. La memoria adicional depende de la longitud de secuencia y del tamano de lote.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: PyTorch/Hugging Face Transformers con el checkpoint upstream; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| claire-wu/esm2-35m-reference | 35M (nominal) | no disponible | Fixture sintetico | no disponible | Repositorio sin pesos derivados |
| facebook/esm2_t12_35M_UR50D | 35M | hasta 1024 residuos (upstream) | Embeddings de proteinas | consultar upstream | Checkpoint publico upstream |
| facebook/esm2_t6_8M_UR50D | 8M | hasta 1024 residuos (upstream) | Embeddings de proteinas | consultar upstream | Checkpoint publico upstream |
| facebook/esm2_t33_650M_UR50D | 650M | hasta 1024 residuos (upstream) | Embeddings de proteinas | consultar upstream | Checkpoint publico upstream |

## Limitaciones y advertencias

- El repositorio es un fixture sintetico declarado como ficticio: no contiene un modelo entrenado ni pesos derivados utilizables.
- No se declara licencia en este repositorio; el uso comercial requiere revisar la licencia y condiciones de acceso del modelo upstream.
- No se especifican sesgos, riesgos de alucinacion ni limitaciones de contexto propias, al no existir artefacto funcional.
- El modelo upstream ESM-2 esta limitado a secuencias de proteinas y no procesa lenguaje natural ni texto libre.
- Para produccion, sustituir siempre por el checkpoint oficial facebook/esm2_t12_35M_UR50D y verificar su model card y terminos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/claire-wu/esm2-35m-reference
- Modelo base upstream: https://huggingface.co/facebook/esm2_t12_35M_UR50D
- Archivos del modelo upstream: https://huggingface.co/facebook/esm2_t12_35M_UR50D/tree/main
