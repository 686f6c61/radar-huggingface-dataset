# agu18dec/final_olens_whitened

## Resumen

final_olens_whitened es una "lente" (OLens) de interpretabilidad de activaciones para el modelo Qwen/Qwen3.6-27B. No es un modelo de lenguaje autónomo, sino un adaptador entrenado que lee cualquier vector del flujo residual (residual stream) del modelo base en cualquiera de sus 64 capas y escribe en texto lo que ese vector codifica. Lo desarrolla el usuario agu18dec y se publica como material de investigación en interpretabilidad mecanicista.

El repositorio contiene la llamada "lens A", hermana de agu18dec/final_olens ("lens B"). Ambas comparten datos, arquitectura de lente, inyección, prompt y muestreador; la diferencia es que la lente A entrena su reconstructor (AR) y calcula su recompensa de RL en un espacio residual blanqueado (whitened) en lugar del espacio crudo. La lente A es la base del estudio de ablaciones agu18dec/olens-ablations.

El modelo base Qwen/Qwen3.6-27B se carga desde el Hub y no se incluye en el repositorio. Los pesos entrenables son LoRA de pequeño tamaño (117M para las lentes, 143M para el AR), más una base de blanqueado congelada de 6,7 GB en fp32. El repo ocupa 9,2 GB en total. La relevancia es de investigación: ofrece una herramienta para leer representaciones internas de un LLM de 27B y evaluar qué información semántica contienen en cada capa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente de lectura de activaciones sobre transformer Qwen3.6-27B; LoRA sobre el modelo base más cabeza de reconstrucción (AR) |
| Parametros totales | 117M entrenables por lente (LoRA); 142.947.328 en el AR (LoRA r16/α32 + LayerNorm→Linear); el modelo base de 27B no se incluye |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible para la lente; depende del modelo base Qwen3.6-27B |
| Tipos de cuantizacion | no disponible (pesos en safetensors; base de blanqueado en fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors por carpeta) + export.json con checkpoint origen y overrides de entrenamiento |
| Modelo base | Qwen/Qwen3.6-27B (revision 6a9e13bd6fc8f0983b9b99948120bc37f49c13e9) |
| Capas de lectura | 64 (bloques 0–63), vector residual de 5120 dimensiones |
| Tamano del repo | 9,2 GB |

## Arquitectura y entrenamiento

La lente opera sobre el flujo residual de Qwen3.6-27B. El vector residual en la capa L se define como la salida del bloque decodificador L (0–63), antes de la RMSNorm final; en output_hidden_states de HF corresponde a hidden_states[L+1] para L < 63. La inyección usa un token de ranura ㈜ en el prompt de la lente, cuya embedding de entrada se sustituye por 1000 · h/‖h‖, donde h es el vector a leer. El renderizado emplea la plantilla de chat con enable_thinking=False y el muestreo usa temperatura 1, top-p 1 y hasta 128 tokens nuevos.

El reconstructor (AR) traduce texto más capa a una dirección residual predicha y se entrena con pérdida 2(1 − cos) en el espacio blanqueado, con pérdida en held-out de 1,283. El AR corresponde a la ejecución ar.whiten.lr7e-5, rama de decaimiento decay171155, paso 205.386, con 994 tensores. La lente A se entrena con RL y se publican checkpoints en los pasos 150, 300 y 600; el paso 300 obtiene el mejor WorkspaceBench de esta lente. El blanqueado usa una base congelada por capa (μ, W) de 6,7 GB en fp32, que también se incluye porque el AR predice direcciones comparadas en esa base.

## Capacidades

- Lectura de activaciones: dado un vector residual de cualquier capa de Qwen3.6-27B, genera texto que describe lo que ese vector codifica.
- Muestreo múltiple: permite generar varias lecturas por vector (n=4), lo que eleva la puntuación de .657 a .758 en el paso 75 de RL.
- Prohibición de plantilla en decodificación (ban_template=True): evita que la lente escriba la plantilla de chat o devuelva lecturas vacías en posiciones de plantilla.
- Prefijo forzado (force_prefix="- "): obliga a que la lectura empiece por un guion de viñeta.
- Reconstructor AR: predice direcciones residuales a partir de texto y capa, usado como recompensa de RL.
- No es un modelo generativo de propósito general: no se documentan tool calling, agentes, visión, audio ni capacidades multilingües.

## Casos de uso

