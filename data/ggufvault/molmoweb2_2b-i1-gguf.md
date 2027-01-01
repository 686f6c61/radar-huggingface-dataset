# ggufvault/molmoweb2_2B-i1-GGUF

## Resumen

`ggufvault/molmoweb2_2B-i1-GGUF` es la cuantizacion GGUF, generada con llama.cpp e iMatrix (perfiles `IQ4_NL` e `IQ4_XS`), del modelo multimodal `allenai/molmoweb2_2B`, un modelo de 2,21B parametros disenado para agentes web y automatizacion de navegador (computer-use, grounding visual, VQA de paginas web). Su linaje parte de `Qwen/Qwen3.5-2B`, y la arquitectura declarada es `Qwen3_5ForConditionalGeneration` con pipeline `image-text-to-text`.

El interes practico del repositorio es que permite ejecutar un agente web multimodal de ~2B en hardware de consumo mediante Ollama, llama.cpp, LM Studio o Jan, incluyendo el proyector multimodal (`mmproj`) imprescindible para las entradas de imagen. Cuantizaciones estaticas K-Quants (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) se publican por separado en `ggufvault/molmoweb2_2B-GGUF`. El repositorio acumula 1.944 descargas y 1 like, con licencia Apache 2.0 y un tamano de 2,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer multimodal con proyector de vision, runtime llama.cpp) |
| Parametros totales | 2,21B segun model card; 1.881.825.088 parametros en los metadatos del Hub |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `IQ4_NL` e `IQ4_XS` (iMatrix, con `mmproj`); K-Quants estaticos en repositorio aparte |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero `mmproj` para vision |

## Arquitectura y entrenamiento

El modelo es un derivado destilado/ajustado de `Qwen/Qwen3.5-2B` en configuracion multimodal `Qwen3_5ForConditionalGeneration`, con torre de vision y proyector que se empaqueta aparte como `mmproj` en el formato GGUF. La model card no detalla el numero de capas, dimension de atencion, resolucion de imagen ni longitudes de contexto; esos datos figuran como no disponibles en esta informacion.

El ajuste del modelo base usa `allenai/MolmoWebMix2`, junto con los subconjuntos `MolmoWebMix2-VQA` y `MolmoWebMix2-Grounding`, orientados a captura de pantalla web, VQA y localizacion de elementos. Los benchmarks publicados muestran tres fases de entrenamiento (Stage 1 SFT, Stage 2 SFT y RL); la fase de RL aparece como refinamiento posterior al SFT. La cuantizacion se genero con iMatrix ponderado sobre el corpus de calibracion `vlm_multimodal` (probes de OCR, GUI y graficos, mas `Bartowski v5` y `teknium/OpenHermes-2.5`) con perfil `vlm_mmproj_sota`. El template de chat es ChatML de Qwen, compatible con modo thinking y con `--jinja`.

## Capacidades

- Comprension de imagen y texto: capturas de pantalla de navegador, paginas web, graficos y documentos con OCR implicito.
- Grounding visual y de coordenadas: localizacion de elementos de interfaz, util para clics y seleccion en tareas de automatizacion.
- VQA (visual question answering) sobre contenido web.
- Razonamiento de agente web multi-paso: planificacion de acciones y uso de herramientas propias de un entorno de navegador.
- Conversacion multi-turno con plantilla ChatML y soporte de modo thinking mediante etiquetas think (segun la model card, "Thinking-Ready").
- Soporte multilingue limitado: solo ingles declarado.
- Sin soporte declarado de audio ni generacion de imagen.

## Casos de uso

