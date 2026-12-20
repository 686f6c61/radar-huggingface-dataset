# mradermacher/CartEdit-0.8B-GGUF

## Resumen

CartEdit-0.8B-GGUF es la version cuantizada en formato GGUF del modelo CartEdit-0.8B, desarrollado originalmente por el usuario vinayak113 y convertido a GGUF por mradermacher. Se trata de un modelo de 0,8 mil millones de parametros orientado al analisis semantico y a tareas de edicion de carrito (cart editing), con soporte para code-switching entre ingles, hindi y marathi. La model card lo etiqueta como un adaptador LoRA sobre un modelo base de 0,8B, lo que sugiere un ajuste fino especializado mas que un entrenamiento desde cero.

El modelo resulta relevante para desarrolladores que necesitan desplegar tareas de parsing semantico y edicion estructurada en entornos con recursos limitados, ya que su tamano reducido permite ejecucion en CPU o en GPUs de consumo. La disponibilidad de multiples cuantizaciones GGUF (desde Q2_K hasta f16) facilita su integracion en herramientas como llama.cpp u Ollama. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 0,8B con adaptador LoRA) |
| Parametros totales | no disponible (el nombre indica 0,8B, dato no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, hi, mr |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base ni el proceso de entrenamiento. La model card indica que se trata de un adaptador LoRA (tags: `lora`, `semantic-parsing`, `code-switching`) sobre el modelo vinayak113/CartEdit-0.8B. El nombre y los tags sugieren un modelo especializado en parsing semantico y edicion de carrito, con capacidad de manejar code-switching entre ingles, hindi y marathi.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La presencia de archivos `mmproj` (multi-modal supplement) en el repositorio sugiere capacidades multimodales, aunque no se detalla su naturaleza.

## Capacidades

- Analisis semantico (semantic parsing) de texto, segun los tags del modelo.
- Edicion de carrito (cart editing), tarea principal inferida del nombre.
- Soporte de code-switching entre ingles, hindi y marathi.
- Capacidades multimodales potenciales (presencia de archivos mmproj).
- Generacion de texto conversacional (tag `conversational`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a en, hi, mr.

## Casos de uso

- Edicion de carrito en comercio electronico: el modelo puede interpretar instrucciones en lenguaje natural para modificar elementos de un carrito de compra (anadir, eliminar, cambiar cantidades), aprovechando su especializacion en cart editing.
- Parsing semantico de comandos de usuario: integracion en asistentes de voz o chat para convertir frases ambiguas en acciones estructuradas sobre un sistema de compras.
- Atencion al cliente multilingue en India: el soporte de code-switching entre hindi, marathi e ingles permite atender consultas mixtas en un mismo turno conversacional.
- Prototipado rapido en entornos con recursos limitados: su tamano reducido y las cuantizaciones GGUF permiten ejecutarlo en portatiles o CPUs para validar ideas antes de escalar a modelos mayores.
- Clasificacion y extraccion de entidades en textos cortos: tareas de parsing semantico en dominios especificos donde no se requiere un modelo de gran escala.
- Despliegue en edge computing: la version Q4_K_S (0,6 GB) cabe en dispositivos con poca memoria, adecuada para aplicaciones moviles o embebidas con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,9 GB segun cuantizacion (Q2_K a Q8_0); 1,7 GB para f16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe en GPUs de consumo como GTX 1650, RTX 3050 o superiores.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la misma categoria (parsing semantico especializado con code-switching en idiomas indios). Como referencia generica de modelos de ~0,8B con licencia permisiva, se podria comparar con Qwen2.5-0.5B o SmolLM2-360M, pero no hay datos de rendimiento del modelo evaluado para establecer una comparacion fundamentada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CartEdit-0.8B-GGUF | ~0,8B (no verificado) | no disponible | Apache 2.0 | GGUF en HF |
| Qwen2.5-0.5B | 0,5B | 32K | Apache 2.0 | HF |
| SmolLM2-360M | 360M | 8K | Apache 2.0 | HF |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al estar entrenado principalmente en en, hi y mr, puede presentar sesgos linguisticos y culturales hacia esos idiomas.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; su tamano reducido puede incrementar errores en tareas complejas.
- Limitaciones de contexto o idioma: solo soporta en, hi y mr; no se documenta la longitud de contexto, lo que limita su uso en conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion.
- Caveats para produccion: el recuento de parametros no esta verificado; la ausencia de benchmarks publicados impide garantizar su rendimiento en produccion; la model card es escasa en detalles tecnicos; los cuants ponderados/imatrix no estan disponibles por el momento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/CartEdit-0.8B-GGUF
- Modelo base: https://huggingface.co/vinayak113/CartEdit-0.8B
- Pagina de resumen del modelo: https://hf.tst.eu/model#CartEdit-0.8B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
