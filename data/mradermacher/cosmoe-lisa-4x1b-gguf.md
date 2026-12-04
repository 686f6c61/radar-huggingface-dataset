# mradermacher/CosMoE-Lisa-4x1b-GGUF

## Resumen

CosMoE-Lisa-4x1b es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado originalmente por el usuario Lambent y publicado en Hugging Face bajo licencia Apache 2.0. La versión aquí descrita es una cuantización GGUF estática realizada por mradermacher, pensada para facilitar su ejecución en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo cuenta con aproximadamente 5.365 millones de parámetros totales (5,36 mil millones), distribuidos en una arquitectura de 4 expertos de aproximadamente 1.000 millones de parámetros cada uno, de ahí la denominación "4x1b".

El modelo está entrenado únicamente en inglés y se distribuye con la etiqueta `generated_from_trainer`, lo que indica que deriva de un proceso de ajuste fino supervisado sobre una base previa. La relevancia de esta ficha radica en que ofrece una alternativa compacta y de licencia permisiva para experimentación local, aunque la información pública disponible sobre su arquitectura interna, datos de entrenamiento y rendimiento es muy limitada.

Esta cuantización concreta incluye un espectro amplio de niveles de cuantización (desde Q2_K hasta f16), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria en función del hardware disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), 4 expertos de ~1b; transformer (detalles internos no disponibles) |
| Parámetros totales | 5.365.860.352 (5,36 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos con 4 expertos de aproximadamente 1.000 millones de parámetros cada uno, sumando un total de 5,36 mil millones de parámetros. La información pública no detalla el número de parámetros activos por token, la estrategia de enrutamiento (top-k), ni la dimensión de las capas ocultas o el número de capas. La etiqueta `generated_from_trainer` sugiere que el modelo ha pasado por un proceso de entrenamiento supervisado (SFT) sobre una base previa, pero no se especifica si hubo etapas de RLHF, DPO u otras técnicas de alineación.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni innovaciones técnicas específicas (como decodificación especulativa o atención lineal). El modelo base original (Lambent/CosMoE-Lisa-4x1b) no aporta en su model card datos adicionales sobre estos aspectos.

## Capacidades

- Generación de texto en inglés.
- Razonamiento básico y respuesta a instrucciones, derivado del ajuste fino supervisado.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No se ha documentado modo de razonamiento explícito (thinking mode), visión ni audio.
- No se dispone de información sobre capacidades de código o matemáticas específicas.

## Casos de uso

- Experimentación local en hardware de consumo: gracias a las cuantizaciones Q4_K_S y Q4_K_M (3,2-3,4 GB), el modelo puede ejecutarse en GPUs con 4-6 GB de VRAM, lo que lo hace adecuado para pruebas de concepto y desarrollo en portátiles.
- Prototipado de aplicaciones de chat en inglés: al ser un modelo de 5,36b con licencia Apache 2.0, sirve para validar pipelines de generación de texto antes de escalar a modelos mayores.
- Fine-tuning posterior sobre dominios específicos: su tamaño compacto y licencia permisiva permiten ajustarlo con LoRA en una sola GPU consumer para tareas de clasificación o generación acotada.
- Investigación sobre arquitecturas MoE: útil para estudiar el comportamiento de modelos con 4 expertos y comparar el rendimiento entre niveles de cuantización (Q2_K frente a Q8_0) en tareas controladas.
- Despliegue en entornos con recursos limitados: la versión Q3_K_S (2,4 GB) o Q2_K (2,1 GB) permite inferencia en CPU mediante llama.cpp para aplicaciones de baja latencia no crítica.
- Educación y demostraciones: adecuado para talleres y tutoriales sobre cuantización GGUF y despliegue con Ollama o llama.cpp, dado el amplio abanico de cuantizaciones disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~2,1 GB de pesos; ~2,5-3 GB de VRAM en total con contexto moderado.
  - Q4_K_M: ~3,4 GB de pesos; ~4-5 GB de VRAM en total.
  - Q8_0: ~5,8 GB de pesos; ~7-8 GB de VRAM en total.
  - f16: ~10,8 GB de pesos; ~12-13 GB de VRAM en total.
- GPU recomendadas: RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4090 (24 GB) para las cuantizaciones mayores; GPUs con 6-8 GB (RTX 3050, GTX 1660) para Q4_K_M o inferiores.
- Cabe en GPU consumer: sí, en todas las cuantizaciones hasta Q8_0 en GPUs de 8 GB o más; f16 requiere 12 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. No se recomienda vLLM ni TGI para esta cuantización concreta (orientadas a safetensors).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| CosMoE-Lisa-4x1b (esta ficha) | 5,36b (MoE 4x1b) | no disponible | Apache 2.0 | GGUF, safetensors | Hugging Face |
| Mistral-7B-v0.1 | 7,24b | 8k | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Qwen2.5-7B | 7,62b | 128k | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Phi-3-mini | 3,82b | 4k | MIT | safetensors, GGUF | Hugging Face |

La comparación es orientativa: no se dispone de datos de rendimiento del modelo CosMoE-Lisa-4x1b que permitan una confrontación cuantitativa con estas alternativas. Mistral-7B y Qwen2.5-7B son modelos densos con mayor número de parámetros y contextos documentados; Phi-3-mini es más pequeño y con licencia MIT. La principal ventaja de CosMoE-Lisa-4x1b es su naturaleza MoE con solo 5,36b totales y licencia Apache 2.0, aunque la falta de benchmarks impide valorar su calidad relativa.

## Limitaciones y advertencias

- Información pública muy limitada: no se documentan datos de entrenamiento, benchmarks ni arquitectura interna detallada, lo que dificulta evaluar su calidad real.
- Entrenado únicamente en inglés: no se recomienda su uso en castellano u otros idiomas sin un ajuste previo.
- Riesgo de alucinación: al no disponer de datos de alineación documentados (RLHF/DPO), el riesgo de generar contenido factualmente incorrecto es elevado.
- Sesgos conocidos: no documentados, pero al derivar de un dataset de entrenamiento no especificado, puede heredar sesgos de género, raza o ideológicos.
- Limitaciones de contexto: se desconoce la longitud máxima de contexto soportada, lo que impide garantizar su uso en tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor original no ofrece garantías ni soporte; conviene verificar la procedencia de los datos de entrenamiento.
- Cuantizaciones bajas (Q2_K, Q3_K_S) degradan notablemente la calidad; para producción se recomienda Q4_K_M o superior.
- Modelo con pocas descargas (30) y sin likes: no hay validación comunitaria significativa sobre su comportamiento en producción.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/mradermacher/CosMoE-Lisa-4x1b-GGUF
- Modelo base original: https://huggingface.co/Lambent/CosMoE-Lisa-4x1b
- Página de descargas del cuantizador: https://hf.tst.eu/model#CosMoE-Lisa-4x1b-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
