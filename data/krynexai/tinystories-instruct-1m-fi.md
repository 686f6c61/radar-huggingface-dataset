# KrynexAI/TinyStories-Instruct-1M-FI

## Resumen

TinyStories-Instruct-1M-FI es un modelo de lenguaje experimental en finlandés publicado por KrynexAI, obtenido mediante un ajuste fino con LoRA sobre el modelo base `roneneldan/TinyStories-Instruct-1M`, un GPT-Neo de 8 capas y aproximadamente 1 millón de parámetros. El modelo resuelve el problema de generar respuestas conversacionales e instructivas en finlandés dentro de un entorno de recursos extremadamente limitados, y destaca por haberse entrenado y exportado íntegramente en NumPy puro, sin PyTorch.

El entrenamiento se realizó sobre un subconjunto estratificado de 24.500 ejemplos del dataset sintético `jejeso/suomi-synth-instruct-250k`, distribuido en 13 categorías como matemáticas, instrucciones, traducción, código o conversación. La ventana de contexto local efectiva es de 256 tokens, y el formato de chat empleado es `Käyttäjä: <mensaje>\nAvustaja: <respuesta><|endoftext|>`.

Su relevancia es fundamentalmente técnica y educativa: demuestra que es viable aplicar LoRA y exportar pesos en formato Hugging Face sin depender de PyTorch, incluso en CPU de teléfono móvil (103,3 minutos de entrenamiento). No obstante, el propio autor lo describe explícitamente como un experimento técnico y no como un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-Neo (`GPTNeoForCausalLM`), 8 capas, vocabulario de 50.257 tokens, `lm_head` atado a los embeddings |
| Parametros totales | 1M (según model card: 1M parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | No disponible (pesos exportados en float32) |
| Idiomas soportados | Finlandés (fi) |
| Licencia | No disponible |
| Formato de pesos | safetensors (float32, formato GPT-Neo de Hugging Face) |

Otros datos relevantes del ajuste LoRA: r=16, alpha=32, módulos objetivo q/k/v/out_proj y c_fc/c_proj, 147.456 parámetros entrenables.

## Arquitectura y entrenamiento

El modelo es un transformer causal GPT-Neo de 8 capas con 1 millón de parámetros, vocabulario de 50.257 tokens y `lm_head` atado a los embeddings. El ajuste se realizó con LoRA (r=16, alpha=32) sobre los módulos de atención y proyecciones feed-forward, con 147.456 parámetros entrenables. Todo el proceso de entrenamiento y exportación se implementó en NumPy puro, sin PyTorch.

Los datos de entrenamiento provienen del dataset sintético `jejeso/suomi-synth-instruct-250k`, generado con generadores de Python (100% sintético, sin texto humano ni corpus copiados). Se usó un subconjunto estratificado de 24.500 ejemplos en 13 categorías (instrucción: 7.000; matemáticas: 6.500; traducción: 2.500; texto: 2.000; código: 1.500; smalltalk: 1.200; conocimiento: 1.000; seguridad: 600; conversación: 500; roleplay: 500; howto: 400; listas: 400; escritura: 400) durante 1 época (3.063 pasos). El prompt de sistema se omitió para ajustar las secuencias a la ventana de 256 tokens. La pérdida se calculó únicamente sobre los tokens del asistente, incluido el token de fin. Hiperparámetros: lr=0.002, wd=0.01, acumulación de gradiente=8, max_len=256, seed=42. No se reporta uso de RLHF ni DPO.

Resultados de entrenamiento: pérdida de validación (134 ejemplos, solo asistente) de 11,5522 a 3,7831 en el mejor paso (3.063); pérdida en test (130 ejemplos, 4.204 tokens objetivo) de 3,8231. Tiempo de entrenamiento: 103,3 minutos en CPU de teléfono.

## Capacidades

- Generación de texto causal en finlandés con formato de chat `Käyttäjä:` / `Avustaja:`.
- Instrucciones generales y conversación multi-turno básica (formato de chat definido en `tokenizer_config.json`).
- Aritmética elemental y resolución de problemas matemáticos simples (categoría `math` del dataset).
- Traducción básica (categoría `translation`).
- Generación de listas, textos cortos, guiones y escritura creativa simple.
- Código elemental (categoría `code`).
- Respuestas de conocimiento general y smalltalk.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento extendido (etiquetas think), visión ni audio.
- Capacidades multilingües limitadas al finlandés; el modelo base era originalmente inglés.

## Casos de uso

- Docencia y experimentación sobre ajuste fino con LoRA: sirve como ejemplo reproducible para aprender a aplicar LoRA, exportar pesos a safetensors y entrenar en NumPy puro sin PyTorch.
- Prototipado de pipelines de chat en finlandés: permite validar plantillas de mensajes (`apply_chat_template`) y el flujo completo de `transformers` en un modelo mínimo antes de escalar a modelos mayores.
- Pruebas de infraestructura de inferencia: su tamaño mínimo (1M parámetros) permite verificar endpoints, tokenizadores y plantillas de chat en entornos CI/CD o dispositivos de recursos muy limitados.
- Generación de ejercicios sintéticos de aritmética elemental: útil para experimentar con generación de pares pregunta-respuesta en finlandés con fines de aumentación de datos.
- Investigación sobre degradación multilingüe: permite estudiar cómo un modelo TinyStories entrenado en inglés se comporta al adaptarse a finlandés con datos sintéticos.
- Pruebas de formato de chat y tokenización en finlandés: verificar el tratamiento de `Käyttäjä:` / `Avustaja:` y el token `<|endoftext|>` en pipelines propios.
- Experimento de generación de texto creativo breve (listas, cuentos cortos) para comparar cualitativamente con el modelo base en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos reportados son las pérdidas de entrenamiento y evaluación:

| Metrica | Valor |
|---|---|
| Perdida de validacion (inicial) | 11,5522 |
| Perdida de validacion (mejor paso, 3.063) | 3,7831 |
| Perdida en test (130 ejemplos) | 3,8231 |
| Tokens objetivo vistos | 573.322 |
| Pasos | 3.063 (1 época) |
| Tiempo de entrenamiento | 103,3 min en CPU de telefono |

Ejemplos de generación codiciosa (40 tokens) reportados por el autor: ante `Paljonko on 17 + 25?` la respuesta es ` Cups + 5 = 5BL.`; ante `Mikä on Suomen pääkaupunki?` responde `Ay againa on lu.`; ante `Käännä suomeksi: Good morning!` responde `Kiitos, Nautaa! Oneisestny vuolegy.`; ante `Mitä teen, jos tulipalo syttyy kotona?` genera texto incoherente. Estos ejemplos evidencian la calidad limitada del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 1M parámetros en float32, los pesos ocupan aproximadamente 4 MB, por lo que cabe en cualquier GPU y en CPU.
- GPU recomendadas: cualquiera; no requiere GPU dedicada. El entrenamiento se realizó en CPU de teléfono móvil.
- Cabe en GPU de consumo (RTX 3060, RTX 4090, etc.) con amplio margen, y también en dispositivos de borde.
- Opciones de despliegue: `transformers` (biblioteca declarada); `endpoints_compatible` según las etiquetas. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI; al no existir pesos GGUF publicados, la cuantización no está disponible.
- Latencia y throughput: no disponibles; no se han publicado mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyStories-Instruct-1M-FI | 1M | 256 tokens | Finlandés | No disponible | Hugging Face (KrynexAI) |
| roneneldan/TinyStories-Instruct-1M (base) | 1M | No disponible | Inglés | No disponible | Hugging Face |
| KrynexAI TinyStories-Instruct-1M-FI-LoRA (adaptador) | Adaptador LoRA (147.456 parametros entrenables) | 256 tokens | Finlandés | No disponible | Hugging Face |

No se dispone de comparativas con modelos de mayor tamaño en finlandés (por ejemplo, modelos de 7B o superiores) dentro de la información proporcionada, y no se han publicado datos de benchmarks que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo base es muy pequeño (1M parámetros) y originalmente un TinyStories en inglés; la calidad en finlandés es limitada, con salidas repetitivas, gramaticalmente débiles o factualmente incorrectas.
- Los datos de entrenamiento son 100% sintéticos, generados por scripts de Python; el modelo no ha visto finlandés escrito por humanos.
- Riesgo elevado de alucinación y de texto incoherente; los ejemplos de generación del autor así lo demuestran.
- Ventana de contexto efectiva de 256 tokens; no se entrenó con secuencias más largas.
- No se ha realizado evaluación de seguridad; no debe usarse para la toma de decisiones.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar si se permite el uso comercial.
- El propio autor lo describe como un experimento técnico de práctica, no como un modelo de producción.
- La model card menciona una URL de uso con el identificador `jejeso/TinyStories-Instruct-1M-FI`, distinto del repositorio publicado por KrynexAI; conviene verificar el identificador correcto antes de integrarlo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/KrynexAI/TinyStories-Instruct-1M-FI
- Modelo base: https://huggingface.co/roneneldan/TinyStories-Instruct-1M (referenciado en la model card)
- Adaptador LoRA separado: https://huggingface.co/jejeso/TinyStories-Instruct-1M-FI-LoRA (referenciado en la model card)
- Dataset de entrenamiento: https://huggingface.co/datasets/jejeso/suomi-synth-instruct-250k (referenciado en la model card)
