# 00sapo/LeanQwen-35B-A3B-IQ3_S-GGUF

## Resumen

LeanQwen-35B-A3B-IQ3_S-GGUF es una cuantizacion hibrida en formato GGUF publicada por el usuario 00sapo, construida a partir de dos fuentes: el ajuste fino LeanQwen-35B-A3B de Headroom y los tensores del modelo base Qwen4-35B-A3B cuantizados a IQ3_S con imatrix por mradermacher. El modelo esta orientado a agentes de programacion locales y busca reducir el numero de tokens de razonamiento y de turnos de herramienta necesarios para resolver tareas de codigo.

La construccion es un transplante de tensores entre ficheros GGUF sin descompresion ni recuantizacion: la mayoria de los pesos de expertos enrutados usan IQ3_S, mientras que las proyecciones ajustadas por Headroom conservan Q8_0, y otros tensores mantienen su precision original (IQ4_NL, Q6_K, BF16 y F32). El nombre del fichero hace referencia a esta construccion hibrida, no a una cuantizacion uniforme IQ3_S. No se realizo entrenamiento adicional.

El modelo parte de una arquitectura Mixture-of-Experts de Qwen4 con 35B de parametros activos y 56.376.690.560 parametros totales segun los metadatos del Hub. Su relevancia radica en que permite ejecutar un agente de codigo ajustado con un presupuesto de memoria reducido en llama.cpp, con soporte de contexto largo y API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (Qwen4-35B-A3B) con atencion lineal y proyecciones de expertos compartidos |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | 35B (segun la denominacion del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | No especificada en la model card; la configuracion de ejemplo usa 128000 tokens |
| Tipos de cuantizacion | Hibrida: IQ3_S, Q8_0, IQ4_NL, Q6_K, BF16 y F32 segun tensor |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo deriva de Qwen4-35B-A3B, un transformer Mixture-of-Experts. Sobre esa base, Headroom aplico un ajuste fino con LoRA de rango 16 sobre las proyecciones de atencion, atencion lineal y expertos compartidos, dando lugar a LeanQwen, disenado para resolver tareas de agente de codigo con menos tokens de razonamiento y menos turnos de agente. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO.

La particularidad tecnica de esta publicacion es el transplante directo de tensores entre dos GGUF: las proyecciones ajustadas proceden de Headroom (IQ4_NL como fuente) y los tensores del modelo base de mradermacher (IQ3_S con imatrix). Al copiar los tensores sin descompresion ni recuantizacion, se conserva la precision original de cada grupo, lo que reduce el tamano del fichero sin degradar las proyecciones criticas del ajuste fino. El repositorio ocupa 29,1 GB.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento orientado a agentes de programacion mediante un presupuesto de razonamiento configurable (`--reasoning-budget` en llama.cpp).
- Uso de herramientas (tool calling) y flujos de agente multi-turno.
- Planificacion de llamadas independientes en paralelo y ejecucion por lotes (segun los prompts recomendados por el autor).
- Ejecucion local con llama.cpp mediante API compatible con OpenAI.
- Capacidades multilingues: no disponible (los idiomas no estan declarados).
- Sin capacidades de vision ni audio documentadas (el modelo se describe como "text-only").

## Casos de uso

- Agentes de codigo locales: el modelo se ejecuta con llama.cpp y un system prompt especifico que fomenta respuestas directas y un uso minimo de herramientas, reduciendo el consumo de tokens de razonamiento y los turnos necesarios para completar tareas.
- Asistentes de edicion de codigo en IDE o CLI: integrado a traves de la API compatible con OpenAI en `http://localhost:8080/v1`, permite conectarse a agentes como Pi mediante su mecanismo de extensiones.
- Pipelines de CI/CD con revision de codigo: el soporte de tool calling y el contexto de 128000 tokens en la configuracion de ejemplo permiten analizar diffs y ficheros completos en una sola pasada.
- Automatizacion de tareas de refactorizacion multi-archivo: el contexto largo y el razonamiento acotado por presupuesto reducen el numero de iteraciones de agente.
- Entornos con memoria limitada: la cuantizacion hibrida IQ3_S reduce el espacio en disco a 29,1 GB, lo que facilita el despliegue en estaciones de trabajo con GPU de consumo.
- Evaluacion de tecnicas de cuantizacion hibrida: el autor detalla la construccion tensor a tensor, por lo que el fichero sirve como referencia practica para estudios de mezcla de precision.
- Servidor local de codigo para equipos pequenos: `--cache-prompt`, `--cache-ram 1024` y `--ctx-checkpoints 8` permiten reutilizar prefijos de prompt y gestionar sesiones concurrentes con `-np 1`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Vram estimada: no se proporciona una cifra en la model card. El fichero GGUF ocupa 29,1 GB, por lo que la inferencia completa en GPU requiere al menos esa capacidad mas el espacio de cache KV.
- La configuracion de ejemplo usa `-c 128000` (contexto de 128000 tokens), `--fit on` y `--moe-cache-fit`, con cache KV cuantizada (`-ctk q4_0 -ctv q4_0`) y `--lazy-mode on` para priorizar la eficiencia de memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; dependeria de si la memoria disponible cubre los 29,1 GB mas la cache KV.
- Opciones de despliegue: llama.cpp con soporte reciente de Qwen4 (`llama serve`). No se mencionan Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.
- El autor indica que el tamano de contexto y los ajustes de cache son puntos de partida, no minimos de hardware, y recomienda reducir el contexto si la memoria es insuficiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LeanQwen-35B-A3B-IQ3_S-GGUF (este) | 56.376.690.560 totales, 35B activos | No disponible (ejemplo 128000) | GGUF hibrido | apache-2.0 | Mezcla Q8_0 en proyecciones ajustadas e IQ3_S en expertos enrutados |
| Headroom LeanQwen IQ4_NL | No disponible | No disponible | GGUF | apache-2.0 (base) | Fuente del ajuste fino; mayor precision en proyecciones y expertos |
| mradermacher Qwen4 IQ3_S (imatrix) | No disponible | No disponible | GGUF | no disponible | Base Qwen4 recuantizada uniformemente a IQ3_S |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion disponible.

## Limitaciones y advertencias

- La denominacion `IQ3_S` no implica cuantizacion uniforme: parte de los tensores permanecen en Q8_0, IQ4_NL, Q6_K, BF16 y F32, por lo que el fichero no es directamente comparable con otros GGUF IQ3_S.
- El presupuesto de razonamiento (`--reasoning-budget`) limita solo el razonamiento dentro de una generacion; no impone un limite global de llamadas a herramientas ni de tokens de salida en un turno de agente.
- Los prompts recomendados por el autor (system prompt y recordatorio tras las llamadas a herramientas) fomentan comportamiento conciso, pero no imponen ningun limite estricto de llamadas a herramientas.
- Requiere una compilacion reciente de llama.cpp con soporte de Qwen4; versiones anteriores pueden no cargar el modelo.
- Los idiomas soportados no estan declarados en los metadatos ni en la model card.
- No hay informacion sobre sesgos conocidos ni sobre evaluaciones de alucinacion.
- La licencia apache-2.0 aparece en los metadatos y en la model card, pero no se indica la licencia del modelo base Qwen4 en la informacion proporcionada.
- El modelo es solo de texto; no hay soporte documentado de vision o audio.
- El numero de descargas y likes es 0, por lo que no existe evidencia publica de uso o validacion por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/00sapo/LeanQwen-35B-A3B-IQ3_S-GGUF
- Modelo base (ajuste fino): https://huggingface.co/headroomlabs/LeanQwen-35B-A3B-GGUF
- Modelo base (Qwen4 IQ3_S imatrix): https://huggingface.co/mradermacher/Qwen4-35B-A3B-i1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Agente de codigo Pi: https://pi.dev/
