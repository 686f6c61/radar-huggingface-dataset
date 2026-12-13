# BuildWithAdrian/Mynah-4B-MLX-4bit

## Resumen

Mynah-4B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Mynah-4B, un modelo de lenguaje de 4.205.751.296 parametros construido sobre la arquitectura Qwen3.5-4B y ajustado por BuildWithAdrian para una tarea muy concreta: redactar publicaciones, respuestas y citas para X (Twitter) que suenen humanas y se limiten estrictamente a los hechos que el usuario proporciona. El modelo base es de tipo transformer denso (no MoE) y esta especializado como asistente de escritura para redes sociales.

La version MLX-4bit esta pensada para ejecutarse en Macs con Apple Silicon y solo 8 GB de memoria unificada, ocupando 2.4 GB en disco y unos 2.8 GB en uso durante la generacion. El autor recomienda la variante de 8 bits si el equipo dispone de 16 GB o mas. La licencia es Apache 2.0, heredada de Qwen3.5-4B.

Su interes practico radica en el enfoque de evaluacion: el autor mide la calidad con un juez que intenta distinguir textos generados de publicaciones reales, y complementa con una comprobacion de hechos inventados. Segun la model card, en publicaciones y respuestas el rendimiento del 4-bit es practicamente identico al del modelo completo en bf16, con diferencias dentro del ruido estadistico de las pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.5-4B (tag `qwen3_5`) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); existe variante de 8 bits del mismo modelo |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de aproximadamente 4.2 mil millones de parametros, y ha sido ajustado por el autor para la tarea de escritura en X. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible. El ajuste se orienta a tres formatos de salida: publicaciones nuevas, respuestas a publicaciones existentes y citas, ademas de la capacidad de imitar la voz de una persona a partir de ejemplos proporcionados en el prompt.

La innovacion destacable no esta en la arquitectura sino en el diseno de evaluacion y en el control de hechos. El autor incorpora un "checker" que detecta hechos inventados y que, segun la model card, reduce a 0% la tasa de datos fabricados en las pruebas. Tambien documenta un flujo de reintento: si tres borradores consecutivos fallan el checker, la API responde con codigo 422. La cuantizacion a 4 bits en MLX busca preservar la calidad del modelo completo, y los resultados reportados indican que en publicaciones y respuestas la perdida es despreciable.

## Capacidades

- Generacion de texto especializada en publicaciones de X, respuestas y citas.
- Escritura con restriccion de hechos: solo utiliza nombres, handles, enlaces y numeros presentes en la peticion del usuario.
- Imitacion de voz: acepta de 5 a 10 publicaciones de ejemplo para replicar el estilo de una persona.
- Generacion conversacional de un solo turno orientada a la tarea (no es un chatbot generalista).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta disenado para producir un unico texto de salida.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: modo de comprobacion de hechos (checker) documentado en USAGE.md, servidor compatible con la API de OpenAI y servidor MCP.

## Casos de uso

- Gestion de cuentas corporativas en X: el modelo redacta publicaciones y respuestas a partir de los datos que el equipo de marketing introduce en el prompt, manteniendo la voz de la marca mediante publicaciones de ejemplo. Es adecuado porque no inventa cifras ni handles, un riesgo critico en comunicacion publica.
- Asistencia a creadores individuales: un usuario puede generar borradores de respuestas a menciones mostrando la publicacion original precedida de `> `, y el modelo produce una contestacion en su estilo con temperatura 1.0 y top-p 0.95.
- Redaccion de citas con contexto: para comentar una publicacion de terceros, el flujo `Quote this post by @handle:` permite generar una cita que referencia solo la informacion aportada.
- Integracion en aplicaciones de escritorio mediante LM Studio: al buscar el modelo en Discover y configurar el system prompt, cualquier usuario de Mac con 8 GB puede disponer de un asistente local sin enviar datos a la nube.
- Servicio backend para herramientas de social media: el comando `mlx_lm.server` expone una API compatible con OpenAI en el puerto 8080, lo que permite integrar el modelo en pipelines existentes que ya consumen esa interfaz.
- Automatizacion con agentes via MCP: el servidor MCP documentado en USAGE.md permite conectar el modelo a asistentes que necesiten redactar contenido para X como una herramienta mas.
- Prototipado rapido en Apple Silicon: con 2.4 GB en disco y 2.8 GB en uso, es viable desplegarlo en portatiles Mac para pruebas de concepto de generacion de contenido sin infraestructura GPU.

## Benchmarks y rendimiento

Resultados reportados en la model card. El juez intenta identificar cual de los dos textos (real o generado) escribio una IA; 50% indica que no puede distinguirlos. Las pruebas usan peticiones de cuentas no vistas en entrenamiento y primeros borradores sin checker, salvo donde se indica.

