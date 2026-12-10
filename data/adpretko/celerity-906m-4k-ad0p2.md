# adpretko/celerity-906m-4k-ad0p2

## Resumen

Celerity 906M — 4k — ad0p2 es un checkpoint de un modelo de lenguaje de aproximadamente 906 millones de parámetros, publicado por el usuario adpretko en Hugging Face. Se trata de la conversión a formato Hugging Face de un checkpoint originalmente entrenado en formato CS (Cerebras) dentro del entorno de experimentación cbcore 2.6.0, correspondiente al checkpoint número 29117. El modelo forma parte de la familia Celerity y está entrenado sobre CommonPile, un corpus de datos de dominio público.

La variante concreta que documenta esta ficha corresponde a una longitud de secuencia de 4k tokens y a una configuración de attention dropout identificada como ad0p2 (probablemente 0,2). Esta revisión sustituye a una versión anterior del mismo tamaño entrenada sobre un pool HDF5 repetido y de tamaño insuficiente; la nueva revisión se describe como un rerun corregido sin repetición de datos (experimento cp_906_msl4k_norepeat).

El modelo emplea código de modelado propio de Celerity, por lo que requiere cargarse con `trust_remote_code=True`. Es relevante para quienes investigan el ecosistema Cerebras y las conversiones de checkpoints entre formatos, así como para experimentación con modelos de menos de mil millones de parámetros entrenados sobre datos libres de derechos. La información pública disponible es muy limitada: no se documentan licencia, idiomas ni resultados de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (implementación custom Celerity; detalles no disponibles) |
| Parámetros totales | 906 M (aproximado, según el nombre del modelo) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (4k) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors/PyTorch con código de modelado custom (repo de 3,6 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de indicar que se trata de un modelo Celerity con código de modelado personalizado. Por el nombre y el tamaño se infiere un transformer decoder-only de aproximadamente 906 millones de parámetros, pero no se especifican número de capas, dimensión oculta, número de cabezas de atención, tipo de normalización ni activación. Tampoco se documenta si emplea atención lineal, decodificación especulativa u otras innovaciones.

En cuanto al entrenamiento, el checkpoint proviene del experimento cp_906_msl4k_norepeat, un rerun corregido del entrenamiento de 906M sobre CommonPile sin repetición de datos. La revisión sustituye a una versión anterior entrenada sobre un pool HDF5 repetido de tamaño insuficiente. Se desconoce el número total de tokens vistos, la composición exacta del dataset más allá de CommonPile, y si hubo fases de RLHF, DPO o instrucción tuning. La variante ad0p2 indica una configuración de attention dropout, probablemente 0,2, aplicada durante el entrenamiento. La conversión desde el formato CS de Cerebras se realizó con coincidencia estricta de claves del checkpoint.

## Capacidades

- Generación de texto autoregresiva con contexto de hasta 4096 tokens.
- Entrenamiento sobre CommonPile, corpus de contenido de dominio público, lo que condiciona el estilo y la cobertura temática de sus respuestas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; no se indica qué idiomas cubre el entrenamiento.
- No se documenta modo thinking, visión, audio ni otras capacidades especiales.
- Al ser un checkpoint base sin evidencias de instrucción tuning, se espera que funcione principalmente como modelo de continuación de texto más que como asistente conversacional.

## Casos de uso

- Investigación sobre conversión de checkpoints Cerebras a Hugging Face: el modelo sirve como referencia práctica para reproducir el pipeline de conversión con coincidencia estricta de claves y validar el código de modelado custom.
- Experimentación con modelos de menos de mil millones de parámetros: útil para estudiar el comportamiento de modelos pequeños entrenados sobre datos de dominio público en tareas de continuación de texto.
- Evaluación de datos CommonPile: permite analizar qué tipo de conocimiento y estilos reproduce un modelo entrenado exclusivamente sobre este corpus.
- Fine-tuning académico: su tamaño (906M) permite ajuste completo o LoRA en una única GPU de gama alta, lo que lo hace adecuado para experimentos de adaptación a dominios concretos.
- Generación de texto en entornos con restricciones de cómputo: con cuantización adecuada podría desplegarse en GPU de consumo, aunque no se documentan formatos GGUF ni cuantizaciones publicadas.
- Estudio de ablaciones de dropout de atención: la variante ad0p2 facilita comparaciones controladas frente a otras variantes del mismo experimento disponibles en el historial del repositorio.
- Reproducibilidad de experimentos cbcore 2.6.0: sirve como artefacto de referencia para validar resultados del entorno de entrenamiento Cerebras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,8 GB solo para pesos, más memoria para activaciones y caché KV (con 4k de contexto, el total práctico se sitúa en torno a 2,5-4 GB según implementación).
- VRAM estimada en fp32: aproximadamente 3,6 GB para pesos, más overhead.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; A100, H100 o RTX 4090 ofrecen margen amplio y buen throughput.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, siempre que el código custom sea compatible con la pila de inferencia elegida.
- Opciones de despliegue: al requerir `trust_remote_code=True` y código de modelado propio, la integración con vLLM, TGI, llama.cpp u Ollama no está garantizada; el despliegue más seguro es mediante Transformers con el código del repositorio. No se documentan conversiones a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 906M — 4k — ad0p2 | ~906 M | 4096 | no disponible | Hugging Face, código custom |
| TinyLlama 1.1B | 1,1 B | 2048 | Apache 2.0 | Hugging Face, amplio ecosistema |
| Qwen2.5 0.5B | 0,5 B | 32768 | Apache 2.0 | Hugging Face, soporte en vLLM, llama.cpp, Ollama |
| SmolLM2 1.7B | 1,7 B | 8192 | Apache 2.0 | Hugging Face, soporte amplio |

La comparación es estructural: los modelos alternativos cuentan con licencias explícitas, contextos mayores y compatibilidad con herramientas de inferencia estándar, mientras que Celerity 906M carece de licencia documentada y depende de código custom. No hay datos de rendimiento que permitan comparar calidad.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse permiso para uso comercial ni para redistribución; es imprescindible contactar con el autor antes de cualquier uso en producción.
- Idiomas no documentados: no se puede garantizar calidad en castellano ni en ningún otro idioma concreto.
- Riesgo de alucinación: al ser un checkpoint base entrenado sobre CommonPile, es probable que genere afirmaciones factualmente incorrectas sin mecanismos de verificación.
- Sesgos: el corpus CommonPile está compuesto por contenido de dominio público, lo que puede introducir sesgos de representación y de época; no se documenta ninguna mitigación.
- Dependencia de `trust_remote_code=True`: ejecutar código de modelado custom implica riesgos de seguridad y de compatibilidad con futuras versiones de Transformers.
- Contexto limitado a 4k tokens, insuficiente para tareas de documentos largos o conversaciones extensas.
- Sin evidencia de instrucción tuning ni de alineación: no es adecuado como asistente conversacional sin ajuste previo.
- Ecosistema mínimo: 8 descargas y 0 likes en el momento de la consulta, sin integraciones conocidas en vLLM, llama.cpp u Ollama.
- Repositorio de 3,6 GB para un modelo de 906M: el tamaño sugiere pesos en precisión alta o artefactos adicionales; conviene revisar el contenido antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-906m-4k-ad0p2
- CommonPile (corpus de entrenamiento): https://huggingface.co/datasets/common-pile/comma-v0
- Cerebras (formato CS de origen): https://www.cerebras.ai
- Transformers, carga con código remoto: https://huggingface.co/docs/transformers/main/en/models#custom-models
