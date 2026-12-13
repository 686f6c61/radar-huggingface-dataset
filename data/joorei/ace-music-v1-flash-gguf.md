# joorei/ACE-Music-V1-Flash-GGUF

## Resumen

ACE Music V1 Flash GGUF es una conversión y cuantización del modelo generativo de música ACE-Music-V1-Flash, desarrollado originalmente por TimeDomain, Inc. (ACE Music). Esta versión, publicada por el usuario joorei, empaqueta los pesos en formato GGUF con el objetivo explícito de ejecutar el modelo en teléfonos Android dentro de la aplicación Localhost Recording Studio, empleando los programas C++ del repositorio oficial acemusic.

El modelo es un sistema de texto-a-música compuesto por tres componentes diferenciados: un modelo de lenguaje "looped" (LM), un transformer de difusión (DiT) y un decodificador de audio. El conjunto suma aproximadamente 181 millones de parámetros según los metadatos del Hub, y el repositorio ocupa 5,6 GB repartidos entre tres ficheros GGUF. No es un LLM de propósito general, sino un pipeline especializado en síntesis musical.

Su relevancia radica en demostrar que la generación musical de calidad puede ejecutarse localmente en hardware móvil, sin depender de servicios en la nube, gracias a la cuantización agresiva del LM (Q4_K_M) y del DiT (Q8_0). La licencia es comunitaria y propietaria (ACE Music v1 Flash Community License Agreement), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres etapas: LM "looped" (transformer con grafo recurrente) + DiT (diffusion transformer) + decodificador de audio |
| Parametros totales | 181.078.274 (metadatos del Hub, pesos completos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LM: Q4_K_M; DiT: Q8_0 (matrices 2-D) con embeddings de texto/letra, silencio, máscara y tiempo en F16; Decodificador: F16 |
| Idiomas soportados | no disponible (condicionado por el texto y las letras de entrada) |
| Licencia | ACE Music v1 Flash Community License Agreement (ace-music-v1-flash-community), Copyright © 2026 TimeDomain, Inc. |
| Formato de pesos | GGUF (tres ficheros: LM 1,55 GB, DiT 3,68 GB, Decoder 362 MB) |

## Arquitectura y entrenamiento

El pipeline se organiza en tres módulos. El primero es un modelo de lenguaje "looped" que, según la model card, requiere un parche específico sobre llama.cpp (`llama.patch`) porque el grafo estándar no soporta la estructura recurrente o en bucle del modelo. El segundo es un DiT (diffusion transformer) que opera sobre latentes musicales, con matrices de pesos cuantizadas a Q8_0 mientras las proyecciones de embeddings (texto, letra, silencio, máscara y tiempo) se mantienen en F16 para preservar precisión. El tercero es un decodificador de audio en F16 que transforma los latentes en la forma de onda final.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona un "drafter" (probablemente para decodificación especulativa) que no está incluido en esta conversión, ya que las muestras en teléfono se generan sin él. La validación de la cuantización reporta, frente al DiT en F16 con las mismas entradas (ventana de 750 frames, CPU), una SNR de 36 dB, una similitud coseno de 0,99987 sobre los latentes y una velocidad 2,2 veces superior.

## Capacidades

- Generación de música a partir de texto (text-to-music) mediante un pipeline LM + DiT + decodificador.
- Condicionamiento por letras (lyrics), a juzgar por la presencia de embeddings de letra en el DiT.
- Generación de ventanas de audio de 750 frames por pasada según la validación descrita.
- Ejecución local en Android dentro de Localhost Recording Studio.
- Inferencia en CPU mediante los programas C++ de acemusic (no requiere GPU dedicada).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Producción musical en movilidad: un músico puede generar bocetos de pistas directamente en un teléfono Android con Localhost Recording Studio, sin conexión a servicios en la nube, gracias a los 5,6 GB de pesos cuantizados que caben en almacenamiento móvil.
- Prototipado rápido de ideas musicales: el pipeline texto-a-música permite describir un estilo y obtener una ventana de audio de 750 frames como punto de partida para arreglos posteriores.
- Generación con letra: el condicionamiento por embeddings de letra permite alinear la síntesis con un texto cantado o recitado concreto.
- Herramientas educativas de música: demos de generación musical en dispositivos de bajo coste sin infraestructura de servidor.
- Investigación en cuantización de pipelines multimodales: el par GGUF/F16 con métricas de SNR y coseno publicadas sirve como referencia para estudiar el impacto de Q4_K_M y Q8_0 en un pipeline de audio.
- Aplicaciones de estudio de grabación integradas: al ejecutarse en C++ sobre llama.cpp parcheado, puede embeberse en DAWs o herramientas de escritorio que ya usen GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, etc.) en la información disponible, ya que el modelo no es un LLM de propósito general. La única métrica reportada es la fidelidad de la cuantización:

