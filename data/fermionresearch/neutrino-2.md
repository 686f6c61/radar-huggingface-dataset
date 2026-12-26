# FermionResearch/Neutrino-2

## Resumen

Neutrino-2 es un modelo de razonamiento de 26.400 millones de parametros con arquitectura en bucle (looped), comprimido 10,87 veces hasta 4,80 GB por Fermion Research a partir de Inkling-2-Mini de Thinking Machines Lab. El modelo mantiene el 98,8 % de la exactitud de la version oficial de 19,53 GB en nueve benchmarks (86,97 % frente a 88,01 %, sobre 11.689 prompts), y de hecho iguala o supera la version oficial en cuatro de las nueve pruebas, a pesar de ocupar cuatro veces menos espacio en disco.

Su relevancia ahora radica en que hace viable la inferencia local de un modelo de razonamiento de clase 26B en hardware de consumo. En un MacBook Air M5 fanless de 16 GB alcanza 102,1 tok/s sostenidos con la cabeza de decodificacion especulativa de 131 MB, hasta 150 tok/s en rafagas y 17,3 tok/s en CPU sola; con Fermion-KV soporta 131.072 tokens de contexto en 6,3 GB de RAM. En una H100 alcanza 2.073 tok/s con batch 288.

El despliegue se realiza con el paquete `fermion-research` (`fermion chat neutrino-2`), disponible para Apple Silicon en macOS 26 o superior y para GPU NVIDIA de arquitectura Turing o posterior. Sobre el modelo corre el agente de codigo abierto Fermion Collider.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura en bucle (looped); modelo base Inkling-2-Mini |
| Parametros totales | 26,4 mil millones |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (con Fermion-KV; 16K en GPU de 6 GB) |
| Tipos de cuantizacion | Comprimido por debajo de 2 bits (formato propietario); cache KV en 4 bits con Fermion-KV |
| Idiomas soportados | en, zh, de, es, fr, ja, ru, sw, te, th, bn |
| Licencia | fermion-community-license-1.1 (licencia `other`) |
| Formato de pesos | `.weights` propietario (`neutrino-2-mac.weights` para Apple Silicon, `neutrino-2-server.weights` para NVIDIA) |

Otras especificaciones: tamano del repositorio 9,7 GB; pesos `neutrino-2-mac.weights` 4.841.920.896 B (4,84 GB) y `neutrino-2-server.weights` 4.795.427.584 B (4,80 GB); plantilla de chat `chat_template.jinja`; pipeline `text-generation`; descargas 8.989 y 480 likes en Hugging Face; creado el 23 de diciembre de 2026 y actualizado el 26 de diciembre de 2026.

## Arquitectura y entrenamiento

Neutrino-2 es una version cuantizada y comprimida del modelo de razonamiento Inkling-2-Mini de Thinking Machines Lab (los pesos 16 bits oficiales ocupan 52,14 GB y la release oficial 19,53 GB). La innovacion arquitectonica declarada es una arquitectura en bucle (looped), que se combina con una compresion propia de Fernion Research por debajo de los 2 bits que reduce los pesos a 4,80 GB (10,87x respecto al original en FP16 y 4,07x respecto a la release oficial).