- Investigación en interpretabilidad mecanicista: leer qué representa un vector residual concreto en una capa concreta para estudiar cómo se forma una representación semántica a lo largo de las 64 capas del modelo base.
- Auditoría de representaciones internas: comprobar si una activación codifica sesgos, entidades o conceptos específicos antes de desplegar el modelo base en producción.
- Evaluación de métodos de lectura: usar WorkspaceBench y las ablaciones publicadas para comparar lentes blanqueadas frente a no blanqueadas y medir el efecto del número de lecturas por vector.
- Análisis de posiciones de plantilla: estudiar por qué la lente escribe la plantilla de chat en posiciones de formato y validar la corrección ban_template en decodificación.
- Depuración de comportamiento del modelo base: inspeccionar la representación del último token de una pregunta (por ejemplo, "Who wrote the opera Carmen?") en una capa intermedia para entender qué información recupera el modelo.
- Desarrollo de herramientas de lectura de activaciones: reutilizar olens.py y el AR como base para construir lectores de activaciones sobre otros modelos transformer.

## Benchmarks y rendimiento

| Checkpoint / configuración | WorkspaceBench (headline_23, 1 lectura por celda) | Parámetros entrenables |
|---|---|---|
| lens_rl_step600 | .657 | 117M (LoRA) |
| lens_rl_step300 | .678 [.663, .695] | 117M |
| lens_rl_step150 | .669 | 117M |
| inverter (solo supervisado, antes de RL) | .616 [.599, .633] | 117M |
| 4 lecturas por vector (medido en paso 75) | .758 | 117M |

| Comparación ban_template | Sin ban | Con ban | Lecturas degeneradas |
|---|---|---|---|
| Blanqueada, RL paso 300 | .678 | .684 | 4,7% → 0,3% |
| No blanqueada, RL paso 600 (final_olens) | .683 | .689 | 7,5% → 0,5% |

El juez es all-Opus, con 23 familias, 1 lectura por celda, IC ≈ ±.017 y 190.602 lecturas por lente, un tercio en posiciones de plantilla. En la comprobación end-to-end con 16 muestras por celda, las lecturas vacías pasan de 15/16 a 0/16 (blanqueada, capas 44 y 52) y de 9/16 y 7/16 a 0/16 (no blanqueada, capas 44 y 52); en la capa 60 el bucle assistant/<|im_start|> de la lente no blanqueada (610 tokens de plantilla en 16 muestras) desaparece con el ban.

## Requisitos de hardware

- Memoria GPU: aproximadamente 60 GB para cargar la lente junto con el modelo base de 27B.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU que sumen al menos 60 GB.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) con el modelo base de 27B cargado; requeriría cuantización del base, no documentada.
- Dependencias: torch 2.9.1, transformers 5.11.0, peft 0.19.1, safetensors y flash-linear-attention 0.5.1.
- Despliegue: el cargador propio olens.py; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros entrenables | Contexto | WorkspaceBench | Licencia |
|---|---|---|---|---|---|
| final_olens_whitened (lens A) | Lente de lectura de activaciones | 117M (LoRA) + AR 143M | no disponible | .678 (paso 300) / .684 con ban | no disponible |
| final_olens (lens B) | Lente de lectura de activaciones | 117M (LoRA) + AR 143M | no disponible | .683 (paso 600) / .689 con ban | no disponible |
| olens-ablations | Estudio de ablaciones | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe usarse para generación de texto, código, matemáticas ni tareas generativas de propósito general.
- Depende del modelo base Qwen/Qwen3.6-27B en una revisión concreta; cambios de revisión pueden invalidar las lecturas.
- En posiciones de plantilla de chat la lente puede escribir la plantilla, entrar en bucles o devolver lecturas vacías; se recomienda ban_template=True, que está desactivado por defecto.
- Incluso con el ban, al final de un turno las lecturas suelen ser texto genérico de cierre ("The user's inquiry has been addressed…") o una predicción del siguiente mensaje del usuario.
- La lente no blanqueada puede escribir  a partir de tokens ordinarios en aproximadamente el 1,4% de las muestras.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas soportados no disponibles; las lecturas de ejemplo están en inglés.
- Riesgo de alucinación en las lecturas: el texto generado es una interpretación del vector, no una etiqueta verificada.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/agu18dec/final_olens_whitened
- Lente hermana (lens B): https://huggingface.co/agu18dec/final_olens
- Estudio de ablaciones: https://huggingface.co/agu18dec/olens-ablations
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Cargador olens.py: incluido en el repositorio agu18dec/final_olens_whitened (descarga con huggingface-cli)
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
