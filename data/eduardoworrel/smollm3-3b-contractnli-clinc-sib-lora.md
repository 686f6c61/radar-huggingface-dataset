# eduardoworrel/SmolLM3-3B-ContractNLI-CLINC-SIB-LoRA

## Resumen

SmolLM3-3B-ContractNLI-CLINC-SIB-LoRA es un adaptador LoRA multi-tarea sobre el modelo base SmolLM3-3B de Hugging Face, publicado por el usuario eduardoworrel. No es un modelo generativo de proposito general: es un especialista de clasificacion que anade una cabeza tipo pointer (pointer head) por tarea sobre las representaciones del modelo base, de modo que cada decision se resuelve en un unico forward pass devolviendo una probabilidad y un margen de confianza.

El adaptador cubre tres tareas concretas: inferencia de clausulas en acuerdos de confidencialidad (ContractNLI, con etiquetas Entailment, Contradiction y Not mentioned), deteccion de consultas fuera de alcance en un asistente conversacional (CLINC150, formulada como clasificacion binaria Yes/No) y clasificacion tematica de noticias en ingles y portugues (SIB-200, con siete categorias). La combinacion de tres dominios dispares en un unico adaptador con cabezas separadas es el rasgo distintivo del artefacto.

El interes practico esta en su planteamiento de "System 1 / System 2": las cabezas ofrecen una respuesta tipada con margen en una sola pasada, y el margen permite decidir cuando derivar la consulta a un razonamiento mas costoso. Existe un hermano ONNX int4 preparado para ejecucion en navegador via WebGPU con la libreria s1s2. El repositorio es pequeno (0,1 GB) y las descargas son muy bajas (59 en el momento de la consulta), por lo que debe tratarse como un experimento de investigacion mas que como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SmolLM3-3B (transformer decoder-only) con una pointer head por tarea |
| Parametros totales | Modelo base SmolLM3-3B (3B); el adaptador LoRA y las cabezas anaden una fraccion no especificada (repo de 0,1 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens para ContractNLI (limite declarado por el autor); no se especifica para el resto de tareas |
| Tipos de cuantizacion | bf16 para el adaptador LoRA; existe un hermano ONNX int4 para navegador |
| Idiomas soportados | en, pt |
| Licencia | CC BY-SA 4.0 (heredada de SIB-200); modelo base Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA y cabezas en `heads/<tarea>/head.safetensors`); ONNX int4 en el repositorio hermano |

## Arquitectura y entrenamiento

El modelo base es SmolLM3-3B, un transformer decoder-only de 3.000 millones de parametros de Hugging Face. Sobre el se aplica un adaptador LoRA (libreria PEFT) y, encima, cuatro cabezas pointer independientes: `cnli`, `clinc`, `sib_en` y `sib_pt`. La probabilidad de cada opcion se calcula como softmax sobre el producto escalar entre el estado oculto en la posicion de decision y el estado oculto al final de cada opcion, dividido por 16. Es decir, el modelo no genera texto libre: puntua opciones predefinidas y devuelve una distribucion sobre ellas junto con un margen entre la mejor y la segunda.

El entrenamiento se realizo durante una sola epoca con semilla 1 en bf16. Las etiquetas de opcion estan fijadas y son sensibles al texto exacto: ContractNLI usa "Entailment", "Contradiction" y "Not mentioned" (la plantilla anade las letras A), B), C)); CLINC150 usa "Yes" y "No"; SIB-200 en ingles usa "science/technology", "travel", "politics", "sports", "health", "entertainment" y "geography", con sus equivalentes en portugues. Cualquier variacion en esas palabras cambia el prompt que lee la cabeza y rompe el comportamiento. La receta de pointer head y entrenamiento se atribuye a Kev, y la idea de separacion System 1 / System 2 con compuerta de margen a CT0 de Alias Robotics.

## Capacidades

- Clasificacion de entailment en contratos NDA: determina si una hipotesis se sigue (Entailment), contradice (Contradiction) o no se menciona (Not mentioned) en el documento.
- Deteccion de consultas fuera de alcance en asistentes conversacionales: clasificacion binaria in-scope / out-of-scope segun el esquema de CLINC150.
- Clasificacion tematica de noticias en ingles y portugues: siete categorias (ciencia/tecnologia, viajes, politica, deportes, salud, entretenimiento, geografia).
- Respuesta tipada con probabilidad y margen en un unico forward pass, apta para umbrales y politicas de derivacion.
- Soporte de ejecucion en navegador mediante el hermano ONNX int4 y la libreria s1s2 (WebGPU).
- Capacidad de razonamiento extendido bajo demanda ("System 2") cuando el margen de la cabeza es bajo, segun el patron S1S2.
- No soporta generacion libre de texto, tool calling ni agentes multi-paso como tales; su salida es una decision clasificatoria.

## Casos de uso

