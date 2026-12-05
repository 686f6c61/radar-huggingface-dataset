# logicwahid/Kotha-S2

## Resumen

Kotha-S2 es un modelo de lenguaje base (no instruido) de 201,4 millones de parámetros desarrollado por Kotha Lab (`logicwahid`) y entrenado desde cero sobre la arquitectura `Qwen2ForCausalLM`. Su particularidad es que está diseñado específicamente para el bilingüismo bengalí-inglés, con un tokenizador ByteLevel BPE propio de 32.768 entradas construido para ambos idiomas, en lugar de reutilizar un vocabulario centrado en inglés. El modelo se distribuye con licencia MIT y pesos en `safetensors`.

El modelo resuelve un problema concreto: la escasez de modelos pequeños y abiertos con cobertura real del bengalí, un idioma con cientos de millones de hablantes pero con poca representación en los vocabularios de los modelos generalistas. Al ser un modelo base, su función no es conversar sino servir como punto de partida para ajuste fino supervisado (SFT), DPO o adaptación de dominio, y para tareas de continuación de texto.

Con 28 capas, tamaño oculto de 768 y una ventana de contexto de 8.192 tokens, Kotha-S2 se sitúa en la categoría de modelos pequeños (SLM) que pueden ejecutarse en hardware modesto. El autor publica además una variante instruida (`Kotha-S2-Instruct`) y compilaciones GGUF para inferencia cuantizada, lo que facilita su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen2ForCausalLM` (transformer decoder-only) |
| Parametros totales | 201.406.208 (~201,4 M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (RoPE theta = 1.000.000) |
| Tipos de cuantizacion | no disponible en el modelo base; existen builds GGUF en `logicwahid/Kotha-S2-Instruct-GGUF` |
| Idiomas soportados | bengalí (`bn`) e inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` |
| Tamano oculto | 768 |
| Tamano intermedio (FFN) | 2.048 |
| Capas ocultas | 28 |
| Cabeceras de atencion | 12 query / 4 KV (GQA) |
| Vocabulario | 32.768 (ByteLevel BPE bilingüe propio) |
| Tamano del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

Kotha-S2 es un transformer decoder-only denso que sigue la arquitectura Qwen2, con normalización previa a la atención y a la FFN, atención con Grouped Query Attention (12 cabeceras de consulta y 4 de clave-valor, lo que reduce el coste de memoria de la caché KV) y codificación posicional rotatoria con `theta = 1.000.000`, un valor alto que suele asociarse a contextos largos y a una mejor extrapolación posicional. La FFN tiene un tamaño intermedio de 2.048, aproximadamente 2,67 veces el tamaño oculto, y el modelo tiene 28 capas con un tamaño oculto de 768.

El entrenamiento se realizó desde cero (no es un ajuste fino de otro modelo) sobre un tokenizador ByteLevel BPE bilingüe de 32.768 entradas. La model card no especifica el número de tokens de entrenamiento, la composición del corpus, ni si se aplicaron fases de RLHF o DPO; el propio autor indica que se trata de un modelo base sin alineamiento conversacional. No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o arquitecturas híbridas.

## Capacidades

- Generación de texto y continuación de texto en bengalí e inglés, con un tokenizador optimizado para ambos idiomas.
- Modelo base sin alineamiento: no está diseñado para seguir instrucciones ni para mantener conversaciones de forma nativa.
- Punto de partida para ajuste fino supervisado (SFT), DPO y adaptación de dominio o de tarea.
- Soporte de tool calling / function calling: no disponible de forma nativa en el modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa en el modelo base.
- Capacidades multilingües limitadas a bengalí e inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Compatible con `text-generation-inference` y con endpoints compatibles según las etiquetas del repositorio.

## Casos de uso

