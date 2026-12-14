# IVAdev/ace-step-1.5-gguf

## Resumen

ACE-Step 1.5 GGUF es una redistribución en formato GGUF de los componentes del modelo de generación musical ACE-Step 1.5, publicada por el usuario IVAdev. No se trata de un modelo nuevo, sino de una conversión de pesos de terceros para su uso con motores basados en GGML, en particular acestep.cpp. El paquete incluye el transformer de difusión (en variantes Turbo de unos 2B parámetros y XL Turbo), el codificador de texto Qwen3-Embedding-0.6B, el autoencoder de audio (VAE), un modelo de lenguaje planificador de 1,7B y el modelo de texto Qwen3-4B-Instruct-2507 para escribir letras.

El objetivo es hacer viable la generación de música a partir de texto en hardware de consumo, sin necesidad de GPUs de datacenter ni de frameworks pesados basados en PyTorch. Al estar cuantizados en Q8_0, Q4_K_M y BF16, los ficheros reducen el peso total del pipeline a unos 16,4 GB repartidos en siete archivos independientes, lo que permite descargar solo los componentes necesarios.

El modelo subyacente, ACE-Step 1.5, está desarrollado por ACE-Music y combina un transformer de difusión para la síntesis de audio con un codificador de texto y un VAE. Esta conversión concreta es relevante para desarrolladores que quieran integrar generación musical en aplicaciones locales, pipelines de CI o entornos con recursos limitados, usando el ecosistema GGML en lugar de dependencias de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) para audio, con codificador de texto Qwen3-Embedding y VAE de audio; LM planificador y modelo de texto auxiliares |
| Parametros totales | 2.394.832.518 (metadatos del Hub, suma agregada de componentes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (8 bits), Q4_K_M (4 bits k-quant mixto), BF16 (sin cuantizar) |
| Idiomas soportados | No disponible (la generación musical es independiente del idioma; el modelo de texto auxiliar Qwen3-4B es multilingüe) |
| Licencia | MIT y Apache-2.0 combinadas (repositorio marcado como `other`) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El pipeline se compone de varias piezas. El núcleo generativo es un transformer de difusión (DiT) que produce el audio a partir de representaciones latentes; se ofrecen dos variantes: Turbo (unos 2B parámetros, Q8_0) y XL Turbo (Q4_K_M y Q8_0). El texto de entrada se codifica con Qwen3-Embedding-0.6B (Q8_0), y el audio se decodifica mediante un VAE en BF16. Opcionalmente, un modelo de lenguaje planificador de 1,7B (derivado de Qwen3-1.7B, Q8_0) puede estructurar la generación y escribir letras, y Qwen3-4B-Instruct-2507 (Q4_K_M) puede redactar letras y títulos.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del modelo original más allá de su naturaleza de difusión para audio. La conversión a GGUF se realizó con el conversor y cuantizador propios de acestep.cpp en un commit fijado, verificando tamaño y SHA-256 de cada fichero de entrada.

## Capacidades

- Generación de música a partir de descripciones textuales (text-to-music).
- Generación de audio condicionada por texto mediante difusión latente.
- Escritura de letras de canciones y títulos mediante el modelo de texto Qwen3-4B-Instruct-2507.
- Planificación de la estructura musical mediante el LM planificador de 1,7B (5 Hz).
- Codificación de texto multilingüe a través de Qwen3-Embedding-0.6B.
- Ejecución local en motores GGML (acestep.cpp) sin dependencias de PyTorch.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada en la información disponible.

## Casos de uso

- Generación musical local en estaciones de trabajo: un desarrollador puede ejecutar el pipeline completo en una máquina con GPU de consumo usando los ficheros Q4_K_M o Q8_0, sin depender de servicios en la nube.
- Creación de bandas sonoras para prototipos de videojuegos: el DiT Turbo genera fragmentos musicales a partir de descripciones textuales, integrándose en pipelines de assets con llamadas al binario de acestep.cpp.
- Composición asistida con letras: combinando el modelo de texto Qwen3-4B (que redacta letras y títulos) con el DiT, se puede producir una canción completa a partir de una idea textual.
- Investigación en generación de audio: los ficheros GGUF permiten reproducir experimentos con cuantizaciones distintas (Q4_K_M frente a Q8_0) para estudiar el impacto de la precisión en la calidad musical.
- Despliegue en entornos con recursos limitados: al poder descargar solo el DiT, el codificador de texto y el VAE (unos 6,6 GB en Q8_0), se evita cargar los modelos auxiliares cuando no se necesitan letras.
- Integración en herramientas de escritorio: aplicaciones de edición musical o DAWs pueden invocar acestep.cpp con los GGUF para ofrecer generación musical offline sin conexión.
- Automatización de contenido musical para podcasts o vídeos: el pipeline puede generar cortinillas o fondos musicales de forma programática, con verificaciones de integridad SHA-256 para garantizar reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el pipeline mínimo (DiT Turbo Q8_0 + codificador de texto Q8_0 + VAE BF16) ocupa unos 3,67 GB en disco; en memoria puede requerir entre 4 y 6 GB según el motor. El pipeline completo con todos los componentes suma 16,44 GB en disco.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, una GPU con 8 GB o más de VRAM debería poder ejecutar el pipeline mínimo; una RTX 4090 o A100 permitiría cargar variantes mayores.
- Cabe en GPU de consumo: sí, al menos el pipeline mínimo con DiT Turbo Q8_0 o XL Turbo Q4_K_M (2,99 GB).
- Opciones de despliegue: acestep.cpp (motor GGML específico); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step 1.5 GGUF (esta ficha) | ~2,4B agregados | No disponible | GGUF | MIT + Apache-2.0 | Hugging Face (IVAdev) |
| ACE-Music/Ace-Step1.5 (original) | No disponible | No disponible | Safetensors | MIT | Hugging Face (ACE-Music) |
| ACE-Music/acestep-v15-xl-turbo (original) | No disponible | No disponible | Safetensors | MIT | Hugging Face (ACE-Music) |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible | Safetensors | Apache-2.0 | Hugging Face (Qwen) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es una redistribución de pesos de terceros: no se ha entrenado ni fine-tuneado ningún modelo en este repositorio.
- La licencia del repositorio es `other` porque combina MIT (componentes ACE-Step) y Apache-2.0 (componentes Qwen); es necesario revisar el fichero LICENSE para cada archivo antes de uso comercial.
- El modelo planificador deriva de Qwen3-1.7B (Apache-2.0) y el modelo de texto de Qwen3-4B-Instruct-2507 (Apache-2.0); los componentes ACE-Step son MIT.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones de idioma en la información disponible.
- La calidad de la música generada puede degradarse con cuantizaciones agresivas (Q4_K_M frente a Q8_0 o BF16); no se aportan métricas al respecto.
- Los ficheros solo se garantizan compatibles con acestep.cpp en el commit fijado; otros motores GGML pueden no cargarlos.
- No hay soporte documentado para tool calling, agentes ni entrada de audio.
- Las descargas y el uso deben verificar el SHA-256 de cada fichero para garantizar la integridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IVAdev/ace-step-1.5-gguf
- Modelo base ACE-Step 1.5: https://huggingface.co/ACE-Music/Ace-Step1.5
- Modelo base XL Turbo: https://huggingface.co/ACE-Music/acestep-v15-xl-turbo
- Modelo de texto Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Codificador de texto Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Repositorio acestep.cpp: https://github.com/ServeurpersoCom/acestep.cpp
- Repositorio ACE-Step 1.5: https://github.com/ACE-Music/ACE-Step-1.5
- GGML: https://github.com/ggml-org/ggml
