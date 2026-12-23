# jgchaparro/Llama-Leonida

## Resumen

Leonida es un modelo de traduccion automatica bidireccional entre griego moderno y tsaconio, una lengua helenica en peligro critico de desaparicion segun la UNESCO, hablada en el Peloponeso oriental y descendiente en gran medida del dorico laconio antiguo. Lo desarrolla jgchaparro en el marco del proyecto Tsakonian Digital, y se distribuye como pesos completos en 16 bits resultantes de fusionar un adaptador LoRA (actualizacion 250 de GRPO) sobre el modelo base `ilsp/Llama-Krikri-8B-Instruct-v1.5`, un Llama 3.1 8B con preentrenamiento continuado en griego por el ILSP (Athena Research Center).

El modelo resuelve un problema de recursos muy escasos: la traduccion entre una lengua con millones de hablantes y otra con un numero reducido de hablantes y ortografia propia (Kostakis, con diacriticos combinantes). Con 8.202.227.712 parametros, el entrenamiento combina un ajuste supervisado sobre 17.541 pares de frases (usados en ambas direcciones, 35.082 ejemplos) y una segunda fase de aprendizaje por refuerzo con GRPO sobre 2.033 pares adicionales no vistos en la fase anterior.

Su relevancia actual radica en que demuestra que un modelo de 8B puede alcanzar chrF++ 84,80 y BLEU 73,12 en un dominio de traduccion de muy bajos recursos usando exclusivamente datos abiertos, y en que el ecosistema asociado incluye variantes destiladas (NLLB-200 1.3B), versiones con vocabulario adaptado al tsaconio y conversiones a GGUF para ejecucion local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B, base `ilsp/Llama-Krikri-8B-Instruct-v1.5`) |
| Parametros totales | 8.202.227.712 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso longitud maxima de secuencia de 768 tokens) |
| Tipos de cuantizacion | Pesos completos en 16 bits (bf16) en el repo principal; GGUF Q8_0 en `Llama-Leonida-GGUF` |
| Idiomas soportados | Griego moderno y tsaconio (codigo `el` en metadatos) |
| Licencia | Llama 3.1 |
| Formato de pesos | safetensors (transformers); GGUF en el repo derivado |
| Tamano del repositorio | 16,4 GB |
| Pipeline | translation |
| Biblioteca | transformers |

## Arquitectura y entrenamiento

El modelo parte de `ilsp/Llama-Krikri-8B-Instruct-v1.5`, un Llama 3.1 8B con preentrenamiento continuado en griego realizado por el ILSP. Sobre esa base se aplico un adaptador LoRA en bf16 con Unsloth, de rango 64 y alpha 64, sin dropout, sobre todas las proyecciones de atencion y MLP. La optimizacion de la primera fase (SFT) uso AdamW de 8 bits, tasa de aprendizaje 0,0002, decaimiento coseno, 3 % de warm-up, weight decay 0,01, batch efectivo de 16, longitud maxima de secuencia de 768 y hasta 3 epocas (6.579 pasos), con semilla 3407. La perdida cubre unicamente la respuesta. La seleccion de checkpoint se hizo cada 750 pasos evaluando chrF++ greedy sobre 400 traducciones de validacion (200 pares en ambas direcciones).

La segunda fase emplea aprendizaje por refuerzo con GRPO (perdida Dr. GRPO de TRL, sin termino KL), continuando desde el adaptador de SFT. Para cada prompt se muestrean 8 traducciones con temperatura 0,9. La recompensa combina mitad chrF++ de frase, mitad (1 - TER), mas 0,2 por coincidencia exacta, con penalizaciones por defectos que la referencia no comparte (errores del alignment-linter, circunflejo incorrecto en τσ̑, repeticiones). Se asignan 0 puntos a salidas vacias, copias de la fuente, texto de plantilla de chat, longitudes muy distintas o respuestas truncadas. La optimizacion usa tasa de aprendizaje 0,00001, 5 % de warm-up, 16 prompts por actualizacion y 400 actualizaciones, con seleccion de checkpoint por chrF++ de validacion cada 50 actualizaciones.

Los datos de entrenamiento provienen exclusivamente de fuentes abiertas: `tsakonika.online`, el sitio web de Panos Marneris, y publicaciones de Michael Deffner. Los textos de Marneris se convirtieron a la ortografia Kostakis y se revisaron. Los pares de validacion y benchmark estan separados y no se usaron en ninguna de las dos fases; se descarto cualquier par de entrenamiento cuyos dos lados coincidieran con un par de validacion o benchmark tras pasar a minusculas y eliminar puntuacion y espacios.

## Capacidades

- Traduccion bidireccional griego moderno a tsaconio y tsaconio a griego moderno con un unico modelo.
- Lectura y escritura de la ortografia Kostakis del tsaconio, con diacriticos combinantes (τσ̑, σ̌, κ̔, ν̇, λ̣, ν̂, α̈).
- Generacion de texto restringida a la traduccion: el modelo responde unicamente con la traduccion cuando se usa la plantilla de chat de Llama 3.1 con el prompt indicado.
- Decodificacion greedy (determinista) como modo de uso recomendado en la model card.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues limitadas a griego y tsaconio; el texto en otras ortografias del tsaconio traduce peor.

## Casos de uso

