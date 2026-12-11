# mradermacher/ProtScribe-SoT-RL-GGUF

## Resumen

ProtScribe-SoT-RL-GGUF es una colección de cuantizaciones en formato GGUF del modelo ProtScribe-SoT-RL, publicado por el usuario mradermacher a partir de los pesos originales de Hanlard. Se trata de una conversión estática de pesos (no de un modelo entrenado desde cero) orientada a facilitar la inferencia local de un modelo de aproximadamente 9.019 millones de parámetros, probablemente vinculado al dominio de proteínas y biología computacional por el prefijo "Prot" del nombre, aunque la model card no lo confirma explícitamente.

El modelo base ProtScribe-SoT-RL parece haber sido ajustado con técnicas de reinforcement learning (indicado por el sufijo "RL" y "SoT", posiblemente "scratchpad of thought"), partiendo de una arquitectura transformer de unos 9.000 millones de parámetros. La model card del repositorio GGUF es extremadamente escueta y se limita a listar los tipos de cuantización generados, sin aportar información sobre arquitectura, entrenamiento, idiomas o licencia.

La relevancia de esta publicación radica en que permite ejecutar el modelo en hardware de consumo mediante cuantizaciones de 2 a 8 bits, con un rango de tamaños que va desde Q2_K hasta Q8_0, además de una versión sin cuantizar en F16. El repositorio ocupa 32,4 GB en total, lo que refleja la suma de todas las variantes incluidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferida por el tamaño y el formato; no confirmada en la model card) |
| Parametros totales | 9.019.339.264 (aprox. 9,02 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (generado con convert_type: hf, quantize_version: 2, output_tensor_quantised: 1) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base ProtScribe-SoT-RL. Por el número de parámetros (9.019 millones) y el formato de conversión (convert_type: hf, es decir, conversión desde pesos Hugging Face), se trata con alta probabilidad de un transformer decoder-only de escala media, similar en tamaño a modelos de 8-9B. No hay datos sobre número de capas, dimensión oculta, número de cabezas de atención ni tipo de atención (full, sliding window, etc.).

Respecto al entrenamiento, el nombre del modelo sugiere un ajuste mediante reinforcement learning ("RL") sobre un modelo previo denominado "ProtScribe" con una variante "SoT" (posiblemente "Scratchpad of Thought" o "Statement of Task"). No se especifican en la información disponible los datos de preentrenamiento, el número de tokens, la composición del dataset, ni si hubo fases de SFT, RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La model card del repositorio GGUF no incluye ninguna de estas informaciones.

## Capacidades

- Generación de texto conversacional: el tag "conversational" del repositorio indica que el modelo está orientado a diálogo multi-turno.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede servirse mediante APIs compatibles con el formato de Hugging Face.
- Posible especialización en proteínas: el prefijo "Prot" del nombre apunta a un dominio de biología computacional, aunque no se confirma en la documentación.
- Razonamiento con "SoT": el sufijo sugiere un modo de razonamiento estructurado o scratchpad, no verificado.
- Tool calling / function calling: no disponible.
- Capacidades de agente y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Inferencia local de un modelo de 9B en hardware de consumo: gracias a las cuantizaciones Q4_K_M y Q5_K_M, el modelo puede ejecutarse en GPUs con 8-12 GB de VRAM mediante llama.cpp u Ollama, lo que facilita experimentación sin infraestructura de datacenter.
- Despliegue en servidores con vLLM o TGI: las variantes F16 y Q8_0 permiten servir el modelo con throughput alto en GPUs A100 o H100 para aplicaciones conversacionales.
- Prototipado de asistentes conversacionales: el tag "conversational" y la compatibilidad con endpoints permiten integrar el modelo en chatbots de prueba con contexto multi-turno, aunque se desconoce la ventana de contexto real.
- Investigación en biología computacional (si se confirma la especialización): el nombre sugiere aplicaciones en anotación o generación de secuencias proteicas, pero no hay documentación que lo respalde.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 12 variantes de cuantización, lo que permite medir el impacto de la compresión en calidad y latencia sobre un mismo modelo base.
- Fine-tuning posterior sobre GGUF: mediante técnicas como LoRA sobre modelos cuantizados (por ejemplo, con llama.cpp), se podría adaptar el modelo a dominios específicos partiendo de las variantes Q4_K_M o Q5_K_M.
- Experimentación con RLHF/RL: si el modelo base incorpora ajuste por refuerzo, puede servir como caso de estudio para comparar comportamientos antes y después del RL, siempre que se disponga del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (9,02B parámetros):
  - F16: ~18 GB
  - Q8_0: ~9,6 GB
  - Q6_K: ~7,4 GB
  - Q5_K_M: ~6,4 GB
  - Q4_K_M: ~5,5 GB
  - Q3_K_M: ~4,4 GB
  - Q2_K: ~3,3 GB
  (estimaciones basadas en el número de parámetros; no confirmadas por el autor)
- GPU recomendadas: A100 40GB o H100 para F16/Q8_0 con contexto largo; RTX 4090 (24 GB) para F16 en contexto corto o Q8_0 con holgura; RTX 3090/4080 (16-24 GB) para Q6_K y Q5_K_M.
- Cabe en GPU de consumo: sí, desde Q4_K_M en adelante en GPUs de 8 GB (RTX 3060 Ti, RTX 4060), y Q2_K en GPUs de 4-6 GB con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLL y TGI para variantes F16/Q8_0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica modelos comparables de la misma categoría ni ofrece datos de rendimiento que permitan establecer una comparación rigurosa con alternativas de tamaño similar (por ejemplo, Llama 3.1 8B, Mistral 7B o Qwen2.5 7B), ya que se desconoce la licencia, el contexto y las capacidades reales del modelo.

## Limitaciones y advertencias

- Información documental mínima: la model card no especifica arquitectura, contexto, idiomas, licencia ni datos de entrenamiento, lo que impide evaluar su idoneidad para producción.
- Licencia desconocida: al no indicarse la licencia, no se puede garantizar el uso comercial; es imprescindible contactar con el autor original (Hanlard) antes de cualquier despliegue comercial.
- Riesgo de alucinación: sin benchmarks ni documentación sobre alineamiento, se desconoce la tasa de alucinación y la fiabilidad factual del modelo.
- Sesgos: no disponibles; al no documentarse la composición del dataset, no se pueden evaluar sesgos de género, idioma o dominio.
- Contexto e idiomas desconocidos: no se puede garantizar el soporte multilingüe ni la longitud de contexto, lo que limita su uso en tareas de contexto largo.
- Cuantizaciones agresivas: Q2_K y Q3_K_S pueden degradar notablemente la calidad; se recomienda validar Q4_K_M o superior antes de usar variantes más comprimidas.
- Especialización incierta: la posible orientación a proteínas no está confirmada; usar el modelo en dominios biomédicos sin validación previa es arriesgado.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de que la comunidad haya validado su comportamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ProtScribe-SoT-RL-GGUF
- Modelo original: https://huggingface.co/Hanlard/ProtScribe-SoT-RL
