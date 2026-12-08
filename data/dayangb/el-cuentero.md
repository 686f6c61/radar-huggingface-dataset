# DayanGB/el-cuentero

## Resumen

El Cuentero es un modelo de lenguaje de 20,5 millones de parámetros entrenado desde cero por DayanGB, autor vinculado a la Institución Universitaria del Putumayo (UNIPUTUMAYO, Mocoa, Colombia), como trabajo final de Ingeniería de Sistemas. Su propósito es muy concreto: generar cuentos infantiles cortos inspirados en leyendas populares colombianas (la Madremonte, el Mohán, el Duende, el Hojarasquín del Monte, la Patasola y la Llorona) a partir de una petición estructurada que combina personaje, protagonista, animal, lugar, tono y moraleja.

Arquitectónicamente es un transformer solo-decodificador de estilo GPT, con 8 bloques, dimensión de 384, 6 cabezas de atención, contexto de 512 tokens y un vocabulario BPE byte-level de 16.000 tokens. El entrenamiento se realizó íntegramente en una GPU de consumo (RTX 5060 de 8 GB), lo que lo convierte en un ejemplo útil de pipeline completo de LLM a pequeña escala: preentrenamiento en español, destilación de datos sintéticos y ajuste fino supervisado.

Su relevancia es sobre todo educativa y de investigación aplicada: demuestra que un modelo funcional para una tarea acotada puede entrenarse con recursos mínimos, y sirve como referencia para experimentos de generación creativa en español con presupuesto de cómputo muy bajo. No compite con modelos de propósito general, sino que ilustra el ciclo completo de construcción de un LLM desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer solo-decodificador estilo GPT |
| Parametros totales | 20.537.088 (20,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | español |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) con tokenizer.json (BPE byte-level) |
| Bloques (capas) | 8 |
| Dimension del modelo (d_model) | 384 |
| Cabezas de atencion | 6 |
| Vocabulario | 16.000 tokens (BPE byte-level) |
| Tamano del repositorio | 0,2 GB |
| Descargas en Hugging Face | 278 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 8 bloques, d_model de 384, 6 cabezas de atención y contexto máximo de 512 tokens. El vocabulario es un tokenizador BPE byte-level de 16.000 tokens. La implementación propia se distribuye junto a los pesos en el repositorio (carpeta `modeling`), y la capa `lm_head` comparte pesos con la embedding de tokens (`tok_emb`), lo que explica que la carga del state dict se haga con `strict=False`.

El entrenamiento se estructuró en tres fases. Primero, un preentrenamiento de modelado de lenguaje (predicción del siguiente token) sobre aproximadamente 100 MB de Wikipedia en español, para que el modelo adquiriera competencia lingüística básica. Segundo, una fase de destilación de datos: un modelo grande local (Qwen3-4B servido con Ollama, licencia Apache 2.0) generó 5.577 cuentos combinando sistemáticamente personaje, protagonista, animal, lugar, tono y moraleja, que después se filtraron. Tercero, un ajuste fino supervisado (SFT) sobre ese corpus, con un formato de prompt del tipo `Cuento de <personaje> con <protagonista> y <animal> en <lugar>. Tono: <tono>. Moraleja: <moraleja>`, delimitado por etiquetas de usuario y asistente. No se documenta uso de RLHF ni DPO. El resultado reportado por el autor es una pérdida de validación de 1,1415 y una perplejidad de 3,1 sobre cuentos no vistos durante el entrenamiento.

No se documentan innovaciones técnicas como decodificación especulativa, atención lineal o arquitecturas híbridas; se trata de un transformer denso convencional con atención estándar.

## Capacidades

- Generación de texto creativo breve: cuentos infantiles cortos en español a partir de una petición estructurada.
- Condicionamiento por atributos: personaje de leyenda, protagonista, animal, lugar, tono (por ejemplo, divertido) y moraleja.
- Generación con muestreo configurable: temperatura, top-k y token de fin de secuencia (`<eos>`).
- Seguimiento de un formato de prompt específico con etiquetas de usuario y asistente.
- Competencia lingüística básica en español adquirida en el preentrenamiento sobre Wikipedia.
- No soporta tool calling ni function calling según la documentación disponible.
- No se documentan capacidades de agente, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al español; no se declaran otros idiomas.

## Casos de uso

