# llaa33219/CWEM-KAN-LM-1.11M-en-chat

## Resumen

CWEM-KAN-LM-1.11M-en-chat es un modelo de lenguaje de 1.112.096 parámetros desarrollado por el usuario llaa33219 (repo llaa33219/cwem-kan en GitHub) como parte de una serie de 30 checkpoints de investigación. Su particularidad es que opera a nivel de byte: recibe UTF-8 crudo y predice el siguiente byte, sin tokenizador, con un vocabulario de 256 valores. El backbone es CWEM-KAN V7 (Chebyshev-Wavelet Evaluation-Matrix Kolmogorov-Arnold Network), una arquitectura que sustituye los pesos escalares de las aristas por funciones univariadas evaluadas mediante una matriz de Chebyshev y wavelets compactas.

Se trata de la receta "chat" en inglés: un ajuste fino del checkpoint base inglés sobre el dataset HuggingFaceTB/smoltalk, con un presupuesto de entrenamiento extendido (4× el presupuesto de bytes original). Alcanza una perplejidad de validación a nivel de byte de 3,464 según el model-index del autor. Es el segundo modelo más grande de la familia (por detrás del de 10,8M) y está pensado como artefacto de investigación sobre qué aprende una KAN byte-level de ~1M de parámetros, no como asistente de producción.

Su relevancia es fundamentalmente arquitectónica: demuestra que un LM sin atención, basado en mezcladores FIR causales en profundidad y un bloque FFN tipo KAN, puede modelar texto a nivel de byte con contexto de 256 bytes. No compite en capacidad con modelos transformer convencionales; su interés está en la exploración de alternativas a la atención y al tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CWEM-KAN V7: embedding de byte + embedding posicional, 2 mezcladores FIR causales depthwise (con LayerNorm y residual), LayerNorm final, backbone FFN KAN (Chebyshev-Wavelet Evaluation-Matrix) con residual, cabeza de salida atada al vocabulario de 256 bytes. Sin atención. |
| Parametros totales | 1.112.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 bytes |
| Tipos de cuantizacion | no disponible (pesos en fp32; el autor indica que no se usa fp16/bf16 ni TF32) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Configuración interna según la rejilla de tamaños del autor: dimensión d = 160, dimensión oculta h = 320, grado polinómico 3, niveles de wavelet 2.

## Arquitectura y entrenamiento

La entrada es texto UTF-8 codificado byte a byte (vocabulario de 256 valores); cada documento termina con un byte EOS (0, NUL), que el autor justifica porque el texto web no contiene bytes NUL y sirve como separador inequívoco. El backbone V7 evalúa funciones de arista mediante una matriz de evaluación Chebyshev-wavelet Y = Psi @ W: N = 2^levels soportes wavelet compactos particionan [-1, 1], con coordenada local z = N*(x+1) - (2n+1) en cada soporte; los polinomios de Chebyshev se construyen con la recurrencia T_0=1, T_1=z, T_{m+1}=2z·T_m - T_{m-1} hasta grado M-1. Un grid warp aprendido reasigna cada característica de entrada a [-1, 1] antes de la evaluación, y se impone continuidad c0 en las fronteras de soporte para evitar saltos en las funciones aprendidas.

El harness completo es: embedding de byte + embedding posicional → 2 mezcladores FIR causales depthwise (cada uno seguido de LayerNorm y residual) → LayerNorm final → backbone FFN V7 con residual → cabeza de salida atada de vuelta al vocabulario de 256 bytes. No se usa atención en ningún punto. Todos los pesos están en fp32.

El ajuste fino chat se realizó sobre HuggingFaceTB/smoltalk a partir del checkpoint base inglés, con un presupuesto de bytes extendido (4×) respecto al entrenamiento original. La plantilla de inferencia es texto plano `User: {contenido}\nAssistant: {contenido}\n`, sin ChatML ni tokens especiales; un mensaje de sistema se renderiza como `System: {contenido}\n`. El autor explica que los modelos byte-level diminutos sobreajustan patrones de tokens especiales con corchetes angulares, por lo que se usan solo etiquetas de rol en texto plano. La model card no detalla el número exacto de tokens de entrenamiento ni la composición completa del dataset más allá de smoltalk.

## Capacidades

- Generación de texto a nivel de byte en inglés, sin tokenizador: entrada UTF-8 cruda y salida de siguiente byte.
- Modelado de conversación con plantilla de roles en texto plano (`User:` / `Assistant:` / `System:`), sin tokens especiales.
- Razonamiento y matemáticas: no disponible como capacidad demostrada; el tamaño de 1,1M de parámetros y el contexto de 256 bytes limitan severamente cualquier razonamiento multi-paso.
- Generación de código: no disponible como capacidad demostrada.
- Tool calling / function calling: no soportado.
- Soporte de agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: solo inglés declarado; el autor menciona que el mecanismo byte-level maneja texto coreano multi-byte de forma idéntica, pero este checkpoint concreto es en inglés.
- Capacidades especiales: ninguna (sin visión, audio ni modo thinking).

