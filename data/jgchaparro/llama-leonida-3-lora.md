# jgchaparro/Llama-Leonida-3-lora

## Resumen

Leonida es un adaptador LoRA para traduccion bidireccional entre griego moderno y tsaconio, una lengua helenica en peligro critico de extincion hablada en el Peloponeso oriental y descendiente en gran medida del dorico laconio antiguo. Lo desarrolla jgchaparro en el marco del proyecto Tsakonian Digital, y se monta sobre el modelo base `ilsp/Llama-Krikri-8B-Instruct-v1.5`, un Llama 3.1 de 8B con preentrenamiento continuado en griego por el ILSP (Athena Research Center).

El adaptador se entrena en dos fases: un ajuste supervisado (SFT) sobre 17.541 pares de frases usados en ambas direcciones (35.082 ejemplos) y, despues, un refinamiento con aprendizaje por refuerzo mediante GRPO sobre 2.033 pares adicionales que el SFT nunca vio. En el conjunto de evaluacion TDB obtiene chrF++ 84,80, BLEU 73,12 y TER 15,51 en decodificacion greedy.

Su relevancia radica en que aborda un caso extremo de baja disponibilidad de recursos: el tsaconio apenas cuenta con corpus digitales y el modelo trabaja exclusivamente con datos abiertos, ofreciendo una via practica para digitalizacion, traduccion y preservacion de una lengua con muy pocos hablantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) con adaptador LoRA (PEFT) |
| Parametros totales | 8B en el modelo base; el adaptador LoRA ocupa 0,7 GB en el repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento usa longitud maxima de secuencia de 768 tokens) |
| Tipos de cuantizacion | El adaptador se distribuye en bf16; existe version GGUF Q8_0 en el repositorio `jgchaparro/Llama-Leonida-GGUF` |
| Idiomas soportados | Griego moderno (el) y tsaconio |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF Q8_0 disponible por separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y alpha 64, sin dropout, aplicado sobre todas las proyecciones de atencion y MLP del modelo base Llama-Krikri-8B-Instruct-v1.5. El entrenamiento se realizo con Unsloth en bf16, usando AdamW de 8 bits, tasa de aprendizaje 0,0002 con decaimiento coseno, 3 % de warm-up, weight decay 0,01, batch efectivo de 16 y semilla 3407. La perdida se calcula unicamente sobre la respuesta. La seleccion de checkpoint se hizo cada 750 pasos midiendo chrF++ greedy sobre 400 traducciones de validacion.

La segunda fase emplea GRPO con la variante de perdida Dr. GRPO de TRL, sin termino KL, partiendo del adaptador SFT. Para cada prompt se muestrean 8 traducciones con temperatura 0,9. La recompensa combina chrF++ de frase (mitad), (1 - TER) (mitad), una bonificacion de 0,2 por coincidencia exacta y penalizaciones por defectos que la referencia no comparte, como errores del linter de alineacion, uso incorrecto del circunflejo en τσ̑ o repeticiones. Se descartaron 265 prompts cuyas 8 muestras SFT obtenian la misma recompensa, quedando 3.801.

Los datos de entrenamiento proceden exclusivamente de fuentes abiertas: textos de tsakonika.online (sitio de Panos Marneris) y publicaciones de Michael Deffner. Los textos de Marneris se convirtieron a la ortografia Kostakis y se revisaron. Los conjuntos de validacion y benchmark estan separados y no se usaron en ninguna de las dos fases.

## Capacidades

- Traduccion bidireccional griego moderno a tsaconio y tsaconio a griego moderno con un unico modelo.
- Generacion de texto restringida a la tarea de traduccion: el modelo devuelve solo la traduccion, sin explicaciones, gracias al prompt de sistema disenado para ello.
- Lectura y escritura de la ortografia Kostakis del tsaconio, con diacriticos combinantes (τσ̑, σ̌, κ̔, ν̇, λ̣, ν̂, α̈).
- Manejo de frases de entre 5 y 40 palabras en tsaconio en la fase de RL.
- Decodificacion determinista (greedy) recomendada para traduccion, con `do_sample=False`.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalizacion de textos historicos en tsaconio: el modelo puede traducir al griego moderno publicaciones de autores como Michael Deffner para facilitar su consulta por investigadores que no dominan la lengua, aprovechando que el adaptador se entreno con ese tipo de fuentes.
- Creacion de materiales didacticos bilingues: un centro educativo o asociacion cultural puede generar pares griego-tsaconio para fichas, glosarios o ejercicios, usando el modelo en modo greedy para obtener salidas estables y reproducibles.
- Traduccion de interfaz y contenidos web: el proyecto Tsakonian Digital puede emplear el modelo para versionar paginas informativas o avisos en tsaconio a partir del griego moderno, con la ortografia Kostakis como formato de salida.
- Apoyo a la documentacion linguistica: investigadores pueden obtener traducciones preliminares de grabaciones transcritas o notas de campo y revisarlas manualmente, acelerando el etiquetado de corpus en una lengua con pocos recursos.
- Traduccion inversa para hablantes de tsaconio: un hablante puede escribir en tsaconio y obtener el equivalente en griego moderno para comunicarse con administraciones o servicios que solo operan en griego.
- Generacion de pares de entrenamiento para modelos ligeros: las traducciones de Leonida se usaron ya para entrenar Leonida Distilled (NLLB-200 1.3B), de modo que el modelo sirve como generador de datos para destilar versiones desplegables en hardware modesto.
- Evaluacion comparativa de sistemas de traduccion en lenguas minorizadas: el adaptador y su benchmark TDB permiten medir el rendimiento de otros traductores en un par de lenguas practicamente ausente de los benchmarks estandar.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto TDB con decodificacion greedy:

