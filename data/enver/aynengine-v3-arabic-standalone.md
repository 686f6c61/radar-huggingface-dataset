# enver/aynengine-v3-arabic-standalone

## Resumen

AynEngine V3 Arabic Standalone es un ajuste fino del modelo Qwen3-0.6B desarrollado por el autor independiente "enver", orientado a la generacion y el razonamiento en arabe clasico (fusha turathiyya). El modelo parte de los 605 millones de parametros de Qwen3-0.6B y anade una cabeza auxiliar de prediccion de raices arabes de 9.057 dimensiones (`RootPredictionHead`), entrenada sobre transiciones de raices extraidas de un corpus de 72 obras clasicas. El resultado es un sistema de doble flujo: generacion de texto autorregresiva convencional y prediccion de la siguiente raiz semantica como senal epistemica.

El corpus de ajuste fino declarado comprende unos 83 MB de manuscritos clasicos (9,17 millones de palabras, aproximadamente 15,4 millones de tokens), con obras de al-Ghazali, al-Razi, Sibawayh, al-Farahidi, Ibn Manzur e Ibn Arabi. La propuesta del autor es combinar logica demostrativa ghazaliana y dialectica raziana con lexicografia arabe clasica, y anade un "protocolo de rechazo epistemico" para reducir la confabulacion de citas.

Es relevante ahora por su enfoque poco habitual: en lugar de competir en capacidad general, especializa un modelo pequeno en un dominio filologico concreto y anade una cabeza interpretable de prediccion de raices. La licencia es no estandar (`aynengine-uni-prishtina-academic`), lo que limita su adopcion comercial sin revision juridica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con cabeza auxiliar de prediccion de raices |
| Parametros totales | 605.133.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | arabe (ar) e ingles (en) |
| Licencia | `aynengine-uni-prishtina-academic` (licencia "other", no estandar) |
| Formato de pesos | safetensors (`model.safetensors`, 1,2 GB) mas `v3_root_head.pt` (36 MB, float32) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso heredado de Qwen3-0.6B, con dimension oculta de 1024 y un vocabulario ampliado de 160.807 tokens: 151.750 tokens base mas 9.057 tokens `<root_XXX>` correspondientes a las raices arabes canonicas. Sobre el estado oculto se anade una proyeccion lineal (1024 a 9.057) que constituye la cabeza epistemica de prediccion de la siguiente raiz, entrenada sobre 2.500 secuencias autenticas de transicion de raices. La inferencia de esta cabeza se declara en 176 ms en CPU para un unico forward pass, y una trayectoria de cinco raices en 865 ms.

El ajuste fino se realizo sobre el corpus clasico descrito (obras de al-Ghazali, al-Razi, lexicografia y gramatica de Sibawayh y al-Farahidi, y obras mistica y escolastica). No se documentan en la informacion disponible el numero de pasos de entrenamiento, la mezcla exacta de datos, ni si se aplicaron tecnicas de RLHF o DPO. El autor describe un "protocolo de rechazo epistemico" que calibra el modelo para responder "I do not know. I lack verified records for this." ante consultas fuera de sus pesos verificados, en lugar de fabricar citas.

## Capacidades

- Generacion de texto en arabe clasico con registro formal y estructura gramatical rigurosa segun el autor.
- Razonamiento estructurado y "codigo de razonamiento" segun la model card; no se detalla el formato exacto.
- Prediccion de la siguiente raiz semantica entre 9.057 raices canonicas, con top-5 declarado del 40,1%.
- Transferencia conceptual declarada: el autor reporta que la cabeza de raices mapea conceptos tecnicos modernos a raices clasicas (por ejemplo, "palindrome" a `ذات` con 25,51% de confianza, o "binary search" a `صفا` y `رسم`).
- Conversacion multi-turno en arabe e ingles (etiquetas `conversational`).
- Protocolo de rechazo ante consultas sin respaldo verificado.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Analisis morfologico y lexicografico: dado un fragmento de texto clasico, el modelo puede generar la siguiente raiz probable y servir de asistente en la desambiguacion de formas derivadas, aprovechando la cabeza de 9.057 raices.
- Investigacion filologica sobre corpus clasicos: generacion de glosas y comentarios en fusha sobre pasajes de al-Ghazali o al-Razi, con un registro ajustado al corpus de entrenamiento.
- Ensenanza de arabe clasico: generacion de ejercicios de gramatica y morfologia (sarf) y explicaciones de gobierno sintactico basadas en terminologia de Sibawayh.
- Asistente de estudio de logica y teologia islamica clasica: respuestas sobre terminologia de mantiq y usul con el protocolo de rechazo activado ante referencias no verificadas, lo que reduce el riesgo de atribuciones falsas.
- Prototipado de bajo coste en CPU: con 605 millones de parametros y pesos de 1,2 GB, puede desplegarse en entornos sin GPU para tareas de generacion acotada y prediccion de raices.
- Normalizacion y limpieza de texto arabe: el autor reporta que la cabeza asocia "text de-noising" con la raiz `صفا`, lo que sugiere uso como senal auxiliar en pipelines de normalizacion de diacriticos, aunque sin validacion independiente.
- Clasificacion semantica asistida por raices: uso de la cabeza como extractor de caracteristicas para tareas de etiquetado conceptual en corpus arabes.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son mediciones internas del autor sobre CPU (Intel Xeon Gold 6226R, 64 nucleos, AVX-512):

