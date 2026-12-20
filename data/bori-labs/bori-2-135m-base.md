# Bori-Labs/Bori-2-135M-Base

## Resumen

Bori-2 135M Base es un modelo de lenguaje pequeno (SLM) bilingue coreano-ingles desarrollado por Bori Labs, adaptado mediante preentrenamiento continuo (CPT) a partir de la arquitectura SmolLM2-135M de HuggingFaceTB. Con aproximadamente 139,7 millones de parametros y una ventana de contexto de 2048 tokens, el modelo amplia el vocabulario original de 49.152 tokens con 8.981 tokens coreanos adicionales para mejorar la eficiencia de representacion del hangul.

El proyecto se posiciona como una prueba de concepto de adaptacion linguistica bajo restricciones extremas de computo: todo el entrenamiento se realizo en notebooks gratuitos de Kaggle con 2 GPU NVIDIA T4 de 16 GB. La relevancia actual reside en su metodologia: combina inicializacion EEVE de embeddings para los tokens nuevos, una fase de calentamiento de embeddings con el backbone congelado y una fase completa de CPT con un scheduler WSD personalizado y una mezcla de datos 90% coreano / 10% ingles de replay para mitigar el olvido catastrofico.

Es un modelo base de completado, sin SFT ni RLHF, orientado a investigadores y desarrolladores interesados en expansion de vocabulario en SLMs, entrenamiento con computo limitado y adaptacion bilingue. No sigue instrucciones fuera de la caja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (base SmolLM2) |
| Parametros totales | 139.688.064 (~135M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales: tamano del repositorio 0,6 GB; tamano de vocabulario 58.133 tokens (49.152 base + 8.981 coreanos); pipeline text-generation; libreria transformers.

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-135M, un transformer decoder-only basado en Llama con atencion escalada (SDPA nativa de PyTorch), precision mixta FP16 y gradient checkpointing para ajustarse a los 16 GB de VRAM de cada T4. La innovacion principal es la expansion de vocabulario: se entreno un tokenizer BPE byte-level independiente para coreano y se fusiono con el tokenizer base, anadiendo 8.981 tokens. Los embeddings de los tokens nuevos no se inicializaron aleatoriamente, sino mediante la estrategia EEVE (Efficient Embedding Vector Extraction), que inicializa cada token nuevo a partir de la media de los embeddings de sus subpalabras inglesas constituyentes en el tokenizer base, reduciendo drasticamente la perdida de entropia cruzada inicial.

El entrenamiento se estructuro en dos fases. La fase 1A (embedding warmup) duro 1.000 pasos con datos 100% coreanos (HuggingFaceFW/fineweb-2:kor_Hang), backbone congelado y solo entrenables la capa de embeddings y la LM head. La fase 1B (CPT completo) duro 10.000 pasos con todos los parametros descongelados, mezcla 90% coreano (fineweb-2:kor_Hang) y 10% ingles de replay (fineweb-edu-dedup) para evitar el olvido catastrofico, y un scheduler Warmup-Stable-Decay (WSD) personalizado que mantiene la tasa de aprendizaje estable durante la mayor parte del entrenamiento y la decae hasta el 10% al final. El checkpoint final corresponde al paso 10.000. No se documenta el numero total de tokens procesados ni si hubo RLHF o DPO (al ser un modelo base, no los hubo).

## Capacidades

- Generacion de texto por completado (modelo base, sin instrucciones).
- Modelado de lenguaje bilingue coreano-ingles, con tokenizacion eficiente del hangul gracias a los 8.981 tokens anadidos.
- Capacidad de continuacion de texto en contexto de hasta 2048 tokens.
- No dispone de soporte de tool calling ni function calling (modelo base sin SFT).
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No dispone de capacidades de vision, audio ni multimodalidad.
- Capacidad de razonamiento, logica y recall factual limitada por su tamano (135M parametros).
- Base adecuada para fine-tuning posterior en coreano (SFT, instrucciones, tareas especificas).

## Casos de uso

- Investigacion en expansion de vocabulario para SLMs: sirve como referencia reproducible para estudiar inicializacion EEVE y comparar curvas de perdida frente a inicializacion aleatoria en modelos de menos de 200M de parametros.
- Fine-tuning bilingue de bajo coste: al ser un base model de 135M con licencia Apache 2.0, se puede adaptar con SFT en una unica GPU consumer para tareas concretas en coreano (clasificacion, resumen, generacion de respuestas cortas).
- Prototipado de chatbots en coreano con recursos minimos: partiendo del modelo base, un equipo puede aplicar SFT ligero para obtener un asistente conversacional desplegable en CPU o GPU de gama baja.
- Experimentos de mitigacion del olvido catastrofico: la mezcla 90/10 coreano/ingles con replay permite estudiar tecnicas de retencion de conocimiento en escenarios de adaptacion linguistica.
- Educacion y docencia en NLP: el modelo y su pipeline (tokenizer fusionado, WSD, EEVE) constituyen un caso practico completo para ensenar CPT en cursos de machine learning.
- Despliegue en entornos edge o embebidos: con 135M de parametros y pesos safetensors de 0,6 GB, es viable ejecutarlo en dispositivos con poca memoria tras cuantizacion (aunque el autor no publica variantes cuantizadas).
- Generacion de texto auxiliar en coreano para tareas de bajo riesgo (autocompletado, sugerencias de texto) donde no se requiera alta precision factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona la metrica de perplexity como metrica de evaluacion, sin valores numericos ni comparaciones.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,3-0,4 GB para los pesos (139,7M parametros x 2 bytes) mas overhead de activaciones y KV cache para 2048 tokens; en la practica cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobrada; tambien funciona en CPU. El entrenamiento original se realizo en 2x NVIDIA T4 de 16 GB.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer de los ultimos 10 anos, e incluso en CPU.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (el modelo esta marcado como endpoints_compatible). No se documentan conversiones a GGUF, Ollama ni vLLM, aunque al ser arquitectura Llama y safetensors es convertible a GGUF con llama.cpp.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Bori-2 135M Base | ~135M (139,7M) | 2048 | ko, en | Apache 2.0 | CPT desde SmolLM2-135M, vocabulario ampliado con 8.981 tokens coreanos |
| SmolLM2-135M (base) | 135M | 2048 | en (principalmente) | Apache 2.0 | Modelo original; tokenizacion ineficiente para coreano |
| SmolLM2-135M-Instruct | 135M | 2048 | en | Apache 2.0 | Version con SFT/DPO; sigue instrucciones |
| Bori-2 135M Instruct | ~135M | 2048 | ko, en | Apache 2.0 | Version instruct del propio Bori-2 (referenciada en la model card) |

No se dispone de datos de benchmarks que permitan comparar rendimiento numerico entre estos modelos.

## Limitaciones y advertencias

- No es un modelo instruct: no ha pasado por SFT ni RLHF y no sigue instrucciones fuera de la caja; para chat debe usarse la variante Instruct.
- Capacidad de razonamiento limitada: con 135M de parametros, el razonamiento complejo, la logica y el recall factual profundo son inherentemente limitados.
- Riesgo de alucinacion: como todo modelo de lenguaje pequeno entrenado sobre web, puede generar contenido plausible pero incorrecto, especialmente en dominios especializados.
- Sesgos: entrenado sobre FineWeb-2 y FineWeb-Edu, puede heredar sesgos de esos corpus; no se documentan analisis de sesgo.
- Contexto corto: 2048 tokens limita tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Cobertura linguistica: solo coreano e ingles; el rendimiento en otros idiomas no esta garantizado.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el autor no ofrece garantias ni soporte.
- Modelo experimental: la propia model card lo etiqueta como experimental y proof-of-concept; no se recomienda para produccion sin validacion previa.
- No se documentan variantes cuantizadas oficiales; cualquier cuantizacion debe realizarla el usuario bajo su responsabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Bori-Labs/Bori-2-135M-Base
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Version Instruct: https://huggingface.co/Bori-Labs/Bori-2-135M-Instruct
- Codigo del proyecto: https://github.com/brandon-baek/Bori
- Perfil del autor: https://huggingface.co/brandonbaek
- Organizacion Bori Labs: https://huggingface.co/Bori-Labs
- Dataset coreano: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset ingles de replay: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu-dedup
