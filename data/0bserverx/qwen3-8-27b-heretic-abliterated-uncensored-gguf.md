# 0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF es una familia de cuantizaciones GGUF de un modelo derivado de Qwen/Qwen3.8-27B, publicado por el usuario 0bserverx en Hugging Face. No es un modelo entrenado desde cero: es el resultado de aplicar abliteration (eliminación quirúrgica de la dirección de rechazo en el espacio de activaciones) sobre el modelo base, primero mediante una pasada de ARA de Tim Rohrbaugh (trohrbaugh) y después con dos pasadas adicionales de ARA en el peso completo para eliminar los rechazos residuales.

El modelo conserva la arquitectura Qwen3.8 de 27B parámetros totales (26.895.998.464 según los metadatos del Hub), con arquitectura `qwen3_5_text` de tipo híbrido Gated DeltaNet: 64 capas, de las cuales 16 son de atención estándar y 48 de atención lineal Gated DeltaNet, con 24 cabezas de atención, 4 KV heads (GQA), head_dim 256, hidden size 5120 y un vocabulario de 248.320 tokens. La longitud de contexto declarada es de 262.144 tokens (262K).

La relevancia de esta publicación se debe a dos factores: el volumen de descargas (más de 6,5 millones) y el enfoque técnico documentado. Frente a la abliteration clásica de una sola dirección, el autor usa ARA (Arbitrary-Rank Ablation, implementado en el proyecto `p-e-w/heretic`), que formula la eliminación del rechazo como una optimización de matrices de peso con LBFGS. Según la model card, esto permite reducir los rechazos frente a prompts dañinos de 3/100 (modelo fuente) a 0-1/100 con un daño conductual medido (KL) de aproximadamente 0,0085.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet (`qwen3_5_text` de la familia Qwen3.8); 64 capas: 16 de atención estándar y 48 de atención lineal Gated DeltaNet |
| Parametros totales | 26.895.998.464 (~27B), según metadatos del Hub |
| Parametros activos | No disponible (no es un modelo MoE según la información proporcionada) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | GGUF cuantizado con imatrix; familia recomendada `*-multilingual*.gguf`, 53 rutas GGUF RVN heredadas y archivos `*-mtp.gguf` con cabecera MTP embebida; tamaños concretos de cuantización no disponibles |
| Idiomas soportados | No disponible (la model card no detalla la lista de idiomas; la familia de cuantización recomendada se denomina "multilingual") |
| Licencia | Apache-2.0 (heredada de Qwen3.8-27B) |
| Formato de pesos | GGUF (llama.cpp) y safetensors (tags del repositorio: transformers, safetensors, gguf) |

Datos adicionales declarados en la model card: hidden size 5120, 24 cabezas de atención, 4 KV heads (GQA), head_dim 256, vocabulario de 248.320 tokens, modelo base Qwen/Qwen3.8-27B, fuente de la abliteration `trohrbaugh/Qwen3.8-27B-heretic-ara`. Tamaño del repositorio: 3991,7 GB.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un modelo de 27B parámetros con arquitectura híbrida que combina 16 capas de atención estándar con 48 capas de atención lineal Gated DeltaNet (delta net con compuerta), lo que reduce el coste cuadrático de la atención estándar en la mayor parte de la red y permite sostener un contexto declarado de 262K tokens. Los detalles sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada; esta publicación no reentrena el modelo, solo modifica pesos.

