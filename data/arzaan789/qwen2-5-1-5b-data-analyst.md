# arzaan789/qwen2.5-1.5b-data-analyst

## Resumen
`arzaan789/qwen2.5-1.5b-data-analyst` es un ajuste fino (fine-tune) LoRA del modelo Qwen/Qwen2.5-1.5B de Alibaba, orientado a tareas de análisis de datos: generación de consultas SQL, código de Pandas e interpretaciones breves de resultados tabulares. Lo publica el usuario arzaan789 en Hugging Face dentro de una serie de fine-tunes piloto entrenados con LoRA sobre un Apple M2 de 8 GB de memoria unificada.

Se trata de un modelo decoder-only de 1.500 millones de parámetros derivado de Qwen2.5, con los adaptadores LoRA (rank 16) fusionados en los pesos originales y una cuantización GGUF Q4_K_M incluida en el mismo repositorio. El objetivo declarado es ofrecer un modelo ejecutable en local (Apple Silicon, Ollama, llama.cpp) para tareas de análisis de datos, no un release optimizado para benchmarks.

Su relevancia es limitada y práctica: ofrece una alternativa de muy baja huella de memoria para prototipos de generación de SQL y Pandas sobre datos tabulares. El entrenamiento se realizó con datos sintéticos generados a partir de plantillas y el propio autor advierte que no hace ninguna afirmación ni afirmación de benchmarks, por lo que debe considerarse un experimento piloto y no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 1.543.714.304 (1,54 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Qwen2.5-1.5B soporta 32.768 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M incluido; pesos safetensors en precisión original |
| Idiomas soportados | No disponible (el modelo base Qwen2.5 es multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino del transformer decoder-only Qwen2.5 de 1,5 B de parámetros, de arquitectura densa (no MoE). El proceso de entrenamiento consistió en SFT con LoRA de rango 16 sobre un conjunto de datos sintéticos generado por plantillas y centrado en tres tareas: redacción de consultas SQL, generación de código Pandas e interpretación breve de resultados tabulares. Los adaptadores se fusionaron en los pesos originales, produciendo un modelo con los mismos 1.543.714.304 parámetros del base.

El autor indica que todo el ajuste se entrenó en un Apple M2 con 8 GB de memoria unificada y que el conjunto de datos es pequeño, sintético y generado con plantillas. Se trata de un fine-tune piloto, no de un modelo sintonizado para benchmarks: no se reporta número de tokens de entrenamiento, composición exacta del dataset, ni si hubo etapas de RLHF o DPO. La cuantización GGUF Q4_K_M se generó con llama.cpp.

## Capacidades
- Generación de texto en modo chat/conversacional, heredada de la configuración del modelo base Qwen2.5-1.5B.
- Generación de consultas SQL para análisis de datos: `SELECT`, agregaciones y filtros sobre esquemas tabulares.
- Generación de código Pandas para manipulación, agrupación y transformación de DataFrames.
- Interpretaciones breves de resultados tabulares en texto natural.
- Capacidad de ejecución local en Apple Silicon, llama.cpp y Ollama.
- Integración con endpoints compatibles (tag `endpoints_compatible`).
- Capacidades lengüísticas: determinadas por el modelo base Qwen2.5; la model card no documenta idiomas específicos.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso
- Generación de consultas SQL sobre esquemas conocidos: dada una tabla o vista descrita en el prompt, el modelo produce una consulta SQL básica. Es adecuado por el ajuste específico en SQL, aunque su fiabilidad está limitada por el entrenamiento sintético.
- Prototipado de análisis exploratorio con Pandas: generación de `groupby`, `merge`, filtros y agregaciones como punto de partida para el analista que revisa y corrige el código.
- Asistente local en portátiles Apple Silicon: ejecutable con Ollama (`ollama run hf.co/arzaan789/qwen2.5-1.5b-data-analyst`) o llama.cpp en un M2 de 8 GB, útil para entornos sin GPU dedicada.
- Generación de resúmenes breves de resultados tabulares: a partir de una tabla textual o un `head()` de un DataFrame, el modelo redacta una interpretación corta para informes preliminares.
- Automatización de la fase de reescritura de consultas: traducción de preguntas en lenguaje natural a SQL en pipelines internos donde el analista revisa la salida antes de ejecutar.
- Pipelines de CI/CD para pruebas de consultas: generación de SQL de ejemplo y su validación sintáctica en entornos de desarrollo con recursos limitados.
- Docencia y aprendizaje: el modelo es lo bastante pequeño para inspeccionar su comportamiento y entender el efecto de un SFT LoRA sobre un modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explícitamente en la model card que no hace ninguna afirmación de benchmark y que el modelo es un fine-tune piloto entrenado con datos sintéticos.

## Requisitos de hardware
- Pesos en precisión completa: 1,54 B parámetros en BF16/FP16 ≈ 3,1 GB de memoria; en safetensors el repositorio ocupa 4,1 GB por incluir también el GGUF.
- GGUF Q4_K_M: aproximadamente 1,0-1,1 GB de fichero; la inferencia requiere del orden de 1,5-2 GB de VRAM/RAM.
- Cabe holgadamente en GPUs de consumo (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090) y en un Apple M2 de 8 GB, en el que el autor entrenó el LoRA.
- Opciones de despliegue documentadas: Ollama (`ollama run hf.co/arzaan789/qwen2.5-1.5b-data-analyst`) y llama.cpp (`./llama-cli -m model-q4_k_m.gguf -n 128 -p ...`), con tag `endpoints_compatible`.
- vLLM y TGI no se documentan en la model card, pero son compatibles con el formato safetensors del modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| arzaan789/qwen2.5-1.5b-data-analyst | 1,54 B | No disponible (base: 32K) | Apache 2.0 | Fine-tune LoRA en SQL/Pandas con datos sintéticos; sin benchmarks |
| Qwen/Qwen2.5-1.5B (base) | 1,54 B | 32.768 tokens | Apache 2.0 | Modelo base multilingüe con benchmark público; no especializado en SQL |
| Qwen/Qwen2.5-Coder-1.5B | 1,54 B | 32.768 tokens | Apache 2.0 | Especializado en código; sin foco específico en análisis de datos |

## Limitaciones y advertencias
- Entrenamiento con datos sintéticos generados por plantillas: el comportamiento fuera de esos patrones puede degradarse; el autor lo califica de piloto.
- Riesgo de alucinación: el modelo puede inventar nombres de columna, tablas o sintaxis SQL incorrecta; validar siempre las consultas antes de ejecutarlas.
- Sin resultados de benchmarks: no hay evidencia cuantitativa de calidad frente al modelo base ni a alternativas.
- Idiomas soportados: no documentados; hereda el comportamiento multilingüe del base, pero el ajuste se centró en tareas técnicas.
- El repositorio declara 0 descargas y 0 likes en el momento de revisar los metadatos; no hay evidencia de uso en producción.
- Licencia Apache 2.0: permite uso comercial y modificación, con los requisitos estándar de atribución y conservación del aviso de licencia.
- La longitud de contexto del fine-tune no está documentada; se asume la del modelo base (32.768 tokens) pero debe verificarse en tiempo de ejecución.

## Enlaces
- Hugging Face: https://huggingface.co/arzaan789/qwen2.5-1.5b-data-analyst
- Modelo base Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
