# kjarni-ai/Llama-3.2-3B-Instruct

## Resumen

Llama-3.2-3B-Instruct es un modelo de lenguaje de 3.212.749.824 parametros desarrollado por Meta y publicado en septiembre de 2024. Se trata de un transformer decoder-only denso, ajustado para dialogo (instruction-tuned), que forma parte de la familia Llama 3.2. El repositorio analizado, kjarni-ai/Llama-3.2-3B-Instruct, no es un modelo nuevo ni un fine-tuning: es una redistribucion byte a byte del checkpoint oficial de Meta, empaquetada para el runtime nativo Kjarni.

La relevancia de esta ficha no esta en el modelo en si, sino en el canal de distribucion. Kjarni es una libreria nativa (Rust, con bindings para Python, C#, C++, Go y CLI) que ejecuta el modelo en local sin runtime de Python, sin servidor y sin necesidad de cuenta o token de Hugging Face. El autor incluye ademas una copia de la cuantizacion Q4_K_M en GGUF de bartowski para inferencia en 4 bits, lo que reduce el peso a una fraccion del original y acelera la generacion en CPU.

El modelo cubre generacion de texto y conversacion multilingue en ocho idiomas oficiales (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes), con una ventana de contexto de 128.000 tokens. Es adecuado para despliegues en hardware modesto, incluida CPU, y para escenarios donde se prioriza la privacidad y la ausencia de dependencias de nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | safetensors en precision original (BF16) y GGUF Q4_K_M (bartowski) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors y GGUF |
| Tamano del repositorio | 8,4 GB |
| Libreria de despliegue | kjarni (runtime nativo) |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct (revision 0cb88a4f764b7a12671c53f0838cd831a0843b95) |
| Descargas | 891 |
| Fecha de creacion | 2026-11-28 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct de Meta: un transformer decoder-only denso con atencion por grupos (GQA) y normalizacion RMSNorm, entrenado con el pipeline de Meta descrito en su model card oficial. El repositorio de kjarni-ai no aporta informacion adicional sobre el entrenamiento, la composicion del dataset, el numero de tokens vistos ni las etapas de alineacion (SFT, RLHF o DPO); esos datos deben consultarse en la model card de Meta, a la que el autor remite explicitamente.

La unica modificacion respecto al original es de empaquetado: se elimina la carpeta `original/` (checkpoint PyTorch de Meta, redundante con los safetensors), se sustituye la model card por un README propio, se anade un fichero NOTICE y se incorpora la cuantizacion Q4_K_M en GGUF de bartowski (revision 5ab33fa94d1d04e903623ae72c95d1696f09f9e8) copiada sin cambios. El resto de ficheros son identicos byte a byte al checkpoint oficial. No hay innovaciones tecnicas propias del autor; el valor anadido esta en el runtime Kjarni, que permite ejecutar el modelo en CPU o GPU con una sola libreria nativa y sin Python.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo chat, con seguimiento de instrucciones razonable para su tamano.
- Razonamiento basico y respuesta a preguntas; el modelo es pequeno, por lo que el razonamiento complejo es limitado en comparacion con modelos de mayor escala.
- Generacion de codigo y explicaciones tecnicas a nivel introductorio y medio.
- Capacidades multilingues en los ocho idiomas oficiales: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Soporte de contexto largo de hasta 128.000 tokens (heredado de Llama 3.2).
- Ejecucion local en CPU o GPU modesta mediante el runtime Kjarni, con CLI y bindings para Python, Rust, C#, C++, Go.
- Modo cuantizado en 4 bits (`--gguf` o `quantized=True`) para reducir memoria y acelerar la generacion en CPU.
- No se documenta soporte explicito de tool calling, function calling, modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de chat local en escritorio: el modelo se ejecuta con la CLI de Kjarni (`kjarni chat -m llama3.2-3b-instruct`) sin cuenta ni token, lo que permite un asistente privado que no envia datos a la nube.
- Clasificacion y resumen de documentos en espanol: con 128.000 tokens de contexto puede procesar informes o articulos largos y devolver resumenes o extraer campos concretos, ejecutandose en CPU.
- Generacion de codigo en entornos sin Python: los bindings de C#, C++, Go y Rust permiten integrar el modelo en aplicaciones nativas de escritorio o herramientas internas sin desplegar un servidor de inferencia.
- Prototipado rapido de funciones de PLN: la API `Chat` de Kjarni en Python (`pip install kjarni`) permite validar prompts y flujos conversacionales antes de migrar a un modelo mayor.
- Educacion y demostraciones: al caber en una GPU de consumo o incluso en CPU con la cuantizacion Q4_K_M, es util para talleres y cursos donde no hay acceso a infraestructura de GPU.
- Preprocesado y enriquecimiento de datos: generacion de descripciones, etiquetado o reformulacion de textos en lote en local, con la version cuantizada para maximizar throughput en CPU.
- Traduccion y atencion al cliente multilingue de bajo volumen: cubre los ocho idiomas oficiales, aunque la calidad en idiomas distintos del ingles es inferior y debe validarse por caso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio remite a la model card oficial de Meta para los resultados de evaluacion; no se incluyen tablas propias ni mediciones de latencia o throughput en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 6,4 GB de pesos mas overhead de activaciones y cache KV; en la practica se recomienda entre 8 y 10 GB de VRAM para contexto moderado.
- VRAM estimada en Q4_K_M: aproximadamente 2 GB de pesos; cabe holgadamente en GPUs de 4-6 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB para BF16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, A10, L4); para Q4_K_M basta con 4 GB (GTX 1650, RTX 3050). En entornos de servidor, A100 o H100 no son necesarias para este tamano.
- CPU: el modelo puede ejecutarse en CPU, especialmente con la cuantizacion Q4_K_M; el autor indica que en 4 bits genera mas rapido en CPU.
- Opciones de despliegue: runtime Kjarni (CLI, Python, Rust, C#, C++, Go) con soporte de `--gpu` y `--gguf`; el GGUF Q4_K_M es compatible con llama.cpp y derivados (Ollama, entre otros), aunque la informacion no lo confirma explicitamente para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct (este repo) | 3,21 B | 128.000 | Llama 3.2 Community | safetensors + GGUF Q4_K_M via Kjarni | Redistribucion byte a byte del original de Meta |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128.000 | Llama 3.2 Community | Repositorio oficial de Meta | Requiere aceptar la licencia y token de HF |
| Llama-3.2-1B-Instruct | 1,24 B | 128.000 | Llama 3.2 Community | Repositorio oficial de Meta | Menor calidad, menor huella de memoria |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 | Apache 2.0 | Repositorio oficial de Qwen | Contexto menor; licencia mas permisiva |

La comparacion con Qwen2.5-3B-Instruct se ofrece como referencia de categoria (modelo denso de ~3B instruction-tuned); no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una redistribucion del original de Meta; cualquier limitacion, sesgo o riesgo de alucinacion de Llama-3.2-3B-Instruct aplica sin cambios. La model card de Meta es la referencia autoritativa.
- Riesgo de alucinacion inherente a un modelo de 3B: la precision factografica es limitada y no debe usarse como fuente unica en dominios sensibles.
- Sesgos: no se documentan evaluaciones de sesgo propias en este repositorio; deben consultarse las de Meta.
- Idiomas: la calidad es notablemente inferior en idiomas distintos del ingles, especialmente en hindi y tailandes, y requiere validacion por caso.
- Contexto: aunque soporta 128.000 tokens, el rendimiento efectivo en contextos muy largos con un modelo de 3B puede degradarse.
- Licencia: Llama 3.2 Community License, no es una licencia de codigo abierto permisiva. El uso comercial esta sujeto a la Acceptable Use Policy de Meta y a las condiciones de la licencia (incluidos requisitos de atribucion y umbrales de usuarios mensuales). Debe revisarse `LICENSE.txt` y `USE_POLICY.md` antes de produccion.
- El autor declara no estar afiliado ni respaldado por Meta; el soporte y las garantias son las de la licencia original.
- El runtime Kjarni es la via de despliegue documentada; no se detallan garantias de compatibilidad con otros runtimes para los safetensors de este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Llama-3.2-3B-Instruct
- Modelo base oficial de Meta: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Cuantizacion GGUF de bartowski: https://huggingface.co/bartowski/Llama-3.2-3B-Instruct-GGUF
- Web de Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Ejemplos de Kjarni: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo local-llm-csharp: https://github.com/kjarni-ai/kjarni-examples/tree/main/local-llm-csharp
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Binding de Go: https://github.com/kjarni-ai/kjarni-go
