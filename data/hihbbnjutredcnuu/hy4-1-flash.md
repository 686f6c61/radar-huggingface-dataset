# hihbbnjutredcnuu/Hy4.1-flash

## Resumen

Hy4.1-flash es un modelo de lenguaje multimodal con arquitectura Mixture-of-Experts (MoE) desarrollado por Tencent Hunyuan. Acepta entradas de texto e imagen y genera texto, con un total de 220.257.630.765 parámetros según los metadatos del Hub, de los cuales solo unos 12.000 millones se activan por token. Esto lo sitúa en la categoría de modelos de gran escala pero con coste de inferencia reducido, pensado para despliegues de producción con presupuesto ajustado.

El modelo destaca por una ventana de contexto de hasta 1.048.576 tokens (1M), una columna vertebral de 42 capas con atención híbrida (atención dispersa intercalada con atención de ventana deslizante en proporción 1:3), y una innovación poco habitual: una tabla de embeddings de n-gramas (bigramas y trigramas) recuperados mediante búsquedas hash multi-cabeza, denominada Engram, que aporta unos 63.500 millones de parámetros adicionales. Incluye además un draftedor de 5 capas (DFly2.1, 0.85B parámetros) para decodificación especulativa de contexto largo.

Su relevancia actual reside en que combina contexto de 1M tokens, multimodalidad nativa y activación dispersa (16 de 512 expertos enrutados por token), lo que permite Servir capacidades de razonamiento y agente con menor huella de cómputo que un modelo denso equivalente. La licencia es Tencent Hy License, de tipo "other", por lo que conviene revisar sus términos antes de un uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atención híbrida (dispersa + ventana deslizante, MLA) y encoder de visión |
| Parametros totales | 220.257.630.765 (155.5B backbone + 63.5B Engram + 0.43B ViT + 0.85B DFly2.1) |
| Parametros activos | 11.3B texto + 0.43B visión por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | no disponible en la información proporcionada; existe repositorio GGUF de terceros |
| Idiomas soportados | no disponible (la model card enlaza README en chino e inglés) |
| Licencia | Tencent Hy License (tipo "other") |
| Formato de pesos | safetensors; GGUF disponible en repositorio de terceros |

## Arquitectura y entrenamiento

La columna vertebral lingüística tiene 42 capas: una capa densa y 41 capas MoE. Cada capa MoE dispone de 512 expertos enrutados y 1 experto compartido, activándose 16 expertos enrutados por token. Los expertos operan en un espacio latente de dimensión 1.536 (LatentMoE), y el tamaño intermedio del experto es también 1.536. El tamaño oculto es 3.072 y el vocabulario, 120.832. Las conexiones residuales usan iHC (identity Hyper-Connections) con 4 flujos residuales.

La atención es híbrida: 12 capas de atención dispersa y 30 de atención de ventana deslizante, con patrón de capas 2 sparse → 10 × (3 SWA → sparse). Ambas usan Multi-head Latent Attention (MLA) con q_lora_rank 1.024, kv_lora_rank 512, dimensión de cabeza QK de 192+64 (RoPE) y dimensión de valor 256. La atención dispersa selecciona hasta 2.048 tokens mediante selección a nivel de grupo; la SWA usa una ventana causal de 512 tokens (511 precedentes + actual). El codificado posicional es MRoPE intercalado para multimodalidad.

El bloque Engram añade representaciones aprendidas de bigramas y trigramas mediante 8 cabezas hash por orden de n-grama, con vocabulario hash de 10,3M por cabeza y dimensión de embedding de 768 por orden (8 × 96), inyectadas en las capas 1, 11, 21 y 31 (índices desde 0). La tabla de parámetros de Engram suma 63,4B. El codificador de visión tiene 27 capas, tamaño oculto 1.152, intermedio 4.304, 16 cabezas de atención, patch de 16×16, embedding posicional de 128×128 y fusión de características 2×2, conectado a la columna vertebral mediante un proyector MLP. El drafter DFly2.1 reutiliza la caché KV e índices dispersos del modelo objetivo para decodificación especulativa de bajo coste constante.

No se proporciona en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Solo se menciona una evaluación interna de bits-per-byte (BPB) en validación de código y agente, representada en una imagen de la model card.

## Capacidades

- Generación de texto y razonamiento a partir de entradas de texto e imagen (pipeline image-text-to-text).
- Comprensión de imágenes mediante encoder de visión SigLIP2-So400m-Patch16-Res512 adaptado.
- Contexto de hasta 1M tokens para documentos y conversaciones extensas.
- Modo instructivo/conversacional (tag instruct).
- Soporte de agentes y uso de ordenador (la model card dedica secciones a "computer use" y "frontend development").
- Capacidad multilingüe: no se detalla en la información disponible; la model card enlaza README en chino e inglés.
- Tool calling / function calling: no se documenta explícitamente en la información proporcionada.
- Decodificación especulativa de contexto largo mediante el drafter DFly2.1 integrado.
- Etiquetas think: no se mencionan en la información disponible.

