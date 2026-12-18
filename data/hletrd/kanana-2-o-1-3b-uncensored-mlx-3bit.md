# hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit

## Resumen

kanana-2-o-1.3b-Uncensored-MLX-3bit es una cuantización en 3 bits (formato MLX, `group_size=64`) del modelo hletrd/kanana-2-o-1.3b-Uncensored, una variante "uncensored" de la familia Kanana 2 de 1.3B parámetros orientada a generación de texto conversacional en coreano e inglés. El modelo está pensado para ejecutarse en Apple Silicon mediante `mlx-lm >= 0.31.3`, con un tamaño de repositorio de 0.8 GB y pesos en safetensors cuantizados.

La relevancia de esta ficha radica en que ofrece una versión extremadamente compacta (0.84 GB) de un modelo bilingüe ko/en, apta para entornos con memoria muy limitada. No obstante, la propia model card advierte de que la cuantización a 3 bits está por debajo de 4.5 bits por peso (bpw) y que la degradación de precisión es sustancial frente a las variantes de 8, 6 y 4 bits del mismo autor.

La arquitectura subyacente corresponde a un transformer de tipo step3p5 según los tags del repositorio, con `embed_tokens` y `lm_head` mantenidos en 8 bits y los codificadores de visión y audio eliminados en esta build (el modelo es solo texto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tag `step3p5`), solo texto |
| Parametros totales | 1.3B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 3-bit, `group_size=64`; `embed_tokens` y `lm_head` en 8-bit |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | kanana-open-license (licencia "other") |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 0.8 GB (build de 0.84 GB) |
| Libreria | mlx / mlx-lm >= 0.31.3 |
| Modelo base | hletrd/kanana-2-o-1.3b-Uncensored |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es una cuantización de un modelo base de 1.3B parámetros identificado con el tag `step3p5`, lo que sugiere una arquitectura transformer de la familia Step 3.5 adaptada o destilada bajo el nombre Kanana 2. La build MLX 3-bit aplica cuantización de grupo con `group_size=64` a los pesos lineales, manteniendo `embed_tokens` y `lm_head` en 8 bits para preservar la fidelidad en la proyección de vocabulario. Los codificadores de visión y audio presentes en el modelo original han sido omitidos, de modo que esta versión es estrictamente de texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento. El sufijo "Uncensored" indica que el modelo base ha sido modificado para retirar o reducir los mecanismos de rechazo y filtrado de contenido, pero no se documenta el procedimiento concreto de esa modificación. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento y respuesta a preguntas generales (la model card incluye un ejemplo de pregunta factual sobre la capital de Corea del Sur).
- Capacidad multilingüe limitada a ko y en.
- Comportamiento "uncensored": el modelo base ha sido modificado para reducir rechazos, lo que amplía el rango de respuestas generadas.
- No soporta visión ni audio en esta build (codificadores omitidos).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido ("thinking mode").
- No se documenta soporte explícito de agentes o razonamiento multi-paso.

## Casos de uso

- **Generación de texto en dispositivos Apple Silicon con memoria limitada**: el modelo ocupa 0.84 GB en disco y puede cargarse con `mlx-lm` en Macs con poca RAM unificada, permitiendo inferencia local de un modelo bilingüe ko/en sin depender de la nube.
- **Prototipado rápido de chatbots conversacionales ko/en**: gracias a su tamaño reducido y a su naturaleza conversacional, sirve para validar pipelines de diálogo multi-turno en fase de desarrollo antes de escalar a modelos mayores.
- **Aplicaciones educativas o de demostración en coreano**: el modelo responde preguntas factuales sencillas (como el ejemplo de la capital de Corea del Sur) y puede integrarse en demos interactivas para usuarios coreanohablantes.
- **Investigación sobre cuantización extrema**: la propia model card publica métricas de KL y top-1 frente a BF16 para builds de 8, 6, 4 y 3 bits, lo que convierte a esta build en un caso de estudio útil para analizar el impacto de la cuantización por debajo de 4.5 bpw.
- **Evaluación de modelos "uncensored"**: investigadores interesados en medir el efecto de retirar mecanismos de rechazo pueden usar esta build como referencia compacta y ejecutable localmente.
- **Generación de texto offline en entornos sin GPU dedicada**: al ejecutarse sobre MLX en Apple Silicon, permite desplegar generación de texto en portátiles Mac sin necesidad de CUDA ni de hardware de servidor.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización (KL divergence y top-1 accuracy) medidas en `mlx-lm 0.31.3` frente a MLX BF16, sobre WikiText-2 (80x512), Chat (33x512) y un conjunto bilingüe Held-out (39x512).

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL | Ans |
|---|---:|---|---|---|---:|---:|
| MLX 8-bit | 1.55 GB | 0.002152 / 97.51% | 0.001334 / 98.17% | 0.001827 / 97.69% | 0.001771 | 6/7 |
| MLX 6-bit | 1.27 GB | 0.005247 / 95.83% | 0.004215 / 96.86% | 0.005333 / 96.11% | 0.004932 | 6/7 |
| MLX 4-bit | 0.98 GB | 0.042427 / 88.96% | 0.039666 / 90.67% | 0.052364 / 88.43% | 0.044819 | 6/7 |
| MLX 3-bit | 0.84 GB | 0.229463 / 75.38% | 0.226546 / 77.77% | 0.296489 / 74.37% | 0.250833 | 7/7 |