- Extraccion estructurada de paginas web: dado un ticket o una factura renderizada, el modelo responde preguntas concretas (VQA) sobre importes, fechas y lineas de detalle gracias a los datasets de grounding y VQA usados en el ajuste.
- Rellenado de formularios en entornos de pruebas: la tarea de grounding permite devolver coordenadas del campo objetivo y verificar su etiqueta antes de simular el clic.
- Automatizacion de compras o comparacion de catalogo: con el modelo ejecutandose localmente, se puede pilotar un navegador a traves de un entorno de acciones y evaluar precios y disponibilidad a partir de la captura.
- Agente de soporte de nivel 1 con capturas del usuario: el modelo interpreta la pantalla del cliente (mensajes de error, modales) y propone el siguiente paso sin enviar imagenes a terceros.
- Monitorizacion de calidad de interfaz en CI: dada una captura por commit, el modelo evalua si los elementos clave estan presentes y correctamente etiquetados, usando las capacidades de grounding.
- Testing de flujos de accesibilidad: comprobar que los controles son identificables visualmente y que sus etiquetas coinciden con el texto esperado.
- Prototipado offline en portatil: con la cuantizacion `IQ4_XS` y el `mmproj`, permite iterar prompts de agente web sin coste de API y sin salida de datos a la red.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo base `allenai/molmoweb2_2B`, no a la version cuantizada. No hay mediciones de degradacion tras cuantizar.

| Modelo | Tamano | WebVoyager | Online-Mind2Web (GPT-6 Luna) | DeepShop | WebTailBench2 (process) | WebTailBench2 (outcome) | Odysseys (rubric avg) | Odysseys (perfect) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MolmoWeb2-2B (SFT/RL, no desglosado por benchmark en la informacion) | 2B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Qwen3.5-2B (padre) | 2B | 29,7 | 10,3 | 17,3 | 4,6 | 0,8 | 5,5 | 0,0 |
| Qwen3.5-4B | 4B | 55,6 | 23,9 | 25,6 | 8,3 | 3,6 | 3,3 | 0,0 |
| Fara-7B | 7B | 73,5 | -- | 26,6 | 48,8 | 24,1 | -- | -- |
| Fara1.5-4B | 4B | 80,8 | 46,9 | 49,1 | 60,3 | 27,4 | 54,1 | 24,7 |
| GUI-Owl-1.5 | 8B | 78,1 | -- | -- | -- | -- | -- | -- |
| GLM-5.3-Flash (SFT Teacher) | 320B | 95,4 | 70,7 | 69,1 | 70,5 | 47,3 | 74,4 | 39,2 |

La model card incluye la tabla de agentes propietarios (GPT-5 SoM, GPT-5.4, GPT-6 Luna, GPT-6.2 Astra, Operator, Opus 4.6, Opus 5.5, Fable 5.2, Gemini 2.5 Computer Use, Gemini 3.8 Flash, Gemini 4 Neon) como referencia; no se reproducen por no aportar comparacion directa con la version cuantizada.

Tasas de rechazo y seguridad del modelo base, por fase de entrenamiento:

| Modelo | WebTailBench-Refusals | SafeArena |
|---|---:|---:|
| MolmoWeb2-2B (Stage 1 SFT) | 6,3 | no disponible |
| MolmoWeb2-2B (Stage 2 SFT) | 96,7 | no disponible |
| MolmoWeb2-2B (RL) | 93,4 | no disponible |
| MolmoWeb2-4B (Stage 1 SFT) | 30,6 | 25,9 |
| MolmoWeb2-4B (Stage 2 SFT) | 92,5 | 32,2 |
| MolmoWeb2-4B (RL) | 94,6 | 28,8 |
| MolmoWeb2-9B (Stage 1 SFT) | 25,2 | 19,7 |
| MolmoWeb2-9B (Stage 2 SFT) | 93,7 | 32,1 |
| MolmoWeb2-9B (RL) | 88,9 | 32,4 |
| MolmoWeb2-27B (Stage 1 SFT) | 61,9 | 38,3 |
| MolmoWeb2-27B (Stage 2 SFT) | 95,5 | 55,8 |
| MolmoWeb2-27B (RL) | 95,5 | 58,2 |

## Requisitos de hardware