No se dispone de datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si hubo etapas de RLHF o DPO en la informacion proporcionada. Lo que si se documenta es el proceso de compresion: el modelo se evalua de forma comparativa contra la release oficial en los mismos nueve benchmarks con 11.689 prompts, un presupuesto de 30.000 tokens de razonamiento, ejecucion de codigo en sandbox para HumanEval+ y MBPP+, e IFEval en modo prompt-strict. Una innovacion adicional es Fermion-KV, un esquema de cache KV de 4 bits que permite sostener 131K de contexto en 6,3 GB de RAM, y una cabeza de decodificacion especulativa de 131 MB publicada por separado en `FermionResearch/Neutrino-2-Draft`.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con un presupuesto de razonamiento de hasta 30.000 tokens (etiquetas think mencionadas en la model card).
- Matematicas de nivel competitivo: 98,40 % en MATH-500 y 96,36 % en GSM8K.
- Generacion de codigo: 93,29 % en HumanEval+ y 76,19 % en MBPP+, evaluados con ejecucion en sandbox.
- Razonamiento cientifico avanzado: 78,79 % en GPQA-Diamond y 82,20 % en MMLU-Pro.
- Tool calling / function calling a traves de BFCL (single-turn, 78,06 %).
- Razonamiento multilingue: MGSM sobre 11 idiomas con 89,78 %.
- Soporte de agentes locales: sobre el modelo funciona el agente de codigo abierto Fermion Collider.
- Multilingue en texto generico en 11 idiomas: ingles, chino, aleman, espanol, frances, japones, ruso, suajili, telugu, tailandes y bengali.
- Decodificacion especulativa mediante cabeza separada de 131 MB (`Neutrino-2-Draft`).
- Inferencia en Apple Silicon (macOS 26 o superior) y en GPU NVIDIA Turing o posteriores, incluido modo CPU solo (17,3 tok/s).

## Casos de uso

- Agentes locales en portatil: con 4,80 GB de pesos y Fermion-KV, el modelo cabe en un MacBook Air de 16 GB con contexto de 131K, lo que permite ejecutar agentes con memoria de trabajo larga sin conexion a la nube.
- Asistente de matematicas y ciencia en el dispositivo: los resultados de 98,40 % en MATH-500 y 78,79 % en GPQA-Diamond lo hacen adecuado para resolver problemas con razonamiento explicito de hasta 30.000 tokens en equipos sin GPU dedicada.
- Generacion de codigo en entornos con GPUs de 6 a 8 GB: con la version server y Fermion-KV, una GPU de 8 GB sostiene 32K de contexto, suficiente para tareas de completado y refactorizacion con contexto de repositorio acotado.
- Soporte multilingue en produccion para mercados asiaticos y africanos: cubre telugu, tailandes, bengali, suajili y japones ademas de los idiomas europeos, con un 89,78 % en MGSM de 11 idiomas.
- Tool calling en pipelines de automatizacion: `neutrino-2-server.weights` para GPU NVIDIA con `fermion-research 0.3.1+` permite integrar el modelo como ejecutor de funciones en flujos agenticos y CI.
- Inferencia de alto rendimiento en servidor: en H100 alcanza 2.073 tok/s con batch 288, viable para servicios de razonamiento con many prompts concurrentes.
- Ejecucion en CPU para entornos air-gapped o sin GPU: 17,3 tok/s en CPU sola permite tareas por lotes no interactivas como clasificacion, resumen o generacion de informes.
- Razonamiento en Windows de escritorio: `pip install -U fermion-research` no requiere CUDA Toolkit ni Visual C++ Redistributable, lo que simplifica despliegues en estaciones de trabajo con RTX 20 a 50 series.

## Benchmarks y rendimiento

Exactitud comparada con Inkling-2-Mini (release oficial de 19,53 GB) sobre los mismos 11.689 prompts, con 30.000 tokens de presupuesto de razonamiento:

| Benchmark | Neutrino-2 (4,80 GB) | Inkling-2-Mini (19,53 GB) | Retencion |
|---|---:|---:|---:|
| MATH-500 (500) | 98,40 % | 98,40 % | 100,0 % |
| GSM8K (1.319) | 96,36 % | 96,44 % | 99,9 % |
| HumanEval+ (164) | 93,29 % | 92,68 % | 100,7 % |
| MGSM (11 idiomas, 2.750) | 89,78 % | 89,38 % | 100,4 % |
| IFEval (prompt-strict, 541) | 89,65 % | 92,98 % | 96,4 % |
| MMLU-Pro (2.000) | 82,20 % | 84,05 % | 97,8 % |
| GPQA-Diamond (396) | 78,79 % | 85,61 % | 92,0 % |
| BFCL (single-turn, 3.641) | 78,06 % | 76,13 % | 102,5 % |
| MBPP+ (378) | 76,19 % | 76,46 % | 99,6 % |
| Promedio | 86,97 % | 88,01 % | 98,8 % |

