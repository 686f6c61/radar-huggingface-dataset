# alphaedge-ai/granite-4.0-1b-kor-32768

## Resumen

`alphaedge-ai/granite-4.0-1b-kor-32768` es una version recortada del modelo `ibm-granite/granite-4.0-1b` de IBM Research, optimizada para coreano mediante reduccion de vocabulario. El autor del ajuste es alphaedge-ai y aplica la tecnica de *trimming* documentada por Hugging Face, que elimina del tokenizador los tokens poco frecuentes en el idioma objetivo.

El resultado es un modelo de 1.493.338.112 parametros frente a los 1.631.750.144 del original (un 8,48 % menos), con un vocabulario reducido de 100.352 a 32.768 tokens (un 67,35 % menos). La arquitectura subyacente es `granitemoehybrid`, la familia híbrida de Granite 4.0, orientada a generacion de texto conversacional y despliegue con huella de memoria reducida.

Su relevancia practica es acotada pero clara: permite ejecutar un modelo de ~1,5 B en entornos con restricciones de VRAM o RAM y con tokenizador mas compacto, a costa de perder cobertura lexica fuera del coreano. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoEHybrid (`granitemoehybrid`) |
| Parametros totales | 1.493.338.112 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el sufijo 32768 del nombre alude al tamano de vocabulario, no a la ventana de contexto) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | coreano (`ko`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano del repo 3,0 GB, libreria `transformers`, pipeline `text-generation`, 75 descargas y 0 likes en el momento de la consulta. Fecha de creacion 2026-03-09, ultima actualizacion 2026-12-14. Modelo base: `ibm-granite/granite-4.0-1b` (relacion declarada: `quantized`).

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `granitemoehybrid` de Granite 4.0, que combina capas de atencion con mecanismos de estado recurrente dentro de un diseno hibrido; no obstante, la model card no detalla la configuracion interna concreta (numero de capas, dimensiones, ratio de mezcla). El modelo no se ha reentrenado: es un derivado del checkpoint `ibm-granite/granite-4.0-1b` tras aplicar el procedimiento de *trimming* de vocabulario.

El proceso de trimming se apoya en un dataset de mineria de 200.000 textos procedentes de `lbourdois/fineweb-2-trimming`. A partir de esas muestras se identifican los tokens realmente usados en coreano y se conservan los 32.768 mas relevantes, descartando el resto del vocabulario original. No se documenta en la informacion disponible si hubo ajuste fino posterior, RLHF, DPO ni que volumen de tokens de entrenamiento del modelo original subyace.

## Capacidades

- Generacion de texto y conversacion en coreano, con plantilla de chat via `apply_chat_template`.
- Reduccion del vocabulario a 32.768 tokens, lo que reduce el tamano de la matriz de embeddings y la huella de memoria.
- Modelo de proposito general heredado de Granite 4.0 1B; las capacidades especificas de razonamiento, codigo o matematicas del base no se detallan en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al coreano por diseno; el propio autor advierte que puede rendir mal en otros idiomas al haberse eliminado tokens poco frecuentes.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en coreano: el modelo puede gestionar conversaciones multi-turno con la plantilla de chat de Granite, adecuado para despliegues ligeros donde el trafico es mayoritariamente coreano y el presupuesto de memoria es reducido.
- Clasificacion y etiquetado de texto coreano: con ~1,5 B de parametros y vocabulario compacto, es viable ejecutarlo en lote sobre grandes volumenes de documentos para tareas de moderacion, enrutado o extraccion de intenciones.
- Generacion de respuestas en asistentes embebidos: su tamano permite integrarlo en aplicaciones de escritorio o moviles con cuantizacion, sirviendo de motor conversacional local en coreano.
- Prototipado rapido de pipelines NLP en coreano: al cargarse con `transformers` y `AutoModelForCausalLM`, sirve para validar prompts y flujos antes de escalar a modelos mayores.
- Resumen y reescritura de contenido coreano: util en herramientas editoriales o de soporte que procesan articulos, tickets o correos en coreano con requisitos de latencia bajos.
- Educacion y demostraciones de trimming: el modelo es un ejemplo reproducible de como reducir vocabulario y medir el impacto en tamano (8,48 % menos de parametros) para ensenar tecnicas de optimizacion de tokenizadores.
- Despliegue en entornos con GPU consumer: al caber en memoria de tarjetas de gama media con cuantizacion, permite servir un chatbot coreano en infraestructura propia sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1.493.338.112 parametros, en fp16 el peso ronda los 3 GB y en cuantizacion de 8 bits aproximadamente 1,5 GB, cifras coherentes con el tamano del repo de 3,0 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: previsiblemente si en tarjetas con 4-8 GB de VRAM tras cuantizacion, aunque el dato no esta confirmado en la documentacion.
- Opciones de despliegue: `transformers` (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/granite-4.0-1b-kor-32768 | 1.493.338.112 | 32.768 | no disponible | Apache 2.0 | Derivado trimmed para coreano |
| ibm-granite/granite-4.0-1b | 1.631.750.144 | 100.352 | no disponible | Apache 2.0 | Modelo base multilingue |
| Otros modelos de ~1-2 B para coreano | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

La comparativa directa mas solida es frente al modelo base: el trimmed reduce un 8,48 % los parametros y un 67,35 % el vocabulario, con la contrapartida de perder cobertura lexica fuera del coreano.

## Limitaciones y advertencias

- El recorte de vocabulario degrada el rendimiento en idiomas distintos del coreano; el propio autor lo advierte explicitamente.
- Riesgo de alucinacion: no evaluado en la informacion disponible, pero es un modelo de ~1,5 B y no se han publicado benchmarks que lo acoten.
- Sesgos conocidos: no disponibles; dependen del dataset de mineria (`lbourdois/fineweb-2-trimming`) y del entrenamiento original de Granite 4.0.
- Limitaciones de contexto: la longitud de contexto no esta documentada; el sufijo 32768 del nombre corresponde al tamano de vocabulario, no a la ventana.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; conviene revisar los terminos del modelo base de IBM.
- Caveat de produccion: la relacion declarada con el base es `quantized`, pero no se especifica el esquema de cuantizacion ni los pesos en otros formatos (GGUF, etc.).
- El modelo tiene 75 descargas y 0 likes, lo que indica escasa validacion comunitaria; no hay evidencia publica de evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-4.0-1b-kor-32768
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Repositorio de Granite 4.0: https://github.com/ibm-granite/granite-4.0-language-models
