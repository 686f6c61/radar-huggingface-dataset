# ggufvault/Mellum2.1-12B-A2.5B-Thinking-GGUF

## Resumen

Mellum2.1-12B-A2.5B-Thinking-GGUF es una cuantizacion en formato GGUF del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking, publicada por el usuario ggufvault en Hugging Face el 24 de diciembre de 2026. Se trata de un modelo de generacion de texto conversacional con arquitectura Mixture of Experts (MoE), a juzgar por la nomenclatura "12B-A2.5B" y el campo de parametros activos implicito: 12.149.923.072 parametros totales, con aproximadamente 2.500 millones activos por token segun la convencion del nombre. La variante "Thinking" sugiere que el modelo esta entrenado para razonamiento explicito mediante etiquetas think.

El modelo base procede de JetBrains, lo que vincula la familia Mellum al ecosistema de herramientas de desarrollo de JetBrains. La relevancia practica de esta publicacion radica en ofrecer pesos cuantizados con tecnica imatrix, compatibles con endpoints de inferencia y con la libreria transformers, lo que facilita el despliegue en entornos locales y servidores con menos recursos que los necesarios para los pesos completos. El repositorio ocupa 34.9 GB y acumula 782 descargas en sus primeros dos dias de publicacion.

Los metadatos disponibles son escasos (model card practicamente vacia, sin detalles de arquitectura, entrenamiento ni benchmarks), por lo que esta ficha documenta explicitamente los datos ausentes. El modelo esta etiquetado como solo ingles y bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) inferida por la nomenclatura 12B-A2.5B; detalles internos no disponibles |
| Parametros totales | 12.149.923.072 (~12,15 mil millones) |
| Parametros activos | ~2.5 mil millones segun la nomenclatura del nombre (dato no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con tecnica imatrix; niveles concretos no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 34.9 GB); libreria declarada en el Hub: transformers |

## Arquitectura y entrenamiento

La informacion disponible no permite detallar la arquitectura interna. Por la nomenclatura "12B-A2.5B" se deduce un diseno Mixture of Experts con aproximadamente 12.150 millones de parametros totales y unos 2.500 millones activos por token, patron habitual en modelos dispersos de ultima generacion. La etiqueta "Thinking" indica capacitacion o configuracion para generar razonamiento explicito con etiquetas think antes de la respuesta final, aunque no se aportan detalles sobre si el modo de razonamiento es opcional o permanente.

No hay datos sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF, DPO u otra alineacion, ni sobre innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, etc.). La cuantizacion GGUF publicada emplea la tecnica imatrix (matrices de importancia) para minimizar la perdida de calidad al comprimir los pesos, un metodo estandar para modelos MoE en el ecosistema llama.cpp. El autor del modelo base es JetBrains; el publicador de esta cuantizacion es el usuario ggufvault.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multirronda (etiqueta "conversational").
- Razonamiento explicito mediante etiquetas think, heredado de la variante Thinking del modelo base.
- Ejecucion compatible con endpoints de inferencia (etiqueta "endpoints_compatible").
- Capacidad desconocida de tool calling / function calling: no disponible.
- Capacidad desconocida de agentes y razonamiento multipaso: no disponible, aunque el modo razonamiento podria habilitarlo parcialmente.
- Capacidades de codigo y matematicas: no documentadas, pese al origen JetBrains del modelo base.
- Capacidades de vision o audio: no disponibles.
- Multilingue: no, solo ingles segun los metadatos.

## Casos de uso

- Asistente conversacional en ingles: el modelo gestiona dialogos multirronda encadenados gracias a su naturaleza conversacional, aunque sin contexto documentado se desconoce el limite real de turnos razonables.
- Razonamiento y resolucion de problemas paso a paso: el modo Thinking genera cadenas de razonamiento observables antes de responder, util para tareas de analisis de problemas complejos.
- Prototipado local en estaciones de trabajo con GPU de consumo: la cuantizacion GGUF permite ejecutar un modelo MoE de 12B con menor huella de memoria que los pesos completos.
- Despliegue en servidores sin GPU de datacenter: la compatibilidad con endpoints y con llama.cpp facilita servir el modelo en CPU o GPU modestas con llama-server y un cliente compatible con la API de OpenAI.
- Evaluacion y pruebas de cuantizaciones: util para investigadores que quieren comparar la calidad del modelo con imatrix frente a los pesos completos en un formato portable.
- Generacion de texto batch en pipelines de datos en ingles: ejecucion embebida con transformers sobre GGUF para tareas de clasificacion, resumen o reescritura off-line.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se especifican niveles de cuantizacion concretos. Como referencia orientativa generica, un GGUF de un modelo MoE de ~12B suele requerir entre 7 y 25 GB segun el nivel (Q4 a Q8/f16), pero estos valores no estan confirmados para este repositorio.
- GPU recomendadas: no disponibles. Un modelo MoE de ~2.5B activos puede ejecutarse con buen throughput en GPU de consumo si la cuantizacion elegida cabe en memoria.
- GPU de consumo: probablemente si, pero sin niveles de cuantizacion documentados no puede confirmarse ninguna tarjeta concreta.
- Opciones de despliegue: llama.cpp, llama-server (endpoints), Ollama (con importacion manual del GGUF), y transformers con soporte GGUF; vLLM y TGI no estan confirmados para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Thinking-GGUF | 12,15B totales, ~2.5B activos (nomenclatura) | No disponible | Apache 2.0 | GGUF en HF | Cuantizacion imatrix del modelo JetBrains |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking | 12,15B totales, ~2.5B activos (nomenclatura) | No disponible | Apache 2.0 | Pesos completos en HF | Modelo base sin cuantizar |
| No disponibles | - | - | - | - | No se conocen alternativas comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Model card practicamente vacia: faltan contexto, datos de entrenamiento, benchmarks y guia de uso, lo que impide validar el rendimiento del modelo de forma objetiva.
- Solo ingles: no soporta castellano ni otros idiomas segun los metadatos.
- Riesgo de alucinacion: desconocido pero esperable en modelos conversacionales sin datos de alineacion documentados.
- Sesgos: no documentados.
- La cuantizacion GGUF introduce perdida de precision respecto a los pesos completos; el impacto concreto de imatrix en este modelo no ha sido medido.
- Licencia Apache 2.0: permite uso comercial y modificaciones, sin restrictiones conocidas mas alla de la atribucion y avisos estandar.
- Origen no oficial: la cuantizacion la publica un tercero (ggufvault), no JetBrains, por lo que la integridad de los pesos depende de esa fuente.
- El modo Thinking puede incrementar la longitud de las respuestas y el coste de inferencia; no se especifica si puede desactivarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- No se dispone de otros enlaces (papers, blogs, demos) en la informacion proporcionada.
