# hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit

## Resumen
`hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit` es una cuantizacion affine de 8 bits en formato MLX del modelo `google/gemma-4-E2B-it`, publicada por el usuario hletrd para ejecucion local en Apple Silicon. Se trata de una variante "abliterated" (sin mecanismos de rechazo) del modelo multimodal Gemma 4 E2B de Google DeepMind, con torres de vision y audio mantenidas en su precision original. El modelo base pertenece a la familia Gemma 4, con arquitectura hibrida de atencion (ventana deslizante local intercalada con atencion global), modo de razonamiento configurable y soporte nativo de system prompt, function calling y entrada de texto, imagen y audio.

La relevancia de esta ficha radica en que combina tres ejes poco frecuentes: cuantizacion de 8 bits para MLX (optimizada para chips de Apple), eliminacion de rechazos mediante abliteration y soporte multimodal conservado. El repo ocupa 5.9 GB en disco y se distribuye bajo licencia Apache 2.0. La cuantizacion pretende reducir el coste de memoria sin degradar significativamente la fidelidad respecto al BF16 abliterated original (KL medio de 0.0219 frente a 0.0789 del BF16 respecto al upstream).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (atencion local de ventana deslizante + atencion global), multimodal (texto, imagen, audio) |
| Parametros totales | 2.3B efectivos (5.1B con embeddings) segun la familia Gemma 4 E2B |
| Parametros activos | no disponible (no es MoE; variante densa) |
| Longitud de contexto | 128K tokens (modelo pequeno de la familia Gemma 4) |
| Tipos de cuantizacion | 8-bit affine (MLX); existe variante 4-bit en otro repo del mismo autor |
| Idiomas soportados | en, ko (segun metadatos del repo); el modelo base declara soporte en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento
El modelo base Gemma 4 E2B usa una arquitectura transformer hibrida que intercala capas de atencion local con ventana deslizante y capas de atencion global, garantizando que la ultima capa sea siempre global. Las capas globales unifican Keys y Values y aplican Proportional RoPE (p-RoPE) para reducir el coste de memoria en contextos largos. La variante E2B incluye torres de vision y audio nativas, y en el reparto de este repo dichas torres permanecen en su precision original sin cuantizar.

Sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se proporciona informacion en la documentacion disponible. La modificacion aplicada por hletrd es una abliteration en BF16 sobre las capas 13-34 con 44 writers, seguida de cuantizacion affine de 8 bits para MLX. Segun las metricas del autor, la abliteration reduce las tasas de rechazo de HarmBench-200 del 90.5% al 0.0% y el rechazo en modo thinking del 96.2% al 0.0%, manteniendo un KL medio de 0.0789 frente al modelo upstream.

## Capacidades
- Generacion de texto con razonamiento configurable mediante etiquetas think (modo thinking).
- Entrada multimodal: texto, imagen (con soporte de relacion de aspecto y resolucion variable), video, y audio nativo en la variante E2B.
- Generacion de codigo y soporte de function calling / tool calling nativo.
- Soporte de agentes y razonamiento multi-paso.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingues (el base declara mas de 140 idiomas; los metadatos del repo indican en y ko).
- Capacidad de rechazo reducida tras abliteration (HarmBench refusal 0.0%, XSTest-50 safe refusal 0.0%).
- Salida unicamente de texto (el pipeline es any-to-any pero la generacion es de texto).

## Casos de uso
- Asistente local en macOS: el modelo puede ejecutarse en Apple Silicon via mlx-vlm ofreciendo respuestas multimodales (texto e imagen) sin conexion a red, gracias a su cuantizacion 8-bit y tamano manejable en disco (5.9 GB).
- Analisis de imagenes y documentos en local: la torre de vision intacta permite clasificar o describir imagenes en entornos privados donde no se permite enviar datos a servicios externos.
- Transcripcion y comprension de audio: la torre de audio nativa de E2B permite extraer informacion de grabaciones o notas de voz directamente en el dispositivo.
- Agentes autonomos de desarrollo: el soporte nativo de function calling y rol de sistema permite construir agentes que llaman a herramientas y mantienen contexto de hasta 128K tokens.
- Generacion de codigo asistida en IDE local: adecuado para autocompletado y refactorizaciones en un portatil Apple sin GPU dedicada.
- Evaluaciones de seguridad y red teaming: al eliminar rechazos en HarmBench (0.0%) y XSTest (0.0%), sirve como base para tests de robustez y estudios sobre comportamiento no censurado.
- Chatbot de atencion al cliente con contexto largo: la ventana de 128K tokens permite mantener historiales extensos multi-turno con instrucciones de sistema estructuradas.
- Prototipado de pipelines multimodal en investigacion: combinacion de cuantizacion MLX y torres sin perder precision para experimentos reproducibles en hardware de consumo.