La build de 3 bits muestra una divergencia KL media de 0.250833, aproximadamente 5,6 veces superior a la de 4 bits y más de 140 veces superior a la de 8 bits, con una caída de top-1 de en torno a 22 puntos porcentuales respecto a BF16. La model card marca explícitamente las builds de 4 y 3 bits como "below 4.5 bpw; intended for memory-limited setups". No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM/RAM estimada para inferencia**: aproximadamente 0.84 GB de pesos en disco; con overhead de runtime de `mlx-lm`, el consumo en memoria unificada se sitúa en torno a 1-1.5 GB, aunque no se documenta una cifra oficial.
- **GPU recomendadas**: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No es compatible con CUDA ni con GPUs NVIDIA.
- **Cabe en consumer GPU**: sí, en cualquier Mac con Apple Silicon, incluidos modelos con 8 GB de memoria unificada.
- **Opciones de despliegue**: `mlx-lm >= 0.31.3` (comando `python -m mlx_lm generate`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-Uncensored-MLX-3bit | 1.3B | no disponible | kanana-open-license | MLX (Apple Silicon) | Build de 0.84 GB, solo texto, ko/en |
| kanana-2-o-1.3b-Uncensored-MLX-4bit | 1.3B | no disponible | kanana-open-license | MLX | 0.98 GB, mejor fidelidad (Mean KL 0.044819) |
| kanana-2-o-1.3b-Uncensored-MLX-8-bit | 1.3B | no disponible | kanana-open-license | MLX | 1.55 GB, fidelidad casi BF16 (Mean KL 0.001771) |
| hletrd/kanana-2-o-1.3b-Uncensored | 1.3B | no disponible | kanana-open-license | Hugging Face | Modelo base sin cuantizar |

No se dispone de información sobre modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- **Degradación severa por cuantización**: la build de 3 bits presenta una Mean KL de 0.250833 y un top-1 de 74-78%, muy inferior a las builds de 4, 6 y 8 bits; la propia model card la recomienda solo para entornos con memoria limitada.
- **Sesgos conocidos**: no documentados, pero el sufijo "Uncensored" implica la retirada de mecanismos de rechazo, lo que puede facilitar la generación de contenido sensible o inapropiado.
- **Riesgo de alucinación**: no se documenta; en un modelo de 1.3B cuantizado a 3 bits, el riesgo de respuestas factualmente incorrectas es previsiblemente alto.
- **Limitaciones de idioma**: solo coreano e inglés; no hay soporte documentado de español ni de otros idiomas.
- **Restricciones de licencia**: la licencia kanana-open-license es de tipo "other"; deben revisarse los términos de `LICENSE`, `AIHUB_DATASETS.md` y `NOTICE` antes de cualquier uso comercial.
- **Sin visión ni audio**: los codificadores correspondientes fueron omitidos en esta build.
- **Compatibilidad restringida**: requiere `mlx-lm >= 0.31.3` y hardware Apple Silicon; no es desplegable en infraestructura CUDA sin conversión previa.
- **Recuento de parámetros sin verificar**: el tamaño de 1.3B proviene del nombre del modelo y no de un recuento verificado.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit
- Modelo base: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored
- Build MLX 8-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit
- Build MLX 6-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit
- Build MLX 4-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit
- Benchmarks: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit/blob/main/BENCHMARKS.md
- Precisión por tamaño: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit/blob/main/LICENSE
- Datasets AIHUB: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit/blob/main/AIHUB_DATASETS.md
- Aviso legal: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit/blob/main/NOTICE