| Metrica | Valor |
|---|---|
| chrF++ | 84,80 [83,34, 86,23] |
| BLEU | 73,12 |
| TER | 15,51 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,7 GB, pero requiere cargar el modelo base Llama-Krikri-8B-Instruct-v1.5 (8B parametros) para la inferencia.
- En bf16, el modelo base completo necesita aproximadamente 16 GB de VRAM, por lo que cabe en GPU consumer de gama alta como la RTX 4090 (24 GB) y en GPUs de datacenter como A100 o H100.
- Con cuantizacion GGUF Q8_0 (repositorio `jgchaparro/Llama-Leonida-GGUF`) el consumo baja a unos 8-9 GB, lo que permite ejecutarlo en GPUs consumer de 12 GB o en CPU con llama.cpp.
- Opciones de despliegue: transformers con PEFT (adaptador), transformers sin PEFT usando la version fusionada `jgchaparro/Llama-Leonida`, llama.cpp, Ollama y LM Studio mediante la version GGUF.
- No se dispone de datos de latencia ni throughput en la informacion proporcionada.
- Para hardware mas limitado existen alternativas del mismo autor: Leonida Distilled (NLLB-200 1.3B), Leonida Micro y Leonida D6 (decoder de 6 capas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Leonida (este adaptador) | 8B base + LoRA | No disponible | Traduccion griego-tsaconio | llama3.1 | Hugging Face (adaptador, fusionado y GGUF) |
| Llama-Krikri-8B-Instruct-v1.5 | 8B | No disponible | LLM general en griego | No disponible en la informacion | Hugging Face (ILSP) |
| Leonida Distilled | 1,3B (NLLB-200) | No disponible | Traduccion griego-tsaconio | No disponible en la informacion | Hugging Face |
| NLLB-200 | Hasta 54,5B (segun variante) | No disponible | Traduccion multilingue general | No disponible en la informacion | Hugging Face (Meta) |

No se dispone de datos de rendimiento de los modelos comparables en el par griego-tsaconio dentro de la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo traduce con fiabilidad texto en la ortografia Kostakis; otras grafias del tsaconio producen traducciones de menor calidad.
- El adaptador esta disenado exclusivamente para traduccion: no debe esperarse comportamiento de asistente general, razonamiento ni generacion libre.
- El entrenamiento se limita a pares de frases de fuentes abiertas y a una longitud de secuencia maxima de 768 tokens; textos muy largos pueden requerir segmentacion previa.
- Riesgo de alucinacion en contenido cultural o terminologia especializada poco representada en el corpus de entrenamiento, dado el bajo volumen de datos (17.541 pares SFT y 2.033 pares GRPO).
- La licencia llama3.1 impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar sus terminos antes de un despliegue en produccion.
- El modelo base Llama-Krikri-8B-Instruct-v1.5 tiene su propia licencia y condiciones, que deben cumplirse adicionalmente.
- La evaluacion se realizo sobre un unico benchmark (TDB) con decodificacion greedy; no hay datos publicados de robustez en dominios distintos ni de latencia en produccion.
- Existen versiones anteriores (`Llama-Leonida-1`, `-1-lora`, `-1-GGUF`) que no corresponden al modelo descrito en el paper y no deberian confundirse con esta.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/jgchaparro/Llama-Leonida-3-lora
- Modelo fusionado en 16 bits: https://huggingface.co/jgchaparro/Llama-Leonida
- Version GGUF Q8_0: https://huggingface.co/jgchaparro/Llama-Leonida-GGUF
- Version destilada (NLLB-200 1.3B): https://huggingface.co/jgchaparro/Leonida-Distilled
- Version Micro: https://huggingface.co/jgchaparro/Leonida-Micro
- Version D6 (decoder de 6 capas): https://huggingface.co/jgchaparro/Leonida-D6
- Modelo base: https://huggingface.co/ilsp/Llama-Krikri-8B-Instruct-v1.5
- Proyecto Tsakonian Digital: https://tsakoniandigital.com
- Fuente de textos en tsaconio: https://tsakonika.online
- Unsloth: https://github.com/unslothai/unsloth
