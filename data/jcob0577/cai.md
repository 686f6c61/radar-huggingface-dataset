# JCob0577/CAI

## Resumen

CAI es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3-8B-Base, desarrollado por el usuario JCob0577 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto de 8.190.735.360 parametros (aproximadamente 8,2 mil millones), construido mediante LoRA sobre el checkpoint base de Qwen3-8B y posteriormente fusionado en un modelo completo. El autor lo etiqueta explicitamente como "research preview" en su version v0.0.1, por lo que no esta pensado para produccion.

El modelo parece orientado a conversacion de tematica religiosa catolica: la model card incluye un descargo de responsabilidad que indica que CAI "no es una fuente de autoridad doctrinal" y que sus respuestas no sustituyen al magisterio de la Iglesia. No obstante, la informacion publicada es muy escasa: no se detalla la composicion del dataset de entrenamiento, no se declaran idiomas soportados y no se aportan resultados de benchmarks.

Su relevancia actual es limitada: cuenta con 0 descargas y 0 likes en el momento de la consulta, y el autor lo presenta como un experimento de investigacion. Resulta interesante como ejemplo de fine-tuning ligero sobre Qwen3-8B con publicacion de metadatos de entrenamiento (epocas, pasos, val_loss, versiones de frameworks), pero no como una alternativa consolidada frente a modelos de su categoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), ajuste fino con LoRA fusionado |
| Parametros totales | 8.190.735.360 (~8,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3-8B-Base; no confirmada en la model card) |
| Tipos de cuantizacion | No disponible en la model card; el tag "gguf" sugiere conversiones GGUF de la comunidad, sin detalle de niveles |
| Idiomas soportados | No disponible (no declarados) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 16,4 GB); tag gguf presente |

## Arquitectura y entrenamiento

CAI parte de Qwen/Qwen3-8B-Base (revision `49e3418fbbbca6ecbdf9608b4d22e5a407081db4`) y se entrena con PEFT 0.21.3 y TRL 0.29.1 sobre Torch 2.6.0+cu124. El proceso consistio en 1 epoca y 85.266 pasos entre el 15 de noviembre y el 12 de diciembre de 2026, con una perdida de validacion final (val_loss) de 3,0134. El resultado es un modelo completo fusionado (full merged model), no un adaptador LoRA separado, lo que simplifica su carga con `Qwen3ForCausalLM` y `AutoTokenizer` de la libreria transformers.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La unica pista sobre el dominio es el descargo de responsabilidad de caracter doctrinal catolico, que sugiere un corpus de tematica religiosa, pero esto no se confirma con datos. Tampoco se documentan innovaciones tecnicas propias mas alla del ajuste fino estandar sobre la arquitectura Qwen3.

## Capacidades

- Generacion de texto en formato conversacional, heredada del modelo base Qwen3-8B.
- Razonamiento y respuesta a preguntas de dominio general (capacidades del base, no verificadas tras el ajuste).
- Posible especializacion en tematica religiosa catolica, segun el descargo de la model card (no cuantificada).
- Soporte de tool calling / function calling: no confirmado para este ajuste concreto.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no declaradas; depende de lo que conserve el base Qwen3-8B.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado de asistentes conversacionales de tematica religiosa: el ajuste parece orientado a este dominio, aunque su estado de research preview lo hace apto solo para experimentacion, no para atencion real a fieles.
- Investigacion sobre fine-tuning de Qwen3-8B: sirve como referencia reproducible al publicar hiperparametros (1 epoca, 85.266 pasos, val_loss 3,0134) y versiones de PEFT/TRL.
- Evaluacion de tecnicas LoRA fusionadas: util para comparar el comportamiento de un modelo merged frente al base sin ajustar en tareas de dominio especifico.
- Generacion de borradores de contenido divulgativo: con supervision humana obligatoria, podria asistir en la redaccion de material catequetico preliminar.
- Base para experimentos de alineacion y seguridad: el descargo doctrinal permite estudiar como un modelo ajustado maneja afirmaciones de autoridad y como mitigar alucinaciones en dominios sensibles.
- Despliegue local en entornos de prueba: al ser un modelo de ~8 B en safetensors y con tag GGUF, puede ejecutarse en estaciones de trabajo para pruebas internas sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion del entrenamiento (val_loss = 3,0134), que no es comparable directamente con metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 16-17 GB solo para pesos, mas overhead de KV cache; se recomienda 24 GB o mas.
- Cuantizacion a 8 bits: aproximadamente 8-9 GB de VRAM; a 4 bits: alrededor de 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de produccion; RTX 4090 (24 GB) para FP16 ajustado; RTX 3090/4080 para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en FP16 y en GPUs de 8-12 GB con cuantizacion GGUF de 4 bits.
- Opciones de despliegue: transformers (soporte nativo segun la model card), llama.cpp/Ollama mediante GGUF, vLLM y TGI (el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad, no verificada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| CAI (JCob0577) | ~8,2 B | No disponible | Apache 2.0 | Research preview, 0 descargas |
| Qwen3-8B (Qwen) | ~8 B | No disponible en esta ficha | Apache 2.0 | Modelo base oficial, ampliamente usado |
| Llama 3.1 8B (Meta) | ~8 B | 128 K | Llama 3.1 Community License | Produccion, ecosistema maduro |
| Mistral 7B (Mistral AI) | ~7,2 B | 32 K | Apache 2.0 | Produccion, muy extendido |

La comparacion directa con benchmarks no es posible porque CAI no publica resultados. Frente al Qwen3-8B base, CAI anade un ajuste de dominio no cuantificado y pierde trazabilidad respecto al modelo oficial; frente a Llama 3.1 8B o Mistral 7B, carece de documentacion de contexto, idiomas y evaluaciones que permitan una eleccion informada.

## Limitaciones y advertencias

- Estado de research preview (v0.0.1): el propio autor advierte de que no es un sistema terminado ni apto para produccion.
- Riesgo de alucinacion elevado, reconocido explicitamente en la model card, especialmente en materia doctrinal.
- El autor declara que CAI no es autoridad doctrinal y que sus respuestas no sustituyen al magisterio ni al consejo de un sacerdote; cualquier uso en contextos de fe requiere supervision humana.
- Sesgos conocidos: no documentados, pero hereda los del modelo base Qwen3-8B.
- Idiomas soportados no declarados; no se puede garantizar un comportamiento correcto fuera del idioma de entrenamiento (no especificado).
- Longitud de contexto no confirmada en la ficha; conviene verificar la del base antes de usarlo con prompts largos.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la falta de evaluaciones desaconsejan ese uso sin validacion previa.
- Sin descargas ni validacion de la comunidad: no hay evidencia externa de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JCob0577/CAI
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Repositorio de PEFT: https://github.com/huggingface/peft
- Repositorio de TRL: https://github.com/huggingface/trl
- Documentacion de transformers: https://huggingface.co/docs/transformers
