# larql/pythia-1b

## Resumen

`larql/pythia-1b` es un contenedor VINDEX3 publicado por el usuario `larql` que empaqueta los pesos originales en F16 del modelo Pythia-1B de EleutherAI (checkpoint final) junto con la estructura del modelo como un grafo ejecutable e inspeccionable. No es un modelo nuevo ni un fine-tuning: es una recodificación del modelo base `EleutherAI/pythia-1b` para el runtime LARQL, una herramienta orientada a la inspección y la intervención sobre el comportamiento interno de redes neuronales.

El interés de esta ficha es acotado: sirve para desarrolladores que quieran ejecutar Pythia-1B desde LARQL, capturar activaciones con LQL o aplicar intervenciones sobre capas concretas. El contenedor reproduce fielmente la arquitectura de Pythia, incluyendo su ejecución en paralelo de atención y FFN sobre el residual entrante a cada capa y la rotación de un cuarto de cada cabeza de atención.

Al tratarse de un modelo base sin plantilla de chat y sin pipeline declarado, su uso previsto es la generación de texto y la experimentación de interpretabilidad, no el despliegue conversacional en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Pythia-1B de EleutherAI), con atención y FFN en paralelo sobre el residual entrante y rotación parcial de cabezas |
| Parametros totales | 1.000 millones (Pythia-1B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el contenedor incluye los pesos originales en F16 |
| Idiomas soportados | No disponibles (modelo base entrenado principalmente en ingles segun la documentacion de Pythia) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor VINDEX3 (pesos F16 mas grafo estructural ejecutable) para el runtime LARQL |
| Tamano del repositorio | 2.0 GB |
| Modelo base | EleutherAI/pythia-1b (commit f73d7dcc545c8bd326d8559c8ef84ffe92fea6b2) |
| Libreria | larql |
| Requisito de runtime | LARQL posterior a v0.6.1 (v0.6.1 y anteriores no pueden ejecutar este contenedor) |

## Arquitectura y entrenamiento

El contenedor no introduce entrenamiento nuevo: repaqueta sin modificar los pesos F16 del checkpoint final de Pythia-1B de EleutherAI, un transformer decoder-only denso de 1.000 millones de parámetros. La particularidad que LARQL declara y respeta es la del bloque de Pythia: atención y FFN se ejecutan en paralelo sobre el residual que entra en cada capa, y cada cabeza de atención rota un cuarto de sus dimensiones. El contenedor añade a los pesos un grafo estructural ejecutable e inspeccionable, lo que permite capturar activaciones e intervenir sobre el cómputo.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens vistos ni sobre si hubo fases de ajuste por preferencias (RLHF/DPO). La model card indica únicamente que se trata de un modelo base, sin plantilla de chat, y remite a `PROVENANCE.md` para verificación y digests de la conversión.

## Capacidades

- Generación de texto autoregresiva (modelo base, completado de texto sin formato conversacional).
- Captura e intervención de activaciones mediante LQL sobre el grafo estructural expuesto por el contenedor.
- Inspección de la estructura interna del modelo (capas, cabezas, bloques) como grafo ejecutable.
- Ejecución en CPU según la model card.
- No soporta tool calling ni function calling de forma nativa (modelo base sin plantilla de chat).
- No soporta modo thinking, visión ni audio.
- Capacidades multilingües no documentadas en la información disponible.
- Exportación a GGUF y composición `INSERT` no soportadas actualmente (rechazadas con motivo explícito).
- Aceleración Metal no soportada todavía.

## Casos de uso

- Investigación de interpretabilidad: ejecutar Pythia-1B desde LARQL y capturar activaciones con LQL para analizar cómo se representa la información en capas y cabezas concretas, aprovechando que el contenedor expone la estructura como grafo inspeccionable.
- Intervenciones controladas sobre el cómputo: aplicar ediciones sobre componentes específicos del grafo (por ejemplo, cabezas de atención o bloques FFN) para estudiar el efecto en la generación, algo que el formato VINDEX3 permite de forma declarativa.
- Reproducción de experimentos académicos: disponer de los pesos F16 sin modificar de Pythia-1B en un contenedor con digests de procedencia, útil para replicar resultados publicados sobre este modelo base.
- Docencia y formación en mecánica interna de transformers: usar la inspección del grafo para mostrar la ejecución en paralelo de atención y FFN y la rotación parcial de cabezas en un modelo de 1.000 millones de parámetros que cabe en un equipo de sobremesa.
- Prototipado de pipelines de evaluación de modelos base: generar completados de texto en CPU con `larql run` para pruebas rápidas de prompts sin depender de GPU.
- Verificación de conversiones: comparar el comportamiento del contenedor VINDEX3 frente al checkpoint original de EleutherAI para validar que la recodificación preserva la salida del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2.0 GB y los pesos están en F16, por lo que se requiere del orden de 2 GB de memoria para los pesos más el overhead del grafo y del runtime.
- GPU recomendadas: no disponibles; la model card indica ejecución en CPU y que Metal no está soportado todavía.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos (2 GB en F16), pero la información proporcionada no confirma soporte de aceleración por GPU en LARQL.
- Opciones de despliegue: runtime LARQL (versión posterior a v0.6.1), con los comandos `larql pull larql/pythia-1b` y `larql run larql/pythia-1b "..."`. No hay soporte de exportación a GGUF, por lo que llama.cpp, Ollama o TGI no son aplicables a este contenedor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| larql/pythia-1b | 1.000 M | No disponible | Contenedor VINDEX3 (LARQL) | Apache 2.0 | Pesos F16 sin modificar de Pythia-1B más grafo inspeccionable; solo CPU |
| EleutherAI/pythia-1b | 1.000 M | No disponible en la informacion | Safetensors (formato original de Pythia) | Apache 2.0 | Modelo base original; ejecutable con transformers y runtimes estándar |
| Otros modelos de 1.000 M | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación relevante es con el propio modelo base: `larql/pythia-1b` no mejora las capacidades de `EleutherAI/pythia-1b`, sino que cambia el formato y el runtime para habilitar inspección e intervención.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no está ajustado para instrucciones ni para diálogo multi-turno.
- Riesgo de alucinación propio de un modelo base de 1.000 millones de parámetros entrenado sin fases de alineación documentadas en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada; al derivar de Pythia, hereda los sesgos del modelo original.
- Idiomas: la model card no declara idiomas soportados; Pythia se entrenó principalmente en inglés según su documentación original.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenedor requiere LARQL posterior a v0.6.1, lo que condiciona el despliegue.
- Funcionalidades no soportadas: Metal, exportación a GGUF y composición `INSERT` están rechazadas explícitamente por el runtime.
- Solo ejecución en CPU según la model card, lo que limita el throughput en comparación con runtimes con aceleración GPU.
- El contenedor tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de adopción ni mantenimiento comunitario.
- La fecha de creación del repositorio (2026-12-23) es posterior a la fecha actual de referencia habitual; conviene verificar la procedencia en `PROVENANCE.md` antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larql/pythia-1b
- Modelo base: https://huggingface.co/EleutherAI/pythia-1b
- Proyecto VINDEX3: https://vindex3.org
- Repositorio LARQL: https://github.com/chrishayuk/larql
- Procedencia y digests: PROVENANCE.md dentro del repositorio de Hugging Face
