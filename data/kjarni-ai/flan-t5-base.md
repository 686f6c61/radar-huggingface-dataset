# kjarni-ai/flan-t5-base

## Resumen

flan-t5-base es un modelo de lenguaje texto-a-texto desarrollado originalmente por Google Research, resultado del ajuste por instrucciones (instruction tuning) del modelo T5 sobre la coleccion Flan, que agrupa mas de 1.000 tareas. Con 247.577.856 parametros (aproximadamente 250 millones), pertenece a la familia T5 de arquitectura encoder-decoder y esta disenado para seguir instrucciones breves en formato de prompt, como traduccion, resumen o respuesta a preguntas.

El repositorio kjarni-ai/flan-t5-base no introduce cambios en el modelo: los pesos en safetensors, la configuracion y el tokenizer son identicos byte a byte a los de google/flan-t5-base en la revision 7bcac572ce56db69c1ea7c8af255c5d7c9672fc2. Su proposito es servir como artefacto de despliegue para Kjarni, una libreria nativa (Rust, con bindings para Python, C#, C++, Go) que ejecuta el modelo localmente sin runtime de Python, sin PyTorch ni ONNX Runtime. En la practica, este repositorio existe para que el modelo pueda descargarse y ejecutarse de forma offline desde una unica libreria nativa.

Es relevante ahora porque demuestra un patron de distribucion de modelos orientado a inferencia embebida y sin dependencias pesadas: el modelo pesa unos 990 MB y se descarga en el primer uso. El caso de uso principal documentado por el autor es la traduccion entre ingles, aleman y frances, aunque el propio autor advierte que la calidad esta muy por debajo de un modelo de traduccion dedicado y recomienda alternativas como opus-mt-en-de u opus-mt-de-en para pares ingles-aleman.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5), ajustado por instrucciones (Flan) |
| Parametros totales | 247.577.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (T5 base usa posiciones relativas; la model card remite al paper original) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, de, fr (segun la model card; el modelo original soporta mas, pero no se detalla aqui) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (se omiten las copias PyTorch, TensorFlow y Flax) |

## Arquitectura y entrenamiento

El modelo es un T5 estandar, es decir, un transformer con encoder y decoder completos y 250 millones de parametros, entrenado originalmente por Google con el objetivo span corruption y posteriormente ajustado por instrucciones sobre la coleccion Flan, que reune mas de 1.000 tareas formuladas como instrucciones en lenguaje natural. El resultado es un modelo que acepta prompts del tipo "translate English to German: ...", "summarize: ..." o una pregunta directa, y devuelve texto como salida. No se documentan en la informacion disponible detalles sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; la model card remite al paper arXiv:2210.11416 y a la model card original de Google para esos datos.

