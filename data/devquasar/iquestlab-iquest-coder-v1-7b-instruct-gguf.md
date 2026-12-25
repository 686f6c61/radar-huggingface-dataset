# DevQuasar/IQuestLab.IQuest-Coder-V1-7B-Instruct-GGUF

## Resumen

IQuest-Coder-V1-7B-Instruct-GGUF es la versión cuantizada en formato GGUF del modelo IQuestLab/IQuest-Coder-V1-7B-Instruct, un modelo de generación de texto especializado en código de 7.612.810.240 parámetros. La conversión la publica DevQuasar, un conocido repositorio de cuantizaciones sobre Hugging Face, manteniendo el pipeline `text-generation` y compatibilidad con `endpoints`.

El modelo base es un instruct de código de 7B entrenado por IQuestLab. Al estar en formato GGUF, está pensado para su ejecución local mediante motores de inferencia como llama.cpp u Ollama, lo que reduce la barrera de acceso frente al checkpoint original en safetensors. La model card del repositorio cuantizado no documenta detalles adicionales de arquitectura ni entrenamiento más allá del modelo base.

La ficha cuenta con 614 descargas y fue creada en marzo de 2026 y actualizada en diciembre de 2026. El tamaño total del repositorio es de 63,5 GB, coherente con la publicación de múltiples niveles de cuantización en un mismo repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: IQuestLab/IQuest-Coder-V1-7B-Instruct) |
| Parámetros totales | 7.612.810.240 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (repositorio GGUF con múltiples ficheros, 63,5 GB totales) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base IQuestLab/IQuest-Coder-V1-7B-Instruct en la información proporcionada. El modelo cuantizado conserva la arquitectura original del checkpoint de 7.612.810.240 parámetros, pero la model card de DevQuasar no incluye descripción de la arquitectura (transformer, MoE u otra), datos de entrenamiento (tokens, composición del dataset), métodos de ajuste (RLHF, DPO, SFT) ni innovaciones técnicas.

El valor añadido de este repositorio es la cuantización a formato GGUF del modelo base, lo que permite ejecución en hardware de consumo mediante motores compatibles con GGUF. No se especifican los algoritmos de cuantización empleados (por ejemplo Q4_K_M, Q5_K_M, Q8_0) ni el número exacto de ficheros publicados.

## Capacidades

- Generación de texto y completado conversacional (pipeline `text-generation`).
- Modelo especializado en tareas de código según la nomenclatura del modelo base ("Coder").
- Compatible con inferencia local en formato GGUF.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo pensamiento, visión, audio): no disponibles.

## Casos de uso

- **Asistencia de código en local**: el modelo puede ejecutarse en una estación de trabajo sin GPU dedicada de gama alta gracias a la versión GGUF cuantizada, ofreciendo autocompletado y generación de código sin enviar el código a servicios externos.
- **Autocompletado en editores y entornos de desarrollo**: al ser un instruct de código, es adecuado para integrarse en extensiones de editor o pipelines de revisión de código mediante llama.cpp u Ollama.
- **Generación de documentación técnica**: el modelo puede redactar docstrings, comentarios y documentación para bases de código a partir de fragmentos de código fuente.
- **Prototipado rápido en entornos sin GPU de centro de datos**: al pesar 7B y estar en GGUF, puede desplegarse en portátiles y equipos de escritorio para pruebas de evaluación.
- **Evaluación de modelos de código en pipelines de investigación**: útil como baseline local para comparar cuantizaciones frente al modelo original en safetensors.
- **Traducción y transformación de código entre lenguajes**: tareas típicas de modelos coder-instruct, siempre sujetas a verificación posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita; para un modelo de 7.612.810.240 parámetros en GGUF se puede estimar que las cuantizaciones de 4 bits ocupan alrededor de 4-5 GB y las de 8 bits alrededor de 8 GB, aunque el repositorio no detalla los niveles publicados.
- **GPU recomendadas**: no disponibles en la información proporcionada.
- **Compatibilidad con GPU de consumo**: previsible al tratarse de un modelo 7B cuantizado en GGUF, apto para GPUs de consumo con suficiente VRAM, pero sin confirmación en la model card.
- **Opciones de despliegue**: llama.cpp y Ollama son las opciones naturales para formato GGUF; vLLM y TGI pueden soportar GGUF con configuración adicional, pero no se documenta en el repo.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se proporcionan modelos comparables específicos en la información disponible. Como referencia estructural, este repositorio se compara consigo mismo en su versión original:

| Modelo | Parámetros | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| DevQuasar/IQuestLab.IQuest-Coder-V1-7B-Instruct-GGUF | 7,61 B | GGUF | no disponible | Hugging Face |
| IQuestLab/IQuest-Coder-V1-7B-Instruct | no disponible | no disponible | no disponible | Hugging Face |

Otros modelos de código 7B comparables (por ejemplo familia Qwen-Coder o CodeLlama) no se han incluido porque la información de la búsqueda web no los documenta para esta ficha.

## Limitaciones y advertencias

- **Licencia no disponible**: no consta la licencia del modelo cuantizado ni la del modelo base, por lo que el uso comercial no puede considerarse autorizado sin verificar el repositorio original de IQuestLab.
- **Idiomas no especificados**: no se documenta el soporte multilingüe; no asumir capacidades fuera del inglés o del dominio de código.
- **Benchmarks ausentes**: sin resultados publicados en la información disponible, no se puede validar el rendimiento frente al modelo sin cuantizar ni frente a competidores.
- **Posible degradación por cuantización**: la cuantización a GGUF puede afectar a la calidad de generación de código en niveles bajos (4 bits o inferior), algo no cuantificado en el repo.
- **Riesgo de alucinación en código**: los modelos coder-instruct pueden generar APIs, funciones o importaciones inexistentes; requiere verificación en producción.
- **Contexto desconocido**: al no documentarse la ventana de contexto, no conviene asumir longitudes elevadas para casos de uso que dependan de ficheros extensos.
- **Sesgos**: no disponibles en la información proporcionada.
- **Modelo orientado a instrucciones**: no debe usarse como base para fine-tuning sin revisar la model card original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/DevQuasar/IQuestLab.IQuest-Coder-V1-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/IQuestLab/IQuest-Coder-V1-7B-Instruct
- Web del autor de la cuantización: https://devquasar.com
- Repositorio GitHub de DevQuasar: https://github.com/csabakecskemeti/devquasar
- Proveedor mencionado en la model card: https://www.civo.com