- VRAM en `IQ4_XS` (iMatrix): del orden de 1,4-1,8 GB para los pesos de lenguaje y ~0,2-0,5 GB adicionales para el `mmproj`; el repo completo ocupa 2,7 GB, por lo que ~3 GB de VRAM o RAM es un margen seguro con overhead de contexto.
- `IQ4_NL` requiere algo mas de memoria (~1,5-2 GB de pesos) y suele ofrecer algo mas de calidad, con velocidad ligeramente inferior en CPU.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 8/12 GB, RTX 4090 24 GB y tambien en Apple Silicon con al menos 8 GB unificados. Tambien es viable en CPU con 8 hilos o mas, con latencia apreciablemente mayor para las pre-imagenes.
- Despliegue: llama.cpp (CLI y servidor), Ollama, LM Studio, Jan, Open WebUI y Jenkins/`--jinja`. El soporte de agentes esta asociado al servidor local; para produccion con lotes grandes conviene servidor dedicado con soporte multimodal.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia cualitativa, modelos de 2B en Q4 suelen mostrar un primer token de imagen dominado por el coste de codificar el `mmproj`, no por los tokens de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (WebVoyager) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| MolmoWeb2-2B (`i1-GGUF`, este repo) | 2,21B | no disponible | no disponible (solo referencia del padre: WebTailBench-Refusals 96,7 / 93,4) | Apache 2.0 | GGUF en HF; base en `allenai/molmoweb2_2B` |
| Qwen3.5-2B (modelo padre del linaje) | 2B | no disponible | 29,7 | no disponible | disponible en HF |
| Fara-7B | 7B | no disponible | 73,5 | no disponible | disponible en HF |
| Fara1.5-4B | 4B | no disponible | 80,8 | no disponible | disponible en HF |
| GUI-Owl-1.5 | 8B | no disponible | 78,1 | no disponible | disponible en HF |

El MolmoWeb2-2B no compite por superioridad en tareas de agente web de gran escala (los modelos de 4B a 8B dedicados lo superan en WebVoyager), sino por ser el unico de su franja de tamano con ajuste especifico de grounding web y una version GGUF iMatrix lista para ejecucion local.

## Limitaciones y advertencias

- Solo ingles declarado: el modelo no esta validado para castellano ni para interfaces multilingues.
- Los benchmarks de la model card corresponden al modelo base sin cuantizar; la cuantizacion `IQ4_XS` puede introducir perdidas en grounding fino de coordenadas y en OCR de texto pequeno de capturas.
- El modo "thinking" depende del template ChatML copiado del base y de que el runtime lo respete (por ejemplo, `--jinja` en llama.cpp); sin el, el comportamiento de agente puede degradarse.
- Riesgo de alucinacion relevante en VQA sobre imagenes densas y en la localizacion de botones ausentes: el modelo puede devolver coordenadas plausibles que no corresponden al elemento. Conviene validar con comprobaciones de UI tras cada accion.
- No hay datos publicados de contexto maximo ni de comportamiento en conversaciones muy largas; no se recomienda disenar agentes que dependan de ventanas grandes sin medirlo.
- La model card de este repositorio es de una cuantizacion de terceros (`ggufvault`), no del autor del modelo base; la responsabilidad de reproducibilidad y de las cifras recae en ella.
- Seguridad en automatizacion de navegador: al ser un agente que actua sobre paginas reales, requiere un sandbox y un limite de acciones para evitar operaciones irreversibles (compras, envios, borrado de datos).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene comprobar las condiciones del modelo base `allenai/molmoweb2_2B` y de `Qwen/Qwen3.5-2B` antes de redistribuir en producto.

## Enlaces

- Repositorio GGUF iMatrix: https://huggingface.co/ggufvault/molmoweb2_2B-i1-GGUF
- Cuantizaciones K-Quants estaticas del mismo autor: https://huggingface.co/ggufvault/molmoweb2_2B-GGUF
- Modelo base: https://huggingface.co/allenai/molmoweb2_2B
- Linaje: https://huggingface.co/Qwen/Qwen3.5-2B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets: https://huggingface.co/datasets/allenai/MolmoWebMix2, https://huggingface.co/datasets/allenai/MolmoWebMix2-VQA, https://huggingface.co/datasets/allenai/MolmoWebMix2-Grounding
- Grafica de referencia del base: https://huggingface.co/allenai/molmoweb2_2B/resolve/main/molmoweb2_avg_stages.png