La innovación técnica reside en el proceso de abliteration. Sobre la fuente `trohrbaugh/Qwen3.8-27B-heretic-ara` (ARA con KL 0,0535 y 3/100 rechazos), el autor aplica dos pasadas adicionales de ARA sobre el peso completo. ARA, implementado en el proyecto `p-e-w/heretic`, trata la eliminación de rechazos como un problema de optimización de matrices: para cada módulo objetivo (out-projection de atención y down-projection del MLP) recoge activaciones de prompts benignos y dañinos y, con un optimizador LBFGS, reescribe la matriz de pesos para (1) preservar las salidas ante prompts benignos (minimizando la KL), (2) acercar las salidas ante prompts dañinos a la variedad de salidas de prompts benignos mediante distancias k-NN, y (3) alejar además las salidas dañinas de las salidas originales dañinas para sobrecorregir mecanismos de rechazo multi-etapa. El resultado declarado es KL ≈ 0,0085 y 0-1/100 rechazos. La model card menciona además que el soporte de Tim Rohrbaugh en el código de heretic (preservación de normas de fila y manejo del híbrido MoE/DeltaNet de Qwen3.5) hizo viable la abliteration de capas DeltaNet.

## Capacidades

- Generación de texto conversacional en pipelines de text-generation, compatible con los endpoints y la API de transformers.
- Razonamiento y control de "thinking" según la plantilla de chat oficial de Qwen3.8 embebida en los GGUF; la model card indica que los archivos multilingual y las 53 rutas GGUF RVN pasaron una verificación por archivo de tool-calling y control de thinking con API compatible con OpenAI.
- Tool calling / function calling, validado por archivo según la model card.
- Decodificación especulativa mediante la cabecera MTP (NextN) del modelo Qwen3.8, embebida en los archivos `*-mtp.gguf`.
- Capacidades multilingües presumibles por la familia de archivos recomendada, aunque la lista exacta de idiomas no está disponible.
- Generación sin censura por diseño en las categorías eliminadas en la abliteration; la model card indica que ciertas barreras de seguridad se mantienen intencionadamente.
- Escritura creativa y roleplay orientados a público adulto (18+), según el uso previsto declarado por el autor.
- Contexto largo de 262K tokens, útil para documentos extensos y conversaciones multipartida.

## Casos de uso

- Escritura creativa y narrativa extensa: la ventana de 262K tokens permite mantener tramas, personajes y estilo a lo largo de novelas completas o sagas, con la reducción de reclamos de censura que busca el autor.
- Roleplay y simulaciones de personaje: el modelo está etiquetado explícitamente para roleplay y conversación sin filtros, con control de plantilla oficial de Qwen3.8 para turnos multiusuario.
- Investigación sobre seguridad y alineación: disponer de una versión abliterada con KL bajo (≈0,0085) y recuento de rechazos medido (0-1/100) permite estudiar qué circuitos de rechazo se eliminan y cuánto degrada el modelo, comparando frente al base y frente a la fuente ARA.
- Evaluación comparativa de técnicas de abliteration: la documentación del proceso (ARA de una a tres pasadas) sirve como referencia reproducible para medir el compromiso entre rechazos eliminados y daño conductual.
- Despliegue local en llama.cpp: al distribuirse en GGUF, el modelo puede ejecutarse con llama.cpp, Ollama o servidores compatibles con GGUF en estaciones de trabajo sin depender de infraestructura en la nube.
- Pipelines con tool calling: los GGUF verificados frente a la plantilla oficial permiten integrar el modelo en flujos de agentes y llamadas a función en entornos OpenAI-compatibles.
- Decodificación especulativa de baja latencia: los archivos `*-mtp.gguf` incluyen la cabecera MTP del modelo base para acelerar la generación en llama.cpp.
- Generación abierta para creación de contenido adulto en entornos legales: el autor lo declara para audiencias 18+ bajo responsabilidad del usuario y las leyes locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas internas del proceso de abliteration: KL ≈ 0,0085 y 0-1/100 rechazos frente a prompts dañinos, frente a KL 0,0535 y 3/100 rechazos de la fuente `trohrbaugh/Qwen3.8-27B-heretic-ara`. No hay datos de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica para las cuantizaciones de este repositorio. Como referencia orientativa de un modelo de 27B en GGUF, las cuantizaciones de 4 bits suelen situarse en torno a 16-18 GB de VRAM, las de 5-6 bits en 20-24 GB y las de 8 bits en torno a 30 GB; estos rangos son aproximaciones generales, no datos publicados en la ficha.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del modelo, emplean un modelo de 27B en cuantización 4 bits con ventana de 262K requeriría GPUs de gama alta (por ejemplo, A100 40/80 GB, H100, RTX 4090/A5000 con cuantización agresiva); no hay confirmación del autor.
- ¿Cabe en GPU de consumo? Posible con cuantizaciones de 4 bits o inferiores en GPUs con 24 GB o más, aunque el contexto de 262K eleva mucho la memoria de la caché KV; no hay pruebas publicadas en la model card.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama y servidores GGUF compatibles con API de OpenAI; los tags incluyen transformers, pero el repositorio está orientado a GGUF. Los archivos `*-mtp.gguf` habilitan decodificación especulativa en llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF (RVN) | ~27B (26.895.998.464) | 262K | KL ≈ 0,0085; rechazos 0-1/100; sin benchmarks estándar publicados | Apache-2.0 | GGUF en Hugging Face, >6,5 M descargas, 1140 likes |
| trohrbaugh/Qwen3.8-27B-heretic-ara | ~27B | 262K (heredado) | KL 0,0535; rechazos 3/100; sin benchmarks estándar | Apache-2.0 (heredada) | HF; es la fuente de este modelo y está superada por RVN según el autor |
| trohrbaugh/Qwen3.8-27B-heretic (original) | ~27B | 262K (heredado) | No disponible | Apache-2.0 (heredada) | HF; se conserva en este repositorio como archivo legacy `Qwen3.8-27B-Heretic-Q4_K_M.gguf` |
| Qwen/Qwen3.8-27B (base) | ~27B | 262K | No disponible | Apache-2.0 | HF; modelo base sin abliteration |

