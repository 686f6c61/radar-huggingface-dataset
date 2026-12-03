# BranchingNLP/Grace-G1-1B-A0.6B

## Resumen

Grace-G1-1B-A0.6B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por BranchingNLP, un proyecto de investigación centrado en modelos de lenguaje pequeños. Se trata de un modelo **base** (no ajustado a instrucciones), bilingüe italiano-inglés, entrenado desde cero. Cuenta con 1.000 millones de parámetros totales y 585 millones activos por token, distribuidos en 4 expertos con enrutamiento top-2.

La arquitectura combina capas de atención con Gated DeltaNet en un esquema recurrente GGGA (3 capas Gated DeltaNet por cada capa de atención), lo que reduce el coste computacional del mecanismo de atención en secuencias largas. El modelo se construyó mediante la técnica Branch-Train-MiX: se parte de una base densa (Grace-350M), se entrenan cuatro ramas especializadas por dominio (italiano, inglés, código y matemáticas) y posteriormente se combinan sus FFN como expertos, con un breve ajuste de los routers.

Su relevancia radica en explorar arquitecturas híbridas eficientes (atención lineal + MoE) a escala reducida, con contexto de 16.000 tokens y licencia Apache 2.0, lo que facilita su uso en investigación y experimentación. Al ser un modelo base, no está pensado para uso conversacional directo; el autor publica una variante Instruct separada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet y MoE (esquema GGGA: 3 capas Gated DeltaNet por 1 de atención) |
| Parametros totales | 1.000.108.464 (1,00B) |
| Parametros activos | 585M por token (4 expertos, top-2) |
| Longitud de contexto | 16.000 tokens (RoPE θ = 500.000) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Italiano (it) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo consta de 24 capas con una dimensión de modelo (d_model) de 1024. La atención usa 16 cabezas de consulta y 4 de clave-valor (GQA) con RoPE de θ = 500.000. Las capas Gated DeltaNet emplean 12 cabezas con K = 64 y V = 128. La FFN contiene 4 expertos SwiGLU con d_ff = 2816 y un router top-2. El vocabulario es de 32.768 tokens con un tokenizer bilingüe italiano-inglés.

El entrenamiento siguió el paradigma Branch-Train-MiX en tres fases: (1) una base densa Grace-350M de 377M parámetros con Gated DeltaNet y optimizador Muon, con contexto extendido a 16k tokens; (2) entrenamiento de cuatro copias del modelo, cada una especializada en un dominio (italiano, inglés, código y matemáticas); (3) combinación MiX, donde los FFN de cada rama se convierten en los cuatro expertos de cada bloque, las demás matrices se promedian y se realiza un breve fine-tuning de los routers con pérdida de balanceo y z-loss. El número total de tokens de entrenamiento no está disponible en la información proporcionada.

## Capacidades

- Generación de texto en italiano e inglés (modelo base, sin ajuste a instrucciones).
- Razonamiento y conocimiento general derivado de los dominios de entrenamiento.
- Generación de código y matemáticas gracias a las ramas especializadas integradas como expertos.
- Capacidad multilingüe limitada a italiano e inglés.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking).
- Al ser un modelo base, requiere prompting de continuación de texto o ajuste posterior para tareas conversacionales.

## Casos de uso

- Investigación en arquitecturas híbridas: sirve como banco de pruebas para estudiar el comportamiento de Gated DeltaNet combinado con MoE en modelos de escala pequeña, comparando eficiencia y calidad frente a transformers densos.
- Generación de texto en italiano: útil para tareas de continuación y redacción en italiano, aprovechando la rama especializada en ese dominio.
- Experimentación con Branch-Train-MiX: permite reproducir y analizar el efecto de combinar ramas especializadas por dominio en un único modelo MoE.
- Fine-tuning para tareas concretas: al ser base y con licencia Apache 2.0, puede ajustarse para clasificación, extracción o generación específica en italiano o inglés.
- Generación asistida de código en entornos de investigación: la rama de código integrada como experto permite experimentar con generación de código a bajo coste computacional.
- Despliegue en hardware limitado: con 585M parámetros activos, es adecuado para prototipos en GPU de consumo, aunque no se dispone de datos de cuantización ni de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 1,00B parámetros en safetensors, los pesos ocupan aproximadamente 4 GB en el repositorio, por lo que en fp16 requeriría alrededor de 2 GB de pesos más overhead.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: probable en GPUs con 8 GB o más de VRAM, aunque no está confirmado por el autor.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la librería indicada es safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Grace-G1-1B-A0.6B | 1,00B totales / 585M activos | 16k | Apache 2.0 | it, en | Hugging Face |
| Grace-350M (base densa del mismo autor) | 377M | 16k | no disponible | it, en | Hugging Face |
| Grace-G1-1B-A0.6B-Instruct (variante conversacional) | 1,00B totales / 585M activos | 16k | Apache 2.0 | it, en | Hugging Face |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de investigación pequeño; el autor advierte explícitamente de que no debe usarse para información que requiera exactitud sin verificación.
- Riesgo de alucinación inherente a un modelo base de 1B parámetros entrenado con datos limitados.
- Al ser un modelo base, no sigue instrucciones de forma fiable; para uso conversacional debe emplearse la variante Instruct.
- Cobertura lingüística restringida a italiano e inglés; no se garantiza un comportamiento correcto en otros idiomas.
- No se documentan sesgos conocidos ni evaluación de seguridad.
- No se dispone de información sobre cuantizaciones oficiales ni sobre el número de tokens de entrenamiento, lo que dificulta estimar su calidad relativa.
- La licencia Apache 2.0 permite uso comercial, pero la falta de benchmarks y de evaluación de sesgos hace recomendable una validación previa en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BranchingNLP/Grace-G1-1B-A0.6B
- Variante Instruct: https://huggingface.co/BranchingNLP/Grace-G1-1B-A0.6B-Instruct
- Organización BranchingNLP: https://huggingface.co/BranchingNLP
