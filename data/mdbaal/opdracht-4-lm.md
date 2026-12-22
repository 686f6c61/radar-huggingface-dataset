# MDBaal/opdracht-4-lm

## Resumen

`MDBaal/opdracht-4-lm` es un repositorio de Hugging Face que no contiene un modelo entrenado propio, sino una demo de aplicacion Gradio (`app.py`) que envuelve el modelo `Qwen/Qwen2.5-0.5B-Instruct` para tareas de chat. El autor es el usuario MDBaal y el repositorio se presenta como un ejercicio academico (el propio identificador, "opdracht-4-lm", sugiere una practica de curso). No hay pesos, configuracion de modelo, tokenizer ni model card tecnica publicada en el repositorio.

Por tanto, la ficha tecnica debe entenderse como una ficha del modelo subyacente referenciado (Qwen2.5-0.5B-Instruct, desarrollado por Alibaba Qwen), ya que el repositorio en si no aporta informacion sobre arquitectura, entrenamiento, licencia o benchmarks propios. Cualquier dato especifico de este repositorio que no aparezca en la informacion proporcionada se marca como "no disponible".

El interes actual de este tipo de repositorios es limitado: se trata de demos educativas de despliegue de LLMs pequenos en Spaces de Hugging Face, utiles como plantilla de integracion Gradio, pero no como modelo a evaluar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en el repositorio; el modelo referenciado (Qwen2.5-0.5B-Instruct) es un transformer decoder-only |
| Parametros totales | no disponible en el repositorio; el modelo referenciado tiene 0.5B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en el repositorio; el modelo referenciado soporta hasta 32 768 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en el repositorio; el modelo referenciado es multilingue (ingles, chino y otros) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio solo declara `app.py` y `sdk: gradio`) |

## Arquitectura y entrenamiento

El repositorio no incluye informacion sobre arquitectura ni proceso de entrenamiento. La model card solo describe una aplicacion Gradio (`sdk_version: "6.34.0"`, `app_file: app.py`) para demostrar `Qwen/Qwen2.5-0.5B-Instruct`, con instrucciones de arranque local mediante `.venv/bin/python app.py`.

El modelo referenciado, Qwen2.5-0.5B-Instruct, es un transformer decoder-only de 0.5 mil millones de parametros, afinado por instrucciones por Alibaba Qwen, con soporte de contexto largo (hasta 32 768 tokens segun la documentacion publica del modelo). No se dispone en la informacion proporcionada de detalles sobre tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones tecnicas especificas de este repositorio.

## Capacidades

- Generacion de texto conversacional en modo chat, segun la descripcion de la demo ("Gradio-chatapplicatie").
- El modelo referenciado Qwen2.5-0.5B-Instruct soporta generacion de texto, razonamiento basico, codigo y matematicas elementales, aunque con el limite propio de un modelo de 0.5B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para este repositorio.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible en el repositorio; el modelo referenciado es multilingue.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Demo educativa de chat en Gradio: el repositorio sirve para desplegar una interfaz web minima de chat sobre Qwen2.5-0.5B-Instruct en un Space de Hugging Face, util en cursos y talleres.
- Plantilla de integracion Gradio + transformers: permite a desarrolladores noveles ver el flujo minimo de carga de un modelo instruct y su exposicion via `app.py`.
- Pruebas de concepto de bajo coste: al usar un modelo de 0.5B, la demo puede ejecutarse en CPU o en GPUs consumer sin requisitos de memoria elevados.
- Evaluacion rapida de calidad conversacional de modelos pequenos: sirve para comparar respuestas de Qwen2.5-0.5B-Instruct frente a otros modelos de tamano similar antes de invertir en modelos mayores.
- Entorno de aprendizaje de despliegue: el uso de `.venv/bin/python app.py` y `sdk: gradio` lo hace adecuado para practicas de empaquetado de aplicaciones de IA.
- Referencia para ejercicios academicos: el identificador "opdracht-4-lm" indica que puede reutilizarse como ejemplo de entrega de practica en asignaturas de procesamiento de lenguaje natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en el repositorio. Para el modelo referenciado Qwen2.5-0.5B-Instruct, en cuantizacion de 16 bits se estiman aproximadamente 1-2 GB de VRAM, y en cuantizaciones de 4-8 bits menos de 1 GB, aunque estos datos no provienen de la informacion proporcionada.
- GPU recomendadas: no disponible. Un modelo de 0.5B puede ejecutarse en GPUs consumer modestas (por ejemplo, GTX 1650 o superiores) o incluso en CPU, pero no se aporta confirmacion en el repositorio.
- Cabe en consumer GPU: previsiblemente si, dado el tamano del modelo referenciado, aunque no se detalla en la informacion proporcionada.
- Opciones de despliegue: la demo usa Gradio (`sdk: gradio`, `sdk_version: "6.34.0"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no publica datos que permitan comparar rendimiento con alternativas. Como referencia contextual, el modelo referenciado (Qwen2.5-0.5B-Instruct) pertenece a la familia Qwen2.5, que incluye variantes de 0.5B, 1.5B, 3B, 7B, 14B y 32B, pero no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni configuracion de modelo: no es un modelo descargable, sino una aplicacion Gradio.
- No se especifica licencia, lo que impide determinar si su uso comercial es posible.
- No se declaran idiomas soportados; la model card esta en neerlandes, pero no hay informacion sobre el idioma de las respuestas del modelo.
- El modelo referenciado (Qwen2.5-0.5B-Instruct) es de muy pequeno tamano, por lo que cabe esperar alucinaciones frecuentes, razonamiento limitado y baja fiabilidad en tareas complejas.
- No hay informacion sobre sesgos conocidos ni sobre datos de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, sin senales de mantenimiento ni de uso en produccion.
- La fecha de creacion (2026-12-22) es posterior a la fecha actual en el momento de redactar esta ficha, lo que sugiere que el repositorio puede ser un ejercicio o una entrada de prueba.
- No se recomienda su uso en produccion sin antes verificar la licencia y el modelo subyacente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MDBaal/opdracht-4-lm
- Modelo referenciado en la model card: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
