# edys21/syde

## Resumen

Syde es un modelo de lenguaje base de 341 millones de parametros desarrollado por el usuario edys21 y publicado en Hugging Face bajo el identificador `edys21/syde`. Se trata de un modelo entrenado desde cero (from-scratch) sobre aproximadamente 3.200 millones de tokens del subconjunto indonesio de FineWeb-2 (ind_Latn), tras un proceso de filtrado propio. Su proposito es servir como modelo de lenguaje fundamental para indonesio, sin ajuste conversacional: no es un modelo de chat, sino un modelo de completado de texto que debe usarse con prompts de continuacion.

La relevancia de este modelo reside en su enfoque: la mayoria de modelos multilingues cubren el indonesio como idioma secundario, mientras que Syde se entrena exclusivamente en ese idioma desde cero, lo que puede ofrecer una representacion mas especializada del vocabulario y las estructuras del indonesio para tareas de continuacion y ajuste posterior. Con 341 millones de parametros se situa en la gama pequena, apto para experimentacion y ajuste fino en hardware modesto.

Se distribuye en formatos safetensors y GGUF, lo que facilita su uso tanto en frameworks de entrenamiento como en inferencia optimizada. La longitud de contexto es de 1024 tokens, un valor limitado que condiciona sus aplicaciones practicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama, segun tags) |
| Parametros totales | 341.099.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | GGUF disponible (niveles no especificados) |
| Idiomas soportados | Indonesio (id) |
| Licencia | other |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Syde es un transformer decoder-only de la familia Llama, con 341 millones de parametros. El autor indica que fue entrenado desde cero sobre aproximadamente 3.200 millones de tokens procedentes de FineWeb-2 en el subconjunto ind_Latn, tras un filtrado propio del dataset. No se especifican en la informacion disponible detalles sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni la composicion exacta del dataset mas alla de la fuente citada.

Tampoco se documenta si hubo fases de RLHF, DPO u otro ajuste por preferencias; el autor lo describe explicitamente como modelo base, no conversacional, y recomienda su uso mediante prompts de continuacion de texto. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto por continuacion: el modelo completa secuencias a partir de un prompt, sin formato conversacional.
- Modelado del indonesio: entrenado exclusivamente en ind_Latn, con vocabulario y estructuras orientadas a ese idioma.
- Base para ajuste fino: al ser un modelo base, sirve como punto de partida para tareas posteriores (clasificacion, generacion especifica, instruccion).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al indonesio; no se documenta soporte de otros idiomas.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Continuacion de texto en indonesio: dado un fragmento de articulo o parrafo, el modelo genera la continuacion coherente gracias a su entrenamiento especifico en ind_Latn.
- Generacion de borradores de contenido: redaccion asistida de textos en indonesio (descripciones, parrafos informativos) con revision humana posterior.
- Ajuste fino para tareas downstream: al ser un modelo base de 341M, puede ajustarse con datasets propios para clasificacion de texto, analisis de sentimiento o extraccion de informacion en indonesio.
- Experimentacion academica: modelo ligero para estudiar el efecto del entrenamiento from-scratch en un unico idioma frente a modelos multilingues.
- Prototipado de completado de codigo o texto tecnico en indonesio: con prompts adecuados, puede generar fragmentos de documentacion tecnica en ese idioma.
- Base para modelos conversacionales: punto de partida para un ajuste por instrucciones que convierta el modelo base en un asistente en indonesio.
- Inferencia en hardware limitado: su tamano y su version GGUF permiten desplegarlo en entornos con poca VRAM para pruebas y demos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,7 GB para los pesos (341M parametros x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion GGUF de 4 bits: en torno a 0,2-0,3 GB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en GPUs de gama baja e incluso en CPU.
- Cabe en GPU consumer: si, con amplio margen, dado el reducido tamano del modelo.
- Opciones de despliegue: llama.cpp y Ollama para la version GGUF; transformers de Hugging Face y vLLM para safetensors (vLLM con soporte de arquitectura Llama).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Syde (edys21) | 341M | 1024 | Indonesio | other | Hugging Face (safetensors, GGUF) |
| Modelos Llama pequenos (familia) | 1B-8B | 2048-8192 | Multilingue | Llama license | Hugging Face |
| Modelos GPT-2 pequenos | 124M-355M | 1024 | Ingles principalmente | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo para Syde, por lo que la comparacion se limita a parametros, contexto y licencia. Los modelos de la familia Llama ofrecen mayor contexto y cobertura multilingue, mientras que Syde se especializa en indonesio con un coste computacional muy bajo.

## Limitaciones y advertencias

- Modelo base, no conversacional: no sigue instrucciones ni mantiene dialogos; requiere prompts de continuacion.
- Contexto limitado a 1024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Entrenado unicamente en indonesio: su rendimiento en otros idiomas sera muy limitado o nulo.
- Riesgo de alucinacion y de generar contenido factualmente incorrecto, especialmente en tareas de conocimiento.
- Sesgos potenciales heredados de FineWeb-2 (ind_Latn) y del filtrado propio del autor; no se documenta evaluacion de sesgos.
- Licencia "other": es necesario revisar los terminos exactos en la model card antes de uso comercial; no se especifican restricciones en la informacion disponible.
- Sin datos publicados de benchmarks, por lo que su calidad real no esta cuantificada.
- Fecha de creacion futura en los metadatos (2026-11-29), lo que puede indicar metadatos inconsistentes; conviene verificar la procedencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edys21/syde
- FineWeb-2 (dataset de entrenamiento citado): no se proporciona enlace directo en la informacion disponible.
- Paper, blog o repositorio adicional: no disponibles en la informacion proporcionada.