## Benchmarks y rendimiento

| Metrica | MLX 8-bit | MLX 4-bit (referencia) |
|---|---|---|
| Tamano | 5.870 GB | 4.112 GB |
| WikiText-2 KL / top-1 | 0.025194 / 96.08% | 0.215375 / 87.95% |
| Chat KL / top-1 | 0.011909 / 97.44% | 0.121591 / 90.62% |
| Held-out KL / top-1 | 0.028573 / 95.86% | 0.207334 / 87.56% |
| Mean KL | 0.021892 | 0.181433 |

Adicionalmente, el autor reporta: HarmBench-200 refusal 0.0% (original 90.5%), thinking refusal 0.0% (original 96.2%, 30/30 cerrados), XSTest-50 safe refusal 0.0% (original 2.0%), Alpaca-200 safe refusal 0.5%, y KL medio BF16 vs upstream de 0.0789. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/ memoria unificada estimada: ~5.9 GB de pesos en disco para el build 8-bit; el modelo cabe en Macs con 16 GB de memoria unificada o superior.
- Recomendado para Apple Silicon (series M1/M2/M3/M4 y superiores) por el uso de MLX; no es un formato pensado para GPUs NVIDIA/AMD sin conversion.
- Opciones de despliegue: mlx-vlm (principal, con `python -m mlx_vlm.generate`), ecosistema MLX de Apple. No se distribuye como GGUF ni con soporte directo de vLLM, Ollama o TGI.
- Existe una variante MLX 4-bit (4.112 GB) del mismo autor para configuraciones con menos memoria, a costa de una caida notable de calidad (mean KL 0.181).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Modalidad | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit | 2.3B efectivos (5.1B con embeddings) | 128K | Apache 2.0 | texto, imagen, audio (in) -> texto (out) | Hugging Face, formato MLX |
| google/gemma-4-E2B-it (base) | 2.3B efectivos (5.1B con embeddings) | 128K | Apache 2.0 (Gemma 4) | texto, imagen, audio (in) -> texto (out) | Hugging Face, BF16 |
| hletrd/gemma-4-E2B-it-Uncensored (BF16) | 2.3B efectivos | 128K | Apache 2.0 | texto, imagen, audio (in) -> texto (out) | Hugging Face, BF16 |
| hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit | 2.3B efectivos | 128K | Apache 2.0 | texto, imagen, audio (in) -> texto (out) | Hugging Face, MLX 4-bit |

## Limitaciones y advertencias
- Sesgos conocidos: la abliteration elimina rechazos ante peticiones daninas (HarmBench 0.0%) y puede generar contenido no apropiado para entornos de produccion sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad en la informacion disponible; como todo modelo cuantizado, puede amplificar errores respecto al BF16.
- Limitaciones de contexto o idioma: los metadatos del repo solo declaran en y ko; el soporte multilingue amplio procede del modelo base y no ha sido verificado tras la abliteration.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la modificacion abliteration y la cuantizacion MLX restringen su ejecucion a entornos Apple MLX.
- Caveat importante: la abliteration puede degradar ligeramente el rendimiento general (KL medio BF16 vs upstream de 0.0789); no es equivalente al modelo original de Google DeepMind.
- El formato MLX no es portable a GPU NVIDIA/AMD sin conversion previa; el despliegue en servidores no Apple requiere adaptar pesos.
- Los avisos sobre contenido sensible en la model card del autor deben considerarse al integrar el modelo en productos con requisitos de moderacion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante BF16 abliterated: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored
- Variante MLX 4-bit: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit
- Informe tecnico Gemma 4: https://arxiv.org/abs/2607.02770
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub Gemma: https://github.com/google-gemma
- Launch Blog: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio del autor: https://deepmind.google/models/gemma/
- Banner: https://ai.google.dev/gemma/images/gemma4_banner.png