- Investigación en modelado de lenguaje bengalí: el modelo sirve como referencia reproducible para estudiar el comportamiento de un SLM entrenado desde cero con un vocabulario bilingüe propio, comparando curvas de pérdida y calidad de generación frente a modelos multilingües generalistas.
- Ajuste fino para asistentes de dominio en bengalí: partiendo del modelo base, se puede aplicar SFT sobre un corpus de atención al cliente o de soporte técnico en bengalí para obtener un asistente especializado con un coste de entrenamiento bajo.
- Generación aumentada de textos cortos: continuación de titulares, descripciones de producto o resúmenes breves en bengalí e inglés, aprovechando la ventana de 8.192 tokens para incluir contexto documental.
- Prototipado educativo y de investigación: al caber en una GPU de consumo y distribuirse con licencia MIT, es adecuado para laboratorios y estudiantes que quieran experimentar con entrenamiento y ajuste fino sin grandes presupuestos.
- Traducción asistida y normalización de texto bilingüe: mediante ajuste fino con pares paralelos bengalí-inglés, el modelo puede adaptarse a tareas de traducción o de transliteración en dominios concretos.
- Generación de datos sintéticos para bengalí: el modelo puede producir texto de relleno o variaciones léxicas que alimenten pipelines de aumento de datos para otros sistemas, siempre con revisión humana.
- Despliegue en entornos con recursos limitados: gracias a su tamaño de 0,2 B y a las compilaciones GGUF de la variante instruida, puede ejecutarse en CPU o en GPU de gama baja para tareas de generación por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,4 GB para los pesos, más la memoria de activaciones y caché KV; en la práctica, menos de 1 GB para contextos moderados.
- VRAM estimada en fp32: aproximadamente 0,8 GB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4060 o superior es más que suficiente. Para entrenamiento de ajuste fino, se recomienda una GPU con 8-16 GB (RTX 3090, RTX 4090, A10) según el tamaño de lote y la longitud de secuencia.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (referencia del autor), `text-generation-inference` (según etiquetas), `llama.cpp` y `Ollama` mediante los builds GGUF de la variante instruida, y `vLLM` para servir la variante instruida en producción.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kotha-S2 | ~201 M | 8.192 | bn, en | MIT | Entrenado desde cero con tokenizador bilingüe propio |
| Qwen2-0.5B | ~494 M | 32.768 | multilingüe (incluye bn) | Apache 2.0 | Mayor tamaño y contexto; no está especializado en bengalí |
| SmolLM2-135M | ~135 M | 8.192 | principalmente inglés | Apache 2.0 | Menor tamaño; cobertura de bengalí limitada |
| Gemma-2-2B | ~2,6 B | 8.192 | multilingüe | Gemma License | Mucho mayor; requiere más VRAM |

La comparación con Qwen2-0.5B y SmolLM2-135M es orientativa: no se dispone de resultados de benchmarks de Kotha-S2 que permitan una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Al ser un modelo base sin alineamiento, las completaciones pueden ser incompletas, repetitivas o factualmente incorrectas; no debe usarse para decisiones críticas sin verificación humana.
- Riesgo de alucinación elevado en tareas factuales, especialmente por el tamaño reducido del modelo y la ausencia de fases de RLHF o DPO.
- Cobertura limitada a bengalí e inglés; no se garantiza un comportamiento correcto en otros idiomas.
- El vocabulario es propio y bilingüe, por lo que no es directamente intercambiable con el tokenizador de Qwen2 estándar; hay que usar el tokenizador del repositorio.
- Sesgos conocidos: la model card no documenta análisis de sesgos; al entrenarse sobre corpus no especificados, pueden aparecer sesgos de género, religión o región presentes en los datos.
- Restricciones de licencia: MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar la procedencia de los datos de entrenamiento, no documentada.
- Para uso conversacional o de instrucciones debe emplearse la variante `Kotha-S2-Instruct`, no el modelo base.
- No se documentan mecanismos de seguridad, filtrado de contenido ni evaluación de robustez frente a prompts adversarios.

## Enlaces

- Modelo base en Hugging Face: https://huggingface.co/logicwahid/Kotha-S2
- Variante instruida: https://huggingface.co/logicwahid/Kotha-S2-Instruct
- Builds GGUF de la variante instruida: https://huggingface.co/logicwahid/Kotha-S2-Instruct-GGUF
- Sitio de Kotha Lab: https://kothalab.com
- Repositorio de Qwen2 (arquitectura de referencia): https://github.com/QwenLM/Qwen2
- Documentación de transformers: https://huggingface.co/docs/transformers
