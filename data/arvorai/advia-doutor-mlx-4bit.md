# ArvorAI/Advia-Doutor-MLX-4bit

## Resumen

Advia Doutor MLX 4bit (`ArvorAI/Advia-Doutor-MLX-4bit`) es una cuantizacion nativa en formato MLX de 4 bits del modelo legal Advia Doutor v15.5, desarrollado por Arvor Intelligence (ArvorCo) y derivado de `google/gemma-4-31B-it`. Esta pensado para ejecutar inferencia local en ordenadores Apple Silicon (macOS) mediante la libreria `mlx-lm`, ofreciendo un modelo especializado en derecho brasileno (CPC/2015, tutela de urgencia, etc.) sin depender de la nube.

El modelo se distribuye bajo licencia Apache 2.0, cubre portugues, ingles y espanol, y declara un corte de conocimiento de dominio en diciembre de 2026 para la base Advia v15.5. El repositorio ocupa 17,3 GB y la model card indica una cuantizacion de 4,501 bits/peso, lo que permite cargarlo en Macs con memoria unificada amplia.

Su relevancia actual radica en ser una alternativa de inferencia local para tareas juridicas y tecnicas (incluye evaluaciones declaradas en derecho, ciberseguridad y Docker) ejecutable en hardware de consumo de Apple, frente a despliegues en GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-31B-it`) |
| Parametros totales | 31B segun el nombre del modelo base (no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (4,501 bits/peso segun la model card); GGUF Q4_K_M y Q8_0 disponibles en el repo base |
| Idiomas soportados | portugues (pt), ingles (en), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 17,3 GB); GGUF en el repo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base Gemma 4 de 31B parametros. La model card solo indica que Advia Doutor v15.5 es una especializacion de dominio sobre `google/gemma-4-31B-it`, con un corte de conocimiento de dominio fijado en diciembre de 2026.

El artefacto publicado es una cuantizacion de 4 bits optimizada para Apple Silicon con MLX, con un promedio de 4,501 bits por peso y un tamano de repositorio de 17,3 GB. No se documentan en la informacion proporcionada detalles sobre volumen de tokens de entrenamiento, composicion del dataset, metodos de alineacion como RLHF o DPO, ni innovaciones tecnicas de atencion o decodificacion.

## Capacidades

- Generacion de texto conversacional en portugues, ingles y espanol.
- Especializacion declarada en derecho brasileno (etiquetas `brazilian-law`, `direito-brasileiro`, `legal-llm`).
- Ejemplo de uso incluido en la model card sobre requisitos de la tutela de urgencia en el CPC/2015.
- Capacidad de razonamiento extendido mediante modo thinking, evidenciado por resultados de benchmark con la opcion `--thinking` (etiquetas think).
- Capacidades declaradas en evaluaciones de ciberseguridad, Docker y temas medicos (ENAMED 2025), aunque derivadas de la documentacion del repo base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Consulta juridica asistida en derecho brasileno: el modelo puede responder preguntas sobre el CPC/2015 y conceptos como la tutela de urgencia, como muestra el ejemplo oficial de la model card, sirviendo como herramienta de apoyo tecnico y educativo.
- Asistencia a abogados y estudiantes de derecho: generacion de borradores explicativos, resumenes de plazos y requisitos procesales, con la salvedad de que no sustituye a un profesional inscrito en la OAB.
- Despliegue local en entornos sin conexion: al ejecutarse en Apple Silicon con MLX, permite trabajar con confidencialidad en documentos legales sin enviar datos a servicios en la nube.
- Evaluacion comparativa de modelos legales: util como linea base local en pruebas de derecho brasileno (Blind 2026, ENAMED 2025) frente a versiones cuantizadas GGUF del mismo modelo.
- Prototipado de asistentes conversacionales multilingues (pt/en/es) en macOS: integracion mediante `mlx-lm` para experimentar con prompt engineering y ajuste de generacion.
- Apoyo en tareas tecnicas auxiliares: la documentacion del repo base reporta evaluaciones en ciberseguridad y Docker, por lo que puede usarse en formacion o demos sobre estos dominios, siempre verificando resultados.

## Benchmarks y rendimiento

Los resultados siguientes provienen de la model card y corresponden al repo base `ArvorAI/Advia-Doutor` (no se han publicado resultados especificos de esta cuantizacion MLX 4-bit):

| Benchmark | Resultado declarado |
|---|---|
| Blind 2026 (Direct) | 85,22% |
| Blind 2026 (`--thinking`) | 83,02% (4/4 pruebas aprobadas) |
| ENAMED 2025 | 91,11% |
| ML/RSI | 92,86% |
| CyberSec | 95,00% |
| Coding Docker | 100% |

No se dispone de comparativas con MMLU, HumanEval o GSM8K en la informacion proporcionada.

## Requisitos de hardware

- Inferencia en Apple Silicon (macOS): uso previsto mediante MLX; el repositorio pesa 17,3 GB, por lo que se requiere un Mac con memoria unificada suficiente (no se especifica minimo).
- VRAM estimada: no disponible de forma oficial; el peso del repositorio (17,3 GB) es la unica referencia.
- GPU recomendadas: chips Apple Silicon (M-series); no se indican modelos concretos.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada adecuada; no se indica compatibilidad con GPUs NVIDIA/AMD para este formato MLX.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`); para GGUF, variantes Q4_K_M y Q8_0 en el repo base compatibles con otros runners.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Advia-Doutor-MLX-4bit (este) | 31B (base, no verificado) | no disponible | MLX 4-bit | Apache 2.0 | Especializado en derecho brasileno, ejecucion Apple Silicon |
| ArvorAI/Advia-Doutor (base) | 31B (base, no verificado) | no disponible | GGUF Q4_K_M/Q8_0 | Apache 2.0 | Mismo modelo en formatos GGUF con benchmarks publicados |
| google/gemma-4-31B-it | 31B (segun nombre) | no disponible | no disponible | no disponible | Modelo base generalista del que deriva |
| Otros LLM legales localizados | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card aclara que es una herramienta de apoyo tecnico y educativo: no sustituye a un abogado inscrito en la OAB ni a orientacion medica profesional.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan tasas especificas.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto; los idiomas declarados son portugues, ingles y espanol, por lo que otros idiomas pueden degradar la calidad.
- Cuantizacion 4-bit: puede introducir perdida de precision frente al modelo sin cuantizar; los benchmarks reportados corresponden al repo base, no a esta version MLX 4-bit.
- Alcance del recuento de parametros sin verificar: el tamano de 31B procede del nombre del modelo base y no esta confirmado en la model card.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el aviso legal de no sustituir asesoramiento profesional debe respetarse en productos derivados.
- Requiere macOS con Apple Silicon; no es desplegable directamente con vLLM o TGI en el formato publicado.

## Enlaces

- Hugging Face: https://huggingface.co/ArvorAI/Advia-Doutor-MLX-4bit
- Modelo base Advia Doutor (GGUF): https://huggingface.co/ArvorAI/Advia-Doutor
- Modelo base Gemma: https://huggingface.co/google/gemma-4-31B-it
- Libreria MLX: https://github.com/ml-explore/mlx-lm
