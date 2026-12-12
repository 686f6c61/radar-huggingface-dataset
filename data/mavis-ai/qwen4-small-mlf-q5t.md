# mavis-ai/Qwen4-Small-MLF-Q5T

## Resumen

Qwen4-Small-MLF-Q5T es una cuantizacion derivada del modelo multimodal Qwen4-35B-A3B del equipo Qwen (Alibaba Group), publicada por mavis-ai. Se construye fusionando en la cabeza de salida el adaptador Multilingual Fix LoRA de LPFchan (Global v3.2, rango 37 sobre la capa de salida) a fuerza 0.6, y aplicando despues una cuantizacion Q5T sobre los pesos. No hay entrenamiento adicional de ningun tipo: es una derivada sin datos del checkpoint original.

El modelo base es un MoE multimodal de 35B parametros totales con 3B activos por token, 40 capas (30 Gated DeltaNet y 10 Qwen Sparse Attention, cada una seguida de un bloque de expertos), 256 expertos enrutados con 8 activos mas 1 compartido, tamano oculto 2048 y vocabulario de 248320 entradas. A esto se suma una tabla de embeddings n-gram de 20B parametros (bigramas y trigramas leidos en la capa 2) y un modulo MTP de 2B para decodificacion especulativa. El contexto nativo declarado es de 1.048.576 tokens.

La relevancia de esta ficha es acotada: el pack esta disenado exclusivamente para R.E.V.I.S., un "Cognitive OS" local de mavis-ai para macOS 27 o posterior en Apple silicon. Los expertos enrutados se almacenan como tensores con codificacion trellis que requieren kernels especificos, y la tabla n-gram vive en un repositorio aparte que debe descargarse por separado. No funciona en mlx-lm, mlx-vlm, transformers ni vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention, cada una seguida de mezcla de expertos; incluye modulo MTP y tabla de embeddings n-gram |
| Parametros totales | 16.199.817.107 en safetensors del repo (el modelo base declara 35B totales con 3B activos, mas 20B de n-gram y 2B de MTP) |
| Parametros activos | 3B (modelo base) |
| Longitud de contexto | 1.048.576 tokens (nativo, modelo base) |
| Tipos de cuantizacion | Q5T (trellis-coded) en este pack; tabla n-gram en 8-bit affine (grupo 32) o BF16 segun repositorio |
| Idiomas soportados | No disponible (la model card no enumera idiomas; el LoRA fusionado apunta a mas de 60 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tensores trellis); tabla n-gram en repositorio separado |

## Arquitectura y entrenamiento

El modelo base combina atencion lineal con estado recurrente (Gated DeltaNet) en 30 de sus 40 capas y atencion dispersa (Qwen Sparse Attention) en las 10 restantes, con un bloque MoE despues de cada capa. Cada token activa 8 de los 256 expertos enrutados mas 1 compartido, con tamano intermedio de experto 512 y tamano oculto 2048. La tabla de embeddings n-gram contiene 160.003.584 filas de 128 valores y se lee en la capa 2; el modulo MTP de 2B actua como drafter para decodificacion especulativa.

No hay entrenamiento en esta publicacion: mavis-ai aplico una cuantizacion sin datos sobre los pesos BF16 de la revision `c06f0c19d9411aba77f8d5948f69ae825c7161cb` de Qwen/Qwen4-35B-A3B. El unico ajuste es la fusion del adaptador de LPFchan (revision `b34eb577a3a488f593a992c8f7a2f82cbf940a67`, Global v3.2) en la cabeza de salida a fuerza 0.6. Segun LPFchan, ese adaptador se obtuvo por regresion ridge en un solo paso sobre las activaciones del propio modelo (sin entrenamiento por gradiente) y reduce chino simplificado espurio, empalmes entre sistemas de escritura y palabras en ingles sueltas en mas de 60 idiomas; esas cifras corresponden al adaptador a escala 1.0 y mavis-ai no las ha reproducido a 0.6.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, por lo que acepta imagenes y texto como entrada.
- Procesamiento de contexto largo: hasta 1.048.576 tokens nativos en el modelo base.
- Decodificacion especulativa mediante el modulo MTP incluido en el pack.
- Recuperacion n-gram: la tabla de bigramas y trigramas leida en la capa 2 actua como memoria lexica y de secuencias, dependiente de un repositorio externo.
- Capacidades multilingues mejoradas por la fusion del LoRA Multilingual Fix (mas de 60 idiomas segun el autor del adaptador).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada; el modelo esta pensado para un entorno multi-agente (R.E.V.I.S.), pero la model card no detalla las capacidades concretas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Apple silicon: el pack esta disenado para ejecutarse integramente en un Mac con macOS 27 o posterior mediante el motor de inferencia de R.E.V.I.S., sin enviar datos a la nube; adecuado para flujos de trabajo con requisitos de privacidad.
- Analisis de documentos e imagenes en local: al ser image-text-to-text, permite extraer y razonar sobre contenido de capturas, PDFs renderizados o fotografias dentro de un pipeline local.
- Conversaciones de contexto muy largo: con 1.048.576 tokens nativos, permite mantener historiales extensos o procesar corpus completos en una sola ventana, util para revision de codigo o analisis de expedientes.
- Correccion de calidad multilingue: el LoRA fusionado reduce mezclas de escritura y palabras intrusas en mas de 60 idiomas, lo que lo hace util como generador de contenido en castellano y otras lenguas con menos riesgo de deriva a chino simplificado.
- Generacion asistida con decodificacion especulativa: el drafter MTP incluido acelera la generacion en el motor R.E.V.I.S., util para tareas interactivas de escritura o resumen donde la latencia importa.
- Prototipado de agentes locales: al integrarse en un "Cognitive OS" multi-agente, sirve como modelo de razonamiento en flujos de automatizacion de escritorio en Mac, siempre que se valide el soporte real de tool calling en el motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona figuras de KLD y velocidad medidas con la tabla n-gram de 8 bits, pero no incluye los valores numericos.

