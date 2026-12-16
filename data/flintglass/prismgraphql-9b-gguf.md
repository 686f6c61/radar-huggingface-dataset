# flintglass/PrismGraphQL-9B-GGUF

## Resumen

PrismGraphQL-9B-GGUF es la version cuantizada en formato GGUF del modelo PrismGraphQL-9B, desarrollado por el usuario flintglass. Se trata de un modelo de generacion de texto de 9B parametros especializado en GraphQL, APIs y desarrollo de backend, ajustado sobre un corpus propio denominado PrismGraphQL-Hard-Corpus. Su proposito es resolver tareas de generacion y validacion de esquemas, consultas y resolvers de GraphQL con alta tasa de validez sintactica.

El modelo esta disenado para su uso con llama.cpp y Ollama, lo que facilita su despliegue en entornos locales y en infraestructura de inferencia ligera. Segun la model card, alcanza un 87,80% de Pass@1 en las tres fixtures del corpus de evaluacion (27 puntos por encima del modelo base) y un 95,80% de salida valida a nivel de esquema. Se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia actual radica en la escasez de modelos especializados en GraphQL con pesos abiertos y licencia permisiva, especialmente en un tamano (9B) que puede ejecutarse en GPU de consumo con cuantizacion Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de 9B, detalles no especificados) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors presumiblemente, no confirmado |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base PrismGraphQL-9B. Por el tamano de parametros (~8,95B) y el pipeline de text-generation, se trata presumiblemente de un transformer decoder-only, pero no se especifica el tipo de atencion, la longitud de contexto nativa ni si emplea tecnicas como GQA o atencion lineal.

El entrenamiento se realizo sobre el dataset flintglass/PrismGraphQL-Hard-Corpus, un corpus orientado a tareas dificiles de GraphQL. La model card reporta una mejora de 27 puntos porcentuales en Pass@1 respecto al modelo base en las tres fixtures del corpus, lo que sugiere un ajuste fino supervisado o un proceso de alineacion especifico para GraphQL. No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto especializada en GraphQL: esquemas, consultas, mutaciones, resolvers y validacion.
- Generacion de codigo para APIs y backend, con enfasis en validez sintactica (95,80% de salida valida a nivel de esquema segun la model card).
- Razonamiento multi-paso sobre tareas de GraphQL, medido mediante Pass@1 en el corpus de evaluacion.
- Conversacional: el tag "conversational" indica soporte para dialogos multi-turno, aunque no se detallan capacidades de tool calling ni function calling.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- No se documentan capacidades de vision, audio, modo thinking ni agentes.

## Casos de uso

- Generacion de esquemas GraphQL: el modelo puede producir definiciones de tipo, interfaces y uniones a partir de una descripcion en lenguaje natural, con alta probabilidad de validez sintactica gracias al 95,80% reportado.
- Autocompletado de consultas en editores: integrado via llama.cpp u Ollama, puede sugerir consultas y mutaciones mientras el desarrollador escribe, reduciendo errores de sintaxis.
- Generacion de resolvers en backend: a partir de un esquema existente, el modelo puede proponer implementaciones de resolvers para servicios Node.js o similares.
- Validacion y correccion de consultas: el modelo puede revisar consultas GraphQL y proponer correcciones cuando detecta errores de esquema o sintaxis.
- Documentacion automatica de APIs: puede generar descripciones y ejemplos de uso para operaciones GraphQL a partir del esquema.
- Prototipado rapido de APIs: en entornos de desarrollo local con Ollama, permite iterar sobre disenos de API sin depender de servicios en la nube.
- Pruebas de regresion de esquemas: el modelo puede generar casos de prueba y fixtures para validar cambios en un esquema GraphQL.

## Benchmarks y rendimiento

| Metrica | PrismGraphQL-9B-GGUF | Modelo base |
|---|---|---|
| All-3-Fixture Pass@1 | 87,80% | 60,80% (inferido: +27,00 pts) |
| Schema-Valid | 95,80% | no disponible |

Los datos provienen de la model card y se evaluan sobre flintglass/PrismGraphQL-Hard-Corpus. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB para la cuantizacion Q4_K_M (tamano del archivo), mas overhead de contexto; en torno a 6-7 GB en la practica.
- GPU recomendadas: RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070, RTX 4090, A100, H100.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 8 GB de VRAM usando Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run hf.co/flintglass/PrismGraphQL-9B-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismGraphQL-9B-GGUF | ~8,95B | no disponible | GraphQL / APIs | Apache-2.0 | GGUF en HF |
| Modelos generalistas 8-9B (p. ej. Llama 3.1 8B) | ~8B | 128K (segun version) | Generica | Licencia propia | Multiples formatos |
| Modelos de codigo 7-9B (p. ej. CodeLlama 7B) | ~7B | 16K | Codigo general | Licencia propia | Multiples formatos |

La comparativa es orientativa: no se dispone de datos de benchmarks cruzados entre PrismGraphQL-9B y estos modelos en la informacion proporcionada. La ventaja diferencial de PrismGraphQL-9B es su especializacion en GraphQL y su licencia Apache-2.0, mas permisiva que las de algunos modelos generalistas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al entrenarse sobre un corpus propio y en ingles, puede presentar sesgos hacia los patrones de ese dataset.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; la tasa de validez de esquema del 95,80% implica que aproximadamente 1 de cada 20 salidas puede ser invalida.
- Limitaciones de contexto o idioma: solo ingles; longitud de contexto no especificada, lo que impide planificar tareas con ventanas largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales conocidas.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica que no ha sido validado por la comunidad; se recomienda evaluacion propia antes de uso en produccion. La unica cuantizacion disponible es Q4_K_M, lo que limita el equilibrio precision/rendimiento.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismGraphQL-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismGraphQL-9B
- Dataset de evaluacion: https://huggingface.co/datasets/flintglass/PrismGraphQL-Hard-Corpus
