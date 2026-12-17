# Decaf-Decompile/decaf-gen-1.3b

## Resumen

Decaf-Gen-1.3b es un modelo de lenguaje de 1.346 millones de parámetros orientado a la descompilación de binarios, desarrollado por Decaf-Decompile como parte de la pipeline Decaf. Se trata de un ajuste fino (fine-tune) del modelo base LLM4Binary/llm4decompile-1.3b-v1.6, entrenado sobre un corpus combinado de binarios con y sin símbolos de depuración (stripped/unstripped), con parada en la mitad stripped (la familia de checkpoints `*_stripped_stop` del paper Decaf).

Su función específica dentro de la pipeline es actuar como generador de candidatos de descompilación a partir de código fuente ya descompilado por Ghidra. Es decir, no descompila directamente desde ensamblador, sino que refina y produce candidatos de código C a partir de la salida de Ghidra, que posteriormente son evaluados y reordenados por los modelos ReRanker de la misma familia.

El modelo es relevante en el contexto de la ingeniería inversa asistida por IA y la investigación en seguridad, donde la descompilación automática de binarios es una tarea de alto valor y difícil de evaluar. Su licencia Apache 2.0 y su disponibilidad en Hugging Face con formatos estándar (safetensors, transformers) facilitan su integración en pipelines de análisis de binarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (derivado de LLM4Binary/llm4decompile-1.3b-v1.6) |
| Parametros totales | 1.346.471.936 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | code (código fuente, principalmente C) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama, heredada del modelo base LLM4Binary/llm4decompile-1.3b-v1.6, un transformer decoder-only de aproximadamente 1.346 millones de parámetros. El ajuste fino se realizó sobre un corpus combinado de binarios stripped y unstripped, con parada en la mitad stripped, lo que corresponde a la familia de checkpoints `*_stripped_stop` descrita en el paper Decaf.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal no reside en la arquitectura sino en el rol dentro de la pipeline Decaf: el modelo actúa como generador de candidatos de descompilación a partir de la salida de Ghidra, y su entrenamiento está orientado a mejorar la calidad de esos candidatos en el contexto de la búsqueda y reordenación posterior.

## Capacidades

- Generación de código fuente (principalmente C) a partir de código descompilado por Ghidra.
- Refinamiento de candidatos de descompilación dentro de una pipeline de búsqueda.
- Generación de texto orientada a código y análisis de binarios.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al dominio de código; no se documentan capacidades de lenguaje natural multilingüe.
- Capacidades especiales: no se documentan modos de razonamiento (thinking), visión ni audio.

## Casos de uso

- Descompilación asistida de binarios en investigación de seguridad: el modelo recibe la salida de Ghidra y genera candidatos de código C que se evalúan con los ReRanker de la familia Decaf, permitiendo construir pipelines de descompilación automática con búsqueda y selección.
- Análisis de malware y binarios sin símbolos: al haberse entrenado con parada en la mitad stripped, el modelo está orientado a binarios sin información de depuración, un escenario habitual en análisis forense y de malware.
- Evaluación de técnicas de descompilación: el modelo forma parte de los conjuntos de evaluación ExeBench y Juliet Funceval publicados por el mismo equipo, lo que permite reproducir experimentos y comparar métodos de descompilación.
- Integración en pipelines de CI/CD de análisis de binarios: mediante la librería transformers o vLLM, el modelo puede invocarse desde scripts de análisis automatizado para generar candidatos de código a partir de binarios compilados.
- Generación de código C para reconstrucción de funciones: en tareas de ingeniería inversa de funciones concretas, el modelo puede producir candidatos que un analista humano revisa y valida.
- Investigación académica en LLMs para código y descompilación: el modelo sirve como punto de partida para experimentos de ajuste fino adicional o comparación con otros enfoques de descompilación basados en LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB en precisión completa (fp16/bf16) para los 1.346 millones de parámetros; en cuantización de 8 bits rondaría 1,4 GB y en 4 bits unos 0,7 GB (estimaciones basadas en el tamaño de parámetros, no en datos publicados).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4090, A100, H100 son suficientes y sobradas.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs consumer modernas.
- Opciones de despliegue: transformers (documentado en la model card), vLLM (mencionado en la pipeline Decaf), text-generation-inference (tag `text-generation-inference` en el Hub). No se documenta soporte de llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Decaf-Gen-1.3b | 1.346 M | no disponible | Apache 2.0 | Generador de descompilación (pipeline Decaf) |
| LLM4Binary/llm4decompile-1.3b-v1.6 | ~1.346 M | no disponible | no disponible | Descompilación de binarios (modelo base) |
| decaf-usenix/Decaf-Gen-6.7b | ~6.700 M | no disponible | no disponible | Generador de descompilación (escala mayor) |
| decaf-usenix/Decaf-Gen-22b | ~22.000 M | no disponible | no disponible | Generador de descompilación (escala mayor) |

La comparativa directa con el modelo base muestra que Decaf-Gen-1.3b es un ajuste fino especializado en el rol de generador dentro de la pipeline Decaf, mientras que el modelo base llm4decompile-1.3b-v1.6 es un modelo general de descompilación. Las variantes de 6.7b y 22b de la misma familia ofrecen mayor capacidad a costa de mayores requisitos de hardware.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al estar entrenado en un dominio muy acotado (descompilación de binarios) su comportamiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación: como todo LLM, puede generar código C sintácticamente plausible pero semánticamente incorrecto; los candidatos deben validarse (por ejemplo, mediante compilación y pruebas, como hace la pipeline Decaf con los ReRanker).
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el modelo está orientado al dominio de código y no se documentan capacidades de lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base (LLM4Binary/llm4decompile-1.3b-v1.6), que no está disponible en la información proporcionada.
- Caveats para producción: el modelo está diseñado para funcionar como componente de una pipeline (generador + reranker), no como descompilador autónomo; su uso aislado puede producir resultados de menor calidad. Además, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Decaf-Decompile/decaf-gen-1.3b
- Modelo base: https://huggingface.co/LLM4Binary/llm4decompile-1.3b-v1.6
- Repositorio de la pipeline Decaf: https://github.com/AlexShypula/decompile_search/tree/open-science
- Conjuntos de evaluación ExeBench (Decaf-Test-Sets): https://huggingface.co/decaf-usenix/Decaf-Test-Sets
- Conjuntos de evaluación Juliet (Decaf-Juliet-Funceval): https://huggingface.co/decaf-usenix/Decaf-Juliet-Funceval
- Reranker stripped: https://huggingface.co/decaf-usenix/Decaf-ReRanker-32b-stripped
- Reranker unstripped: https://huggingface.co/decaf-usenix/Decaf-ReRanker-32b-unstripped
