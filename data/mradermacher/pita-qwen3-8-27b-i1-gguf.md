# mradermacher/PITA-Qwen3.8-27B-i1-GGUF

## Resumen

PITA-Qwen3.8-27B-i1-GGUF es la versión cuantizada con imatrix del modelo PITA-Qwen3.8-27B, un ajuste fino de la familia Qwen3 orientado a salud mental, trabajo social, líneas de crisis, consejería psicológica y triaje clínico. La cuantización la publica mradermacher, un conocido generador de cuantizaciones GGUF para llama.cpp, a partir de los pesos originales de JohnWang10086. El modelo base declara 26.895.998.464 parámetros (aproximadamente 27B) y está pensado para su uso en conversación clínica y apoyo psicológico.

El interés de esta ficha radica en que combina un modelo denso de gran tamaño con una especialización vertical sensible (salud mental) y un conjunto amplio de cuantizaciones GGUF, lo que permite desplegarlo desde estaciones de trabajo con GPU de consumo hasta servidores con múltiples aceleradores. La model card indica que se trata de un modelo de visión (los ficheros mmproj, si existen, están en el repositorio estático), aunque la información disponible no detalla la arquitectura interna ni los datos de entrenamiento.

La licencia es Apache 2.0 según los metadatos, y el idioma declarado es únicamente inglés. La información pública disponible es escasa: no hay pipeline declarado, ni benchmarks, ni detalles de entrenamiento, por lo que muchas especificaciones se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3, presumiblemente transformer denso; no confirmado en la información) |
| Parámetros totales | 26.895.998.464 (~27B) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix); cuantizaciones estáticas en repositorio separado |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. El nombre sugiere una base Qwen3 de aproximadamente 27B parámetros, lo que apunta a un transformer denso con atención estándar, pero la model card no confirma ni la profundidad, ni el número de cabezas, ni el tipo de atención. Tampoco se especifica si emplea mezcla de expertos; el recuento de parámetros activos no aparece y el tamaño de pesos es coherente con un modelo denso.

Respecto al entrenamiento, no hay datos sobre el número de tokens, la composición del corpus, ni si se aplicaron técnicas de alineación como RLHF o DPO. Los tags del repositorio (mental-health, social-work, crisis-hotline, counseling, psychological-support, clinical-nlp, triage) indican una especialización temática en el dominio clínico y de apoyo psicológico, pero no se documenta el proceso de ajuste fino. La model card menciona que se trata de un modelo de visión, lo que implicaría un componente multimodal, aunque no se detalla su arquitectura ni los datos multimodales empleados.

## Capacidades

- Generación de texto conversacional orientada a consejería psicológica y apoyo emocional.
- Triaje clínico y clasificación de situaciones de crisis según los tags del repositorio.
- Soporte de conversaciones multi-turno en contextos de atención a la salud mental.
- Capacidad multimodal declarada por el autor de la cuantización (modelo de visión), aunque sin detalles sobre resolución, tipos de imagen o tareas soportadas.
- Idiomas: únicamente inglés declarado; no se garantiza calidad en castellano ni en otros idiomas.
- Tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Modo thinking explícito: no disponible en la información.

## Casos de uso