- Generación de cuentos infantiles personalizados: dado un personaje de leyenda colombiana, un nombre de protagonista y una moraleja, el modelo produce un relato corto en segundos, adecuado para talleres escolares o aplicaciones de lectura infantil.
- Material didáctico para educación primaria: docentes pueden generar variantes de una misma leyenda cambiando tono y moraleja para trabajar valores en clase, aprovechando el condicionamiento por atributos del prompt.
- Demostración educativa de un pipeline de LLM: el modelo sirve como ejemplo completo (preentrenamiento, destilación y SFT) en cursos de aprendizaje automático con presupuesto de hardware mínimo.
- Prototipado rápido de aplicaciones de escritura creativa: al requerir solo unos pocos cientos de MB de VRAM, permite iterar sobre la interfaz y el formato de prompt antes de escalar a un modelo mayor.
- Investigación sobre datos sintéticos: el corpus de 5.577 cuentos generado por Qwen3-4B y filtrado puede reutilizarse para estudiar técnicas de destilación y filtrado de datos en dominios creativos.
- Generación de contenido cultural divulgativo: producción de borradores de relatos inspirados en el folclore colombiano para blogs, podcasts o aplicaciones móviles, siempre con revisión humana posterior.
- Experimentos de generación condicionada de bajo coste: útil para comparar estrategias de muestreo (temperatura, top-k) en un modelo pequeño con una tarea bien delimitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor únicamente reporta métricas de validación del propio entrenamiento:

| Metrica | Valor |
|---|---|
| Loss de validacion | 1,1415 |
| Perplejidad de validacion | 3,1 |

Estas cifras corresponden a cuentos no vistos durante el entrenamiento y no son comparables con benchmarks de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 20,5 M de parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 82 MB, y en fp16 unos 41 MB. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el propio autor lo entrenó en una RTX 5060 de 8 GB. Funciona también en CPU sin problema.
- Cabe en GPU de consumo: sí, en cualquier modelo actual (GTX 1650, RTX 3050, RTX 4090, etc.) e incluso en placas integradas.
- Opciones de despliegue: el repositorio incluye código propio de PyTorch (`modeling/models/transformer.py`) que debe cargarse junto a los pesos; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos en GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, la generación de 200 tokens debería completarse en menos de un segundo en GPU moderna, aunque no se aporta medición oficial.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparación cuantitativa fiable con otros modelos. A continuación se comparan características estructurales con alternativas de tamaño y enfoque similares:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| El Cuentero (DayanGB) | 20,5 M | 512 | Apache 2.0 | Cuentos infantiles en español sobre leyendas colombianas |
| Qwen3-4B (Alibaba) | 4.000 M | no disponible en esta ficha | Apache 2.0 | LLM de propósito general; se usó como generador del corpus |
| TinyLlama-1.1B | 1.100 M | 2.048 | Apache 2.0 | LLM de propósito general en inglés |
| SmolLM-135M (Hugging Face) | 135 M | 2.048 | Apache 2.0 | LLM pequeño de propósito general |

La comparación relevante es de escala: El Cuentero es entre 6 y 200 veces más pequeño que estas alternativas y está especializado en una única tarea, por lo que no es un sustituto de un modelo de propósito general. No se dispone de comparaciones de rendimiento publicadas.

## Limitaciones y advertencias

- Modelo muy pequeño: puede repetir frases, perder el hilo narrativo y cometer errores gramaticales en español, algunos heredados del modelo grande que generó los datos de entrenamiento.
- Solo conoce el formato de petición y el catálogo de personajes, lugares, tonos y moralejas con los que fue entrenado; fuera de ese esquema su comportamiento es impredecible.
- Inventa todo el contenido: no es una fuente fiable de información sobre las leyendas colombianas ni sobre el Putumayo; no debe usarse como referencia factual.
- Riesgo de alucinación alto por diseño: el objetivo es la ficción, no la precisión.
- Contexto limitado a 512 tokens, insuficiente para relatos largos o conversaciones multi-turno extensas.
- Idioma restringido al español; no se declaran capacidades en otras lenguas.
- Sesgos: no se documenta una evaluación de sesgos; al entrenarse sobre Wikipedia en español y datos sintéticos, puede reproducir sesgos de esas fuentes.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el autor no ofrece garantías sobre la calidad del contenido generado.
- Para producción: requiere cargar código propio del repositorio (`modeling`), no hay integración documentada con servidores de inferencia estándar, y no se han publicado evaluaciones de robustez ni de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DayanGB/el-cuentero
- Código del proyecto en GitHub: https://github.com/dayanp3/el-cuentero