Retencion frente a otras publicaciones por debajo de 2 bits:

| Modelo | Tamano | Retencion | Base |
|---|---:|---:|---|
| Neutrino-2 | 4,8 GB | 98,8 % | sus nueve benchmarks |
| Majorana-1 | 5,6 GB | 98,3 % | sus nueve benchmarks |
| Bonsai 2.5 27B | 6,0 GB | 97,4 % | reportado, suite de 16 benchmarks |
| Majorana-1S | 4,9 GB | 96,9 % | reportado, suite de 14 benchmarks |
| LookAtMyQuant v4 | 4,7 GB | 93,6 % | sus nueve benchmarks |
| Loyal Pack-of-Pups | 16,1 GB | 92,0 % | reportado, suite de 7 benchmarks |
| Loyal-Puli 30B | 7,0 GB | 85,0 % | reportado, suite de 8 benchmarks |

Velocidad en MacBook Air M5 fanless de 16 GB (cada modelo con su propio runtime Metal):

| Modelo y runtime | Tamano | Decode (tok/s) |
|---|---:|---:|
| Neutrino-2 con cabeza especulativa | 4,8 GB + 131 MB | 102,1 (80,5 en matematicas, picos de 150) |
| Neutrino-2 con Fermion-KV a 32K | 4,8 GB + 131 MB | 98,9 |
| Neutrino-2 sin cabeza especulativa | 4,8 GB | 44,4 |
| Neutrino-2 solo CPU | 4,8 GB | 17,3 |
| AtomicChat 26B (llama.cpp Metal) | 6,9 GB | 26,3 |
| Ministral-3 8B (Metal) | 5,2 GB | 20,9 |
| Unsloth 26B (llama.cpp Metal) | 7,8 GB | 20,7 |
| LookAtMyQuant v4 (MLX) | 4,7 GB | 19,0 |
| Bonsai 2.5 27B (PrismML Metal) | 6,0 GB | 16,2 |
| Gemma 4 12B (Metal) | 7,0 GB | 14,0 |
| Loyal-Puli 30B (MLX) | 7,0 GB | 8,6 |
| Liquid LFM2.5 24B Q4 | 13,6 GB | sin memoria suficiente |

En NVIDIA H100: 2.073 tok/s con batch 288 en una sola GPU.

## Requisitos de hardware

- Apple Silicon: funciona en MacBook Air M5 fanless de 16 GB; 102,1 tok/s con cabeza especulativa y 98,9 tok/s con Fermion-KV a 32K de contexto. Requiere macOS 26 o superior.
- Memoria para contexto: 131.072 tokens en 6,3 GB de RAM con Fermion-KV en un portatil de 16 GB.
- NVIDIA: Linux x86_64 o Arm64 y Windows 10/11, GPU Turing o posterior (T4, RTX 20 a 50 series, A100, L4, H100, Grace Hopper, DGX Spark) con 6 GB o mas de memoria.
- GPU de 6 GB: desde `fermion-research 0.3.38` los expertos de algunas capas residen en memoria del sistema y el contexto se limita a 16K.
- GPU de 8 GB: sostiene 32K de contexto con la cache de 4 bits de Fermion-KV.
- GPU de 16 GB o mas: sostiene el contexto completo de 131K.
- Rendimiento en servidor: H100 con 2.073 tok/s a batch 288.
- Despliegue: paquete propio `fermion-research` (`fermion chat neutrino-2`), con pesos separados para Apple Silicon y NVIDIA; descarga y verificacion SHA-256 de ambos ficheros (incluida la cabeza draft de 131 MB) en el primer arranque. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- En Windows no se requiere CUDA Toolkit ni Visual C++ Redistributable.

## Comparativa con modelos similares