- Triaje en líneas de crisis: el modelo puede clasificar mensajes entrantes de usuarios en categorías de riesgo y derivar a recursos humanos o protocolos de emergencia, aprovechando su ajuste específico en crisis-hotline y triage.
- Primer contacto en servicios de salud mental digital: gestión de conversaciones iniciales multi-turno para recoger síntomas, historial y factores de riesgo antes de la intervención de un profesional, con el inglés como único idioma soportado.
- Formación y simulación clínica: generación de diálogos sintéticos realistas para entrenar a estudiantes de psicología y trabajo social en entrevistas de evaluación, usando cuantizaciones Q4_K_M o Q5_K_M para entornos de laboratorio.
- Apoyo a la documentación de casos: resumen y estructuración de notas de sesión en inglés para trabajadores sociales, siempre con revisión humana obligatoria dada la sensibilidad del dominio.
- Investigación en NLP clínico: evaluación de sesgos y robustez de modelos especializados en salud mental, comparando cuantizaciones (por ejemplo, IQ3_S frente a Q5_K_M) para medir la degradación de calidad en tareas de clasificación de riesgo.
- Despliegue en entornos con recursos limitados: uso de cuantizaciones IQ2 o IQ3 en estaciones de trabajo con GPU de consumo para prototipos de asistentes de apoyo emocional, asumiendo la pérdida de calidad asociada a compresiones agresivas.
- Análisis de imágenes en contexto clínico: si el componente de visión se confirma, podría emplearse para describir o clasificar material visual aportado por el usuario, aunque la falta de documentación hace recomendable validarlo antes de cualquier uso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (tamaños de fichero del repositorio): i1-IQ1_S ~7,8 GB; i1-IQ2_M ~10,5 GB; i1-IQ3_S ~12,7 GB; i1-IQ4_XS ~15,4 GB; i1-Q4_K_M ~16,8 GB; i1-Q5_K_M ~19,4 GB; i1-Q6_K ~22,2 GB. A estos valores hay que sumar el espacio para el contexto KV y, si se usa visión, los ficheros mmproj del repositorio estático.
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores, una RTX 4090 (24 GB) o RTX 3090 (24 GB) permite cargar el modelo completo en VRAM con contexto moderado. Para Q6_K conviene una GPU de 24 GB con contexto corto o una A6000 (48 GB) para mayor holgura.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con cuantizaciones IQ3_S a Q5_K_M; en tarjetas de 16 GB solo con cuantizaciones IQ2 o IQ3 agresivas y contexto reducido, o mediante offload parcial a CPU.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, KoboldCpp) al ser formato GGUF; los tags indican endpoints_compatible y transformers, por lo que también puede servirse con vLLM o TGI si se dispone de los pesos safetensors del modelo base, no de estos GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PITA-Qwen3.8-27B-i1-GGUF | ~27B | no disponible | Apache 2.0 | GGUF | Especializado en salud mental y triaje; solo inglés |
| Qwen3 (base, 27B aprox.) | ~27B | no disponible | Apache 2.0 (según familia Qwen3) | safetensors, GGUF | Modelo generalista sin especialización clínica |
| Alternativas clínicas open source | no disponible | no disponible | no disponible | no disponible | No se dispone de información verificable sobre modelos comparables especializados en salud mental de este tamaño |

La comparación cuantitativa con alternativas no es posible con los datos disponibles; no se han publicado métricas del modelo ni de sus competidores directos en la información proporcionada.

## Limitaciones y advertencias

- Dominio de alto riesgo: el modelo está orientado a salud mental y crisis, un ámbito donde los errores pueden causar daño; cualquier despliegue debe incluir supervisión humana y protocolos de derivación a profesionales.
- Riesgo de alucinación: no hay datos sobre la tasa de alucinación ni evaluaciones de seguridad clínica; se debe asumir un riesgo no cuantificado.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está garantizado y probablemente sea deficiente.
- Sesgos: no se documentan evaluaciones de sesgo demográfico, cultural o clínico; la especialización en un corpus no descrito impide conocer su cobertura.
- Licencia: Apache 2.0 permite uso comercial, pero la ausencia de garantías y la naturaleza sensible del dominio exigen revisión legal y ética propia antes de producción.
- Cuantizaciones agresivas: las variantes IQ1 e IQ2 degradan notablemente la calidad (el propio autor las etiqueta como "for the desperate" o "very low quality"); para uso clínico no se recomiendan por debajo de Q4_K_M o IQ4_XS.
- Visión: aunque se declara modelo de visión, no se documentan capacidades multimodales; validar antes de usar en producción.
- Contexto: se desconoce la longitud máxima de contexto, lo que impide planificar conversaciones largas con garantías.
- Fecha de creación: el repositorio figura creado el 2026-11-30, dato que conviene verificar por si se trata de un error de metadatos.

## Enlaces

- Repositorio Hugging Face (cuantización i1): https://huggingface.co/mradermacher/PITA-Qwen3.8-27B-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/PITA-Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/JohnWang10086/PITA-Qwen3.8-27B
- Página de descargas del autor: https://hf.tst.eu/model#PITA-Qwen3.8-27B-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Comparativa de calidad de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
