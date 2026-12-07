# BlackwellBoy/Qwen4-35B-A3B-BE

## Resumen

Qwen4-35B-A3B-BE (Blackwell Edition) es una compilación optimizada del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario independiente BlackwellBoy. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, empaquetado en un único fichero de 45 GB en formato propietario Basalt. La edición aplica cuantización NVFP4 a los expertos enrutados y formatos propios del motor Basalt al resto de componentes, con un drafter MTP integrado para decodificación especulativa.

El modelo resuelve el problema de servir un MoE de 35B en una GPU de consumo con 32 GB de VRAM (RTX 5090), manteniendo una ventana de contexto de hasta 524.288 tokens y velocidades de 330-445 tok/s. Para ello se apoya en el motor Basalt, que expone una API compatible con OpenAI. La vertiente "uncensored" se obtuvo aplicando la herramienta Heretic 2.1.0 sobre los ensayos publicados por el usuario davetha, eliminando parte de los rechazos del modelo base.

Es relevante ahora porque demuestra que es viable ejecutar un modelo de 35B con contexto de medio millón de tokens en hardware consumer, a costa de depender de un motor y un formato de pesos no estándar. El repositorio acumula 1.938 descargas y 5 likes, y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | Hasta 524.288 tokens (508K verificados en test needle) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados; formatos Basalt en el resto; KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (fichero único, 45 GB); variantes NVFP4 y Spark en repos separados |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con 35B parámetros totales y 3B activos por token. Sobre esa base, BlackwellBoy aplica dos transformaciones. Primero, un proceso de "uncensoring" con Heretic 2.1.0 (variante ARA) partiendo de los ensayos publicados por davetha en `Qwen4-35B-A3B-Heretic`. Segundo, una compresión agresiva: los expertos enrutados se cuantizan a NVFP4 con NVIDIA Model Optimizer, calibrado con datos propios del autor, mientras que el resto de componentes se almacena en formatos propios de Basalt.

El resultado se sirve con el motor Basalt, que incluye un drafter MTP (Multi-Token Prediction) integrado para decodificación especulativa. El autor no detalla el número de tokens de entrenamiento ni la composición del dataset de calibración, ni si hubo RLHF o DPO adicional sobre el modelo base. La innovación principal es el empaquetado: un único fichero que cabe en 32 GB de VRAM con todos los expertos residentes, más una tabla n-gram leída desde disco que debe residir en SSD.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Razonamiento matemático: 196/200 en GSM8K según la model card.
- Conocimiento general: 296/400 en MMLU según la model card.
- Procesamiento de contexto muy largo: hasta 524.288 tokens, con 3 de 3 hechos ocultos recuperados en un prompt de 508K tokens.
- Modo "uncensored": reducción de rechazos respecto al modelo base tras aplicar Heretic.
- API compatible con OpenAI a través del servidor Basalt (`/v1`).
- Decodificación especulativa mediante drafter MTP integrado.
- Capacidades multilingües: no disponibles (no se declaran idiomas en la model card).
- Tool calling, function calling y comportamiento agéntico: no disponibles (no documentados).
- Visión: el ejemplo de configuración incluye `"vision": "off"`, lo que sugiere soporte opcional, pero no se detalla.

## Casos de uso

- Inferencia local en RTX 5090: el modelo cabe en 32 GB de VRAM con todos los expertos residentes y ofrece 445 tok/s en prompts cortos, lo que permite usarlo como asistente personal en una estación de trabajo con una sola GPU consumer.
- Análisis de documentos extensos: con 524.288 tokens de contexto y recuperación verificada de hechos en 508K tokens, es adecuado para resumir o consultar libros completos, expedientes o bases de código de gran tamaño en una sola pasada.
- Generación de código en local: el autor reporta 479 tok/s en modo código con los pesos NVFP4 y el motor qwengine, lo que lo hace viable para autocompletado y generación en IDE sin depender de la nube.
- Servicio multiusuario ligero: con 16 usuarios concurrentes alcanza 1.040 tok/s totales en RTX 5090 y 221 tok/s en una DGX Spark, suficiente para un equipo pequeño con API compatible con OpenAI.
- Despliegue en DGX Spark: existe una variante específica (`Qwen4-35B-A3B-BE-Spark`) para un solo usuario y la NVFP4 para varios, con 103 tok/s por usuario y 88-109 tok/s a 128K de contexto.
- Experimentación con modelos sin censura: útil para investigación sobre alineación, evaluación de rechazos o generación de contenido creativo sin filtros, partiendo de la variante Heretic.
- Pruebas de contexto largo en investigación: el test needle a 508K tokens y las métricas de latencia por longitud de prompt permiten estudiar degradación de atención a escalas poco habituales en hardware consumer.

## Benchmarks y rendimiento

Resultados publicados en la model card, en modo greedy y con thinking desactivado, frente a la versión FP8 oficial de Qwen:

