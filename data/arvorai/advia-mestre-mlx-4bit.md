# ArvorAI/Advia-Mestre-MLX-4bit

## Resumen

Advia Mestre MLX 4-bit (`ArvorAI/Advia-Mestre-MLX-4bit`) es una cuantizacion en 4 bits para Apple Silicon, mediante la libreria MLX, del modelo Advia Mestre v15.5 desarrollado por Arvor Intelligence (ArvorCo). Se trata de un ajuste de dominio orientado a derecho brasileno (`direito-brasileiro`, `brazilian-law`) construido sobre el modelo base `google/gemma-4-26B-A4B-it`, una arquitectura Gemma 4 de tipo MoE con 26 000 millones de parametros totales y aproximadamente 4000 millones de parametros activos.

El modelo resuelve el problema de ejecutar un LLM especializado en derecho brasileno en equipos macOS con chips Apple Silicon (serie M), donde la cuantizacion 4-bit nativa de MLX reduce el peso del repositorio a 14,2 GB (4,502 bits por peso segun la model card) manteniendo el acceso a los parametros activos de la arquitectura MoE. Es relevante ahora porque combina un modelo base reciente de Gemma 4, un corte de conocimiento de dominio declarado en diciembre de 2026 y una licencia Apache 2.0 permisiva, lo que facilita su evaluacion y despliegue local sin GPU dedicada.

El modelo esta etiquetado para generacion de texto conversacional en portugues, ingles y espanol, con soporte de modo de razonamiento explicito (etiquetas think) segun los datos de benchmark declarados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Gemma 4), cuantizada en 4 bits para MLX |
| Parametros totales | 26B (modelo base `google/gemma-4-26B-A4B-it`) |
| Parametros activos | ~4B (A4B, segun el nombre del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX (4,502 bits/peso); el repositorio principal ofrece tambien GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | Portugues (pt), ingles (en), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `mlx`); GGUF en el repositorio `ArvorAI/Advia-Mestre` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 del checkpoint `google/gemma-4-26B-A4B-it`: un transformer con mezcla de expertos (MoE) de 26 000 millones de parametros totales y aproximadamente 4000 millones activos por token. Sobre ese checkpoint, Arvor Intelligence aplica un ajuste de dominio en derecho brasileno (linea Advia Mestre, version v15.5) y publica posteriormente una conversion a MLX en 4 bits para ejecucion en Apple Silicon.

Los detalles del proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO o tecnicas de alineacion) no estan disponibles en la informacion proporcionada. La model card si declara un corte de conocimiento de dominio en diciembre de 2026 y menciona un modo de razonamiento adicional (`--thinking`, con etiquetas think) evaluado de forma separada en benchmarks.

## Capacidades

- Generacion de texto conversacional en portugues, ingles y espanol.
- Razonamiento juridico aplicado a derecho brasileno (CPC/2015, tutela de urgencia, entre otros, segun los ejemplos de la model card).
- Modo de razonamiento explicito con etiquetas think, seleccionable en inferencia (`--thinking`).
- Generacion de codigo y tareas tecnicas de infraestructura (el autor reporta resultados en "Coding Docker").
- Capacidades de ciberseguridad y matematicas/razonamiento logico (segun benchmarks declarados por el autor: CyberSec 95,00%, ML/RSI 92,86%).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el modo think sugiere capacidad de cadena de razonamiento.
- Capacidades de vision o audio: no disponibles (el pipeline es `text-generation`).

## Casos de uso

- Asistencia juridica local en macOS: un despacho puede ejecutar el modelo en un MacBook con Apple Silicon para redactar y revisar escritos sobre el CPC/2015 sin enviar datos a la nube, gracias a la cuantizacion MLX de 14,2 GB.
- Analisis de jurisprudencia y resumen de expedientes: el modelo esta ajustado al dominio de derecho brasileno y responde en portugues, lo que permite resumir documentos legales y extraer requisitos procesales en flujos internos.
- Formacion y estudio juridico: uso como tutor tecnico para explicar requisitos de medidas cautelares o tutela de urgencia, con la advertencia de que no sustituye a un abogado colegiado en la OAB.
- Prototipado rapido en investigacion: el formato MLX y la licencia Apache 2.0 permiten a investigadores evaluar un LLM de dominio legal de 26B en portatiles Apple sin infraestructura GPU.
- Despliegue de codigo y automatizacion Docker: segun el autor, el modelo obtiene un 100% en pruebas de coding Docker en ambos modos, lo que lo hace util para generar y revisar Dockerfiles en pipelines de desarrollo.
- Tareas de ciberseguridad y analisis tecnico: los resultados declarados (95,00% en CyberSec) lo situan como candidato para asistencia en revisiones de configuracion y analisis de riesgos en entornos de habla portuguesa.
- Generacion multilingue pt/en/es: util para equipos de la region iberica y latinoamericana que necesitan un mismo modelo para documentacion tecnica y legal en tres idiomas.
- Integracion via CLI de `mlx-lm`: la model card documenta un comando directo (`mlx_lm.generate`) que permite incorporar el modelo en scripts y herramientas internas sin servidor de inferencia dedicado.

