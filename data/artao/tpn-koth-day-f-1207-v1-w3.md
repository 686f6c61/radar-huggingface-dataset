# artao/tpn-koth-day-f-1207-v1-w3

## Resumen

`artao/tpn-koth-day-f-1207-v1-w3` es un modelo de generacion de texto derivado de `HuggingFaceTB/SmolLM2-135M-Instruct` (134.515.008 parametros), publicado por el usuario artao dentro de la competicion "King of the TPN" de la plataforma True Performance Network. Se distribuye como un unico fichero GGUF cuantizado y su proposito declarado es servir como artefacto de competicion: una variante afinada del modelo base que conserva en gran medida su comportamiento original, segun las metricas de fidelidad aportadas por el propio autor.

La relevancia del modelo es acotada y de naturaleza experimental. No se trata de un lanzamiento de un laboratorio con model card completa, sino de un checkpoint de competicion con evaluacion parcial: un unico benchmark (Fluid Knowledge, 1.9 puntos, 0-shot) y una comparacion de divergencia KL frente al modelo base. Con cero descargas y cero likes en el momento de la consulta, no hay evidencia de adopcion por parte de la comunidad.

Arquitectonicamente hereda las caracteristicas de SmolLM2-135M-Instruct: un transformer decoder-only de 135 millones de parametros, disenado para ejecucion en dispositivos con recursos muy limitados. El interes practico de esta ficha esta, por tanto, en entender que se puede y que no se puede esperar de un artefacto de este tipo, y en advertir de las lagunas de informacion (licencia, idiomas, contexto) que condicionan cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base SmolLM2-135M-Instruct emplea 8.192 tokens, dato no confirmado para este derivado) |
| Tipos de cuantizacion | GGUF cuantizado (fichero `model.gguf`); nivel de cuantizacion exacto no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Tamano del repositorio | 0,1 GB |
| Memoria GPU medida | 540.672 KB (aproximadamente 528 MB) |
| Modelo base | HuggingFaceTB/SmolLM2-135M-Instruct @ `12fd25f` |
| Fuente del checkpoint | artao/c43-d8be-b @ `99f8aadb73388a14df0d819b14c7a503cc2ef97e` |

## Arquitectura y entrenamiento

El modelo es un derivado del checkpoint `HuggingFaceTB/SmolLM2-135M-Instruct`, un transformer decoder-only de 135 millones de parametros orientado a inferencia en el borde. La model card no documenta la arquitectura interna ni modificaciones estructurales, por lo que se asume la del modelo base sin cambios de diseno. El artefacto publicado es un GGUF generado con la herramienta `imatrix` (segun los tags), lo que sugiere una cuantizacion guiada por matriz de importancia.

No se proporciona informacion sobre el proceso de entrenamiento o afinado: numero de tokens, composicion del dataset, uso de RLHF/DPO o tecnicas de alineacion. Lo unico documentado es la procedencia (un checkpoint intermedio `artao/c43-d8be-b`) y el resultado de la comparacion de fidelidad frente al modelo base: una divergencia KL media de 0,061 nats, una retencion del 94,1 % de las predicciones del siguiente token del original y un incremento de perplejidad del 4,9 %. La evaluacion de la competicion reporta ademas una puntuacion KL de 0,3022 nats en el percentil 99 sobre el corpus privado del certamen (KL score 0,7392). Estos datos indican una modificacion moderada del comportamiento del modelo base, no una reescritura profunda.

## Capacidades

- Generacion de texto conversacional, heredada de la variante Instruct del modelo base.
- Razonamiento basico y respuesta a instrucciones simples, limitado por el tamano de 135 millones de parametros.
- Generacion de codigo muy basica y tareas de continuacion de texto; no se documenta soporte fiable para lenguajes de programacion complejos.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; poco probable en un modelo de este tamano.
- Capacidades multilingues: no documentadas; los idiomas soportados figuran como no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere despliegue mediante la infraestructura de Hugging Face.

## Casos de uso

