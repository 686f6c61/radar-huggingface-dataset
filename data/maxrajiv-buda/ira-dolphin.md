# maxrajiv-buda/ira-dolphin

## Resumen

Polar Orca (publicado originalmente como IRA Dolphine bajo el identificador `maxrajiv-buda/ira-dolphin`) es un ajuste fino mediante LoRA del modelo Qwen2.5-3B-Instruct en su variante cuantizada a 4 bits, desarrollado por Rajiv Buda. El objetivo declarado del autor es ofrecer orientación experta en materia de carrera profesional, negocio y tecnologia de forma gratuita, asi como facilitar la comunicacion entre culturas y equipos. Se trata de un proyecto individual, entrenado en una GPU Colab T4 gratuita con Unsloth y TRL.

El modelo hereda la arquitectura transformer densa de Qwen2.5-3B, con 3.085.938.688 parametros totales segun los pesos en safetensors, y conserva la ventana de contexto nativa de la familia Qwen2.5. El ajuste incorpora datos de identidad y de vision propios del proyecto Polar Orca, que segun el autor residen en el cuaderno de entrenamiento y no necesariamente en los pesos publicados.

Su relevancia es limitada en terminos de rendimiento: se trata de un ejercicio de ajuste fino de bajo coste con 13 descargas y sin evaluacion formal por benchmarks. Resulta util como ejemplo reproducible de fine-tuning LoRA en hardware consumer y como base conversacional ligera, pero no como sustituto de modelos de mayor escala en tareas que exijan rigor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso fija `max_seq_length=2048`) |
| Tipos de cuantizacion | 4 bits (bnb) en el modelo base; build GGUF disponible en repositorio aparte |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en `maxrajiv-buda/polar-orca-GGUF` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA sobre `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, es decir, sobre la version de Qwen2.5-3B-Instruct cuantizada a 4 bits con bitsandbytes. El entrenamiento se realizo con Unsloth y TRL en una unica GPU T4 de Google Colab, lo que condiciona tanto el presupuesto computacional como la longitud de secuencia efectiva. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO; la model card menciona datos de identidad y de vision del proyecto que viven en el cuaderno de entrenamiento.

No se documentan innovaciones tecnicas propias (decodificacion especulativa, atencion lineal, atencion hibrida ni similares). El valor tecnico del artefacto reside en la receta: LoRA sobre un modelo de 3B cuantizado a 4 bits, reproducible en hardware gratuito, con exportacion a GGUF para inferencia local.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, heredada de Qwen2.5-3B-Instruct.
- Razonamiento basico y respuesta a preguntas de caracter general.
- Generacion de codigo y matematicas a nivel basico, limitado por el tamano del modelo base.
- Soporte de plantilla de chat (`apply_chat_template`) con roles system, user y assistant.
- Capacidades multilingues: la model card declara unicamente `en`; el multilingueismo del Qwen2.5 subyacente no esta garantizado tras el ajuste.
- No se documenta soporte de tool calling ni de function calling especifico del ajuste.
- No se documenta modo thinking, vision ni audio.
- No se documenta soporte de agentes o razonamiento multi-paso.

## Casos de uso

- Asistente conversacional ligero en ingles: el modelo puede mantener dialogos multi-turno con una ventana de 2048 tokens en el ejemplo oficial, adecuado para prototipos y demos donde el coste de inferencia es critico.
- Orientacion profesional basica: responde a preguntas sobre carrera, negocio y tecnologia, que es el dominio declarado del ajuste; util como primer nivel de triaje antes de derivar a un modelo mayor.
- Despliegue en hardware consumer: al ser un modelo de 3B en 4 bits o GGUF, cabe en GPUs de gama media y en CPU via llama.cpp u Ollama, lo que permite ejecutarlo en portatiles.
- Base para nuevos ajustes LoRA: sirve como punto de partida reproducible para experimentos de fine-tuning en Colab T4, con cuaderno publico.
- Generacion de texto en pipelines por lotes: tareas de resumen, reformulacion o clasificacion simple en ingles donde la latencia y el coste importan mas que la precision maxima.
- Educacion y divulgacion: ejemplo didactico de como un individuo puede publicar un modelo ajustado con herramientas abiertas, documentado con vision, cuaderno y estudio de caso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion realizada hasta la fecha es una prueba de humo sobre un conjunto reservado (held-out smoke test), no un benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en 4 bits (bnb) para los pesos, mas overhead de activaciones y cache KV; en FP16 serian unos 6-7 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas para FP16; 4 GB o mas para 4 bits. Una T4, RTX 3060, RTX 4060 o superior es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada moderna; tambien en CPU via GGUF.
- Opciones de despliegue: transformers, Unsloth (`FastLanguageModel`), llama.cpp, Ollama y TGI (el tag `text-generation-inference` esta presente); vLLM es viable con los pesos safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Polar Orca (este modelo) | 3,09B | no disponible | apache-2.0 | Hugging Face, GGUF | Ajuste LoRA comunitario, sin benchmarks |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens (nativo de la familia) | apache-2.0 | Hugging Face, oficial | Modelo base; evaluacion oficial publicada |
| Llama 3.2 3B Instruct | 3,21B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, oficial | Requiere aceptar licencia; buenos resultados en benchmarks |
| Phi-3.5-mini Instruct | 3,82B | 128.000 tokens | MIT | Hugging Face, oficial | Orientado a razonamiento y codigo |

La comparativa se ofrece a titulo orientativo: los datos de contexto y licencia de los modelos alternativos provienen de sus fichas oficiales, no de la informacion proporcionada para este modelo.

## Limitaciones y advertencias

- Modelo de 3B: propenso a errores factuales y a alucinaciones, especialmente en dominios especializados; el propio autor lo advierte.
- Evaluacion insuficiente: solo se ha realizado una prueba de humo, sin benchmarks publicos; no hay evidencia cuantitativa de calidad.
- Idioma: la model card declara solo ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Contexto: no se documenta la longitud de contexto efectiva tras el ajuste; el ejemplo oficial usa 2048 tokens.
- Identidad del modelo: el autor indica que los datos de identidad y vision del proyecto Polar Orca residen en el cuaderno de entrenamiento, por lo que los pesos publicados pueden no reflejar completamente el comportamiento descrito.
- Licencia apache-2.0: permite uso comercial, pero al derivar de Qwen2.5 conviene verificar las condiciones de la licencia del modelo base y de los datos de entrenamiento, no detallados.
- Proyecto individual con mantenimiento incierto: 13 descargas y 0 likes en el momento de la ficha; no hay garantia de soporte ni de actualizaciones.
- Renombrado del repositorio: el identificador original `maxrajiv-buda/ira-dolphin` redirige a `maxrajiv-buda/polar-orca`; conviene fijar la revision en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxrajiv-buda/ira-dolphin
- Repositorio renombrado: https://huggingface.co/maxrajiv-buda/polar-orca
- Build GGUF: https://huggingface.co/maxrajiv-buda/polar-orca-GGUF
- Estudio de caso: https://rajivbuda.com/projects/polar-orca/
- Cuaderno de entrenamiento: https://colab.research.google.com/github/maxrajiv-buda/maxrajiv-buda.github.io/blob/main/projects/AI-Projects.ipynb
- Perfil del autor: https://huggingface.co/maxrajiv-buda
- Unsloth: https://github.com/unslothai/unsloth
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
