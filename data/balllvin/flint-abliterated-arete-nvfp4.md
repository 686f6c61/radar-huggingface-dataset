# balllvin/Flint-abliterated-Arete-NVFP4

## Resumen

Flint-abliterated-Arete-NVFP4 es un ajuste fino del modelo Flint-abliterated-NVFP4, publicado por el usuario balllvin en Hugging Face. Se trata de un modelo de generacion de texto de arquitectura Mixture-of-Experts (MoE) con aproximadamente 39.800 millones de parametros totales, distribuido en formato NVFP4 (cuantizacion de 4 bits de NVIDIA via modelopt) y con pesos en safetensors compatibles con transformers. El ajuste se ha realizado sobre el dataset NousResearch/arete-data-pairs, orientado a conversacion.

La particularidad del modelo es doble: por un lado, la variante "abliterated" implica que se han eliminado o atenuado las direcciones de rechazo en el espacio de activaciones, de modo que el modelo no aplica las negativas aprendidas por alineamiento ante peticiones sensibles. Por otro, el sufijo "Arete" indica un fine-tuning conversacional adicional sobre pares de datos de NousResearch. El resultado es un modelo orientado a dialogo sin restricciones de rechazo, empaquetado en 4 bits para reducir huella de VRAM.

Es relevante ahora porque combina tres tendencias del ecosistema open source: la cuantizacion NVFP4 para servir modelos grandes en hardware Blackwell, la tecnica de abliteration para eliminar el comportamiento de rechazo y el fine-tuning conversacional sobre datasets abiertos. El acceso esta restringido (gated) y la licencia declarada es Apache 2.0, aunque la naturaleza abliterated plantea caveats importantes para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; detalles de capas y expertos no disponibles |
| Parametros totales | 39.785.287.456 (~39,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, modelopt), 8 bits (tag), safetensors cuantizados |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4, cuantizacion de 4 bits con modelopt) |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada en NVFP4 de Flint-abliterated-NVFP4, que a su vez deriva de un modelo base Flint no identificado en la informacion disponible. La arquitectura declarada en las etiquetas es MoE, con 39.785.287.456 parametros totales segun los safetensors. No se especifican el numero de capas, el numero de expertos, el numero de parametros activos por token ni la longitud de contexto nativa, por lo que estos datos deben considerarse no disponibles.

El entrenamiento consta de dos etapas reconocibles: primero una abliteration sobre el modelo Flint original (que elimina las direcciones de rechazo mediante proyeccion ortogonal en las activaciones), y despues un fine-tuning supervisado sobre el dataset NousResearch/arete-data-pairs, un conjunto de pares conversacionales. No hay informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni sobre si se aplico RLHF o DPO en alguna fase. La cuantizacion NVFP4 se realiza con NVIDIA modelopt, que produce pesos de 4 bits con escalas por bloque, pensados para aceleracion en GPUs Blackwell (B200, GB200) y, con soporte parcial, en Ada Lovelace.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Fine-tuning especifico sobre pares de dialogo (Arete), orientado a respuestas conversacionales.
- Comportamiento abliterated: no aplica rechazos aprendidos por alineamiento ante peticiones sensibles.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Razonamiento multi-paso y uso como agente: no confirmado.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es text-generation.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo thinking explicito: no disponible.

## Casos de uso

- Investigacion sobre alineamiento y abliteration: el modelo permite estudiar como se comporta un MoE de ~40 B tras eliminar las direcciones de rechazo, comparando respuestas frente a la variante no abliterated. Es adecuado porque el efecto de la abliteration es precisamente el objeto de estudio.
- Generacion de datos sinteticos sin filtros de rechazo: util para crear datasets de dialogo en dominios donde los modelos alineados se niegan a responder (ficcion, roleplay, escenarios de seguridad ofensiva controlada). El fine-tuning Arete refuerza el formato conversacional.
- Evaluacion de cuantizacion NVFP4: sirve como banco de pruebas para medir la degradacion de calidad de un MoE de ~40 B al pasar a 4 bits con modelopt, comparando con la version de 8 bits o con el modelo base sin cuantizar.
- Despliegue en hardware Blackwell: al estar en NVFP4, es candidato para servir en GPUs B200/GB200 con kernels nativos de 4 bits, reduciendo VRAM frente a FP8 o BF16.
- Chat de roleplay y escritura creativa: el ajuste Arete y la ausencia de rechazos lo hacen adecuado para narrativa interactiva y personajes, con contexto conversacional multi-turno (siempre que la ventana de contexto lo permita; dato no disponible).
- Experimentacion con tecnicas de cuantizacion extrema en MoE: permite analizar como afecta NVFP4 a la especializacion de expertos y al enrutamiento, un fenomeno poco estudiado en modelos de este tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 22,9 GB en NVFP4, por lo que se necesita al menos ~24 GB de VRAM para cargar los pesos, mas overhead de activaciones y KV cache (que puede elevar el requisito a 30-40 GB segun contexto y batch).
- GPUs recomendadas: NVIDIA B200, GB200 o H100 con soporte de kernels NVFP4 (Blackwell preferible); en Ada Lovelace (RTX 4090, L40S) el soporte NVFP4 es parcial y puede requerir de-cuantizacion a FP8/BF16.
- Cabe en GPU consumer: marginalmente en RTX 4090 (24 GB) solo si el overhead se mantiene bajo; en RTX 3090 (24 GB) probablemente no sin offloading a CPU.
- Opciones de despliegue: transformers con modelopt (ruta nativa), vLLM (soporte NVFP4 dependiente de version), TensorRT-LLM (soporte nativo de NVFP4 en Blackwell). llama.cpp y Ollama no soportan NVFP4 de forma estable.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|
| Flint-abliterated-Arete-NVFP4 | ~39,8 B (MoE) | no disponible | NVFP4 (4 bits) | Apache 2.0 | Gated |
| Flint-abliterated-NVFP4 (base) | ~39,8 B (MoE) | no disponible | NVFP4 (4 bits) | Apache 2.0 | Gated |
| Modelo Flint original | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a la relacion de parentesco entre el modelo y su base.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de direcciones de rechazo implica que puede generar contenido danino, ilegal o inseguro sin filtros. No es apto para aplicaciones de cara al usuario sin moderacion adicional.
- Solo ingles: la etiqueta de idioma es "en"; el rendimiento en castellano no esta garantizado.
- Dataset de fine-tuning pequeno y especifico (NousResearch/arete-data-pairs): puede degradar capacidades generales o de codigo/matematicas respecto al modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; un fine-tuning conversacional sobre pares puede aumentar la tendencia a respuestas plausibles pero incorrectas.
- Cuantizacion NVFP4: introduce degradacion adicional frente a BF16/FP8, especialmente en tareas de razonamiento y en la especializacion de expertos del MoE.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso en pipelines automatizados.
- Licencia Apache 2.0 declarada, pero la naturaleza abliterated y el origen del modelo base Flint no estan documentados; conviene verificar la licencia del modelo original antes de uso comercial.
- Sin datos de contexto, parametros activos ni benchmarks: dificil de evaluar para produccion sin pruebas propias.
- Fecha de creacion futura (2026-11-15) en los metadatos: posible inconsistencia que conviene verificar.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/Flint-abliterated-Arete-NVFP4
- Modelo base: https://huggingface.co/balllvin/Flint-abliterated-NVFP4
- Dataset de fine-tuning: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- No se han encontrado papers, blogs, repos ni demos adicionales en la informacion disponible.
