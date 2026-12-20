# AethronPhantom/NexaSci

## Resumen

NexaSci es un proyecto de modelado de lenguaje cientifico desarrollado por AethronPhantom, orientado a explorar como los modelos de mezcla de expertos (MoE) pueden ayudar a investigadores a proponer hipotesis y esbozar metodologias en fisica, biologia y ciencia de materiales. El proyecto se encuentra en desarrollo activo y su objetivo declarado es asistir en tareas de generacion de texto cientifico especializado en ingles.

El repositorio contiene actualmente un unico checkpoint, NexaMOE_MINI.pt, procedente de los experimentos Mini de 2025. Segun la model card, este checkpoint conserva una etapa temprana del proyecto y las variantes mayores descritas en la hoja de ruta original no tienen pesos publicados en este repositorio. El tamano del repositorio es de 0,2 GB, lo que sugiere un modelo de dimensiones reducidas.

Es relevante ahora porque representa un caso de estudio de un proyecto MoE cientifico temprano y abierto bajo licencia Apache 2.0, aunque su estado incompleto (sin codigo de arquitectura ni preprocesado incluidos) limita su uso directo en produccion. No se dispone de especificaciones detalladas de arquitectura, datos de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun la model card; detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch (.pt), NexaMOE_MINI.pt |

## Arquitectura y entrenamiento

La model card indica que NexaSci es un proyecto de modelado de lenguaje cientifico que explora el uso de modelos de mezcla de expertos (MoE) para asistir en la propuesta de hipotesis y el diseno de metodologias en fisica, biologia y ciencia de materiales. No se proporcionan detalles sobre el numero de expertos, la dimension del modelo, el mecanismo de enrutamiento ni la arquitectura del transformer subyacente.

El entrenamiento se asocia al dataset AethronPhantom/Scientific_Research_Tokenized, que documenta colecciones de texto cientifico y sus versiones. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. El unico checkpoint disponible, NexaMOE_MINI.pt, proviene de los experimentos Mini de 2025 y representa una etapa temprana del proyecto.

## Capacidades

- Generacion de texto en ingles orientada a contenido cientifico.
- Asistencia en la propuesta de hipotesis en fisica, biologia y ciencia de materiales (objetivo declarado del proyecto).
- Esbozo de metodologias de investigacion (objetivo declarado del proyecto).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistencia en la generacion de borradores de hipotesis cientificas: el modelo puede proponer hipotesis iniciales en fisica, biologia o ciencia de materiales a partir de descripciones textuales, aunque su estado experimental exige revision humana posterior.
- Esbozo de metodologias experimentales: puede generar esquemas preliminares de diseno experimental o protocolos a partir de un planteamiento de investigacion, como apoyo a la redaccion de propuestas.
- Exploracion de literatura cientifica: puede resumir o reformular fragmentos de texto cientifico en ingles, facilitando la comprension de articulos por parte de investigadores.
- Prototipado de asistentes de investigacion: sirve como base para experimentos academicos sobre modelos MoE aplicados a dominios cientificos, dado su caracter de proyecto de investigacion abierto.
- Generacion de texto tecnico en ingles: puede redactar parrafos tecnicos o descripciones de fenomenos fisicos y biologicos para documentos internos.
- Estudio comparativo de arquitecturas MoE: el checkpoint Mini permite analizar el comportamiento de un MoE de dimensiones reducidas en tareas cientificas, como referencia para futuros desarrollos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio (0,2 GB) sugiere un modelo pequeno que previsiblemente cabria en GPU consumer, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada; por el tamano del checkpoint es plausible, pero no hay datos oficiales.
- Opciones de despliegue: no disponible. La model card advierte que la inferencia requiere la arquitectura del modelo y el codigo de preprocesado correspondientes, que no estan incluidos en el repositorio, por lo que no se puede desplegar directamente con vLLM, llama.cpp, Ollama o TGI sin codigo adicional.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (MoE cientifico de codigo abierto) con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Proyecto en desarrollo: la model card indica explicitamente que NexaSci esta "in development" y que el unico checkpoint disponible (NexaMOE_MINI.pt) conserva una etapa temprana del proyecto.
- Sin codigo de inferencia: la arquitectura del modelo y el codigo de preprocesado no estan incluidos en el repositorio, por lo que no es posible ejecutar inferencia directamente con el checkpoint publicado.
- Variantes mayores no publicadas: las variantes descritas en la hoja de ruta original no tienen pesos disponibles.
- Solo ingles: el modelo no soporta otros idiomas segun la model card.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; en tareas cientificas el riesgo de generar hipotesis o metodologias incorrectas es relevante y requiere validacion humana.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado experimental del proyecto desaconseja su uso en produccion sin validacion previa.
- Sin benchmarks publicados: no hay datos de rendimiento que permitan evaluar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/AethronPhantom/NexaSci
- Checkpoint NexaMOE_MINI.pt: https://huggingface.co/AethronPhantom/NexaSci/blob/main/NexaMOE_MINI.pt
- Dataset Scientific_Research_Tokenized: https://huggingface.co/datasets/AethronPhantom/Scientific_Research_Tokenized
- Model card original (revision fcfaa7e): https://huggingface.co/AethronPhantom/NexaSci/blob/fcfaa7e12c6f8b08c1d49eacb9b84cd6b96a54bd/README.md