Nota: la model card menciona como sucesor de nueva generación el modelo RVN Qwen4-35B-A3B (abliteración de un MoE de 35B con evaluación publicada), pero no ofrece datos comparativos detallados.

## Limitaciones y advertencias

- Reducción intencionada de barreras de seguridad: el autor advierte que el modelo no es apto para todas las audiencias y lo destina a público adulto (18+) en investigación, escritura creativa, roleplay y generación sin censura.
- Riesgo elevado de responder a solicitudes dañinas: la abliteration elimina mecanismos de rechazo que el modelo base tenía entrenados; determinadas barreras se mantienen, pero el margen de seguridad es menor que en el base.
- Riesgo de alucinación: no hay datos sobre tasas de alucinación; al tratarse de un modelo de 27B con abliteration (KL bajo pero no nulo) conviene validar salidas factuales.
- Sesgos: no disponibles; se heredan los del modelo base Qwen3.8-27B, no documentados en la información proporcionada.
- Idiomas: la lista soportada no está disponible; la familia recomendada se denomina "multilingual" pero sin detalle.
- Licencia: Apache-2.0 permite uso comercial, pero el autor añade responsabilidad legal local y la advertencia 18+; conviene revisar la política de la infraestructura (Hugging Face, proveedores) antes de desplegarlo.
- Historial del repositorio: los archivos legacy provienen de una abliteration anterior (fuente `trohrbaugh/Qwen3.8-27B-heretic`) y están superados por los cuantizados RVN; el autor recomienda usar los RVN para nuevos despliegues.
- Compatibilidad de plantilla: la model card indica que los GGUF multilingual y las 53 rutas legacy RVN embebieron la plantilla oficial de chat de Qwen3.8 tras una verificación por archivo; conviene comprobar la versión del archivo descargado.
- Tamaño del repositorio (3991,7 GB): el alojamiento completo es enorme; para despliegues locales es necesario descargar únicamente los archivos GGUF concretos que se vayan a usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fuente de la abliteration ARA (Tim Rohrbaugh): https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Herramienta heretic (implementación de ARA): https://github.com/p-e-w/heretic
- Sucesor anunciado en la model card (RVN Qwen4-35B-A3B): https://huggingface.co/0bserverx/Qwen4-35B-A3B-RVN-Abliterated-Uncensored
