# dineth9d/qwen2.5-1.5b-earnings-risk-extractor

## Resumen

El modelo `dineth9d/qwen2.5-1.5b-earnings-risk-extractor` es un adaptador LoRA (PEFT) entrenado sobre `Qwen/Qwen2.5-1.5B-Instruct` para extraer registros estructurados de riesgos a partir de comentarios de directivos en llamadas de resultados y secciones MD&A. Su salida es un objeto JSON con una lista de riesgos categorizados, severidad, horizonte temporal y una cita textual de evidencia extraída del pasaje.

Lo desarrolla el usuario de Hugging Face `dineth9d` y está orientado a un caso de uso muy concreto: información financiera estructurada en inglés. La relevancia radica en que demuestra un flujo de trabajo completo de ajuste fino con QLoRA sobre una GPU de consumo (Colab T4) y un conjunto de datos etiquetado por un modelo profesor, lo que lo convierte en un ejemplo reproducible de extracción de información con salida restringida por esquema.

Con tan solo 1,5 mil millones de parámetros en el modelo base, su interés no es el rendimiento generalista, sino la especialización en una tarea de extracción con taxonomía cerrada de 10 categorías y evidencia anclada al texto fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), adaptador LoRA sobre Qwen2.5-1.5B-Instruct |
| Parametros totales | 1,5B en el modelo base; adaptador LoRA con r=16, alpha=32 sobre proyecciones de atención y MLP |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens durante el entrenamiento; el modelo base Qwen2.5-1.5B-Instruct soporta 32 768 tokens nativos |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4 con doble cuantización y cómputo fp16; los pesos del adaptador se publican en safetensors |
| Idiomas soportados | Inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el modelo base Qwen/Qwen2.5-1.5B-Instruct |
| Tamano del repo | 3,1 GB |
| Libreria | peft |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante QLoRA de `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de la familia Qwen2. El adaptador LoRA utiliza r=16, alpha=32 y dropout de 0,05, aplicado a todas las proyecciones de atención y MLP. El entrenamiento se realizó con cuantización 4-bit NF4 con doble cuantización y cómputo en fp16, usando el optimizador `paged_adamw_8bit` con learning rate 2e-4, programación coseno y un 3 % de pasos de calentamiento.

La configuración de entrenamiento incluye 3 épocas, tamaño de lote efectivo de 16 y longitud máxima de secuencia de 1024 tokens. La pérdida se calcula únicamente sobre los tokens de completación, enmascarando los tokens del prompt con -100. El conjunto de datos consta de 83 ejemplos de entrenamiento, 10 de validación y 11 de prueba, etiquetados por el modelo profesor `openai/gpt-oss-120b` a lo largo de 11 sectores. Todo el entrenamiento se ejecutó en una única GPU Colab T4.

## Capacidades

- Extracción de información estructurada en formato JSON a partir de texto financiero en inglés.
- Clasificación de riesgos en una taxonomía cerrada de 10 categorías: SUPPLY_CHAIN, DEMAND, COMPETITION, REGULATORY, FX_MACRO, LIQUIDITY, TALENT, TECHNOLOGY, CYBER_SECURITY y LEGAL_LITIGATION.
- Asignación de severidad (high, medium, low) y horizonte temporal (near_term, medium_term, long_term) a cada riesgo.
- Extracción de citas textuales de evidencia (`evidence_span`) copiadas literalmente del pasaje de entrada.
- Estimación de un tono de riesgo global (`overall_risk_tone`: elevated, moderate, contained).
- Generación de texto y razonamiento generales heredados del modelo base Qwen2.5-1.5B-Instruct.
- No dispone de visión, audio, tool calling específico ni modo de razonamiento extendido documentado.

## Casos de uso

- Extracción automatizada de registros de riesgo en llamadas de resultados: el modelo recibe un pasaje de comentarios de directivos junto con el sector y devuelve un JSON con los riesgos identificados, su severidad y la cita textual que los respalda, lo que permite alimentar bases de datos de riesgo sin revisión manual previa.
- Análisis comparativo de riesgos entre empresas: al procesar pasajes de distintas compañías con la misma taxonomía cerrada de 10 categorías, se pueden agregar y comparar perfiles de riesgo sectoriales de forma homogénea.
- Monitorización de cambios en el discurso de gestión: ejecutando el modelo sobre transcripciones trimestrales sucesivas se pueden detectar variaciones en el tono de riesgo global (`elevated`, `moderate`, `contained`) y en la severidad asignada a cada categoría.
- Construcción de conjuntos de datos etiquetados para investigación financiera: la salida estructurada con evidencia textual permite generar anotaciones verificables sobre riesgos divulgados, útiles para entrenar o evaluar otros modelos de extracción.
- Integración en pipelines de análisis documental: el formato JSON de salida encaja en flujos de procesamiento que requieren campos tipados (categoría, severidad, horizonte) y una referencia textual para auditoría posterior.
- Prototipado de asistentes de análisis financiero: al ejecutarse en una GPU de consumo (fue entrenado en una T4), el modelo sirve para validar rápidamente ideas de producto basadas en extracción de riesgos antes de escalar a modelos mayores.
- Verificación de evidencia en revisión de documentos: la restricción de que `evidence_span` se copie literalmente del pasaje facilita la comprobación humana de cada riesgo extraído contra el texto original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA se carga sobre el modelo base Qwen2.5-1.5B-Instruct. En fp16 el modelo base ocupa aproximadamente 3 GB de VRAM; en cuantización 4-bit (NF4) se reduce a alrededor de 1 GB, más el adaptador y la caché KV.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; una GPU de 8 GB como la RTX 3070/4060 es suficiente para inferencia en fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 3070 o superiores, y en una Colab T4 (la misma que se usó para entrenar).
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; para despliegue en producción se puede fusionar el adaptador con el modelo base y servir con vLLM, TGI o llama.cpp tras conversión a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dineth9d/qwen2.5-1.5b-earnings-risk-extractor | 1,5B (base) + LoRA | 1024 en entrenamiento; 32 768 en base | Extracción de riesgos financieros en JSON | no disponible | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32 768 | Instrucciones generales | Apache 2.0 (según el modelo base) | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32 768 | Instrucciones generales | Apache 2.0 (según el modelo base) | Hugging Face |

La comparativa directa con otros extractores financieros especializados no está disponible en la información proporcionada. Frente al modelo base, este adaptador añade una taxonomía cerrada y un formato de salida JSON estricto, a costa de un dominio muy restringido y un conjunto de entrenamiento pequeño.

## Limitaciones y advertencias

- Entrenado sobre pasajes sintéticos generados por un modelo profesor (`openai/gpt-oss-120b`), no sobre documentos reales de la SEC; hereda el estilo y los puntos ciegos del profesor.
- No ha sido validado frente a documentos SEC reales, por lo que su fiabilidad en filings auténticos es incierta.
- Las citas de evidencia (`evidence_span`) están ancladas por construcción, pero deben verificarse contra la fuente antes de cualquier uso posterior.
- El conjunto de datos es muy pequeño (83 ejemplos de entrenamiento, 11 de prueba), lo que limita la generalización y aumenta el riesgo de sobreajuste.
- Solo soporta inglés.
- La licencia no está especificada en la información disponible, lo que impide confirmar si se permite uso comercial.
- El modelo debe usarse con el prompt de sistema exacto con el que fue entrenado; desviarse de él puede degradar la calidad de la salida.
- No es asesoramiento de inversión; la salida debe tratarse como un borrador sujeto a revisión humana.
- Riesgo de alucinación inherente a los modelos de lenguaje, aunque mitigado parcialmente por la restricción de taxonomía cerrada y la exigencia de cita textual.

## Enlaces

- Hugging Face: https://huggingface.co/dineth9d/qwen2.5-1.5b-earnings-risk-extractor
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
