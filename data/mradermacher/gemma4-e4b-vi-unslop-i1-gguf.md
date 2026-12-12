# mradermacher/gemma4-e4b-vi-unslop-i1-GGUF

## Resumen

`mradermacher/gemma4-e4b-vi-unslop-i1-GGUF` es una cuantizacion GGUF del modelo `manh231/gemma4-e4b-vi-unslop`, un ajuste fino de la familia Gemma 4 (variante E4B) realizado con Unsloth y orientado a conversacion. El trabajo de cuantizacion lo firma mradermacher, un autor conocido en Hugging Face por publicar versiones GGUF optimizadas de modelos populares, en este caso con cuantizaciones ponderadas mediante fichero imatrix. El modelo base cuenta con aproximadamente 7.518 millones de parametros (unos 7,5 mil millones) segun los pesos en safetensors del repositorio.

La relevancia de esta ficha radica en que ofrece un modelo de ~7,5B en formato GGUF listo para ejecutarse en hardware de consumo mediante llama.cpp u Ollama, con un abanico amplio de cuantizaciones que van desde IQ1_S (3,4 GB) hasta Q6_K (6,3 GB). La model card indica que se trata de un modelo con capacidad de vision, ya que menciona la existencia de ficheros mmproj en el repositorio estatico asociado.

Conviene senalar que la informacion publicada es escasa: no se detallan datos de entrenamiento, contexto nativo, composicion del dataset ni resultados de benchmarks. La model card se limita a listar las cuantizaciones disponibles y a remitir a la documentacion habitual de mradermacher sobre el uso de ficheros GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B); detalles no disponibles |
| Parametros totales | 7.518.069.290 (~7,5B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (i1, con imatrix) |
| Idiomas soportados | en (segun la model card); resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 en su variante E4B, ajustada mediante Unsloth segun indican las etiquetas del repositorio (`unsloth`, `gemma4`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, etc.). La model card del repositorio cuantizado no aporta estos detalles y se limita a describir el proceso de cuantizacion.

El proceso de cuantizacion aplicado por mradermacher utiliza cuantizaciones ponderadas con fichero imatrix (etiqueta `i1`), lo que en la practica mejora la calidad respecto a cuantizaciones estaticas del mismo tamano. El repositorio incluye el propio fichero imatrix (0,1 GB) para quien quiera generar sus propias cuantizaciones. Existe ademas un repositorio hermano con cuantizaciones estaticas (`mradermacher/gemma4-e4b-vi-unslop-GGUF`), donde se alojan los ficheros mmproj necesarios para el modo vision.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational` del repositorio.
- Capacidad de vision: la model card indica que es un modelo de vision y remite a los ficheros mmproj del repositorio estatico.
- Ajuste fino orientado a conversacion mediante Unsloth.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: la model card solo declara `en`; el resto no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse en formato GGUF con llama.cpp u Ollama en equipos de sobremesa, gestionando dialogos multi-turno sin depender de la nube. La cuantizacion Q4_K_M (5,4 GB) ofrece un equilibrio razonable entre calidad y huella de memoria.
- Prototipado rapido en portatiles con GPU de consumo: las cuantizaciones IQ3_S o Q4_K_S (4,8-5,3 GB) permiten ejecutar el modelo en GPUs con 8 GB de VRAM, lo que facilita iterar sobre prompts y flujos conversacionales.
- Procesamiento de imagenes con descripcion textual: al tratarse de un modelo de vision, puede emplearse para generar descripciones o responder preguntas sobre imagenes, cargando el fichero mmproj correspondiente del repositorio estatico.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye un abanico muy amplio de cuantizaciones (de IQ1_S a Q6_K) e incluso el fichero imatrix, lo que lo hace util para estudiar el impacto de la cuantizacion en la calidad de salida.
- Fine-tuning posterior o destilacion: al estar bajo licencia Apache 2.0 y disponible en GGUF, puede servir como base para experimentos de ajuste o para generar datos sinteticos en ingles.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ2 e IQ3 (3,6-4,8 GB) permiten ejecutar el modelo en dispositivos con poca memoria, aunque con perdida de calidad notable segun advierte la propia model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,4 GB (IQ1_S) y 6,3 GB (Q6_K) solo para los pesos; hay que anadir el espacio para el contexto KV y, en su caso, el fichero mmproj para vision.
- GPU recomendadas: no se especifican en la model card. Por tamano, una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090 de 24 GB pueden alojar comodamente las cuantizaciones Q4-Q6.
- Cabe en GPU de consumo: si, en la mayoria de GPUs con 6-8 GB o mas de VRAM para cuantizaciones Q4; las cuantizaciones IQ2/IQ3 caben en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF. La etiqueta `text-generation-inference` aparece en el repositorio, aunque TGI suele requerir safetensors; para GGUF lo habitual es llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma4-e4b-vi-unslop-i1-GGUF (este) | ~7,5B | no disponible | apache-2.0 | GGUF (i1) | Cuantizacion imatrix de un fine-tune de Gemma 4 E4B |
| gemma4-e4b-vi-unslop-GGUF (estatico) | ~7,5B | no disponible | apache-2.0 | GGUF (estatico) | Mismo modelo base, cuantizaciones sin imatrix; aloja los mmproj |
| manh231/gemma4-e4b-vi-unslop (base) | ~7,5B | no disponible | apache-2.0 | safetensors | Modelo original sin cuantizar |
| Qwen3-30B-A3B-abliterated-GGUF | ~30B (MoE) | no disponible | no disponible | GGUF | Alternativa de mayor tamano del mismo cuantizador; no directamente comparable por escala |

## Limitaciones y advertencias

- La model card solo declara ingles (`en`); el rendimiento en castellano u otros idiomas no esta documentado y podria ser deficiente.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion: inherente a los modelos de ~7,5B; no se han publicado evaluaciones que lo cuantifiquen.
- Las cuantizaciones muy bajas (IQ1, IQ2, Q2_K) degradan notablemente la calidad; la propia model card advierte de que IQ1_S es "for the desperate" y Q2_K_S es de "very low quality".
- El repositorio cuantizado no incluye los ficheros mmproj; para usar la vision hay que descargarlos del repositorio estatico hermano.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base original y de Gemma 4, ya que la licencia del cuantizado no necesariamente cubre todos los componentes derivados.
- El repositorio ocupa 111,7 GB en total por acumulacion de todas las cuantizaciones; descargar solo los ficheros necesarios.
- No se dispone de informacion sobre contexto nativo, por lo que no se puede garantizar el comportamiento en conversaciones de contexto largo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma4-e4b-vi-unslop-i1-GGUF
- Modelo base: https://huggingface.co/manh231/gemma4-e4b-vi-unslop
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/gemma4-e4b-vi-unslop-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#gemma4-e4b-vi-unslop-i1-GGUF
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
