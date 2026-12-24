# hassan2aamir/qwen2.5-0.5b-urdu-en-sft-lora

## Resumen
`hassan2aamir/qwen2.5-0.5b-urdu-en-sft-lora` es un adaptador LoRA de ajuste supervisado (SFT) publicado por el autor hassan2aamir sobre el modelo base Qwen2.5-0.5B de Alibaba Cloud. Se enmarca en un proyecto academico (CS-417 Large Language Models, NUST SEECS) que sigue un pipeline en dos etapas: preentrenamiento continuo (CPT) sobre texto urdu depurado con un 30 % de buffer de repeticion en ingles, y posteriormente SFT bilingue urdu/ingles con plantilla ChatML.

El adaptador esta pensado para aplicarse sobre el modelo CPT fusionado, no sobre el checkpoint original de Qwen2.5-0.5B, por lo que su uso requiere disponer de ese artefacto intermedio. Con 0,5 mil millones de parametros del base y un repositorio de 0,1 GB, es una propuesta orientada a entornos con recursos muy limitados (CPU, GPU de consumo, edge) y a la investigacion sobre adaptacion linguistica de bajo coste al urdu.

Su relevancia practica es limitada pero concreta: demuestra una receta reproducible (LoRA r=64 para CPT y r=32 para SFT) para extender un modelo multilingue pequeno a un idioma de bajos recursos, con licencia Apache 2.0 y compatibilidad con `transformers` y `endpoints_compatible`.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only del base Qwen2.5-0.5B con adaptadores LoRA (r=32 en SFT, r=64 en CPT previo) |
| Parametros totales | Aproximadamente 0,5 mil millones en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha del adaptador; el base Qwen2.5-0.5B soporta hasta 32 768 tokens (dato del modelo base, no confirmado para este ajuste) |
| Tipos de cuantizacion | No disponible (pesos safetensors para el adaptador; la cuantizacion depende del base fusionado) |
| Idiomas soportados | Urdu (ur) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repositorio `transformers`, ~0,1 GB) |

## Arquitectura y entrenamiento
El adaptador se monta sobre Qwen2.5-0.5B, un transformer decoder-only con atencion causal, en el lineamiento habitual de la familia Qwen2.5. El entrenamiento descrito en la model card consta de dos fases: primero un preentrenamiento continuo sobre texto urdu depurado mezclado con un 30 % de ingles como buffer de repeticion, usando LoRA con rango 64; despues un ajuste supervisado sobre instrucciones bilingues urdu/ingles formateadas con la plantilla ChatML, con LoRA de rango 32.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, el optimizador ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La innovacion destacable es metodologica: el uso de LoRA en ambas fases para adaptar un modelo multilingue de 0,5 B a un idioma de bajos recursos con un coste computacional reducido y un buffer de ingles para mitigar el olvido catastrofico.

## Capacidades
- Generacion de texto en urdu e ingles tras la adaptacion.
- Instrucciones conversacionales basicas en el esquema ChatML (etiquetas think no mencionadas en la ficha).
- Capacidad de seguir instrucciones simples gracias a la fase de SFT bilingue.
- Manejo de conversaciones de un solo turno o multi-turno simples, con la limitacion de contexto del modelo base.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, vision ni audio.
- No se documenta modo de pensamiento ni generacion estructurada.

## Casos de uso
- Asistente de conversacion en urdu de baja latencia en entornos locales: un modelo de 0,5 B puede ejecutarse en CPU o en GPU integrada, sirviendo como base para demos de chat bilingue en dispositivos sin GPU dedicada.
- Educacion y tutoria en urdu: generacion de explicaciones y respuestas en urdu para un publico escolar, aprovechando el ajuste de instrucciones y el buffer de ingles para terminos tecnicos.
- Prototipado de aplicaciones de traduccion urdu-ingles en pipelines sencillos: el modelo puede generar borradores de traduccion o reformulaciones bilingues, integrable en un flujo `transformers` con `apply_chat_template`.
- Investigacion academica en adaptacion linguistica de bajo coste: replicar la receta LoRA de CPT+SFT sobre otros idiomas de bajos recursos y comparar con el checkpoint base.
- Servicio de atencion al cliente en urdu para pymes con infraestructura minima: respuestas automatizadas en un chatbot con contexto corto, ejecutado en un servidor modesto mediante `transformers` o `llama.cpp` tras fusionar y cuantizar.
- Generacion de contenido breve en urdu para redes sociales o boletines: resumenes, titulares y respuestas rapidas en un entorno desplegable con endpoints compatibles (`endpoints_compatible`).
- Evaluacion comparativa de SFT: uso del adaptador como referencia en experimentos sobre perdida de capacidad en ingles frente a mejora en urdu.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible para el adaptador; para el base Qwen2.5-0.5B en FP16 se situa aproximadamente en 1-2 GB incluyendo overhead, y por debajo de 1 GB en cuantizacion de 4 bits del base fusionado (estimacion orientativa).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; tambien ejecutable en CPU.
- Cabe en GPU de consumo: si, incluyendo GTX 1650, RTX 3050, RTX 4060 y superiores; tambien en Apple Silicon y CPU con cuantizacion.
- Opciones de despliegue: `transformers` (metodo documentado por el autor), vLLM, TGI, llama.cpp u Ollama tras fusionar el adaptador con el modelo CPT y convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Urdu | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hassan2aamir/qwen2.5-0.5b-urdu-en-sft-lora` | ~0,5 B (base) + LoRA | No disponible | Si, via SFT especifico | Apache 2.0 | Hugging Face |
| `Qwen/Qwen2.5-0.5B` | 0,5 B | 32 768 tokens (base) | Multilingue general, sin ajuste especifico | Apache 2.0 | Hugging Face |
| `Qwen/Qwen2.5-0.5B-Instruct` | 0,5 B | 32 768 tokens (base) | Multilingue general, instrucciones | Apache 2.0 | Hugging Face |
| `google/gemma-2-2b` | 2 B | 8 192 tokens | No especifico de urdu | Gemma Terms | Hugging Face |

La comparativa con otros adaptadores LoRA especificos de urdu no esta disponible.

## Limitaciones y advertencias
- El adaptador requiere aplicarse sobre el modelo CPT fusionado, no sobre `Qwen/Qwen2.5-0.5B` directamente; la model card no publica la ruta de ese checkpoint intermedio en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: no hay validacion comunitaria del resultado.
- No se han publicado benchmarks que cuantifiquen la mejora en urdu ni la posible degradacion en ingles.
- Riesgo de alucinacion alto por el tamano del modelo (0,5 B) y por la ausencia de datos de alineacion.
- Sesgos linguisticos y culturales probables por el uso de un buffer de ingles del 30 % y de datasets no documentados.
- La ventana de contexto real tras el ajuste no esta confirmada; el SFT con ChatML suele reducir la robustez mas alla de longitudes cortas.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento y su procedencia no estan detallados, por lo que conviene revisar posibles obligaciones derivadas de las fuentes.
- No documenta soporte de tool calling ni comportamiento en produccion con herramientas externas.

## Enlaces
- Hugging Face: https://huggingface.co/hassan2aamir/qwen2.5-0.5b-urdu-en-sft-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio Qwen2.5 (codigo y documentacion): https://github.com/QwenLM/Qwen2.5
- No se han encontrado en la informacion disponible papers, blogs, demos ni repositorios adicionales asociados al adaptador.