## Benchmarks y rendimiento

Los datos de benchmarks disponibles provienen de la model card y corresponden al modelo fuente `ArvorAI/Advia-Mestre` (no necesariamente al checkpoint MLX 4-bit):

| Benchmark | Resultado declarado |
|---|---|
| Blind 2026 (modo Direct) | 80,19% |
| Blind 2026 (modo `--thinking`) | 77,99% (4/4 pruebas aprobadas) |
| ENAMED 2025 | 91,11% |
| ML/RSI | 92,86% |
| CyberSec | 95,00% |
| Coding Docker | 100% en ambos modos |

No se han publicado resultados de benchmarks especificos para la version MLX 4-bit en la informacion proporcionada, ni comparativas con modelos de referencia en esas mismas pruebas.

## Requisitos de hardware

- VRAM/RAM unificada estimada: el repositorio ocupa 14,2 GB, por lo que se recomienda al menos 16 GB de memoria unificada en Apple Silicon; 24 GB o 32 GB dejan margen para el contexto y la cache KV.
- Hardware objetivo: chips Apple Silicon (serie M1, M2, M3, M4 y variantes Pro/Max/Ultra). No esta pensado para GPU NVIDIA/AMD, ya que usa la libreria MLX.
- Cabe en equipos consumer: si, en cualquier Mac con Apple Silicon y 16 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y API Python). Para GGUF Q4_K_M y Q8_0, el repositorio `ArvorAI/Advia-Mestre` puede usarse con llama.cpp u Ollama, aunque no se documenta en la informacion proporcionada. vLLM y TGI no son compatibles con pesos MLX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Advia-Mestre-MLX-4bit | 26B totales / ~4B activos (MoE) | No disponible | Apache 2.0 | Hugging Face, formato MLX |
| google/gemma-4-26B-A4B-it | 26B totales / ~4B activos (MoE) | No disponible | No disponible | Hugging Face (modelo base) |
| ArvorAI/Advia-Mestre | 26B totales / ~4B activos (MoE) | No disponible | Apache 2.0 | Hugging Face, GGUF Q4_K_M y Q8_0 |

No se dispone de datos de benchmarks comparativos entre estos modelos ni de alternativas de dominio legal en portugues en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles de forma explicita; al estar ajustado a derecho brasileno, puede tener un sesgo hacia el ordenamiento juridico de Brasil y no cubrir otras jurisdicciones.
- Riesgo de alucinacion: presente como en cualquier LLM; en ambito legal es especialmente critico, y la propia model card advierte de que es una herramienta de apoyo tecnico y educacional que no sustituye a un abogado inscrito en la OAB ni a orientacion medica profesional.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; los idiomas declarados son pt, en y es, por lo que el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso en asesoramiento legal o medico debe validarse con profesionales habilitados.
- Caveats para produccion: el modelo esta cuantizado en 4 bits, lo que puede degradar ligeramente la calidad frente al modelo en precision completa; el checkpoint MLX solo se ejecuta en Apple Silicon; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad; los benchmarks citados corresponden al modelo fuente y no a esta cuantizacion.
- Corte de conocimiento declarado en diciembre de 2026 para el dominio; no hay informacion sobre la fecha de corte del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArvorAI/Advia-Mestre-MLX-4bit
- Modelo fuente y archivos GGUF: https://huggingface.co/ArvorAI/Advia-Mestre
- Modelo base: google/gemma-4-26B-A4B-it (referenciado en la model card, sin URL explicita en la informacion proporcionada)
- Libreria MLX-LM: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