- Revision automatizada de NDAs: el adaptador permite comprobar en una sola pasada si una clausula propuesta se infiere, contradice o no aparece en el contrato, util para triaje previo a revision legal humana en documentos de hasta 2.048 tokens.
- Filtrado de consultas en chatbots de atencion al cliente: la cabeza CLINC150 detecta consultas fuera de alcance antes de invocar el modelo generativo, evitando respuestas inventadas y ahorrando coste de inferencia.
- Enrutado tematico de noticias en redacciones: la cabeza SIB-200 asigna categoria a titulares o parrafos en ingles y portugues, adecuada para etiquetado masivo con latencia de una pasada.
- Moderacion de alcance en asistentes de voz o texto embebidos: al ejecutarse en navegador con el modelo ONNX int4, permite descartar peticiones no soportadas sin enviar datos a un servidor.
- Politica de escalado con margen: en un pipeline de soporte, si el margen de la decision cae por debajo de un umbral, la consulta se deriva a un modelo mayor o a un humano, usando la cabeza como compuerta barata.
- Investigacion en eficiencia de inferencia: sirve como banco de pruebas para comparar decisiones System 1 (cabeza) frente a System 2 (razonamiento completo) en tareas de clasificacion con contexto largo.
- Etiquetado asistido de corpus multilingues: para generar preetiquetas de tema en ingles y portugues que luego se revisan, dado el bajo coste por ejemplo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre los splits de test oficiales, balanced accuracy de la cabeza correspondiente, en bf16, una epoca y semilla 1.

| Conjunto de test | Balanced accuracy (%) | Azar (%) |
|---|---|---|
| CLINC150 out-of-scope, n = 2.000 | 88,3 | 50,0 |
| ContractNLI, n = 1.190 | 67,2 | 33,3 |
| SIB-200 ingles, n = 204 | 90,8 | 14,3 |
| SIB-200 portugues, n = 204 | 92,1 | 14,3 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA y las cabezas ocupan unos 0,1 GB; el modelo base en bf16 requiere aproximadamente 6 GB, y en cuantizacion de 8 bits alrededor de 3-4 GB (estimacion a partir del tamano del base, no publicada por el autor).
- GPU recomendadas: A100 o H100 para lotes grandes en bf16; RTX 4090 y RTX 3090 para inferencia en bf16 o fp16 de una sola peticion.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 8 bits, y en 6-8 GB en bf16 con margen ajustado; el hermano ONNX int4 esta pensado para ejecucion en navegador con WebGPU.
- Opciones de despliegue: transformers con PEFT (merge_and_unload), ONNX Runtime GenAI para el hermano int4, y la libreria s1s2 para navegador. No se documentan integraciones con vLLM, TGI, llama.cpp ni Ollama para este adaptador.
- Latencia y throughput: no disponibles; al ser una sola pasada por peticion, la latencia deberia ser la de un forward de 3B, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (SmolLM3-3B + LoRA + cabezas) | 3B base + adaptador | 2.048 (ContractNLI) | Clasificacion multi-tarea (NLI contractual, out-of-scope, tema) | CC BY-SA 4.0 | Hugging Face, ONNX int4 en navegador |
| SmolLM3-3B base | 3B | no disponible en esta ficha | Generacion de texto general | Apache-2.0 | Hugging Face |
| Modelos NLI genericos (p. ej. DeBERTa NLI) | 0,1-0,4B | 512 tipico | NLI de dos frases | variable | Hugging Face |
| Clasificadores de intencion dedicados (BERT-base) | 0,1B | 512 | Clasificacion de intenciones | variable | Hugging Face |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada. Frente a clasificadores BERT pequenos, este adaptador aporta contexto mas largo en ContractNLI y multiples tareas en un solo artefacto, a costa de un modelo base mucho mayor y mayor coste de inferencia.

## Limitaciones y advertencias

- ContractNLI solo cubre NDAs de hasta 2.048 tokens; documentos mas largos quedan truncados y las decisiones pueden ser incorrectas.
- CLINC150 se ha reformulado como clasificacion binaria in/out of scope, no como clasificacion de las 150 intenciones originales.
- Las etiquetas de SIB-200 en portugues se proyectan desde el ingles, no se anotaron de forma nativa, lo que puede introducir sesgo en esa tarea.
- Entrenamiento con una sola semilla y sin medicion en otros dominios; la robustez fuera de los splits oficiales no esta caracterizada.
- Sensibilidad estricta al texto de las opciones: cambiar las palabras de las etiquetas o el formato del prompt invalida las cabezas.
- Riesgo de alucinacion no aplica a la generacion, pero si de calibracion: una probabilidad alta de la cabeza no garantiza correccion, especialmente en ContractNLI (67,2 % de balanced accuracy).
- Licencia CC BY-SA 4.0 con clausula ShareAlike por herencia de SIB-200: los productos derivados deben distribuirse bajo la misma licencia, lo que condiciona el uso comercial cerrado.
- El modelo base SmolLM3-3B es Apache-2.0, pero la licencia del adaptador prevalece sobre el artefacto combinado.
- Descargas y adopcion muy bajas (59 descargas, 0 likes): no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eduardoworrel/SmolLM3-3B-ContractNLI-CLINC-SIB-LoRA
- Hermano ONNX int4 para navegador: https://huggingface.co/eduardoworrel/SmolLM3-3B-ContractNLI-CLINC-SIB-ONNX-genai-int4-S1S2
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Libreria s1s2: https://github.com/eduardoworrel/s1s2
- ContractNLI: https://stanfordnlp.github.io/contract-nli/
- CLINC150: https://github.com/clinc/oos-eval
- SIB-200: https://huggingface.co/datasets/Davlan/sib200
- Receta de pointer head (Kev): https://github.com/jaredpalmer/kev
- Precursor alias3-web: https://huggingface.co/aliasrobotics/alias3-web
- Paper Browser Immune System: https://arxiv.org/abs/2611.15302
