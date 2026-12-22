# mkan1ewski/mermaid-qwen3-4b-lora-2000

## Resumen

`mkan1ewski/mermaid-qwen3-4b-lora-2000` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507` para una tarea muy concreta: convertir una descripción en polaco de un proceso de negocio en código Mermaid sin formato adicional (`flowchart` o `sequenceDiagram`), o bien devolver la cadena literal `BRAK_PROCESU` cuando el texto de entrada no describe ningún proceso. El autor es el usuario de Hugging Face `mkan1ewski` y el modelo se publica bajo licencia Apache 2.0.

La relevancia práctica está en su especialización extrema y en las métricas publicadas por el autor: frente al modelo base, el adaptador mejora el F1 de nodos de 0,77 a 0,92 y el F1 de aristas de 0,63 a 0,79, y eleva los diagramas que renderizan correctamente de 114/125 a 124/125 sobre un conjunto de prueba de 125 diagramas más 5 textos fuera de alcance. Se entrenó con 2.000 registros sintéticos, LoRA con rango 16 y 3 épocas.

El repositorio (4,4 GB) incluye tanto el adaptador LoRA (`adapter_*`) como el modelo fusionado en cuantización q8_0 en formato GGUF (`*.gguf`), listo para ejecutarse en Ollama con su plantilla de chat, system prompt y parámetros preconfigurados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-4B-Instruct-2507) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (el recuento de parametros del repo esta sin verificar; no se infiere tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la ficha) |
| Tipos de cuantizacion | q8_0 (GGUF incluido en el repo); el adaptador LoRA se distribuye en precision PEFT |
| Idiomas soportados | Polaco (`pl`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) y GGUF (modelo fusionado q8_0) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA (rango 16) sobre `Qwen/Qwen3-4B-Instruct-2507`, un transformer denso de 4.000 millones de parámetros de la familia Qwen3. El entrenamiento se realizó durante 3 épocas sobre 2.000 registros sintéticos que emparejan descripciones de procesos en polaco con su representación en Mermaid (`flowchart` o `sequenceDiagram`), incluyendo ejemplos negativos etiquetados con la cadena `BRAK_PROCESU` para que el modelo aprenda a rechazar entradas que no describen un proceso.

La innovación técnica es de dominio más que de arquitectura: el adaptador convierte una tarea de generación abierta en una tarea de traducción estructurada con salida restringida a un vocabulario de sintaxis Mermaid y un token de rechazo explícito. El autor publica además el modelo fusionado en GGUF q8_0 con plantilla de chat, system prompt y parámetros de inferencia (temperatura 0 en evaluación) para Ollama, lo que elimina la necesidad de aplicar el adaptador manualmente en despliegues locales.

## Capacidades

- Generación de código Mermaid (`flowchart` y `sequenceDiagram`) a partir de texto descriptivo en polaco.
- Detección de entradas fuera de alcance: devuelve `BRAK_PROCESU` cuando el texto no describe un proceso.
- Salida limpia y sin envoltorios: el modelo emite únicamente el código Mermaid, sin markdown ni explicaciones, según la model card.
- Conversacional: el repositorio está etiquetado como `conversational` y `endpoints_compatible`, con plantilla de chat incluida en el GGUF.
- Especialización monolingüe en polaco: no se documenta soporte para otros idiomas.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Documentación automática de procesos internos: a partir de actas o descripciones en polaco de un flujo de trabajo (por ejemplo, un procedimiento de compras), el modelo genera el diagrama Mermaid listo para insertar en un README, una wiki o una página de Confluence. La salida restringida a sintaxis Mermaid evita post-procesado.
- Generación de diagramas de secuencia en ingeniería de software: descripciones de interacciones entre servicios en polaco se traducen a `sequenceDiagram`, útil para documentar integraciones en equipos cuyo idioma de trabajo es el polaco.
- Integración en pipelines de documentación continua: el GGUF q8_0 con parámetros preconfigurados permite invocar el modelo desde Ollama en un paso de CI que regenere diagramas a partir de ficheros de especificación en texto.
- Filtrado de entradas en herramientas de diagramación: el token `BRAK_PROCESU` actúa como clasificador de alcance, de modo que una aplicación puede descartar textos que no describen procesos antes de intentar renderizar un diagrama.
- Asistencia en herramientas internas de BPM: un formulario donde el usuario describe un procedimiento en polaco y el modelo devuelve el diagrama Mermaid para previsualización inmediata, con la ventaja de que 124 de 125 diagramas del conjunto de prueba renderizan correctamente.
- Migración de documentación heredada: conversión masiva de descripciones textuales de procesos almacenadas en sistemas legacy a diagramas versionables en Git, aprovechando que el modelo base de 4B cabe en hardware modesto y el adaptador es ligero.
- Evaluación de calidad de descripciones: el modelo puede señalar descripciones ambiguas o incompletas devolviendo `BRAK_PROCESU`, lo que sirve como señal para pedir al autor del texto que complete la descripción.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (conjunto de prueba de 125 diagramas y 5 textos fuera de alcance, zero-shot, temperatura 0):

| Metrica | Modelo base | Este modelo |
|---|---|---|
| F1 de nodos | 0,77 | 0,92 |
| F1 de aristas | 0,63 | 0,79 |
| Diagramas que renderizan | 114 de 125 | 124 de 125 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 4,4 GB e incluye el modelo fusionado en GGUF q8_0, por lo que el peso en disco del GGUF q8_0 es del orden de varios GB (el tamaño exacto del fichero no se detalla en la información proporcionada).
- GPU recomendadas: no especificadas por el autor. Por el tamaño del modelo base (Qwen3-4B), es previsible que funcione en GPU consumer con suficiente VRAM para un modelo de 4B en q8_0, pero no hay datos confirmados en la ficha.
- Cabe en GPU consumer: no confirmado en la información disponible; el autor proporciona instrucciones para ejecutarlo con Ollama, lo que sugiere despliegue en equipos locales.
- Opciones de despliegue: Ollama (comando documentado: `ollama run hf.co/mkan1ewski/mermaid-qwen3-4b-lora-2000:Q8_0`), y aplicación del adaptador PEFT sobre el modelo base con frameworks compatibles con LoRA. El repositorio está etiquetado como `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mkan1ewski/mermaid-qwen3-4b-lora-2000` | Base 4B + LoRA r16 | No disponible | F1 nodos 0,92; F1 aristas 0,79; 124/125 renderizan | Apache 2.0 | Hugging Face (adaptador + GGUF) |
| `Qwen/Qwen3-4B-Instruct-2507` (modelo base) | 4B | No disponible en esta ficha | F1 nodos 0,77; F1 aristas 0,63; 114/125 renderizan | Apache 2.0 | Hugging Face |
| Otros modelos especializados en Mermaid | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos es frente a su propio modelo base; no se dispone de información sobre alternativas especializadas en generación de Mermaid para comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Especialización monolingüe en polaco: el modelo está entrenado y evaluado solo con descripciones en polaco; su comportamiento con otros idiomas no está documentado.
- Entrenamiento con datos sintéticos (2.000 registros): el rendimiento en descripciones reales, con ruido, jerga o estructuras atípicas, puede diferir del obtenido en el conjunto de prueba.
- Alcance restringido a dos tipos de diagrama (`flowchart` y `sequenceDiagram`); no se documenta soporte para otros tipos de Mermaid (gantt, classDiagram, stateDiagram, etc.).
- Riesgo de alucinación: como todo modelo generativo, puede inventar pasos o relaciones no presentes en la descripción; el F1 de aristas de 0,79 indica que aproximadamente una quinta parte de las relaciones no coincide con la referencia.
- El token de rechazo `BRAK_PROCESU` es una cadena literal en polaco; las aplicaciones que lo consuman deben gestionarlo explícitamente.
- El recuento de parámetros del repositorio está sin verificar según la propia información de Hugging Face; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; no se documentan restricciones adicionales.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mkan1ewski/mermaid-qwen3-4b-lora-2000
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
