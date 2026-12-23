# desert-ant-labs/inkling-2-mini

## Resumen

Inkling-2-Mini es un modelo de lenguaje multimodal (texto e imagen) con arquitectura de mezcla de expertos (MoE), desarrollado originalmente por Thinking Machines Lab y redistribuido por Desert Ant Labs en formato `.antk` para su SDK de inferencia local. El modelo está orientado a tareas de programación, matemáticas y razonamiento técnico, y se distribuye en dos ediciones cuantizadas (Silver sub-4-bit de 12,72 GB y Standard 4-bit de 18,12 GB) pensadas para ejecutarse en equipos de escritorio y portátiles con 24 GB de memoria o más.

La relevancia de esta ficha radica en que Desert Ant Labs publica mediciones de velocidad de decodificación frente a llama.cpp y MLX en hardware de consumo (RTX 5090, Apple silicon M1 a M6, AMD Radeon 780M), lo que permite evaluar el rendimiento real de un MoE multimodal cuantizado en local. El repositorio incluye el tokenizador original y pesos con cabecera de predicción multi-token DSpark y codificador de visión Q8 embebidos en el mismo archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer; 24 capas segun la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Silver sub-4-bit (expertos MoE enrutados a 3 bits NL3, capas densas a 4 bits, embeddings a 8 bits); Standard 4-bit (NVFP4 y NL4) |
| Idiomas soportados | Ingles y multilingue (sin listado detallado) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.antk` (formato propietario del SDK Desert Ant); tokenizador en `tokenizer.json` |
| Tamano del repositorio | 128,3 GB |
| Modalidades de entrada | Texto e imagen (pipeline `image-text-to-text`) |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Estado | Beta |
| Plataformas | macOS, Linux, Windows (Metal, CUDA, Vulkan y CPU) |

## Arquitectura y entrenamiento

Inkling-2-Mini es un modelo de mezcla de expertos con 24 capas, segun la descripcion de la edicion Silver. Desert Ant Labs no entrena el modelo: convierte los pesos de Thinking Machines Lab a su formato `.antk` y los empaqueta con el SDK. La edicion Silver aplica cuantizacion sub-4-bit a los expertos enrutados (3 bits NL3) manteniendo las capas densas a 4 bits y los embeddings a 8 bits; la edicion Standard conserva la estructura NVFP4 y NL4 no lineal del modelo original.

Ambas ediciones incorporan en el archivo de pesos la cabecera nativa DSpark de prediccion multi-token (MTP), que el SDK usa para decodificacion especulativa, y un codificador de vision Q8 de 344 MB que se carga de forma perezosa en la primera imagen en Metal y Vulkan. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento tecnico.
- Programacion y generacion de codigo, con enfasis declarado en codigo y matematicas.
- Razonamiento matematico.
- Comprension de imagenes: responde preguntas sobre imagenes pasadas junto al texto.
- Conversacion multiturno mediante sesiones del SDK.
- Modo de razonamiento explicito ("thinking mode", segun la guia del SDK).
- Decodificacion especulativa mediante la cabecera DSpark MTP integrada.
- Capacidades multilingues (el tag declara `multilingual`, sin detalle de idiomas).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local: el modelo puede generar y explicar codigo en un portatil con 24 GB de memoria usando la edicion Silver de 12,72 GB, sin depender de la nube. Es adecuado porque el modelo esta orientado explicitamente a codigo y matematicas y el SDK ofrece streaming de tokens.
- Resolucion de problemas matematicos y razonamiento tecnico en escritorio: con 300 tokens/s en una RTX 5090 o 54,7 tokens/s en un Mac mini M6, resulta viable iterar sobre problemas con cadenas de razonamiento largas y modo de razonamiento activado.
- Analisis de imagenes en local: el codificador de vision Q8 embebido permite preguntar por el contenido de una imagen (por ejemplo, capturas de pantalla o diagramas) con un tiempo hasta el primer token de 1,56 s en RTX 5090 para una imagen de 1 MP.
- Automatizacion de tareas de desarrollo en estaciones de trabajo: mediante la CLI (`da run inkling-2-mini`) o la API Swift, se puede integrar en scripts de terminal para resumir documentacion tecnica, generar fragmentos JSON o revisar codigo.
- Evaluacion comparativa de motores de inferencia: el repositorio publica un benchmark reproducible (`da bench inkling-2-mini --share`) con cuatro prompts (codigo, matematicas, JSON y prosa), util para comparar Desert Ant, llama.cpp y MLX en el mismo equipo.
- Prototipado de aplicaciones multimodales en Swift: la API `LLM.load(.inkling2Mini)` y `LLMImage` permiten construir asistentes de escritorio para macOS que combinan texto e imagen sin salir del ecosistema Swift.
- Despliegue en equipos sin GPU dedicada: la edicion Silver puede ejecutarse en CPU con 16 GB o mas de memoria, lo que habilita entornos de desarrollo modestos o servidores sin acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Si se publican mediciones de velocidad de decodificacion (tokens/s, media de cuatro prompts, greedy, 256 tokens generados, SDK 7.1.0):

| Dispositivo | Desert Ant | llama.cpp | MLX |
|---|---:|---:|---:|
| NVIDIA RTX 5090 (32 GB, CUDA) | 300 | 238 | no disponible |
| Mac Studio M3 Ultra (96 GB) | 97,0 | no disponible | no disponible |
| MacBook Pro M4 Max (36 GB) | 80,5 | no disponible | no disponible |
| Mac mini M5 Pro (24 GB) | 77,6 | no disponible | no disponible |
| Mac mini M6 (32 GB) | 54,7 | 24,6 | 33,6 |
| MacBook Pro M1 Max (32 GB) | 46,9 | no disponible | no disponible |
| AMD Radeon 780M (30 GB, Vulkan) | 25,1 | no disponible | no disponible |

Sin decodificacion especulativa (MTP), Desert Ant decodifica a 269 tokens/s en RTX 5090 (frente a 169 de llama.cpp UD-Q4_K_M y 175 de UD-Q3_K_XL en modo simple), 47,0 tokens/s en Mac mini M6 (frente a 20,1 de llama.cpp UD-Q3_K_XL y 33,6 de MLX) y 22,2 tokens/s en AMD Radeon 780M. En una imagen de 1 MP (1024x1024), el tiempo mediano hasta el primer token en caliente es de 1,56 s en RTX 5090 (el dato de otros dispositivos queda truncado en la informacion disponible).

## Requisitos de hardware

- Memoria recomendada: 24 GB o mas en escritorio o portatil; 16 GB o mas en CPU para la edicion Silver.
- VRAM estimada para inferencia: aproximadamente 12,72 GB para la edicion Silver y 18,12 GB para la edicion Standard, mas el codificador de vision Q8 de 344 MB que se carga de forma perezosa en la primera imagen.
- GPU recomendadas: NVIDIA RTX 5090 (300 tokens/s medidos); Apple silicon M3 Ultra, M4 Max, M5 Pro, M6 y M1 Max con Metal; AMD Radeon 780M con Vulkan.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas para la edicion Silver y 24 GB o mas para la Standard; en Apple silicon, en equipos con 24 GB unificados o mas.
- Opciones de despliegue: SDK Desert Ant (CLI, Swift y API `LLM`), con backends Metal, CUDA, Vulkan y CPU. Tambien existen pesos compatibles con llama.cpp (cuantizaciones UD-Q4_K_M y UD-Q3_K_XL) y con MLX, segun las mediciones publicadas.
- Latencia y throughput: 300 tokens/s en RTX 5090, 97,0 en Mac Studio M3 Ultra, 54,7 en Mac mini M6 y 25,1 en AMD Radeon 780M con Desert Ant; primer token en 1,56 s para una imagen de 1 MP en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el benchmark de velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini (Desert Ant, Silver) | no disponible (MoE, 24 capas) | no disponible | 300 tokens/s en RTX 5090; 54,7 en Mac mini M6 | Apache-2.0 | Hugging Face, SDK Desert Ant, llama.cpp, MLX |
| Inkling-2-Mini (Thinking Machines Lab, original) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (`thinkingmachines/Inkling-2-Mini`) |
| llama.cpp UD-Q4_K_M / UD-Q3_K_XL sobre el mismo modelo | no disponible | no disponible | 238 tokens/s en RTX 5090; 24,6 en Mac mini M6 (UD-Q3_K_XL) | Apache-2.0 (heredada) | llama.cpp |
| MLX sobre el mismo modelo | no disponible | no disponible | 33,6 tokens/s en Mac mini M6 | Apache-2.0 (heredada) | MLX |

No se dispone de datos de modelos de otros fabricantes de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a las distintas distribuciones y motores del mismo modelo base.

## Limitaciones y advertencias

- Estado beta: la model card marca el paquete como "Beta", por lo que la estabilidad de la API y del formato `.antk` no esta garantizada.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de Thinking Machines Lab y del SDK Desert Ant por separado.
- Formato propietario: los pesos `.antk` requieren el SDK Desert Ant; para usar llama.cpp o MLX hay que recurrir a otras conversiones o al modelo original.
- Idiomas: solo se declara ingles y "multilingue" sin listado; el rendimiento en castellano no esta documentado.
- Contexto: no se ha publicado la longitud de contexto, lo que impide evaluar tareas de contexto largo.
- Vision: el codificador de vision se carga de forma perezosa en Metal y Vulkan, lo que anade latencia en la primera imagen; solo se documenta el tiempo hasta el primer token en RTX 5090.
- Alucinacion y sesgos: no hay informacion publicada sobre evaluaciones de sesgo, seguridad o tasas de alucinacion.
- Tool calling y agentes: no se documenta soporte, por lo que no debe asumirse en produccion.
- Tamano del repositorio: 128,3 GB, muy superior a los archivos de pesos individuales; conviene descargar solo los archivos necesarios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/desert-ant-labs/inkling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pesos v0.2.4: https://huggingface.co/desert-ant-labs/inkling-2-mini/tree/v0.2.4
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- CLI de Desert Ant: https://github.com/Desert-Ant-Labs/desert-ant-cli
- Guia del SDK para LLM: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/llm.md
- Requisitos de Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Grafico de velocidad: https://raw.githubusercontent.com/Desert-Ant-Labs/desert-ant-core/main/docs/models/assets/inkling-2-mini/speed-sdk-7.1.0.png
- Instalador macOS/Linux: https://desertant.com/install.sh
- Instalador Windows: https://desertant.com/install.ps1
