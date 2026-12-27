# Harisanth/qwen25-1.5b-ticket-triage-lora

## Resumen

Harisanth/qwen25-1.5b-ticket-triage-lora es un adaptador LoRA (ficheros safetensors, 0,1 GB) publicado por el usuario Harisanth sobre el modelo base Qwen2.5-1.5B, orientado a la clasificacion y triaje de tickets de soporte. El repositorio se publico el 27 de diciembre de 2026 y lleva la etiqueta de licencia Apache-2.0.

Por el nombre del repositorio, el adaptador especializa un modelo de 1.500 millones de parametros en una tarea concreta de atencion al cliente (triage de incidencias), lo que permite desplegarlo en hardware modesto y con un coste de fine-tuning muy bajo frente a un ajuste completo. La model card no contiene ningun texto descriptivo, unicamente el encabezado con la licencia, por lo que no hay informacion verificable sobre datos de entrenamiento, hiperparametros del LoRA ni metricas.

La relevancia practica del proyecto es limitada tal como esta publicado: se trata de un adaptador sin documentar, sin descargas ni likes y sin pipeline declarado, por lo que debe considerarse un artefacto experimental o un punto de partida para reproducir el entrenamiento, no un modelo listo para produccion. Los datos tecnicos del modelo base Qwen2.5-1.5B se indican a continuacion cuando son conocidos del modelo base y se marcan como "no disponible" cuando dependen exclusivamente de esta model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-1.5B); adaptador LoRA de bajo rango sobre el modelo base |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B); rangos y parametros entrenables del LoRA: no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-1.5B soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; no se indica GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (el modelo base Qwen2.5 soporta multiples idiomas, pero el adaptador no lo declara) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio de 0,1 GB; adaptador LoRA) |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA destilado para triaje de tickets sobre el modelo base Qwen2.5-1.5B, un transformer decoder-only de 1.500 millones de parametros. Al tratarse de un LoRA, los pesos publicados (0,1 GB en safetensors) representan solo las matrices de bajo rango anadidas a las capas del modelo base, que debe cargarse por separado.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, el rango del LoRA, la tasa de aprendizaje, si se aplico RLHF o DPO, ni ninguna innovacion tecnica. No hay informacion sobre decodificacion especulativa, atencion lineal ni tecnicas equivalentes en el adaptador. Todo lo relativo al entrenamiento se considera "no disponible".

## Capacidades

- Clasificacion y triaje de tickets de soporte: la denominacion del repositorio indica como tarea prevista el encaminamiento de incidencias, aunque la model card no lo confirma con ejemplos.
- Generacion de texto: heredada del modelo base Qwen2.5-1.5B, sin garantia de que el ajuste LoRA no haya degradado capacidades generales.
- Razonamiento y matematicas basicas: disponibles en el modelo base, no verificadas tras el ajuste.
- Codigo: disponible en el modelo base, no documentado para el adaptador.
- Tool calling / function calling: no documentado para este adaptador.
- Agentes y razonamiento multi-paso: no documentado.
- Multilingue: no declarado; el modelo base Qwen2.5 tiene soporte multilingue amplio, pero el adaptador no especifica idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Triaje automatico de tickets de soporte: clasificar correos o incidencias entrantes en categorias (facturacion, tecnica, cuentas) y asignar prioridad; el tamano de 1,5B permite desplegarlo en una GPU de consumo con latencia baja.
- Enrutamiento a equipos de segunda linea: usar la salida del modelo como etiqueta para asignar el ticket al equipo correspondiente en un ticketing tipo Zendesk o Jira Service Management.
- Clasificacion multilingue leve en entornos con recursos limitados: si el ajuste conserva el comportamiento multilingue del modelo base, puede aplicarse a bandejas de entrada con idiomas mezclados (no verificado en la model card).
- Experimentacion academica con LoRA: reproducir o comparar el flujo de fine-tuning de bajo rango sobre Qwen2.5-1.5B para tareas de clasificacion, dado el reducido tamano del repositorio (0,1 GB).
- Punto de partida para un modelo interno de soporte: cargar el adaptador sobre Qwen2.5-1.5B con las librerias PEFT/transformers y evaluar su calidad antes de integrarlo en un pipeline interno.
- Prototipado en entornos sin GPU dedicada: combinar el modelo base cuantizado (GGUF) con el adaptador para pruebas en CPU o GPU de gama media, siempre que se valide que el formato del adaptador es compatible con el runtime elegido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia del modelo base Qwen2.5-1.5B: en FP16 requiere aproximadamente 3-4 GB de VRAM; en cuantizacion de 8 bits, unos 2 GB; en 4 bits, alrededor de 1-1,5 GB. El adaptador LoRA anade una carga minima (repositorio de 0,1 GB).
- GPU recomendadas: no hay recomendaciones del autor. Por el tamano del modelo base, son adecuadas GPUs de consumo con 8-16 GB de VRAM; para lotes grandes se recomiendan GPUs de centro de datos (A100, H100), aunque no hay datos de throughput.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU con 8 GB o mas de VRAM, y compartible con otras cargas en GPUs de 12-24 GB, siempre que se cargue tambien el modelo base.
- Opciones de despliegue: no documentadas. Se recomienda validar con PEFT/transformers (admite adaptadores LoRA), vLLM (soporte de LoRA), o llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Harisanth/qwen25-1.5b-ticket-triage-lora | 1,5B base + LoRA | no disponible | no disponible | Apache-2.0 | Repositorio creado el 2026-12-27, 0 descargas, 0 likes |
| Qwen2.5-1.5B (base) | 1,5B | 32.768 tokens | Publicado por Qwen en su model card | Apache-2.0 | Ampliamente disponible en Hugging Face |
| Qwen2.5-3B (base) | 3B | 32.768 tokens | Publicado por Qwen en su model card | Apache-2.0 | Ampliamente disponible en Hugging Face |
| Modelos de clasificacion de tickets tipo DeBERTa | no disponible (no se comparan con datos) | no disponible | no disponible | variable | no disponible |

La comparativa se limita al modelo base, ya que no hay datos de rendimiento del adaptador ni de modelos de triaje comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no contiene descripcion alguna: no hay garantia de que el adaptador este entrenado, convergido ni evaluado.
- Riesgo de alucinacion y de etiquetas incorrectas en el triaje: no existen metricas de precision, recall ni F1 para las categorias.
- Sesgos conocidos: no documentados; el adaptador hereda los sesgos del modelo base Qwen2.5-1.5B y de los datos (desconocidos) de su fine-tuning.
- Limites de idioma: no declarados; aunque el modelo base es multilingue, el ajuste puede degradar idiomas no presentes en los datos de entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificaciones, pero conviene revisar tambien la licencia del modelo base Qwen2.5-1.5B (Apache-2.0) al combinarlos.
- Despliegue en produccion: requiere cargar el modelo base y verificar compatibilidad del adaptador; sin versiones, sin datos de entrenamiento y sin evaluaciones, es un artefacto experimental.
- No se indica si el LoRA debe fusionarse en los pesos ni si el repo incluye el tokenizer o la configuracion de PEFT; el tamano de 0,1 GB sugiere que solo contiene el adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harisanth/qwen25-1.5b-ticket-triage-lora
- Modelo base Qwen2.5-1.5B (no incluido en la informacion proporcionada; enlace de referencia): https://huggingface.co/Qwen/Qwen2.5-1.5B
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion disponible.