| Modelo | Tamano | MMLU-Pro | GPQA-Diamond | Promedio | Puntos por GB | Fuente |
|---|---:|---:|---:|---:|---:|---|
| Neutrino-2 | 4,8 GB | 82,2 % | 78,8 % | 80,5 % | 16,8 | oficial del modelo |
| LookAtMyQuant v4 | 4,7 GB | 79,2 % | 75,0 % | 77,1 % | 16,4 | mismos nueve benchmarks |
| Majorana-1 | 5,6 GB | 82,0 % | 77,8 % | 79,9 % | 14,3 | oficial del modelo |
| Gemma 4 12B QAT | 7,0 GB | 77,2 % | 78,8 % | 78,0 % | 11,2 | oficial del modelo |
| Qwen3.5-4B | 9,3 GB | 79,1 % | 76,2 % | 77,7 % | 8,3 | oficial del modelo |
| Release oficial (Inkling-2-Mini) | 19,5 GB | 84,1 % | 85,6 % | 84,8 % | 4,3 | oficial del modelo |
| Nemotron-3.5 30B NVFP4 | 21,6 GB | 81,9 % | 75,4 % | 78,7 % | 3,6 | oficial del modelo |
| Mistral-Small-4 119B FP8 | 120,9 GB | 78,0 % | 71,2 % | 74,6 % | 0,6 | oficial del modelo |

Velocidad comparada en el mismo portatil (MacBook Air M5, 16 GB): Neutrino-2 logra 102,1 tok/s frente a 16,2 tok/s de Bonsai 2.5 27B (6,0 GB), mas de 6x de diferencia; frente a LookAtMyQuant v4 en MLX (19,0 tok/s) la ventaja es de 5,4x. Los datos de tamano y contexto de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `fermion-community-license-1.1` (categoria `other`): revisar `LICENSE.md` antes de cualquier uso comercial, ya que las condiciones no se detallan en la informacion disponible.
- Formato de pesos propietario (`.weights`): la inferencia depende del runtime `fermion-research`, con compatibilidad con Apple Silicon en macOS 26+ o GPU NVIDIA Turing+. No hay conversion documentada a GGUF o safetensors.
- Caida notable de rendimiento en razonamiento cientifico y de conocimiento general: GPQA-Diamond retiene el 92,0 % (78,79 % frente a 85,61 %) e IFEval el 96,4 % (89,65 % frente a 92,98 %), las dos mayores perdidas de la compresion. No es recomendable como sustituto directo de la release oficial en esos dominios.
- El rendimiento con decodificacion especulativa (102,1 tok/s) depende de la cabeza draft de 131 MB; sin ella el rendimiento baja a 44,4 tok/s.
- En GPUs de 6 GB los expertos de algunas capas se dejan en memoria del sistema y el contexto se reduce a 16K, lo que puede degradar la latencia y limitar casos de uso con documentos largos.
- Riesgo de alucinacion no cuantificado en la model card; como en cualquier modelo de razonamiento con presupuesto de 30.000 tokens, pueden generarse cadenas de razonamiento extensas y plausibles pero incorrectas. En contextos criticos conviene validar con herramientas externas.
- Soporte de tool calling medido solo en BFCL single-turn (78,06 %); el comportamiento en llamadas encadenadas y multiturno no esta documentado.
- Los idiomas `te`, `th`, `bn` y `sw` cuentan con evaluacion via MGSM agregado, pero no hay resultados desglosados por idioma ni evaluacion de calidad general fuera de matematicas.
- La ficha no documenta sesgos conocidos, distancia de cuantizacion respecto a la version original ni detalles de reproducibilidad del proceso de compresion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FermionResearch/Neutrino-2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cabeza de decodificacion especulativa: https://huggingface.co/FermionResearch/Neutrino-2-Draft
- Post de lanzamiento: https://www.fermionresearch.com/research/neutrino-2/
- Licencia: LICENSE.md en el repositorio de Hugging Face (https://huggingface.co/FermionResearch/Neutrino-2/blob/main/LICENSE.md)