| Metrica | Valor |
|---|---|
| SNR frente a DiT F16 (750 frames, CPU) | 36 dB |
| Similitud coseno de latentes | 0,99987 |
| Aceleracion frente a F16 | 2,2x |

## Requisitos de hardware

- Almacenamiento: 5,6 GB para los tres ficheros GGUF (1,55 GB LM + 3,68 GB DiT + 362 MB decodificador).
- VRAM/RAM: no se especifica cifra exacta; el diseño apunta a ejecución en CPU de teléfono, por lo que la RAM necesaria debe cubrir al menos el DiT Q8_0 (3,68 GB) más overhead del runtime.
- GPU recomendadas: no aplica; el caso de uso objetivo es CPU móvil. Para escritorio, cualquier CPU x86 moderna con suficiente RAM.
- ¿Cabe en GPU de consumo? No se documenta; el DiT Q8_0 de 3,68 GB cabría teóricamente en GPUs con 6-8 GB de VRAM, pero el runtime C++ de acemusic está pensado para CPU.
- Despliegue: exclusivamente mediante los programas C++ de acemusic (`acemusic-lm`, `acemusic-audio`) con su llama.cpp parcheado (`llama.patch`). No funciona con llama.cpp estándar ni con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles más allá del factor 2,2x de aceleración de la cuantización frente a F16 en CPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de texto-a-música en formato GGUF ni datos de rendimiento frente a alternativas como MusicGen, Stable Audio o similares.

## Limitaciones y advertencias

- Licencia propietaria y comunitaria: el uso está sujeto al ACE Music v1 Flash Community License Agreement, con una Acceptable Use Policy (Exhibit A) que puede restringir usos comerciales. Es obligatorio revisar el fichero LICENSE antes de cualquier despliegue en producción.
- Compatibilidad rota con llama.cpp estándar: el LM requiere el parche `llama.patch` de acemusic; sin él, el grafo en bucle no se ejecuta.
- El "drafter" no está incluido, por lo que no se aprovecha la posible decodificación especulativa en esta conversión.
- Sesgos y alucinaciones: no hay información publicada sobre sesgos musicales, estilos infrarepresentados o fidelidad al prompt.
- Idiomas: no se documentan idiomas soportados; el condicionamiento por letras puede degradarse en lenguas distintas a las del entrenamiento (desconocidas).
- Calidad de cuantización: el LM en Q4_K_M es una cuantización agresiva; la validación de fidelidad solo se reporta para el DiT, no para el LM ni el decodificador.
- Repositorio sin descargas ni likes y con fecha de creación futura (2026-12-13), lo que sugiere escasa validación por parte de la comunidad.
- Sin datos de benchmarks objetivos de calidad musical (MOS, FAD, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/joorei/ACE-Music-V1-Flash-GGUF
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Sitio de ACE Music: https://acemusic.ai
- Repositorio C++ de acemusic: https://github.com/ACE-Music/ACE-Music-V1-Flash
- Aplicación Localhost Recording Studio: https://cypherpunk.today/studio-localhost/
