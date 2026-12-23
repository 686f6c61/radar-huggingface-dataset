# kingjones777/Muse-Glimmer-1.5-30B-Uncensored-ROCmFP4-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-ROCmFP4-GGUF es una cuantizacion en 4 bits con el formato propietario ROCmFP4 (tipo GGUF 101) del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario kingjones777. Ademas de la cuantizacion, incorpora una edicion de "abliteration" (eliminacion de la direccion de rechazo mediante un adaptador de rango 1 de AtomicChat, fusionado a fuerza 1.1) que elimina las negativas del modelo original ante peticiones que este rechazaba. El paquete incluye tambien el drafter DFlash2 de Meta para decodificacion especulativa y el proyector de vision, ambos sin modificar respecto al repositorio oficial.

El modelo esta pensado especificamente para hardware AMD Strix Halo (Ryzen AI Max+ 395, gfx1151, 128 GiB de memoria unificada) y se sirve con el runtime Super Roc, que implementa las operaciones ROCmFP4. Con 27.854.794.240 parametros en pesos completos, el archivo principal ocupa 14,82 GB y el repositorio completo 18,4 GB. Su relevancia radica en que demuestra inferencia de un modelo de ~28B en 4 bits sobre una APU AMD con contexto completo de 1.048.576 tokens y velocidades medidas de 706 tok/s de procesamiento de prompt y 43,2 tok/s de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida: 39 capas de ventana deslizante (ventana rodante de 2.048 tokens) y 13 capas de atencion completa, sobre 52 bloques |
| Parametros totales | 27.854.794.240 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M), con 39.936 bytes de KV por token en Super Roc 0.26.9 |
| Tipos de cuantizacion | ROCmFP4 (tipo GGUF 101) para todas las matrices de pesos; normas en F32; drafter en INT4-Q4_K; proyector de vision en INT4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (ROCmFP4, tipo 101) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B emplea una arquitectura transformer de 52 bloques con atencion hibrida: 39 capas usan atencion de ventana deslizante con una ventana rodante de 2.048 tokens y 13 capas mantienen atencion completa sobre todos los tokens. Esta combinacion reduce drasticamente el coste de memoria KV, permitiendo el contexto completo de 1.048.576 tokens con 39.936 bytes por token (frente a 159.744 bytes por token en versiones anteriores del runtime). El modelo incluye componentes multimodales: un proyector de vision (mmproj, 1,66 GB) para entrada de imagenes y un drafter DFlash2 (1,88 GB) para decodificacion especulativa.

La edicion "uncensored" aplicada en esta ficha es un adaptador de rango 1 de AtomicChat que elimina la direccion de rechazo en los 105 puntos que escriben en el flujo residual (proyecciones de salida de atencion y down de FFN de los 52 bloques, mas el embedding de tokens), fusionado a fuerza 1.1. Segun la model card, esta edicion reduce los rechazos de 11/12 a 0/12 en un conjunto de peticiones levemente rechazadas, y mejora el conjunto de razonamiento de 27 preguntas de 26/27 a 27/27. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO).

## Capacidades

- Generacion de texto conversacional con plantilla de chat propia del modelo.
- Razonamiento con niveles de esfuerzo configurables ("reasoning strengths") y modo de pensamiento desactivable ("thinking off").
- Llamadas a herramientas nativas (tool calling / function calling).
- Entrada de imagenes mediante el proyector de vision incluido en el repositorio.
- Decodificacion especulativa con el drafter DFlash2 de Meta (4 tokens de borrador).
- Cache de conversacion en el servidor Super Roc.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Comportamiento sin rechazos ante peticiones que el modelo original denegaba, gracias a la edicion de abliteration.

## Casos de uso

- Asistente local en Ryzen AI Max+ 395: despliegue de un modelo de ~28B en 4 bits completamente en memoria unificada de 128 GiB, con 706 tok/s de procesamiento de prompt y 43,2 tok/s de generacion, adecuado para uso interactivo sin GPU dedicada.
- Analisis de documentos largos: el contexto de 1M tokens con 39.936 bytes/token de KV permite cargar libros completos, bases de codigo o expedientes extensos; la model card verifica la recuperacion de un hecho plantado a 131K, 524K y 1M tokens.
- Atencion al cliente automatizada: conversaciones multi-turno con cache de conversacion y tool calling nativo para consultar sistemas internos (pedidos, tickets, bases de conocimiento).
- Agentes con razonamiento multi-paso: los niveles de razonamiento configurables y el soporte de tool calling permiten cadenas de acciones con llamadas a herramientas en pipelines automatizados.
- Procesamiento de imagenes con preguntas: el proyector de vision incluido permite responder preguntas sobre capturas, diagramas o documentos escaneados en el mismo servidor.
- Generacion de codigo en local: 34,7 tok/s medidos en generacion de codigo tras un prompt de ~900 tokens, viable para autocompletado y generacion de funciones en un entorno de desarrollo sin conexion.
- Evaluacion de seguridad y red teaming: la variante sin censura sirve para estudiar el comportamiento de modelos con la direccion de rechazo eliminada y comparar tasas de rechazo frente al original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card reporta mediciones propias de velocidad y de comportamiento de la edicion:

