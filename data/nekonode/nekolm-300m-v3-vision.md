# nekonode/NekoLM-300M-V3-Vision

## Resumen

NekoLM-300M-V3-Vision es un prototipo experimental de modelo vision-lenguaje desarrollado por el usuario independiente nekonode. Se construye sobre el backbone de lenguaje denso NekoLM-300M-V3, un modelo bilingue (ruso e ingles) entrenado desde cero con un presupuesto de computo propio de un proyecto hobby. Este checkpoint concreto anade un codificador visual y un proyector sobre el modelo base, permitiendo entrada de imagen y texto y salida de texto conversacional.

El modelo cuenta con 398.073.600 parametros totales segun los pesos en safetensors y un repositorio de 1,6 GB. No es un modelo orientado a produccion: el propio autor lo describe como una pieza de aprendizaje para experimentar con preentrenamiento base, SFT, trazas de razonamiento, capas con bucle (looped layers) y vision en modelos pequenos. Su relevancia es divulgativa y experimental, no competitiva frente a asistentes de 7B o superiores.

La licencia Apache 2.0 y el soporte de `trust_remote_code` lo hacen facil de inspeccionar y modificar, lo que resulta util para quienes quieran estudiar como se acopla un encoder visual a un backbone linguistico pequeno sin depender de infraestructura pesada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con codificador visual y proyector acoplados (modulo propio `nekolm_v3_vision`) |
| Parametros totales | 398.073.600 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo publica safetensors en bfloat16) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de un backbone de lenguaje denso de aproximadamente 300M parametros entrenado desde cero de forma bilingue (ruso e ingles). Sobre ese backbone se anaden un codificador visual y un proyector definidos en el archivo `modeling_nekolm_vision.py`, que se carga mediante codigo remoto. La familia V3 incluye variantes base, instruct, thinking, con capas en bucle (looped) y esta vision, lo que sugiere un trabajo de exploracion sobre distintas tecnicas de entrenamiento y arquitectura a pequena escala.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni detalles del codificador visual empleado (resolucion, modelo de vision subyacente). El autor indica que este prototipo sirvio como base para la configuracion posterior con SigLIP-2 a 512 px y audio del modelo NekoLM-1B-V4-Omni-Instruct, pero no se documentan mas innovaciones tecnicas concretas en la model card.

## Capacidades

- Generacion de texto conversacional en ruso e ingles.
- Comprension de imagen y texto con salida de texto (pipeline image-text-to-text).
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidad de razonamiento limitada, segun advierte el propio autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, audio, vision de alta resolucion): no disponibles en este checkpoint; el autor remite a la version V4 Omni para vision a 512 px y audio.

## Casos de uso

- Experimentacion educativa con modelos vision-lenguaje pequenos: sirve para estudiar como se acopla un encoder visual a un backbone de 300M y como se comporta la generacion condicionada por imagen en un entorno local.
- Prototipado rapido de demos de captioning o descripcion de imagenes en ruso e ingles, aceptando la calidad limitada propia de un modelo de este tamano.
- Pruebas de integracion con `transformers` y `trust_remote_code` para validar pipelines de carga de modelos personalizados antes de migrar a checkpoints mayores.
- Fine-tuning experimental sobre dominios concretos (por ejemplo, descripcion de imagenes tecnicas) partiendo de un modelo pequeno y con licencia permisiva.
- Investigacion sobre tecnicas de entrenamiento (SFT, trazas de razonamiento, capas en bucle) comparando esta variante con las demas de la familia V3.
- Generacion de respuestas conversacionales bilingues en entornos con recursos muy limitados, donde un modelo de 300M cabe en GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 0,8 GB solo para los pesos (398M parametros), con overhead adicional del codificador visual y del codigo remoto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060 o superior es suficiente. A100/H100 no son necesarias.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de consumo (RTX 2060 en adelante) e incluso en CPU para pruebas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via documentada. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI, y la presencia de codigo remoto personalizado complica su uso en esos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NekoLM-300M-V3-Vision | 398M | No disponible | Si (prototipo) | Apache 2.0 | Hugging Face |
| NekoLM-300M-V3-Instruct | ~300M | No disponible | No | Apache 2.0 | Hugging Face |
| NekoLM-1B-V4-Omni-Instruct | ~1B (MoE) | No disponible | Si (SigLIP-2 512 px) + audio | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo entrenado con presupuesto de computo hobby; el autor advierte que cometera errores factuales y tendra dificultades con codigo complejo y cadenas de razonamiento largas.
- Riesgo elevado de alucinacion por el tamano reducido y el entrenamiento limitado.
- Solo soporta ruso e ingles; no hay soporte documentado de castellano.
- Longitud de contexto no documentada, lo que dificulta planificar su uso en produccion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene revisar `modeling_nekolm_vision.py` antes de desplegarlo.
- No apto para sustitucion de asistentes de 7B o superiores en entornos de produccion.
- Aunque la licencia es Apache 2.0, el uso comercial no esta respaldado por garantias de calidad ni por benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nekonode/NekoLM-300M-V3-Vision
- NekoLM-300M-V3-Base: https://huggingface.co/nekonode/NekoLM-300M-V3-Base
- NekoLM-300M-V3-Instruct: https://huggingface.co/nekonode/NekoLM-300M-V3-Instruct
- NekoLM-300M-V3-Instruct-GGUF: https://huggingface.co/nekonode/NekoLM-300M-V3-Instruct-GGUF
- NekoLM-300M-V3-Thinking: https://huggingface.co/nekonode/NekoLM-300M-V3-Thinking
- NekoLM-300M-V3-Thinking-GGUF: https://huggingface.co/nekonode/NekoLM-300M-V3-Thinking-GGUF
- NekoLM-300M-V3-Looped: https://huggingface.co/nekonode/NekoLM-300M-V3-Looped
- NekoLM-1B-V4-Omni-Instruct: https://huggingface.co/nekonode/NekoLM-1B-V4-Omni-Instruct