## Casos de uso

- Investigación sobre alternativas a la atención: sirve para estudiar cómo un LM sin mecanismo de atención, basado en mezcladores FIR y un bloque KAN, modela dependencias locales en texto byte a byte. Adecuado por su tamaño reducido y su arquitectura claramente documentada.
- Estudio de modelado byte-level sin tokenizador: permite analizar qué representaciones emergen cuando el vocabulario es de 256 bytes y no hay segmentación previa, útil para comparar con enfoques BPE.
- Experimentos de arquitecturas KAN en NLP: el bloque V7 con evaluación Chebyshev-wavelet y grid warp aprendido es un banco de pruebas para medir si las funciones de arista aprendidas aportan ventaja frente a pesos escalares en tareas de lenguaje.
- Reproducción y ablación de recetas de ajuste fino: al existir checkpoints base, chat y from-scratch-chat-training para cada tamaño, permite aislar el efecto del ajuste fino conversacional frente al entrenamiento desde cero con datos de chat.
- Docencia y divulgación: un modelo de 1,1M de parámetros que cabe en cualquier equipo y se ejecuta en fp32 permite explicar de forma tangible conceptos de perplejidad, contexto y modelado de lenguaje sin infraestructura pesada.
- Pruebas de pipelines de inferencia byte-level: útil para validar herramientas de serving que trabajen con vocabulario de bytes y plantillas de prompt en texto plano, antes de escalar a modelos mayores de la misma familia.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | HuggingFaceTB/smoltalk | byte-level validation perplexity | 3,464 |

Comparación dentro de la propia familia (mejor perplejidad de validación declarada por el autor):

| Modelo | Parametros | Mejor val ppl |
|---|---|---|
| CWEM-KAN-LM-100k-en-chat | 100.048 | 4,52 |
| CWEM-KAN-LM-1.11M-en-base | 1.112.096 | 4,95 |
| CWEM-KAN-LM-1.11M-en-from-scratch-chat-training | 1.112.096 | 3,79 |
| CWEM-KAN-LM-1.11M-en-chat (este modelo) | 1.112.096 | 3,46 |
| CWEM-KAN-LM-10.8M-en-chat | 10.767.104 | 3,40 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint tiene 1.112.096 parámetros en fp32, lo que supone aproximadamente 4,4 MB de pesos; la huella real en memoria es de unos pocos megabytes, holgada en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos cientos de MB libres; no requiere A100 ni H100. Funciona en CPU sin problema.
- Cabe en consumer GPU: sí, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en CPU y en dispositivos de borde.
- Opciones de despliegue: al ser un modelo de pesos safetensors con arquitectura custom (CWEM-KAN V7) y sin atención, no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin implementación propia del backbone. Requiere el código del repositorio del autor. El autor no documenta opciones de serving estándar en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables en la información proporcionada. Las alternativas naturales serían otros LMs byte-level de tamaño similar o las demás variantes de la propia familia CWEM-KAN-LM, cuyos datos se recogen en la tabla de benchmarks. Frente a transformers convencionales de ~1M de parámetros, la comparación no es directa porque este modelo no usa atención ni tokenizador.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CWEM-KAN-LM-1.11M-en-chat | 1.112.096 | 256 bytes | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-1.11M-en-base | 1.112.096 | 256 bytes | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-10.8M-en-chat | 10.767.104 | 256 bytes | Apache 2.0 | Hugging Face |
| Modelos transformer ~1M de parámetros | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un asistente: el propio autor lo describe como artefacto de investigación sobre qué aprende una KAN byte-level de ~1M de parámetros, no como modelo de producción.
- Contexto muy limitado: 256 bytes, lo que equivale aproximadamente a 85 sílabas en coreano según el autor; insuficiente para conversaciones multi-turno o documentos largos.
- Riesgo alto de alucinación y de texto incoherente por el tamaño reducido del modelo y el modelado byte a byte.
- Solo inglés declarado; el rendimiento en otros idiomas no está documentado para este checkpoint.
- Sin atención: la arquitectura depende de mezcladores FIR locales, lo que limita la captura de dependencias de largo alcance incluso dentro de la ventana de 256 bytes.
- Pesos en fp32 sin soporte documentado de cuantización; no se indica compatibilidad con GGUF ni con runtimes estándar.
- Licencia Apache 2.0 permite uso comercial, pero la falta de benchmarks estándar y de garantías de calidad desaconseja su uso en producción.
- La perplejidad declarada (3,464) no está verificada de forma independiente y se refiere a validación byte-level sobre smoltalk, no a métricas de calidad conversacional.
- El modelo se creó y actualizó el 2026-11-26 según los metadatos; conviene comprobar la vigencia del repositorio y del código asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.11M-en-chat
- Repositorio GitHub del proyecto (referenciado en la model card para el logo): https://github.com/llaa33219/cwem-kan
- Dataset de ajuste fino: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
