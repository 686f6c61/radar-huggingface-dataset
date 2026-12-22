# DexagonAI/Jave-2-Medium-GGUF

## Resumen

Jave 2 Medium es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Dexagon, derivado del modelo base LiquidAI/LFM2.5-8B-A1B mediante poda de expertos y ajuste supervisado (SFT). El modelo resultante tiene aproximadamente 5.600 millones de parametros totales con unos 1.200 millones activos por token, lo que lo situa en la categoria de modelos disenados para ejecucion en dispositivos con recursos limitados, concretamente telefonos de 12 GB de RAM.

La propuesta principal de Jave 2 Medium es ofrecer capacidades de generacion de codigo, uso de herramientas (tool calling) y depuracion en ingles dentro de un paquete GGUF lo suficientemente compacto como para caber en memoria de movil: la cuantizacion Q4_K_M ocupa aproximadamente 3,4 GB. Frente a su predecesor Jave 1 Medium (~4,1B parametros), incrementa la capacidad en unos 1.500 millones de parametros manteniendo el enfoque en inferencia local.

Se trata de un modelo experimental: la poda agresiva (de 32 a 20 expertos por capa y de top-4 a top-2) y un presupuesto de SFT limitado implican una perdida de calidad esperada frente al modelo base de 8.500 millones de parametros. La arquitectura heredada es hibrida (18 capas convolucionales y 6 de atencion) con una ventana de contexto efectiva de 32.000 tokens, aunque el modelo base soporta hasta 128.000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (18 capas conv + 6 capas de atencion) |
| Parametros totales | ~5.600 millones (5.560.663.224 segun metadatos del Hub) |
| Parametros activos | ~1.200 millones (~940 millones excluyendo embeddings) |
| Longitud de contexto | 32.000 tokens practicos (128.000 heredados del base, no entrenado en contexto largo) |
| Tipos de cuantizacion | BF16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles |
| Licencia | LFM Open License v1.0 (heredada del modelo base) |
| Formato de pesos | GGUF |

Detalles adicionales de la arquitectura MoE: 20 expertos enrutados por capa, top-k = 2, dimension oculta de 2048, 24 capas en total.

## Arquitectura y entrenamiento

Jave 2 Medium parte de LiquidAI/LFM2.5-8B-A1B (8.500 millones de parametros totales, 1.500 millones activos, 32 expertos enrutados, top-4). El proceso de creacion consistio en una poda de expertos (de 32 a 20 por capa) y una reduccion de top-k (de 4 a 2), seguida de un ajuste supervisado (SFT) para recuperar capacidad, orientado a codigo en ingles, uso de herramientas en modo agente y depuracion. La arquitectura resultante conserva las 24 capas del base (18 convolucionales y 6 de atencion) y una dimension oculta de 2048.

No se dispone de informacion sobre el numero de tokens de entrenamiento del SFT, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo no incluye vision. La fecha de corte de conocimiento declarada es mediados de 2025. El modelo conoce su nombre ("Jave") y su creador ("Dexagon").

## Capacidades

- Generacion de texto en ingles con enfasis en codigo y depuracion.
- Razonamiento multi-paso y uso de herramientas (tool calling / function calling), orientado a flujos agente.
- Ejecucion en dispositivo (on-device) con cuantizaciones GGUF optimizadas para moviles de 12 GB de RAM.
- Capacidad multilingue reducida respecto al modelo base (entrenado principalmente en ingles).
- Sin soporte de vision ni de audio.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- No se menciona modo de razonamiento extendido ni etiquetas think en la informacion disponible.

## Casos de uso

- Asistente de codigo en movil: el modelo cabe en Q4_K_M (~3,4 GB) en telefonos de 12 GB de RAM y puede generar funciones, explicar errores y proponer correcciones sin conexion a servidores externos.
- Depuracion interactiva en editor ligero: con 32.000 tokens de contexto efectivo, puede mantener el historial de un archivo y las conversaciones de depuracion en sesiones de trabajo acotadas.
- Agente local con tool calling: integrado en flujos que invocan herramientas (ejecucion de comandos, consultas a APIs locales) mediante function calling, con la advertencia de verificar las llamadas antes de ejecutarlas.
- Automatizacion de tareas de desarrollo en pipelines ligeros: generacion de scripts, transformacion de codigo o creacion de tests en entornos con recursos limitados donde no es viable desplegar un modelo de mayor tamano.
- Prototipado rapido con Ollama o llama.cpp: el formato GGUF y las instrucciones de despliegue incluidas permiten levantar el modelo en local con `llama-cli` u Ollama en cuestion de minutos.
- Educacion y experimentacion: util como modelo de referencia para estudiar tecnicas de poda MoE y SFT de recuperacion en un caso real documentado por el autor.
- Chat conversacional en ingles en dispositivos de gama media: el pipeline es text-generation y la model card lo etiqueta como conversacional.

## Benchmarks y rendimiento

La model card indica explicitamente que los benchmarks completos estan pendientes. Se mencionan ejecuciones preliminares a pequena escala (100 ejemplos por benchmark, cuantizacion Q8, llama.cpp), pero no se publican resultados numericos en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion:
  - BF16: ~11,13 GB (servidor / referencia).
  - Q8_0: ~5,92 GB (escritorio, 16 GB+ de RAM).
  - Q5_K_M: ~3,97 GB (escritorio o movil de gama alta).
  - Q4_K_M: ~3,4 GB (objetivo movil: telefonos de 12 GB de RAM).
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, el modelo es viable en GPUs de consumo con 8 GB o mas de VRAM en cuantizaciones Q5/Q4; en Q8 y BF16 requeriria GPUs de 16 GB o superiores.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M y Q5_K_M (por ejemplo, tarjetas con 8 GB de VRAM o mas).
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (con `Modelfile` incluido en la model card), y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jave 2 Medium | ~5,6 B | ~1,2 B | 32k practicos (128k heredados) | LFM Open License v1.0 | GGUF en Hugging Face |
| LiquidAI/LFM2.5-8B-A1B (base) | 8,5 B | 1,5 B | 128k | LFM Open License v1.0 | Hugging Face |
| Jave 1 Medium (predecesor) | ~4,1 B | no disponible | no disponible | LFM Open License v1.0 | GGUF en Hugging Face |

Jave 2 Medium ocupa un punto intermedio entre Jave 1 Medium y el modelo base: mas capacidad que el primero, menor huella que el segundo. La contrapartida es una perdida de calidad esperada frente a LFM2.5-8B-A1B en conocimiento general y algunos benchmarks, segun reconoce el propio autor.

## Limitaciones y advertencias

- Modelo experimental: la poda agresiva (32 a 20 expertos, top-2) y el SFT con presupuesto limitado pueden degradar el rendimiento frente al base de 8,5 B en conocimiento general y benchmarks.
- Enfocado en ingles: la capacidad multilingue esta reducida respecto al modelo base.
- Contexto: 32.000 tokens es el objetivo practico para movil; los 128.000 heredados no estan respaldados por entrenamiento en contexto largo.
- Riesgo de alucinacion y errores en tool calling: el autor recomienda verificar siempre las llamadas a herramientas antes de ejecutarlas.
- Licencia LFM Open License v1.0: revisar los terminos antes de redistribucion comercial; es una licencia "other" heredada del modelo base.
- Sin vision ni audio.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento mas alla de ejecuciones preliminares no publicadas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/DexagonAI/Jave-2-Medium-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Predecesor: https://huggingface.co/DexagonAI/Jave-1-Medium-GGUF