La innovacion relevante de este repositorio no esta en el modelo sino en su empaquetado: los pesos se sirven en safetensors y se ejecutan mediante la libreria Kjarni, que realiza la inferencia de forma nativa sin Python ni frameworks de deep learning. Segun el autor, la generacion con Kjarni produce la misma salida que `generate` de transformers con 4 beams para la frase de ejemplo, lo que sugiere una implementacion de decodificacion por haz (beam search) equivalente. No se documentan tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto texto-a-texto: traduccion, resumen y respuesta a preguntas a partir de instrucciones breves.
- Traduccion entre ingles, aleman y frances, con codigos de idioma como `en`, `de`, `fr` (el autor menciona tambien `es` y `ro` como codigos aceptados por la libreria, aunque los idiomas declarados en la model card son en, de y fr).
- Seguimiento de instrucciones en formato prompt ("translate English to German: ...", "summarize: ...").
- Ejecucion offline y local mediante libreria nativa, sin runtime de Python, PyTorch, ONNX Runtime ni servidor.
- Integracion multilingue desde Python, Rust, C#, C++ (C++23) y Go a traves de los bindings de Kjarni.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion embebida en aplicaciones de escritorio o moviles: el modelo se descarga una vez (unos 990 MB) y se ejecuta localmente a traves de la libreria nativa, sin depender de una API externa ni de conectividad, lo que encaja en productos que requieren funcionamiento offline.
- Traduccion de cadenas de interfaz y contenido en pipelines de localizacion: para pares en-de y en-fr con frases cortas, el modelo puede integrarse en scripts de build o en herramientas internas mediante los bindings de Python o Go, aceptando la calidad limitada a cambio de cero coste por token.
- Prototipado rapido de funcionalidades de resumen y respuesta a preguntas: al ser un modelo texto-a-texto que sigue instrucciones breves, sirve para validar flujos de resumen o QA en entornos con recursos limitados antes de invertir en modelos mayores.
- Despliegue en entornos con restricciones de dependencias: equipos que no pueden instalar PyTorch o Python en produccion pueden usar el modelo desde Rust, C++ o C# a traves de la libreria Kjarni, reduciendo la superficie de dependencias.
- Educacion y experimentacion: su tamano (250 millones de parametros) y su licencia Apache 2.0 lo hacen adecuado para ensenar arquitecturas encoder-decoder y ajuste por instrucciones, o para experimentar con traduccion sin infraestructura GPU dedicada.
- Traduccion de textos internos de baja criticidad: para correos, notas o documentacion interna en-de y en-fr donde un error ocasional es tolerable, el modelo ofrece una solucion local y gratuita; el autor recomienda explicitamente usar modelos dedicados cuando la calidad es prioritaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper arXiv:2210.11416 y a la model card original de google/flan-t5-base para datos de evaluacion, pero no incluye cifras propias.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 247,6 millones de parametros en precision completa (fp32) los pesos ocupan aproximadamente 990 MB, y en fp16 alrededor de 500 MB, aunque estas cifras son estimaciones a partir del tamano de parametros y no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamano, el modelo es apto para GPU de consumo, pero la informacion proporcionada no especifica modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo, aunque no se confirma en la documentacion disponible.
- Opciones de despliegue: la via documentada es la libreria Kjarni (CLI, Python, Rust, C#, C++, Go). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor solo indica que la salida coincide con `generate` de transformers con 4 beams para una frase de ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kjarni-ai/flan-t5-base | 247,6 M | no disponible | Apache 2.0 | Hugging Face, via Kjarni | Copia identica de google/flan-t5-base; enfoque en inferencia nativa offline |
| kjarni-ai/flan-t5-large | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face, via Kjarni | Segun el autor, tres veces el tamano y mas preciso |
| kjarni-ai/opus-mt-en-de | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face, via Kjarni | Modelo de traduccion dedicado; el autor lo recomienda por encima de flan-t5-base para en-de |
| kjarni-ai/opus-mt-de-en | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face, via Kjarni | Modelo de traduccion dedicado para de-en |

## Limitaciones y advertencias

- Calidad de traduccion limitada: el propio autor advierte que la calidad esta muy por debajo de un modelo de traduccion dedicado y que frases cortas pueden devolverse sin traducir o con errores, igual que en el modelo original.
- Idiomas: la model card declara solo en, de y fr; el autor menciona codigos como `es` o `ro` como aceptados por la libreria, pero no se garantiza la calidad en esos idiomas.
- Riesgo de alucinacion: no se documenta de forma especifica, pero al ser un modelo generativo texto-a-texto es susceptible de producir contenido incorrecto, especialmente en tareas abiertas.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada; la model card remite a la documentacion original de Google para ese analisis.
- Licencia: Apache 2.0, lo que permite uso comercial, pero el autor aclara que Kjarni y este alojamiento no estan afiliados ni respaldados por Google.
- Dependencia de la libreria Kjarni: el valor anadido del repositorio depende de esa libreria; fuera de ella, el modelo es una copia sin cambios de google/flan-t5-base y puede usarse con las herramientas habituales de transformers.
- Sin datos de benchmarks ni de rendimiento en la informacion disponible, lo que dificulta una evaluacion cuantitativa previa al despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/flan-t5-base
- Modelo original: https://huggingface.co/google/flan-t5-base
- Paper: https://arxiv.org/abs/2210.11416
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Binding de Go: https://github.com/kjarni-ai/kjarni-go
- Modelo de traduccion en-de: https://huggingface.co/kjarni-ai/opus-mt-en-de
- Modelo de traduccion de-en: https://huggingface.co/kjarni-ai/opus-mt-de-en
- Version mayor: https://huggingface.co/kjarni-ai/flan-t5-large
