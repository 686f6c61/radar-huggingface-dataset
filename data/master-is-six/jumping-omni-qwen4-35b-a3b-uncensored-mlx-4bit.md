# master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit es una conversión a formato MLX de 4 bits del modelo base master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored, publicada por el usuario master-is-six. Se trata de un derivado orientado a ejecución local en Apple Silicon, empaquetado específicamente para LM Studio, mlx-lm y mlx-vlm, con el objetivo de que un modelo de gran tamaño pueda correr en equipos Mac con memoria unificada. El nombre sugiere una arquitectura MoE (35B totales, 3B activos) con capacidades multimodales ("Omni"), pero la model card no documenta la arquitectura ni el entrenamiento.

El dato verificable es el recuento de parámetros en safetensors: 55.964.637.075 parámetros totales, es decir, unos 56B, no los 35B que indica el nombre. El repositorio ocupa 32,2 GB y la model card declara un tamaño de 30,00 GiB tras la cuantización de 4 bits con group_size=64 y tipo affine. El autor afirma haber verificado la conversión mediante una prueba de carga y decodificación con mlx antes de subirla.

La relevancia de esta ficha es limitada: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, no declara licencia, idiomas ni pipeline, y no se han publicado benchmarks. Es un artefacto de cuantización derivado de un modelo base a su vez no documentado, por lo que debe tratarse con cautela en cualquier evaluación de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según el tag `qwen4_moe`; no documentada en la model card) |
| Parametros totales | 55.964.637.075 (aprox. 56B, según safetensors) |
| Parametros activos | no disponible (el nombre indica 3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX, group_size=64, affine (única variante publicada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna más allá del tag `qwen4_moe`, que apunta a un transformer con mezcla de expertos. El nombre comercial sugiere 35B de parámetros totales y 3B activos, pero el recuento real de safetensors (55.964.637.075) contradice esa cifra, de modo que la configuración de expertos, el número de capas, la dimensión oculta y la ventana de contexto no pueden confirmarse. Tampoco hay datos sobre el tokenizador, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF, DPO o ajuste por preferencias.

Lo único documentado es el proceso de cuantización: conversión a 4 bits con MLX, group_size=64 y cuantización afín, verificada mediante una prueba de carga y decodificación en vivo antes de la subida. El modelo base (master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored) tampoco aporta, en la información disponible, detalles de entrenamiento. El sufijo "Uncensored" indica que se ha eliminado o reducido el alineamiento de seguridad, pero no se especifica la metodología (ablación, fine-tuning con datos sin filtrar, etc.).

## Capacidades

- Generación de texto y decodificación autoregresiva verificada mediante la prueba de humo del autor con mlx.
- Capacidades multimodales potenciales: la model card menciona compatibilidad con `mlx-vlm`, lo que sugiere entrada de visión, aunque no se detalla qué modalidades cubre realmente.
- Compatibilidad con servidor OpenAI local: puede exponerse mediante `python -m mlx_lm.server` y consumirse desde Open WebUI, Claude Code, OpenCode o SillyTavern.
- Ejecución en LM Studio con backend MLX.
- Comportamiento sin censura declarado por el nombre y el tag `uncensored`, sin especificar el alcance.
- Tool calling, function calling, agentes multi-paso, modo thinking y soporte multilingüe: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el paquete MLX 4-bit de 30 GiB está pensado para cargarse en equipos Apple Silicon de gama alta (64 GB o más) usando mlx-lm o LM Studio, sin necesidad de GPU dedicada.
- Servidor OpenAI-compatible para herramientas de desarrollo: levantando `mlx_lm.server` en el puerto 8080 se puede conectar Claude Code, OpenCode u otros clientes que esperen una API compatible con OpenAI, útil para probar flujos de codificación asistida en local.
- Experimentación con modelos sin alineamiento: investigadores que estudien el efecto de la eliminación de salvaguardas pueden comparar este derivado con su base, siempre que asuman los riesgos asociados.
- Prototipado de asistentes conversacionales en local: la integración con Open WebUI y SillyTavern permite montar un chat privado sin enviar datos a la nube, adecuado para pruebas de concepto.
- Evaluación de cuantización MLX: sirve como caso de estudio de cómo se comporta un MoE de ~56B cuantizado a 4 bits con group_size=64 en Apple Silicon, comparando calidad y velocidad frente al modelo en precisión completa.
- Pruebas de pipelines multimodales con mlx-vlm: si el modelo base conserva capacidades de visión, este paquete permitiría experimentar con entrada de imágenes en local, aunque la model card no lo confirma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 30 GiB solo para los pesos en 4 bits, más overhead de contexto y caché KV; en la práctica se recomienda un Mac con 48-64 GB de memoria unificada como mínimo.
- GPU recomendadas: Apple Silicon de gama alta (M2 Max, M2 Ultra, M3 Max, M3 Ultra o superiores). No está pensado para GPU NVIDIA, ya que el formato es MLX.
- Cabe en GPU de consumo: no en el sentido habitual; requiere un Mac con memoria unificada amplia, no una RTX 4090 (24 GB) ni similares.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.server`), `mlx-vlm`, LM Studio con backend MLX, y clientes OpenAI-compatibles (Open WebUI, SillyTavern, Claude Code, OpenCode).
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit | 55,96B (safetensors) | no disponible | MLX 4-bit | no disponible | 0 descargas |
| Modelo base (Jumping-Omni-Qwen4-35B-A3B-Uncensored) | no disponible | no disponible | safetensors | no disponible | referenciado como base |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas de la misma categoría (MoE cuantizados para Apple Silicon) sin recurrir a datos no proporcionados.

## Limitaciones y advertencias

- Recuento de parámetros inconsistente: el nombre indica 35B-A3B pero safetensors reporta 55,96B; conviene verificar la configuración real antes de dimensionar hardware.
- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; hay que contactar con el autor o revisar el modelo base.
- Modelo "uncensored": cabe esperar una reducción de las salvaguardas de seguridad, con mayor riesgo de generar contenido dañino, sesgado o inexacto; no apto para producción orientada al público sin filtros adicionales.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia de calidad, razonamiento o robustez frente al modelo base.
- Sin datos de idiomas: no se puede garantizar un rendimiento aceptable en castellano.
- Riesgo de alucinación no cuantificado: al no haber evaluaciones, se desconoce la tasa de errores factuales.
- Cero tracción comunitaria (0 descargas, 0 likes) y publicación reciente: no hay retroalimentación de terceros sobre su funcionamiento real.
- Dependencia del ecosistema MLX: no es portable a vLLM, llama.cpp ni TGI sin reconversión.
- La verificación del autor se limita a una prueba de carga y decodificación, no a una evaluación funcional completa.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Repositorio MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- LM Studio: https://lmstudio.ai