- Digitalizacion y traduccion de corpus historicos: el modelo puede traducir textos de Deffner y Marneris del tsaconio al griego moderno para alimentar bases de datos linguisticas y estudios academicos, aprovechando que fue entrenado con esas mismas fuentes abiertas y en la ortografia Kostakis.
- Herramientas de aprendizaje del tsaconio: una aplicacion educativa puede ofrecer traduccion instantanea griego-tsaconio para hablantes y estudiantes, con la ventaja de que el modelo emite solo la traduccion sin texto adicional.
- Preservacion de lenguas en peligro: proyectos de documentacion como Tsakonian Digital pueden usar el modelo para generar versiones en griego moderno de materiales en tsaconio y facilitar su difusion.
- Traduccion asistida en publicaciones comunitarias: articulos, avisos o materiales divulgativos escritos en griego moderno pueden convertirse a tsaconio para su publicacion en medios locales, dado el chrF++ de 84,80 en el benchmark TDB.
- Integracion en pipelines de traduccion automatica: al ser compatible con transformers y text-generation-inference, puede desplegarse como endpoint de traduccion dentro de una arquitectura mayor que gestione deteccion de idioma y preprocesado de la ortografia.
- Ejecucion local en equipos sin GPU de gran capacidad: mediante la variante GGUF Q8_0 (`Llama-Leonida-GGUF`) se puede usar en llama.cpp, Ollama o LM Studio para traduccion en escritorio, o recurrir a las variantes destiladas (NLLB-200 1.3B, Leonida Micro, Leonida D6) en hardware mas limitado.
- Investigacion en traduccion de bajos recursos: el modelo y sus variantes sirven como linea base reproducible para experimentos de SFT + GRPO en lenguas con pocos datos, con datos y recetas de entrenamiento documentados.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| TDB (greedy) | chrF++ | 84,80 [83,34; 86,23] |
| TDB (greedy) | BLEU | 73,12 |
| TDB (greedy) | TER | 15,51 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos completos en 16 bits ocupan aproximadamente 16,4 GB, por lo que se necesita una GPU con al menos 16-24 GB de VRAM para cargar el modelo en bf16 con margen para el contexto.
- GPU recomendadas: A100 40/80 GB, H100 o GPU de consumo de gama alta con 24 GB (RTX 3090, RTX 4090) para los pesos en 16 bits; para GPUs con menos VRAM, usar la variante GGUF Q8_0 o las variantes destiladas.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con pesos bf16; en GPUs con 8-12 GB es preferible la conversion GGUF o Leonida Distilled/Micro/D6.
- Opciones de despliegue: transformers (repo principal), llama.cpp, Ollama y LM Studio (via `Llama-Leonida-GGUF`), text-generation-inference (el repo esta marcado como `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-Leonida | 8.202.227.712 | No disponible | chrF++ 84,80 / BLEU 73,12 / TER 15,51 en TDB | Llama 3.1 | Hugging Face (pesos 16 bits, LoRA, GGUF) |
| Leonida-Distilled | NLLB-200 1.3B | No disponible | No disponible | No disponible | Hugging Face |
| Leonida-Micro | NLLB-200 1.3B con vocabulario adaptado al tsaconio | No disponible | No disponible | No disponible | Hugging Face |
| Leonida-D6 | Leonida Micro con decoder de 6 capas | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo traduce correctamente texto en tsaconio escrito en la ortografia Kostakis; otras ortografias producen traducciones de menor calidad.
- El uso requiere seguir estrictamente la plantilla de chat de Llama 3.1 y el prompt documentado (system y user); desviarse puede degradar la salida.
- Riesgo de alucinacion y de salidas defectuosas: la propia receta de GRPO penaliza errores de alignment-linter, circunflejos incorrectos, repeticiones, copias de la fuente y truncamientos, lo que indica que estos fallos pueden aparecer en inferencia.
- Cobertura limitada a griego y tsaconio; no esta pensado para otros idiomas ni para tareas generales de generacion de texto.
- La licencia Llama 3.1 impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar sus terminos antes de un despliegue en produccion.
- El modelo se entreno con datos de fuentes abiertas de un dominio muy concreto (textos de Marneris y Deffner), por lo que su rendimiento fuera de ese registro linguistico no esta garantizado.
- El repositorio principal contiene pesos completos de 16,4 GB; el despliegue en entornos con VRAM limitada exige usar las variantes GGUF o destiladas.
- Existen repositorios de una version anterior (`Llama-Leonida-1`, `-1-lora`, `-1-GGUF`) que no corresponden al modelo del paper; hay que asegurarse de usar los repositorios correctos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jgchaparro/Llama-Leonida
- Adaptador LoRA: https://huggingface.co/jgchaparro/Llama-Leonida-lora
- Version GGUF Q8_0: https://huggingface.co/jgchaparro/Llama-Leonida-GGUF
- Leonida Distilled: https://huggingface.co/jgchaparro/Leonida-Distilled
- Leonida Micro: https://huggingface.co/jgchaparro/Leonida-Micro
- Leonida D6: https://huggingface.co/jgchaparro/Leonida-D6
- Modelo base: https://huggingface.co/ilsp/Llama-Krikri-8B-Instruct-v1.5
- Proyecto Tsakonian Digital: https://tsakoniandigital.com
- Fuente de textos en tsaconio: https://tsakonika.online
- Unsloth: https://github.com/unslothai/unsloth
