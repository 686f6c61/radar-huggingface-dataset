# CallMitraAI/Mitra-0.6B

## Resumen

Mitra-0.6B es un modelo de lenguaje causal de 574,7 millones de parámetros entrenado desde cero por CallMitra AI para inglés y diez lenguas indias (hindi, bengalí, maratí, telugu, tamil, guyaratí, canarés, malabar, oriya y panyabí). A diferencia de otros modelos pequeños que se limitan a hacer fine-tuning sobre un backbone occidental, Mitra parte de pesos inicializados aleatoriamente y de un vocabulario BPE byte-level propio de 131.072 tokens diseñado para preservar los sistemas de escritura índicos (devanagari, bengalí, telugu, tamil, guyaratí, canarés, malabar, oriya y gurmuji) sin fragmentar las matras.

El modelo es compatible con la arquitectura `Qwen3ForCausalLM` (28 capas, GQA con 16 cabezas de consulta y 8 de clave/valor, `head_dim=128`, QK-Norm, SwiGLU con FFN de 3.072) y ofrece una ventana de contexto nativa de 32.768 tokens con `rope_theta=1.000.000`. Incorpora modos conmutables de razonamiento (etiquetas think) y respuesta directa, además de soporte de function calling compatible con esquemas JSON de OpenAI.

Su relevancia radica en cubrir el hueco de modelos pequeños, permisivos (Apache-2.0) y con fidelidad lingüística real para el mercado indio, un segmento donde la mayoría de alternativas sub-1B o no cubren lenguas índicas o las tratan como ciudadanas de segunda categoría. Está pensado para despliegue en entornos con recursos limitados, incluidos dispositivos de borde y GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only, compatible con `Qwen3ForCausalLM` (GQA, QK-Norm, SwiGLU) |
| Parametros totales | 574.685.184 (~0,57B); 440.467.456 no-embedding + 134.217.728 de embedding atado |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (`rope_theta=1.000.000`) |
| Tipos de cuantizacion | GGUF disponible en `CallMitraAI/Mitra-0.6B-GGUF`; cuantizaciones concretas no detalladas en la información disponible |
| Idiomas soportados | en, hi, bn, mr, te, ta, gu, kn, ml, or, pa, más texto romanizado y code-mixed índico |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

Mitra-0.6B es un transformer decoder-only denso de 28 capas con atención de consultas agrupadas (GQA): 16 cabezas de consulta y 8 de clave/valor con `head_dim=128`, normalización QK-Norm y FFN SwiGLU de 3.072 dimensiones sobre un `hidden_size` de 1.024. El vocabulario de 131.072 tokens es un BPE byte-level personalizado, entrenado específicamente para mantener intactos los glifos de los sistemas de escritura índicos por palabra en lugar de fragmentarlos entre matras. El embedding está atado a la cabeza de salida (134,2M de parámetros compartidos).

El modelo se entrenó desde inicialización aleatoria (no es un fine-tuning de un backbone existente) sobre el modelo base `CallMitraAI/Mitra-0.6B-Base`, del que esta versión es un fine-tuning orientado a conversación, razonamiento y uso de herramientas. La model card no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esa información no está disponible. Sí se documenta la extensión de contexto a 32K mediante `rope_theta=1.000.000` y el soporte de modos conmutables de razonamiento mediante etiquetas think, lo que sugiere un entrenamiento supervisado con datos mixtos de razonamiento paso a paso y respuestas directas.

## Capacidades

- Generación de texto multilingüe en inglés y diez lenguas índicas, con manejo de texto romanizado y code-mixed.
- Razonamiento paso a paso conmutable mediante etiquetas think (`enable_thinking=True`) y modo directo de baja latencia (`enable_thinking=False`).
- Function calling y tool use con esquemas JSON compatibles con OpenAI y invocación estilo Hermes mediante etiquetas tool_call.
- Traducción inglés→lenguas índicas con alta fidelidad lingüística (99,9% en FLORES en→xx) y chrF++ de 42,3 / 49,3 en las diez lenguas.
- Conversación multi-turno con ventana de 32.768 tokens.
- Capacidad de razonamiento aritmético básico y resolución de problemas sencillos en modo thinking.
- Integración con vLLM mediante parsers de herramientas (`hermes`) y de razonamiento (`qwen3`).
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Atención al cliente en lenguas índicas: el modelo puede gestionar conversaciones multi-turno con 32K tokens de contexto y responder en hindi, bengalí, tamil o telugu, lo que lo hace adecuado para centros de contacto que atienden a usuarios en su lengua materna sin necesidad de traducción intermedia.
- Traducción automática inglés→índico en producción: con 99,9% de fidelidad lingüística en FLORES en→xx y chrF++ de 42,3 / 49,3, puede integrarse en pipelines de localización de contenido para webs, documentación o soporte, siempre con revisión humana en dominios sensibles.
- Asistentes de voz y chatbots embebidos: al ser un modelo de 0,57B parámetros con cuantización GGUF, cabe en dispositivos de borde y GPUs de consumo, lo que permite desplegar asistentes conversacionales locales en kioscos, apps móviles o hardware de bajo coste.
- Agentes con tool calling: soporta esquemas JSON de OpenAI y el parser `hermes` de vLLM, de modo que puede conectarse a APIs externas (clima, reservas, consultas de catálogo) en flujos de agente de varios pasos con un 89,5% de acierto en el nombre de función y un 69,5% de coincidencia AST exacta.
- Generación de código y consultas técnicas en inglés: aunque no es su foco principal, el modelo puede generar snippets y responder preguntas técnicas; conviene validar la salida porque no se han publicado benchmarks de código.
- Procesamiento de documentos largos en lenguas índicas: con 32K de contexto puede resumir contratos, informes o actas en hindi o maratí, o extraer entidades de textos legales y administrativos.
- Educación y tutoría: el modo thinking permite explicar paso a paso problemas de matemáticas o conceptos en la lengua del estudiante, y el modo directo sirve para respuestas rápidas en interfaces de chat.
- Investigación lingüística sobre lenguas índicas: al estar entrenado desde cero con un vocabulario propio, sirve como base para estudiar tokenización, fidelidad ortográfica y transferencia entre lenguas del subcontinente.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas internas de la model card:

