# Issei-s2k/Qwen3.6-35B-A3B-REAP176-JP-GGUF

## Resumen

Qwen3.6-35B-A3B-REAP176-JP-GGUF es una cuantizacion GGUF de un modelo derivado de Qwen/Qwen3.6-35B-A3B, publicado por el usuario Issei-s2k. Se trata de una poda de expertos (expert pruning) mediante la tecnica REAP que reduce la red de mezcla de expertos de 256 a 176 expertos por capa (un 31,2 % de poda), incluyendo el modulo MTP embebido en la capa 40, y posteriormente se cuantiza a 3,52 bits por peso en formato Q3_K_S, ocupando 11,09 GB.

El objetivo declarado del autor es ejecutar un modelo MoE de gran tamano en equipos con solo 4 GB de VRAM, combinando una estrategia de estratificacion de pesos en VRAM y RAM (4gbVramStrata) con un componente llamado Intel NPU-Engram que descarga parte del trabajo a la NPU de Intel. El modelo esta especializado en japones, ingles y codigo, y se distribuye bajo licencia Apache-2.0.

Su relevancia actual radica en que demuestra un flujo reproducible de poda de expertos y cuantizacion agresiva para modelos MoE, con benchmarks medidos en un portatil con RTX 500 Ada de 4 GB, lo que lo convierte en una referencia practica para despliegue en hardware muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con modulo MTP embebido en la capa 40; poda REAP de 256 a 176 expertos por capa |
| Parametros totales | 25.180.546.176 (segun metadatos del Hub); el modelo base Qwen3.6-35B-A3B se denomina 35B-A3B |
| Parametros activos | No disponible (el nombre del modelo base indica A3B, aproximadamente 3B activos, pero no se detalla en la informacion proporcionada) |
| Longitud de contexto | 64K (mencionado en la tabla de benchmarks: "64K Context") |
| Tipos de cuantizacion | Q3_K_S (3,52 bits por peso); el autor menciona una version previa en IQ2_XXS (2,06 bpw) |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo principal Qwen3.6-35B-A3B-REAP176-JP-Q3_K_S.gguf de 11,09 GB) y parche KLRouter en formato .npz (57,7 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B (y su variante FP8) y aplica una poda de expertos REAP que reduce cada capa de 256 a 176 expertos, con una cobertura de activacion declarada del 84,45 % para japones y codigo. Incluye el modulo MTP (multi-token prediction) embebido en la capa 40. Sobre el modelo podado se aplica un parche de router denominado KLRouter, con un delta en FP32 de dimensiones 40 x [176, 2048] y un factor de escala de 0,25, que se aplica mediante el script fix_reap176_gguf_and_patch.py.

El autor indica que el modelo se construyo a partir de Qwen/Qwen3.6-35B-A3B-FP8 utilizando exclusivamente conjuntos de datos publicos abiertos, citando llm-jp/llm-jp-4.1-thinking-sft-data. No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es el pipeline de poda y cuantizacion combinado con el esquema 4gbVramStrata y el componente Intel NPU-Engram, que descarga parte de la inferencia a la NPU y utiliza una base de conocimiento estatica de 32 hechos verificados en japones (engram_jp_static_kb.json).

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Generacion y asistencia de codigo, con enfasis declarado en Python (se evaluan pruebas unitarias de Python en los benchmarks).
- Razonamiento de multiples pasos: el modelo base pertenece a la familia Qwen3.6, con datos de SFT de tipo thinking, aunque la model card no detalla un modo de pensamiento explicito.
- Capacidad de contexto largo de hasta 64K tokens.
- Soporte de despliegue via endpoints compatibles (tag endpoints_compatible) y pipeline de text-generation.
- Integracion con una base de conocimiento estatica de hechos en japones mediante Intel NPU-Engram.
- No se menciona soporte de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistente conversacional en japones en portatiles de gama baja: el modelo cabe en un equipo con 4 GB de VRAM gracias a la cuantizacion Q3_K_S y al esquema de estratificacion, lo que permite mantener conversaciones multi-turno con hasta 64K tokens de contexto en hardware consumer.
- Generacion de codigo Python en entornos locales: los benchmarks del autor evaluan pruebas unitarias de Python, y el modelo puede integrarse en flujos de desarrollo sin conexion a la nube en maquinas con RTX 500 Ada o similares.
- Prototipado de agentes con contexto largo: la ventana de 64K permite procesar documentos extensos o historiales de conversacion largos en un solo paso.
- Evaluacion e investigacion de tecnicas de poda de expertos: el repositorio de GitHub del autor incluye el pipeline reproducible completo, util para investigadores que quieran replicar o adaptar la poda REAP a otros modelos MoE.
- Despliegue hibrido CPU/NPU/GPU: el componente Intel NPU-Engram permite descargar parte del trabajo a la NPU de Intel, util en portatiles con NPU integrada y VRAM limitada.
- Traduccion y procesamiento de texto japones-ingles: el modelo esta especializado en ambos idiomas y puede emplearse en tareas de traduccion o resumen bilingue en local.
- Educacion y demos offline: al ejecutarse en hardware modesto, es adecuado para talleres o demostraciones sin infraestructura de servidor.

## Benchmarks y rendimiento

El autor publica una tabla de ablacion en tres etapas medida en un portatil con RTX 500 Ada de 4 GB de VRAM, contexto de 64K y menos de 12 GB de RSS total:

| Etapa | Expertos en VRAM | RSS pico (+NPU) | Decodificacion media (tok/s) | Hechos JP (/4) | No codigo (/11) | Pruebas unitarias Python (/4) |
|---|---|---|---|---|---|---|
| S1: Base 2,06 bits (256 exp) + KLRouter | 513 / 10.496 | 10,16 GB | 45,4 | 3/4 | 10/11 | 2/4 |
| S2: REAP-176 3,52 bits + KLRouter | 609 / 7.216 | 9,55 GB | 46,9 | 3/4 | 9/11 | 3/4 |
| S3: REAP-176 + KLRouter + Intel NPU-Engram | 609 / 7.216 | 9,65 GB (10,52 GB) | 51,1 (+12,6 %) | 4/4 (100 %) | 11/11 (100 %) | 0 falsos positivos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: disenado para 4 GB de VRAM (RTX 500 Ada), con un RSS pico de entre 9,55 y 10,52 GB incluyendo RAM y NPU.
- GPU recomendadas: RTX 500 Ada 4 GB (usada en los benchmarks del autor); no se especifican otras GPU.
- Cabe en GPU consumer: si, en tarjetas con 4 GB de VRAM o mas mediante el esquema 4gbVramStrata; el modelo completo en Q3_K_S ocupa 11,09 GB, por lo que requiere apoyo en RAM.
- Opciones de despliegue: llama.cpp/GGUF (formato principal), endpoints compatibles; se menciona integracion con Intel NPU mediante openvino y el componente NPU-Engram.
- Latencia y throughput estimados: 45,4 tok/s en S1, 46,9 tok/s en S2 y 51,1 tok/s en S3 (RTX 500 Ada 4 GB, contexto 64K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-REAP176-JP-GGUF | 25.180.546.176 (poda REAP 176 expertos) | 64K | 51,1 tok/s en RTX 500 Ada 4 GB (benchmark del autor) | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.6-35B-A3B (base) | 35B-A3B (denominacion) | No disponible | No disponible en la informacion | No disponible | Hugging Face |
| Qwen/Qwen3.6-35B-A3B-FP8 | 35B-A3B (denominacion) | No disponible | No disponible en la informacion | No disponible | Hugging Face |
| Issei-s2k/Qwen3.6-35B-A3B-KLRouter-4GB | No disponible | No disponible | No disponible | No disponible | Hugging Face (serie del mismo autor) |

No se dispone de datos de benchmarks comparativos con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La poda REAP reduce la cobertura de activacion: el autor declara un 84,45 % de cobertura para japones y codigo, lo que implica que aproximadamente un 15 % de las activaciones originales se pierden y pueden degradar tareas fuera de ese dominio.
- La cuantizacion Q3_K_S (3,52 bits por peso) introduce perdida de precision frente al modelo base en FP8 o BF16; los benchmarks del autor muestran una caida en la tarea "No codigo" de 10/11 en S1 a 9/11 en S2.
- El modelo esta especializado en japones, ingles y codigo; su rendimiento en otros idiomas no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni de tasas de alucinacion; el uso de una base de conocimiento estatica de 32 hechos no cubre consultas generales.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de Qwen3.6-35B-A3B, cuyas condiciones deben verificarse en el repositorio base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y los benchmarks son autoinformados por el autor en un unico equipo, sin validacion independiente.
- El despliegue requiere aplicar el script fix_reap176_gguf_and_patch.py para normalizar formas GGUF y aplicar el parche KLRouter, lo que anade complejidad operativa.
- El rendimiento depende de la disponibilidad de una NPU Intel para el componente NPU-Engram; sin ella, se pierde la mejora de 12,6 % en velocidad y la cobertura completa de hechos.

## Enlaces

- Hugging Face: https://huggingface.co/Issei-s2k/Qwen3.6-35B-A3B-REAP176-JP-GGUF
- Repositorio GitHub del pipeline: https://github.com/IsseiMatsuzoe/qwen36-reap176-npu-engram
- Serie Parte 1: https://huggingface.co/Issei-s2k/Inkling-2-Mini-KLRouter-4GB
- Serie Parte 2: https://huggingface.co/Issei-s2k/Qwen3.6-35B-A3B-KLRouter-4GB
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Modelo base FP8: https://huggingface.co/Qwen/Qwen3.6-35B-A3B-FP8
