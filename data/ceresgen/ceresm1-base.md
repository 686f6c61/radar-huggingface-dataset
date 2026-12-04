# CeresGen/CeresM1-base

## Resumen

CeresM1-base es un modelo de lenguaje causal compacto desarrollado por CeresGen (GCai), orientado especificamente al idioma ruso. Con aproximadamente 22 millones de parametros, 8 capas, 8 cabezas de atencion y una dimension de embedding (d_model) de 384, se trata de un transformer decoder-only entrenado desde cero sobre texto ruso, dialogos y tareas basicas de razonamiento y matematicas. Su rasgo distintivo es el uso de etiquetas think para estructurar cadenas de razonamiento (chain-of-thought) en las respuestas.

El modelo se distribuye bajo licencia MIT en formato safetensors con pesos PyTorch, lo que facilita su inspeccion, reentrenamiento y despliegue en entornos con recursos muy limitados. Su ventana de contexto maxima es de 192 tokens, un valor reducido que condiciona fuertemente los casos de uso posibles.

Por su tamano y contexto, CeresM1-base no compite con modelos de proposito general: es una pieza de investigacion y experimentacion para estudiar el comportamiento de modelos pequenos en ruso con razonamiento explicito, asi como una base para fine-tuning en tareas acotadas. La model card indica que el checkpoint publicado se denomina internamente CeresM1-it y que deriva de AntResearcher/CeresM1-base, lo que sugiere un linaje de fine-tuning sobre una version previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM) |
| Parametros totales | 21.916.032 (~22 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 192 tokens (max_len) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16, sin variantes GGUF publicadas) |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |
| Capas | 8 |
| Cabezas de atencion | 8 |
| Dimension del modelo (d_model) | 384 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

CeresM1-base es un transformer causal clasico (decoder-only) con 8 capas, 8 cabezas de atencion y d_model de 384, entrenado desde cero sobre un corpus en ruso que combina texto general, dialogos y tareas basicas de razonamiento y matematicas. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF, DPO o SFT; esa informacion figura como no disponible.

La innovacion declarada es el formato de razonamiento: el modelo genera cadenas de pensamiento delimitadas por etiquetas think antes de la respuesta final, segun el ejemplo de la model card (`15 * 4 = 60` dentro de las etiquetas y `Ответ: 60` fuera). No se documentan tecnicas como decodificacion especulativa, atencion lineal ni arquitecturas hibridas SSM; el diseno es el de un transformer denso convencional de escala muy reducida.

## Capacidades

- Generacion de texto en ruso con estilo conversacional y de continuacion de prompt.
- Razonamiento basico con cadena de pensamiento explicita mediante etiquetas think.
- Aritmetica elemental y problemas matematicos simples (multiplicaciones, operaciones de una o dos cifras).
- Respuesta a dialogos multi-turno muy cortos, limitados por la ventana de 192 tokens.
- Capacidad multilingue practicamente nula: solo se declara ruso.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso complejo: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Experimentacion academica sobre chain-of-thought en modelos pequenos: permite estudiar como un modelo de 22 M parametros estructura razonamiento explicito en ruso sin coste computacional apreciable, ideal para trabajos de interpretabilidad.
- Fine-tuning para clasificacion o extraccion de informacion en ruso: al ser un checkpoint base pequeno y con licencia MIT, sirve como punto de partida para tareas acotadas (etiquetado, resumen de frases cortas) con datasets propios.
- Generacion de respuestas breves en asistentes de dominio restringido: con prompts de menos de 192 tokens, puede generar contestaciones de una o dos frases en ruso para FAQs o formularios.
- Prototipado rapido en CPU: sus 22 M parametros permiten inferencia en CPU en milisegundos, util para validar pipelines de generacion antes de migrar a modelos mayores.
- Educacion y demostraciones de LLM: sirve para mostrar de forma tangible el funcionamiento de un transformer causal, la tokenizacion en ruso y el formato de etiquetas think en cursos o talleres.
- Generacion de datos sinteticos de razonamiento simple en ruso: puede producir pares pregunta-respuesta con pasos intermedios para aumentar datasets de entrenamiento de modelos mayores, siempre con revision humana.
- Pruebas de robustez y evaluacion de sesgos en modelos pequenos: su bajo coste permite ejecutar baterias de evaluacion exhaustivas sobre grandes volumenes de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (22 M parametros ocupan unos 88 MB); en fp16, alrededor de 44 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; tambien funciona en CPU sin problemas.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en Raspberry Pi o moviles con runtime adecuado.
- Opciones de despliegue: PyTorch nativo (transformers), ONNX Runtime; llama.cpp y Ollama requeririan conversion manual a GGUF, no publicada por el autor.
- Latencia y throughput: no disponibles de forma oficial; por el tamano, se espera latencia de milisegundos en GPU y decenas de milisegundos por token en CPU, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CeresM1-base | ~22 M | 192 | ru | MIT | Hugging Face |
| Qwen2.5-0.5B | 494 M | 32.768 | multilingue | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135 M | 8.192 | ingles principalmente | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2.048 | ingles | Apache 2.0 | Hugging Face |

La comparativa es orientativa: CeresM1-base es entre uno y dos ordenes de magnitud menor que cualquiera de las alternativas citadas y su contexto es drasticamente inferior. Su ventaja relativa es la licencia MIT sin restricciones y el enfoque especifico en ruso con etiquetas de razonamiento; sus alternativas ofrecen mucha mayor capacidad y contexto, a cambio de mas recursos.

## Limitaciones y advertencias

- Ventana de contexto de solo 192 tokens: cualquier prompt o conversacion que la exceda se trunca, lo que invalida su uso en dialogos largos o documentos.
- Capacidad de razonamiento muy limitada por el tamano (22 M parametros); los errores aritmeticos y logicos seran frecuentes fuera de operaciones triviales.
- Riesgo elevado de alucinacion: al ser un modelo pequeno entrenado con un corpus no documentado, puede inventar hechos con fluidez.
- Sesgos desconocidos: la model card no documenta la composicion del dataset ni procesos de filtrado, por lo que no se puede evaluar el sesgo de genero, politico o cultural.
- Solo ruso: no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Inconsistencia de nomenclatura: el repositorio se llama CeresM1-base pero la model card se titula CeresM1-it y referencia un modelo base distinto (AntResearcher/CeresM1-base), lo que puede indicar un checkpoint intermedio o un error de publicacion; conviene verificar antes de usarlo en produccion.
- Sin garantias de produccion: no hay benchmarks, evaluaciones de seguridad ni soporte del autor; la licencia MIT exime de responsabilidad al desarrollador.
- Uso comercial permitido por la licencia MIT, pero la ausencia de evaluaciones hace recomendable una validacion exhaustiva antes de cualquier despliegue real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CeresGen/CeresM1-base
- Modelo base referenciado en la model card: https://huggingface.co/AntResearcher/CeresM1-base
- Repositorio del autor (variante it): https://huggingface.co/AntResearcher/CeresM1-it
- Paper, blog o demo oficial: no disponible