| Benchmark | Metrica | Resultado |
|---|---|---|
| FLORES en→xx (10 lenguas índicas) | Fidelidad lingüística | 99,9% |
| FLORES en→xx (10 lenguas índicas) | chrF++ | 42,3 / 49,3 |
| Function calling (nombre de función) | Acierto | 89,5% |
| Function calling (coincidencia AST exacta) | Acierto | 69,5% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las cifras de FLORES y function calling proceden del propio autor y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 1,2 GB solo para pesos (0,57B × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 2 y 3 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,6-0,8 GB de pesos; en 4 bits, unos 0,4 GB, con overhead adicional.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en GPUs integradas o CPUs con suficiente RAM mediante llama.cpp.
- GPU recomendadas para producción: A100, H100 o L40S para servir muchas peticiones concurrentes con contexto largo; una sola RTX 4090 es suficiente para decenas de usuarios simultáneos con contexto moderado.
- Opciones de despliegue: transformers (≥4.51.0, versiones anteriores fallan con `KeyError: 'qwen3'`), vLLM con `--tool-call-parser hermes` y `--reasoning-parser qwen3`, llama.cpp y Ollama mediante los GGUF de `CallMitraAI/Mitra-0.6B-GGUF`, y text-generation-inference (el tag `text-generation-inference` aparece en el repositorio).
- Latencia y throughput: no se han publicado cifras oficiales de latencia ni de tokens por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas indicos | Licencia | Notas |
|---|---|---|---|---|---|
| Mitra-0.6B | 0,57B | 32.768 | 10 lenguas + inglés | Apache-2.0 | Entrenado desde cero con vocabulario índico propio; thinking y tool calling |
| Qwen2.5-0.5B | 0,49B | 32.768 | Cobertura parcial, no nativa | Apache-2.0 | Backbone multilingüe generalista; no optimizado para escrituras índicas |
| Gemma 2 2B | 2,6B | 8.192 | Cobertura limitada | Gemma license | Mayor tamaño y capacidad, pero licencia no permisiva y contexto menor |
| SmolLM2-360M | 0,36B | 8.192 | Solo inglés | Apache-2.0 | Referencia en inglés para edge; sin soporte índico |

La comparación se basa en características públicas de cada modelo; no se dispone de benchmarks cruzados verificados entre Mitra-0.6B y estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de 0,57B parámetros: la capacidad de razonamiento complejo, matemáticas avanzadas y código es limitada en comparación con modelos de 7B o superiores; el modo thinking ayuda pero no elimina esta restricción.
- Riesgo de alucinación inherente a los modelos de lenguaje pequeños, especialmente en preguntas factuales y en dominios especializados.
- El 89,5% de acierto en nombre de función y el 69,5% en AST exacta implican que aproximadamente una de cada tres llamadas a herramientas puede no ser exacta; es necesario validar y sanear argumentos antes de ejecutar acciones en producción.
- Cobertura lingüística limitada a inglés y diez lenguas índicas; otras lenguas (incluidas las lenguas cooficiales de España) no están soportadas de forma declarada.
- El vocabulario personalizado de 131.072 tokens, aunque beneficioso para escrituras índicas, puede penalizar la eficiencia en inglés frente a vocabularios más compactos.
- La model card no documenta la composición del dataset ni posibles sesgos; no se han publicado evaluaciones de sesgo, toxicidad o seguridad.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución con atribución; conviene revisar el archivo LICENSE del repositorio para confirmar los términos exactos.
- Fecha de creación del repositorio en diciembre de 2026 y ausencia de descargas o likes en el momento de la consulta: ecosistema todavía sin validación comunitaria ni reportes independientes de rendimiento.
- No se han publicado cifras de latencia, throughput ni consumo energético, lo que dificulta dimensionar despliegues de producción sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CallMitraAI/Mitra-0.6B
- Modelo base: https://huggingface.co/CallMitraAI/Mitra-0.6B-Base
- Cuantizaciones GGUF: https://huggingface.co/CallMitraAI/Mitra-0.6B-GGUF
- Licencia Apache-2.0: https://huggingface.co/CallMitraAI/Mitra-0.6B/blob/main/LICENSE
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