| Metrica | Valor medido | Nota |
|---|---|---|
| Tamano del modelo | 1,2 GB (`model.safetensors`) | Fusionado, sin adaptador |
| Tamano de vocabulario | 160.807 tokens | 151.750 base + 9.057 `<root_XXX>` |
| Tamano de la cabeza de raices | 36 MB (`v3_root_head.pt`) | 1024 a 9.057, float32 |
| Latencia de prediccion de raiz | 176 ms | Un forward pass en CPU |
| Trayectoria de 5 raices | 865 ms | Razonamiento conceptual |
| Top-5 accuracy de raices | 40,1% | Sobre 9.057 clases |
| Throughput de generacion | ~11,5 TPS | En CPU |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes en arabe) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,3-1,5 GB para los pesos, mas overhead de activaciones y cache KV; en la practica, menos de 4 GB.
- Cabe en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y cualquier GPU con 4 GB o mas de VRAM.
- El autor reporta funcionamiento en CPU puro (Xeon Gold 6226R con AVX-512) a ~11,5 TPS, por lo que es viable sin GPU.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta `text-generation-inference`) y endpoints compatibles. No se documentan pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion previa no oficial.
- Latencia declarada de la cabeza de raices: 176 ms por forward pass en CPU; no se documenta throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| AynEngine V3 Arabic Standalone | 605 M | no disponible | ar, en | `aynengine-uni-prishtina-academic` (no estandar) | Cabeza de raices de 9.057 clases; corpus clasico de 83 MB |
| Qwen3-0.6B (modelo base) | 600 M aprox. | no disponible en esta ficha | multilingue | Apache 2.0 (segun el modelo base) | Capacidad general; sin especializacion filologica |
| Modelos arabes de ~0,5-1 B (familia no especificada) | no disponible | no disponible | ar | variable | No se dispone de datos verificados en la informacion proporcionada |

La comparacion cuantitativa con alternativas arabes especializadas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no estandar (`aynengine-uni-prishtina-academic`) con enlace a un fichero LICENSE no incluido en la informacion: es imprescindible revisarla antes de cualquier uso comercial o institucional.
- El modelo base tiene solo 605 millones de parametros; la capacidad de razonamiento general y de conocimiento factual es limitada en comparacion con modelos de mayor tamano.
- El ajuste fino se realizo sobre unos 15,4 millones de tokens de un corpus muy especifico (teologia, logica, lexicografia clasica), lo que puede producir sobreajuste estilistico y degradar el rendimiento fuera de ese dominio.
- Riesgo de alucinacion en citas y atribuciones: el autor declara un protocolo de rechazo, pero no se aportan evaluaciones independientes que lo validen.
- El top-5 de la cabeza de raices es del 40,1% sobre 9.057 clases; la prediccion de raiz individual es, por tanto, poco fiable sin contexto adicional.
- Cobertura limitada a arabe e ingles; no se documenta soporte de otros idiomas.
- No se documenta la longitud de contexto efectiva, lo que dificulta planificar aplicaciones con documentos largos.
- Los benchmarks reportados son mediciones internas del autor en CPU, sin comparacion con lineas base ni evaluacion por terceros.
- El uso de terminologia religiosa y teologica requiere supervision experta; el modelo no sustituye la verificacion por especialistas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enver/aynengine-v3-arabic-standalone
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Fichero de licencia (referenciado en la model card): LICENSE dentro del repositorio del modelo
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios ni demos adicionales.