## Casos de uso

- Atención al cliente con historial largo: el modelo puede gestionar conversaciones multi-turno y resúmenes de tickets extensos gracias a su ventana de 1M tokens, evitando truncar el contexto.
- Análisis de documentos largos con imágenes: extracción de información de informes PDF escaneados, facturas o manuales técnicos combinando texto e imagen en una sola pasada de hasta 1M tokens.
- Desarrollo frontend asistido: la model card destaca mejoras en desarrollo frontend; se puede integrar en editores o asistentes que generen y revisen componentes de interfaz a partir de capturas de pantalla y especificaciones.
- Automatización de uso de ordenador (computer use): el modelo puede actuar como agente que interpreta capturas de pantalla y decide acciones en flujos de trabajo de automatización, una de las áreas que la model card señala como mejoradas frente a Hy4.
- Chat multimodal sobre imágenes de producto o soporte: un asistente que responde preguntas sobre fotografías enviadas por el usuario, con contexto conversacional largo.
- Servicio de inferencia económico en producción: con solo 11,3B parámetros activos de texto, es adecuado para despliegue con vLLM o SGLang tras revisar requisitos de VRAM y cuantización.
- Investigación sobre mecanismos de n-gram embedding: el componente Engram permite estudiar cómo las representaciones de bigramas y trigramas afectan a la perplejidad en tareas de código y agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una figura de bits-per-byte (BPB) en validación interna de código y agente, sin valores numéricos en el texto proporcionado.

## Requisitos de hardware

- Peso completo en safetensors: 440,5 GB en el repositorio del Hub; la carga en precisión nativa requiere un entorno multi-GPU de gran memoria.
- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 220.257.630.765 parámetros totales, una cuantización de 4 bits rondaría los 110-120 GB, y de 8 bits unos 220 GB, como estimación orientativa no confirmada por el autor.
- GPU recomendadas: no especificadas en la información proporcionada; por tamaño, se requerirían nodos con múltiples GPU de 80 GB (A100/H100) o superiores.
- Cabe en GPU de consumo: no en configuración completa; solo cabría en GPU de consumo con cuantizaciones muy agresivas y descarga de pesos, no confirmado.
- Opciones de despliegue: transformers, vLLM, SGLang, y un repositorio GGUF de terceros (AngelSlim/Hy4.1-flash-GGUF) para llama.cpp u Ollama.
- Decodificación especulativa: DFly2.1 integrado para reducir latencia en contexto largo; no se proporcionan cifras de throughput ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash | 220.257.630.765 (con Engram) | 11,3B texto + 0,43B vision | 1M tokens | Tencent Hy License | Hugging Face, ModelScope, AtomGit |
| Hy4 (referencia citada) | no disponible | no disponible | no disponible | no disponible | no disponible en esta ficha |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar con Hy4, del que la model card menciona tres cambios arquitectónicos (atención híbrida, LatentMoE y Engram) sin dar cifras de parámetros ni benchmarks. No se dispone de datos suficientes para comparar con otros modelos MoE de escala similar.

## Limitaciones y advertencias

- Licencia Tencent Hy License de tipo "other": es necesario revisar el texto completo en el enlace de licencia antes de cualquier uso comercial; no se garantiza permiso comercial por defecto.
- Riesgo de alucinación habitual en modelos generativos de gran escala; no se documentan mecanismos específicos de mitigación en la información disponible.
- Idiomas soportados no documentados: aunque la model card enlaza README en chino e inglés, no se confirma la calidad en castellano u otros idiomas.
- La ventana declarada de 1M tokens no implica que la calidad se mantenga uniformemente en toda su longitud; no hay evidencia publicada en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- El repositorio donde se publica esta ficha (hihbbnjutredcnuu/Hy4.1-flash) tiene 0 descargas y 0 "likes" y muestra fecha de creación el 2026-12-30; la model card apunta a los repositorios oficiales de Tencent, por lo que conviene verificar la procedencia de los pesos antes de usarlos en producción.
- El tamaño del repositorio (440,5 GB) exige almacenamiento y ancho de banda considerables para su descarga.
- Tool calling y function calling no están documentados explícitamente; no asumir su soporte sin validación.
- No se publican resultados de benchmarks independientes ni requisitos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/hihbbnjutredcnuu/Hy4.1-flash
- Repositorio oficial citado en la model card: https://huggingface.co/tencent/Hy4.1-flash
- Licencia: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- README en chino: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
- Página oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- GGUF de terceros: https://huggingface.co/AngelSlim/Hy4.1-flash-GGUF
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