| Metrica | Posts (500) | Respuestas (500) | Citas (200) |
|---|---|---|---|
| Juez identifica la publicacion real como IA: esta build | 54.5% | 52.5% | 53.8% |
| Juez identifica la publicacion real como IA: modelo completo bf16 | 54.9% | 54.1% | 63.3% |
| Hechos inventados, primer borrador: esta build | 1.4% | 2.2% | 1.5% |
| Hechos inventados, primer borrador: modelo completo bf16 | 1.4% | 1.8% | 0.5% |
| Hechos inventados con checker: esta build | 0% | 0% | 0% |
| Peticiones con 3 borradores fallidos seguidos (API responde 422) | 0.0% | 0.0% | 1.5% |
| Marcado por 2 de 3 detectores de IA: esta build | 2.2% | 2.6% | 1.0% |
| Texto sin sentido (auditoria): esta build | 4.4% | 1.4% | 1.0% |
| Texto sin sentido (auditoria): modelo completo bf16 | 3.8% | 1.6% | 0.5% |

El autor advierte que el ruido de las pruebas es de aproximadamente ±4 puntos con 500 peticiones y ±7 puntos con 200, por lo que la diferencia en citas (53.8% frente a 63.3%) debe interpretarse como "posiblemente algo peor", no como una conclusion firme. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 2.8 GB en uso durante la generacion; 2.4 GB en disco.
- Hardware objetivo: Apple Silicon (MLX). El autor indica que funciona en Macs con 8 GB de memoria.
- GPU NVIDIA: no aplicable directamente, ya que el formato es MLX; para CUDA seria necesario el modelo base o una conversion a otro formato.
- Cabe en GPU de consumo: si, en Macs de 8 GB o mas; con 16 GB o mas el autor recomienda la variante de 8 bits.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate`), `mlx_lm.server` con API compatible OpenAI en el puerto 8080, LM Studio (busqueda en Discover) y servidor MCP documentado en USAGE.md.
- Parametros de muestreo recomendados: temperatura 1.0, top-p 0.95, top-k 0, min-p 0 y repeat penalty desactivado. El autor advierte que la temperatura por defecto del servidor es 0, lo que produce siempre la misma publicacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Mynah-4B-MLX-4bit | 4.205.751.296 | no disponible | Ingles | Apache 2.0 | MLX 4-bit, Apple Silicon |
| Mynah-4B (bf16) | 4.205.751.296 | no disponible | Ingles | Apache 2.0 | safetensors bf16, requiere mas memoria |
| Mynah-4B-MLX-8bit | 4.205.751.296 | no disponible | Ingles | Apache 2.0 | MLX 8-bit, recomendado con 16 GB o mas |
| Qwen3.5-4B (modelo base) | ~4.200 millones | no disponible | multiple | Apache 2.0 | safetensors, uso generalista |

La comparativa relevante es interna a la familia Mynah: el 4-bit iguala al bf16 en publicaciones y respuestas dentro del ruido, y queda ligeramente por detras en citas. Frente a Qwen3.5-4B, la diferencia es de especializacion: el modelo base es generalista y multilingue, mientras que Mynah esta ajustado exclusivamente para escritura en X en ingles. No se dispone de datos para comparar con otros modelos especializados en social media.

## Limitaciones y advertencias

- Modelo unicamente en ingles; no soporta castellano ni otros idiomas.
- Especializado en una sola tarea: no es adecuado como asistente general, para codigo, matematicas o razonamiento multi-paso.
- Riesgo de alucinacion residual: aunque el checker reduce los hechos inventados a 0%, sin checker la tasa en primeros borradores es del 1.4% al 2.2% segun el formato.
- En citas, el 4-bit rinde peor que el modelo completo (53.8% frente a 63.3% en la prueba del juez), aunque la diferencia esta dentro del margen de error.
- Un 4.4% de las publicaciones generadas fueron calificadas como "sin sentido" en la auditoria, frente al 3.8% del modelo completo.
- La temperatura por defecto del servidor es 0 y produce siempre la misma salida; es imprescindible configurarla manualmente.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en GPUs NVIDIA sin conversion.
- La licencia Apache 2.0 permite uso comercial, pero el autor restringe explicitamente el uso para cuentas falsas o inundacion de respuestas; esa restriccion es una peticion del autor, no un termino juridico adicional de la licencia.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.
- No hay informacion sobre sesgos especificos, composicion del dataset de entrenamiento ni longitud de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuildWithAdrian/Mynah-4B-MLX-4bit
- Modelo base: https://huggingface.co/BuildWithAdrian/Mynah-4B
- Variante de 8 bits: https://huggingface.co/BuildWithAdrian/Mynah-4B-MLX-8bit
- Documentacion de uso, checker y servidores API/MCP: https://huggingface.co/BuildWithAdrian/Mynah-4B/blob/main/docs/USAGE.md
