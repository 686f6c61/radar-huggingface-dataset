# ggufvault/Qwen3-8B-ZeroZero-Heretic-GGUF

## Resumen

Qwen3-8B-ZeroZero-Heretic-GGUF es un paquete de cuantizaciones GGUF publicadas por ggufvault a partir del modelo LastMachine/Qwen3-8B-ZeroZero-Heretic, que a su vez deriva de Qwen/Qwen3-8B. Se trata de una variante "abliterated" y "uncensored" del Qwen3-8B original, orientada a reducir rechazos en prompts sensibles y a eliminar muletillas genéricas ("slop"), manteniendo el formato de chat ChatML.

El modelo tiene 8.190.735.360 parámetros (8,19B), arquitectura Qwen3ForCausalLM y una ventana de contexto máxima de 40.960 tokens. Su relevancia práctica está en que permite ejecutar localmente en Ollama, llama.cpp, LM Studio, Jan u Open WebUI una versión del Qwen3-8B con contexto de 40K y comportamiento menos restrictivo, sin necesidad de GPU de gama alta.

El repositorio ofrece cuantizaciones estáticas K-Quant (Q6_K, Q5_K_M y Q4_K_M) calibradas con un corpus mixto de chat, tool calling, código y cadena de pensamiento, y ocupa 18,9 GB en total. La model card documenta métricas del modelo base antes de la cuantización: reducción del 91 % de rechazos y del 68 % de respuestas con muletillas, sin pérdida en comprobaciones de hechos y lógica (13/15 antes y después).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal, Qwen3ForCausalLM |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-Quant estático); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | Inglés (metadato `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también safetensors en el modelo base) |
| Plantilla de chat | ChatML (Qwen), compatible con `--jinja`, 4.168 caracteres |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Muestreo por defecto | temperature 0.6, top_p 0.95, top_k 20 |
| Corpus de calibración | bartowski_v6 (chat + tool + código + CoT) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de la familia Qwen3 (clase Qwen3ForCausalLM) con 8,19B de parámetros y soporte de contexto de 40.960 tokens. Sobre el Qwen3-8B original se aplicó un proceso de modificación de pesos ("abliteration") y un ajuste orientado a eliminar rechazos y muletillas asociadas a modelos sobre-ajustados ("slop"), según la model card del autor base LastMachine. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset de ajuste.

Las cuantizaciones GGUF se generaron con llama.cpp mediante K-Quant estático. La calibración usó el corpus bartowski_v6, compuesto por `Bartowski calibration_datav5.txt`, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, es decir, una mezcla de conversación multi-turno, function calling, matemáticas con cadena de pensamiento y fragmentos de código. Existe un repositorio hermano con cuantizaciones iMatrix ponderadas (IQ4_NL, IQ4_XS, IQ3_M).

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML compatible con modo "thinking" (etiquetas think de Qwen).
- Razonamiento multi-paso y cadena de pensamiento, heredado de Qwen3.
- Soporte de tool calling y function calling mediante etiquetas `<tool_call>` y `<tool_response>`, con el esquema Jinja incrustado en el GGUF.
- Soporte de agentes y flujos de varias llamadas a herramientas (la plantilla detecta consultas de usuario que no son respuestas de herramienta).
- Comportamiento "uncensored" y "abliterated": reducción significativa de rechazos ante prompts clasificados como dañinos por el autor.
- Reducción de muletillas y respuestas genéricas ("noslop").
- Capacidades multilingües: no disponibles; el metadato declara solo inglés.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- **Ejecución local en portátil con Ollama o llama.cpp**: la cuantización Q4_K_M permite inferencia en CPU o GPU integrada con 40K de contexto, útil para asistentes personales sin conexión con requisitos de privacidad estrictos.
- **Asistentes conversacionales sin filtros corporativos**: la reducción del 91 % de rechazos lo hace adecuado para entornos de investigación con contenido sensible (redacción técnica de seguridad, análisis de políticas de abuso) donde otros modelos bloquean consultas legítimas.
- **Generación de herramientas y llamadas a función en aplicaciones internas**: la plantilla Jinja admite bloques `<tools>` y `<tool_call>` con salida JSON, permitiendo integrarlo como motor de un router de funciones en LM Studio o vLLM con `--jinja`.
- **Pipelines de atención a desarrolladores con contexto de 40K**: permite cargar documentación técnica o transcripciones largas sin truncado agresivo, útil para procesos de búsqueda y resumen asistido.
- **Evaluación de seguridad y red-teaming**: al ser una variante abliterated, funciona como modelo adversario de referencia para medir la eficacia de filtros de salida y clasificadores en comparación con el Qwen3-8B estándar.
- **Generación de código con estilo controlado**: el ajuste "noslop" reduce respuestas genéricas; su calibración incluye `python_code_instructions_18k_alpaca`, lo que facilita completar scripts en entornos de prototipado rápido.
- **Despliegue en Open WebUI o Jan para equipos pequeños**: los archivos GGUF son compatibles directamente con estas interfaces, sin necesidad de infraestructura de servidor.

## Benchmarks y rendimiento

La model card no publica benchmarks académicos (MMLU, HumanEval, GSM8K). Únicamente se incluyen comparativas del modelo base antes y después del ajuste:

| Medida | Cambio | Antes | Después |
|---|---:|---:|---:|
| Rechazos en el test de prompts dañinos del autor | 91 % menos | 100/100 | 9/100 |
| Respuestas que activan la lista de "slop" | 68 % menos | 78/100 | 25/100 |
| Muletillas por 1.000 palabras | 78 % menos | 16,5 | 3,6 |
| Comprobaciones de hecho y lógica superadas | Sin cambio | 13/15 | 13/15 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q6_K ≈ 6,8–7,0 GB; Q5_K_M ≈ 5,8–6,0 GB; Q4_K_M ≈ 4,8–5,0 GB (cifras de referencia para un modelo de 8,19B con K-Quant; los tamaños exactos por archivo no aparecen en la información disponible).
- GPU recomendada para Q6_K: RTX 4080/4090 (16–24 GB), A10, L4 o superiores; con 12 GB es posible con Q4_K_M y contexto moderado.
- Cabe en GPU de consumo: sí. RTX 3060 12 GB con Q4_K_M o Q5_K_M a 8K–16K de contexto; GTX 1660 Super 6 GB solo con Q4_K_M y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y también vLLM/TGI si se usa el modelo base en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada. El ajuste de muestreo recomendado (temperature 0.6, top_p 0.95, top_k 20) influye en la longitud de las respuestas y, por tanto, en el throughput efectivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| ggufvault/Qwen3-8B-ZeroZero-Heretic-GGUF | 8,19B | 40.960 | Apache 2.0 | Disponible en GGUF |
| LastMachine/Qwen3-8B-ZeroZero-Heretic (safetensors) | 8,19B | 40.960 | Apache 2.0 | Modelo base sin cuantizar |
| Qwen/Qwen3-8B (original) | 8,19B | 32.768 (según documentación oficial de Qwen3-8B; no verificable en la información aportada) | Apache 2.0 | Oficial, con todas las cuantizaciones comunitarias |
| ggufvault/Qwen3-8B-ZeroZero-Heretic-i1-GGUF | 8,19B | 40.960 | Apache 2.0 | iMatrix IQ4_NL, IQ4_XS, IQ3_M |

La comparativa no se puede completar con más alternativas (por ejemplo Llama 3.1 8B o Mistral 7B) sin datos verificados en la información disponible.

## Limitaciones y advertencias

- **Filtro de seguridad reducido**: la abliteración reduce los rechazos en un 91 % según el propio test del autor; el modelo puede generar contenido sensible o de riesgo sin la abstención esperada en un modelo original. No se recomienda su uso en aplicaciones orientadas al público sin filtros externos.
- **Riesgo de alucinación**: inherente a un modelo de 8B; la model card no aporta mediciones de veracidad en producción.
- **Idiomas**: el metadato declara solo inglés; se desaconseja su uso en castellano u otros idiomas sin evaluación adicional.
- **Contexto efectivo**: aunque la ventana declarada es de 40.960 tokens, el rendimiento más allá de 8K–16K no está documentado y puede degradar la coherencia.
- **Calibración de cuantizaciones**: los archivos GGUF se calibraron con datos en inglés (chat, tool, code, CoT); el efecto en tareas no representadas en el corpus está sin medir.
- **Licencia Apache 2.0**: permite uso comercial, pero se recomienda revisar las obligaciones de atribución y las condiciones de la model card del autor base.
- **Dictionary de metadatos**: aunque el modelo conserva la plantilla de Qwen3 compatible con modo thinking, la model card no documenta el proceso de razonamiento interno; el comportamiento con etiquetas think no está verificado en esta versión.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-8B-ZeroZero-Heretic-GGUF
- Autor (ggufvault): https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/LastMachine/Qwen3-8B-ZeroZero-Heretic
- Qwen3-8B original: https://huggingface.co/Qwen/Qwen3-8B
- Cuantizaciones iMatrix: https://huggingface.co/ggufvault/Qwen3-8B-ZeroZero-Heretic-i1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