## Requisitos de hardware

- VRAM/espacio unificado estimado: el repo de pesos ocupa 25,4 GB; la tabla n-gram Q8 ocupa 23,04 GB (21,5 GiB) y la version BF16 40,96 GB (38,1 GiB). En total, el conjunto supera los 48 GB en la configuracion estandar y los 66 GB con la tabla completa.
- GPU recomendadas: exclusivamente Apple silicon con macOS 27 o posterior mediante R.E.V.I.S.; no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no en el sentido habitual; requiere un Mac con memoria unificada suficiente para alojar pesos y tabla n-gram simultaneamente.
- Opciones de despliegue: solo el motor de inferencia integrado en R.E.V.I.S. No es compatible con vLLM, llama.cpp, Ollama, TGI, transformers, mlx-lm ni mlx-vlm.
- Latencia y throughput: no disponible; la model card referencia cifras de velocidad sin publicarlas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4-Small-MLF-Q5T | 35B totales / 3B activos (base) | 1.048.576 | Apache 2.0 | Solo R.E.V.I.S. en Apple silicon | Cuantizado Q5T, requiere tabla n-gram aparte |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Ecosistema estandar (transformers, vLLM, etc.) | Modelo base sin cuantizar ni LoRA fusionado |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | Adaptador (rango 37) | No aplica | Apache 2.0 | Se aplica sobre el modelo base | Corrige deriva multilingue; cifras a escala 1.0 |

## Limitaciones y advertencias

- Compatibilidad restringida: no funciona en mlx-lm, mlx-vlm, transformers ni vLLM; solo en el motor de R.E.V.I.S., y la version concreta que soporta este pack no se indica en la model card.
- Dependencia externa obligatoria: sin la tabla n-gram en un directorio hermano, la carga se rechaza con el codigo `unsupportedProfile`; una tabla colocada dentro del directorio del pack tampoco se lee.
- Requisito de sistema: macOS 27 o posterior en Apple silicon, lo que excluye servidores Linux y GPUs NVIDIA.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como derivado sin entrenamiento del modelo base, hereda sus sesgos y tasas de error.
- Sesgos: no documentados en la model card; el LoRA mitiga un sesgo linguistico concreto (deriva a chino simplificado), pero no se han evaluado otros.
- Idiomas: la lista oficial no esta disponible; las mejoras del LoRA se declaran para mas de 60 idiomas, sin cifras reproducidas a fuerza 0.6.
- Licencia: Apache 2.0 permite uso comercial, pero los derechos del modelo base y del adaptador permanecen con sus autores; conviene conservar los avisos de atribucion.
- Madurez: 25 descargas y 0 likes en el momento de la consulta, creado el 2026-12-09; no hay evidencia de validacion independiente.

## Enlaces

- [Hugging Face: mavis-ai/Qwen4-Small-MLF-Q5T](https://huggingface.co/mavis-ai/Qwen4-Small-MLF-Q5T)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Adaptador: LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA](https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA)
- [Tabla n-gram 8-bit: mavis-ai/Qwen4-Small-NGram-Q8](https://huggingface.co/mavis-ai/Qwen4-Small-NGram-Q8)
- [Tabla n-gram BF16: mavis-ai/Qwen4-Small-NGram](https://huggingface.co/mavis-ai/Qwen4-Small-NGram)
- [Sitio oficial de R.E.V.I.S.](https://mavis-ai.co.jp/revis/)
- [Cuenta de X de mavis-ai](https://x.com/mavis_ai_jp)