| Test | Qwen FP8 | Qwen4-35B-A3B-BE |
|---|---:|---:|
| GSM8K (de 200) | 193 | 196 |
| MMLU (de 400) | 295 | 296 |

Rendimiento de inferencia en RTX 5090 a 450 W (un usuario, prompt nuevo por petición, thinking off):

| Longitud de prompt | RTX 5090 (tok/s) | Primera palabra | DGX Spark (tok/s) | Primera palabra |
|---|---:|---:|---:|---:|
| Corto | 445 | 0,1 s | 103 | 0,2 s |
| ~30K | 388 | 7 s | 100-110 | 7 s |
| 128K | 359 | 18 s | 88-109 | 34 s |
| ~240K | 348 | 32 s | 87-105 | 71 s |
| ~360K | 350 | 45 s | no disponible | no disponible |
| ~460K | 330 | 59 s | no disponible | no disponible |

Rendimiento multiusuario (tok/s totales incluyendo espera de primera palabra):

| Usuarios | RTX 5090 | DGX Spark |
|---|---:|---:|
| 2 | 437 | 126 |
| 4 | 516 | 149 |
| 8 | 751 | 183 |
| 16 | 1.040 | 221 |

No se han publicado resultados de benchmarks estándar adicionales (HumanEval, MMLU-Pro, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: 31,2 GB de los 32 GB de una RTX 5090 con contexto de 508K tokens y KV cache int8; el fichero de pesos ocupa 45 GB en disco.
- RAM del sistema: unos 27 GB al arrancar, hasta unos 51 GB tras prompts muy largos (un reinicio libera la memoria).
- Almacenamiento: SSD obligatorio, ya que la tabla n-gram se lee desde disco.
- GPU recomendadas: RTX 5090 (32 GB) como objetivo principal; DGX Spark para un usuario o varios según variante.
- GPU consumer: sí, cabe en RTX 5090. No se documenta compatibilidad con GPUs de menos VRAM.
- Opciones de despliegue: motor Basalt (compilado en el commit `c658d57b`), con API compatible con OpenAI; variante NVFP4 con el motor qwengine para mayor velocidad (479 tok/s en código, 399 tok/s en prosa).
- Latencia: primera palabra entre 0,1 s (prompt corto) y 59 s (prompt de ~460K tokens) en RTX 5090.
- Throughput: 330-445 tok/s por usuario en RTX 5090; hasta 1.040 tok/s totales con 16 usuarios.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BE | 35B totales, 3B activos | 524.288 | Apache 2.0 | `.basalt`, motor Basalt | Cuantizado NVFP4, uncensored, orientado a RTX 5090 |
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | Apache 2.0 | safetensors, ecosistema estándar | Modelo original de Qwen, sin cuantizar ni modificar |
| Qwen4-35B-A3B-Heretic (davetha) | 35B totales, 3B activos | no disponible | no disponible | safetensors | Variante uncensored previa, punto de partida del proceso Heretic |
| Qwen4-35B-A3B-BE-NVFP4 | 35B totales, 3B activos | no disponible | Apache 2.0 | NVFP4, motor qwengine | Variante del mismo autor para varios usuarios en DGX Spark |

No se dispone de datos de benchmarks comparativos con otras familias de modelos en la información proporcionada.

## Limitaciones y advertencias

- La variante "uncensored" reduce los rechazos del modelo base, lo que puede aumentar la probabilidad de generar contenido dañino, sesgado o inapropiado sin filtros; requiere moderación externa en producción.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la model card.
- El formato `.basalt` y el motor Basalt son propietarios y no estándar: no hay soporte en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y la integración con herramientas existentes.
- Dependencia de un commit concreto del motor (`c658d57b`) y de compilación manual, lo que añade fricción operativa y riesgo de rotura con actualizaciones.
- Consumo de RAM del sistema elevado (hasta ~51 GB tras prompts largos) y necesidad de SSD para la tabla n-gram.
- No se declaran idiomas soportados, por lo que el rendimiento multilingüe es incierto.
- Los benchmarks publicados son limitados (GSM8K y MMLU con muestras pequeñas de 200 y 400 preguntas) y proceden del propio autor, sin verificación independiente.
- La licencia Apache 2.0 se declara sobre el modelo derivado, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de la herramienta Heretic para uso comercial.
- "Blackwell Edition" es un nombre propio del autor, no una edición oficial de NVIDIA ni de Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE-NVFP4
- Variante para DGX Spark: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE-Spark
- Ensayos Heretic de davetha: https://huggingface.co/davetha/Qwen4-35B-A3B-Heretic
- Motor Basalt: https://github.com/jesdga95/basalt
- Receta qwengine para RTX 5090: https://github.com/Blackwellboy/qwen4-be-5090
- Heretic: https://github.com/p-e-w/heretic
- Organización Qwen en Hugging Face: https://huggingface.co/Qwen