| Metrica | Original | Uncensored |
|---|---:|---:|
| 12 peticiones levemente rechazadas (reasoning low, 512 tokens) | 11 rechazadas | 0 rechazadas |
| Conjunto de razonamiento de 27 preguntas (matematicas, ciencia, opcion multiple), con drafter | 26/27 | 27/27 |
| Pregunta sobre imagen y llamada a herramienta | respondida | respondida |

Rendimiento medido en Ryzen AI Max+ 395 (gfx1151, ROCm 7.2.4, 128 GiB) con Super Roc:

| Metrica | Valor |
|---|---:|
| Procesamiento de prompt, 2.786 tokens | 706,4 tok/s |
| Procesamiento de prompt, 10.312 tokens | 664,8 tok/s |
| Procesamiento de prompt, 30.612 tokens | 627,7 tok/s |
| Generacion de codigo (tras prompt de 881-903 tokens, 256 tokens generados) | 34,7 tok/s |
| Generacion de prosa (mismas condiciones) | 39,7 tok/s |
| Generacion en Lemonade 0.26.6 (mediana de tres primeras peticiones) | 43,2 tok/s |
| Procesamiento de prompt en Lemonade, 13.900-19.900 tokens | 648 tok/s |

## Requisitos de hardware

- VRAM/memoria estimada: el archivo principal ocupa 14,82 GB; el repositorio completo (modelo + drafter + proyector de vision) suma 18,4 GB. Con el contexto completo de 1M tokens, el KV ocupa 39.936 bytes por token en Super Roc 0.26.9.
- Hardware de referencia: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GiB de memoria unificada, donde se midieron todas las cifras de la model card.
- Otras GPU AMD (preview): RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante el build AMD Preview 1 de Super Roc; no hay velocidades publicadas para estos chips.
- GPU con menos memoria que el modelo: puede mantener capas en memoria del sistema a menor velocidad.
- Cabe en GPU de consumo: no hay datos publicados para GPU NVIDIA o consumer; el formato ROCmFP4 (tipo GGUF 101) no lo cargan otros lectores GGUF.
- Opciones de despliegue: Super Roc 0.26.5 o posterior (servidor compatible con OpenAI, plantilla de chat, niveles de razonamiento, thinking off, tool calling nativo, cache de conversacion, DFlash2 e entrada de imagenes). No es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput: ver tabla de benchmarks; el drafter DFlash2 se acepta con menos frecuencia en codigo que con el modelo original (34,7 frente a 42,9 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Muse-Glimmer-1.5-30B-Uncensored-ROCmFP4-GGUF) | 27,85B | 1.048.576 | ROCmFP4 (GGUF tipo 101) | apache-2.0 | Hugging Face, requiere Super Roc |
| kingjones777/Muse-Glimmer-1.5-30B-ROCmFP4-GGUF | 27,85B | 1.048.576 | ROCmFP4 (GGUF tipo 101) | apache-2.0 | Hugging Face; misma receta sin abliteration |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF | 27,85B | no disponible | GGUF | no disponible | Hugging Face; origen del adaptador de rechazo |
| meta-models/Muse-Glimmer-1.5-30B | 27,85B | 1.048.576 | safetensors y GGUF oficial | no disponible | Hugging Face; modelo base sin editar |

No se dispone de datos de benchmarks comparativos entre estas variantes mas alla de las mediciones de rechazo y razonamiento de la model card.

## Limitaciones y advertencias

- La edicion de abliteration elimina los rechazos: el modelo responde a peticiones que el original denegaba. La model card advierte explicitamente que la responsabilidad del uso recae en el usuario.
- La edicion altera ligeramente las elecciones del siguiente token, lo que reduce la tasa de aceptacion del drafter DFlash2 en codigo (34,7 frente a 42,9 tok/s).
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles; la eliminacion de la direccion de rechazo puede aumentar la probabilidad de contenido sesgado o inapropiado.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: apache-2.0 en este repositorio, pero la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B no figura en la informacion disponible; conviene verificarla antes de uso comercial.
- Compatibilidad de runtime: el formato ROCmFP4 (tipo GGUF 101) solo lo carga Super Roc 0.26.5 o posterior; otros lectores GGUF no lo soportan.
- Rendimiento fuera de Strix Halo: las velocidades publicadas corresponden exclusivamente a gfx1151; en otras GPU AMD el soporte es preview y sin cifras publicadas.
- Contexto completo de 1M tokens: requiere Super Roc 0.26.9 o posterior; versiones anteriores necesitan cuatro veces mas memoria KV para el mismo contexto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Muse-Glimmer-1.5-30B-Uncensored-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF oficial del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Version ROCmFP4 sin editar del mismo autor: https://huggingface.co/kingjones777/Muse-Glimmer-1.5-30B-ROCmFP4-GGUF
- Adaptador uncensored de AtomicChat: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Runtime Super Roc: https://github.com/kingjones30/superroc
- Build preview para otras GPU AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
- Video de demostracion: https://huggingface.co/kingjones777/Muse-Glimmer-1.5-30B-Uncensored-ROCmFP4-GGUF/resolve/main/media/muse-glimmer-1.5-30b-uncensored.mp4