- Prototipado rapido de pipelines de generacion de texto: el modelo cabe en menos de 1 GB de memoria GPU medida, por lo que sirve para validar integraciones de inferencia (tokenizacion, streaming, plantillas de chat) antes de escalar a modelos mayores.
- Pruebas de humo en CI/CD: al ser un GGUF pequeno, se puede cargar en runners con CPU o GPU modesta para verificar que el codigo de inferencia funciona sin depender de hardware caro.
- Experimentacion con cuantizacion y fidelidad: el repositorio incluye metricas de divergencia KL frente al modelo base, lo que lo convierte en un caso de estudio util para quienes investigan tecnicas de compresion y su impacto en la distribucion de salida.
- Educacion y demostraciones: adecuado para explicar el funcionamiento de un transformer decoder-only y de la cuantizacion GGUF en entornos docentes con recursos limitados.
- Inferencia en el borde o en dispositivos sin GPU dedicada: con aproximadamente 528 MB de memoria, puede ejecutarse en portatiles, Raspberry Pi de gama alta o telefonos mediante llama.cpp u Ollama, para tareas de generacion corta.
- Evaluacion comparativa de artefactos de competicion: util como referencia para reproducir las metricas de fidelidad (KL media, retencion de predicciones) y contrastarlas con otras variantes del mismo certamen.
- Generacion de texto auxiliar de bajo coste: borradores, resumenes muy cortos o respuestas plantilla en entornos donde la latencia y el coste importan mas que la calidad.

## Benchmarks y rendimiento

| Benchmark | Puntuacion | ± stderr | Setting | Fecha de medicion |
|---|---:|---:|---|---|
| Fluid Knowledge | 1,9 | – | 0-shot | 2026-12-02 |

| Comprobacion de fidelidad | Comparado con | KL media | Retencion (Keeps) | Perplejidad | Fecha |
|---|---|---:|---:|---:|---|
| Comparison | SmolLM2-135M-Instruct @ `12fd25f` | 0,061 | 94,1 % | +4,9 % | 2026-10-23 |

Datos adicionales reportados en la model card: KL de 0,3022 nats en P99 frente al control F16 sobre el corpus privado de la competicion (KL score 0,7392). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 528 MB medidos por el autor (540.672 KB); en la practica, entre 0,5 y 1 GB segun la ventana de contexto y el backend.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, y backends compatibles con GGUF; el tag `endpoints_compatible` sugiere despliegue gestionado en Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera inferencia en tiempo real en CPU moderna, pero no hay cifras medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| tpn-koth-day-f-1207-v1-w3 | 134,5 M | no disponible | no disponible | GGUF | Derivado de competicion, evaluacion parcial |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135 M | 8.192 tokens (modelo base) | Apache 2.0 (modelo base) | safetensors, GGUF | Modelo original, model card completa |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Mayor capacidad, requiere mas memoria |
| TinyLlama-1.1B-Chat | 1,1 B | 2.048 tokens | Apache 2.0 | safetensors, GGUF | Mas parametros, mejor calidad general |

La comparacion con SmolLM2-135M-Instruct es la mas directa: este artefacto es un derivado cuantizado del mismo, con una retencion del 94,1 % de sus predicciones y un aumento de perplejidad del 4,9 %. Frente a alternativas de mayor tamano como Qwen2.5-0.5B o TinyLlama, la diferencia de capacidad es sustancial, aunque el consumo de memoria de este modelo es mucho menor.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Conviene verificar la licencia del modelo base (Apache 2.0 en SmolLM2-135M-Instruct) antes de cualquier despliegue.
- Idiomas soportados no documentados: no hay garantia de calidad fuera del ingles, idioma predominante en el modelo base.
- Longitud de contexto no confirmada para este derivado; el valor del modelo base no debe asumirse sin verificacion.
- Riesgo elevado de alucinacion y de respuestas incoherentes en tareas de razonamiento, matematicas o codigo, dado el reducido tamano del modelo.
- Evaluacion muy limitada: un unico benchmark (Fluid Knowledge) y una comparacion de fidelidad; no hay datos de MMLU, HumanEval ni de calidad conversacional.
- Sin adopcion verificable: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente.
- Artefacto de competicion: su objetivo es maximizar metricas especificas del certamen, no la robustez general; puede presentar comportamientos atipicos fuera del corpus de evaluacion.
- La cuantizacion GGUF introduce una degradacion medible (perplejidad +4,9 %), aceptable para prototipos pero no ideal para tareas sensibles a la precision.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artao/tpn-koth-day-f-1207-v1-w3
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Checkpoint de origen: https://huggingface.co/artao/c43-d8be-b
- Plataforma True Performance Network: https://bench.trueperformancenetwork.com
- Modelos TPN Workbench en Hugging Face: https://huggingface.co/models?other=tpn-workbench
