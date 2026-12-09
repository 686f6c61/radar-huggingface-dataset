# lugman/Qwen2.5-1.5B-KK-EGR-Luna

## Resumen

Qwen2.5-1.5B-KK-EGR-Luna es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario lugman en Hugging Face. Se trata de un modelo de generacion de texto de 1.543.714.304 parametros (1,5 mil millones) construido sobre la arquitectura Qwen2 de Alibaba, y entrenado con la libreria Unsloth y TRL de Hugging Face, segun indica el propio autor en la model card. El nombre del repositorio sugiere un ajuste orientado a un dominio o conjunto de datos especifico ("KK-EGR-Luna"), aunque la model card no detalla la composicion de los datos de entrenamiento.

El modelo hereda las capacidades del Qwen2.5-1.5B-Instruct original: generacion de texto conversacional, razonamiento basico y soporte multilingue limitado. Al ser un fine-tuning sobre la variante Instruct, mantiene el formato de chat y la ventana de contexto de la familia Qwen2.5, aunque el autor no documenta cambios en dichas capacidades.

La relevancia de esta ficha es limitada: el modelo no registra descargas ni likes en el momento de la consulta, la model card es minimalista y no aporta informacion sobre el dataset de ajuste, hiperparametros ni evaluaciones. Es util como ejemplo de fine-tuning ligero con Unsloth, pero no como modelo de produccion sin una evaluacion adicional por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, segun la documentacion de Qwen) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el modelo base admite cuantizacion GGUF/AWQ via herramientas externas |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, con 1,5 mil millones de parametros. Segun la model card, fue entrenado con Unsloth y la libreria TRL de Hugging Face, lo que indica un proceso de fine-tuning supervisado (SFT) o posiblemente DPO/ORPO sobre el modelo base unsloth/Qwen2.5-1.5B-Instruct. El autor afirma que el entrenamiento fue "2x faster" gracias a Unsloth, pero no se especifican el numero de tokens de entrenamiento, la composicion del dataset, la duracion del entrenamiento ni los hiperparametros utilizados.

No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.) mas alla de las propias de la arquitectura Qwen2. El modelo base Qwen2.5-1.5B-Instruct incorpora tecnicas como RoPE, SwiGLU y atencion con sesgo QKV, pero la model card no confirma si el fine-tuning modifica alguna de estas caracteristicas. Tampoco se indica si se aplico RLHF o DPO tras el ajuste supervisado.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones, gracias al ajuste Instruct del modelo original.
- Generacion de codigo y matematicas a nivel basico, limitado por el tamano de 1,5B parametros.
- Soporte de tool calling / function calling: no documentado en la model card; el modelo base Qwen2.5-1.5B-Instruct lo soporta, pero no se confirma que el fine-tuning lo preserve.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: la model card declara unicamente ingles ("en"), aunque el modelo base Qwen2.5 es multilingue; el fine-tuning podria haber reducido el soporte a otros idiomas.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo cabe en GPUs de consumo y permite iterar sobre prompts y formatos de chat sin infraestructura dedicada, gracias a sus 1,5B parametros.
- Fine-tuning adicional sobre dominios especificos: al ser un modelo pequeno y con licencia Apache 2.0, sirve como punto de partida para ajustes con Unsloth en entornos con recursos limitados.
- Generacion de texto en aplicaciones de bajo coste: tareas como resumen, reescritura o clasificacion simple donde la latencia y el coste por token son criticos.
- Educacion e investigacion: analisis de como un fine-tuning sobre Qwen2.5-1.5B-Instruct afecta al comportamiento del modelo, comparando con el base.
- Despliegue en edge o dispositivos con poca VRAM: al poder cuantizarse a 4 bits (aprox. 1 GB), es viable en GPUs integradas o incluso CPU con llama.cpp.
- Generacion de respuestas en chatbots de dominio cerrado: si el ajuste "KK-EGR-Luna" esta orientado a un nicho concreto, podria usarse en atencion al cliente o asistentes internos de ese dominio, previa evaluacion.
- Experimentacion con pipelines de Hugging Face: el tag `text-generation-inference` y `endpoints_compatible` facilita su despliegue en TGI o Inference Endpoints para pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB (1,543B parametros x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 1,6 GB.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4_K_M): aproximadamente 1,0-1,2 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) para FP16; para 4 bits basta con 2 GB. GPUs de datacenter (A100, H100) no son necesarias y estarian infrautilizadas.
- Cabe en GPU consumer: si, en practicamente todas las GPUs modernas, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (nativo), vLLM, llama.cpp (previa conversion a GGUF), Ollama (previa conversion), TGI (tag `text-generation-inference`), Hugging Face Inference Endpoints (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; para un modelo de 1,5B en una RTX 4090 se espera un throughput de cientos a miles de tokens por segundo, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-EGR-Luna (este) | 1,543B | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Fine-tuning no documentado |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | 32.768 tokens (segun Qwen) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo oficial de Alibaba, con benchmarks publicados |
| Llama 3.2 1B Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, muy usado | Requiere aceptar licencia; buen rendimiento en ingles |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa ligera de Hugging Face, con benchmarks publicados |
| Gemma 2 2B IT | 2,6B | 8.192 tokens | Gemma Terms of Use | Hugging Face, requiere aceptacion | Mayor tamano, buen rendimiento en razonamiento |

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, los hiperparametros ni el proceso de evaluacion, por lo que el comportamiento real del modelo es incierto.
- El modelo declara unicamente soporte de ingles; el fine-tuning podria haber degradado el multilingusimo del base Qwen2.5.
- Riesgo de alucinacion inherente a modelos de 1,5B parametros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- No se confirma que el fine-tuning preserve el soporte de tool calling del modelo base; verificar antes de usar en pipelines de agentes.
- El modelo no registra descargas ni likes, lo que sugiere ausencia de validacion por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5 conviene revisar los terminos del modelo base (tambien Apache 2.0) y las licencias de las herramientas usadas (Unsloth, TRL).
- El nombre "KK-EGR-Luna" no se explica en la model card; podria indicar un dominio especifico no documentado.
- No apto para produccion sin una evaluacion propia en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-EGR-Luna
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL: https://github.com/huggingface/trl
- Documentacion de Qwen2.5: https://qwen.readthedocs.io/
