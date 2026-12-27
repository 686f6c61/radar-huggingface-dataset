# 00Max0013/NEXA-1

## Resumen
NEXA-1 es un adaptador LoRA publicado por el usuario 00Max0013 sobre el modelo base Qwen/Qwen2.5-3B-Instruct, asociado a la marca AURALIS y bautizado en la model card como "NEXA IA". Se trata de un fine-tuning ligero (PEFT) orientado a que el modelo se presente con esa identidad y responda en castellano. El repositorio no contiene pesos completos, sino el adaptador, y su tamano en disco aparece como 0.0 GB, con cero descargas y cero "likes" en el momento de la consulta.

Por la informacion disponible, el objetivo declarado es muy acotado: identidad conversacional y respuestas en espanol. No hay documentacion sobre dataset de entrenamiento, numero de pasos, hiperparametros, evaluaciones ni licencia. Su relevancia es limitada fuera de experimentacion personal: sirve como ejemplo de personalizacion de un modelo de 3B parametros mediante LoRA en un contexto hispanohablante, pero carece de artefactos que permitan reproducir o auditar el entrenamiento.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-3B-Instruct, transformer decoder-only denso del modelo base |
| Parametros totales | No disponible el numero exacto de parametros del adaptador; el modelo base tiene 3B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la ficha; el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; las cuantizaciones dependerian del modelo base) |
| Idiomas soportados | Espanol (segun la model card); el modelo base es multilingue |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador LoRA via PEFT) |

## Arquitectura y entrenamiento
NEXA-1 no es una arquitectura nueva: es un adaptador de bajo rango (LoRA) cargado sobre Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only denso de 3.000 millones de parametros. La libreria declarada es PEFT y los pesos se almacenan en formato safetensors. No se proporcionan datos sobre el rango del adaptador, el modulo objetivo (por ejemplo, atencion o MLP), la tasa de aprendizaje ni otros hiperparametros.

Tampoco hay informacion sobre el dataset de entrenamiento: no se indica numero de tokens, composicion, si se uso RLHF o DPO, ni si hubo evaluacion cualitativa. La unica intencion declarada es que el modelo se identifique como "NEXA IA" y responda en espanol. El campo languages de la ficha indica espanol como idioma.

## Capacidades
- Generacion de texto conversacional en espanol sobre la base de Qwen2.5-3B-Instruct.
- Presentacion con identidad propia ("NEXA IA, creada por AURALIS") segun la model card.
- Herencia potencial de las capacidades del modelo base: razonamiento basico, generacion de codigo, matematicas sencillas y soporte multilingue (no verificado para el adaptador).
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo thinking, vision, audio ni otras capacidades multimodales.
- Capacidades reales del adaptador no verificadas: no existen benchmarks ni ejemplos reproducibles en la ficha.

## Casos de uso
- Prototipado de un asistente conversacional con identidad de marca propia en espanol: el adaptador anade la personalidad "NEXA IA" sobre Qwen2.5-3B-Instruct, util para pruebas internas de tono y presentacion.
- Experimentacion academica o personal con LoRA y PEFT: sirve como ejemplo minimo de fine-tuning de un modelo de 3B para observar como un adaptador cambia la identidad del asistente.
- Demostraciones de bajo coste en hardware modesto: al cargar solo el adaptador sobre un modelo 3B, se puede desplegar en una GPU de consumo (por ejemplo, RTX 3060/4060 en cuantizacion 4 bits) para pruebas locales.
- Base para futuros fine-tunings en espanol: el adaptador puede combinarse con otros adaptadores o continuar el entrenamiento con datos propios del dominio, siempre que se respete la licencia del modelo base.
- Evaluacion de riesgos de personalizacion de identidad: util para estudiar como un LoRA pequeno modifica el comportamiento conversacional y si conserva las capacidades originales de Qwen2.5.
- No se recomienda para produccion sin validacion adicional, dado que no hay datos de rendimiento, licencia ni documentacion de entrenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia del modelo base Qwen2.5-3B-Instruct: aproximadamente 6-7 GB en fp16/bf16; unos 2-3 GB en cuantizacion 4 bits; el adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para fp16 (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070), y con 16-24 GB (A10, L4, RTX 4090) para mayor comodidad o mayor longitud de contexto. Para el adaptador en si, no es necesario hardware dedicado.
- Cabe en GPU de consumo: si, mediante cuantizacion 4 o 8 bits, en tarjetas de 6-8 GB.
- Opciones de despliegue: compatible con el ecosistema PEFT (transformers + peft); la inferencia cuantizada via llama.cpp, Ollama o vLLM depende de fusionar el adaptador con el modelo base y convertir los pesos, no del adaptador en si.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NEXA-1 (adaptador LoRA sobre Qwen2.5-3B-Instruct) | 3B (base) + adaptador no especificado | no disponible (base: 32k) | sin benchmarks publicados | no disponible | Hugging Face, repo 0.0 GB |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens | benchmarks publicados por Qwen | Qwen License (segun repositorio oficial) | Hugging Face |
| Otros adaptadores LoRA en espanol sobre Qwen2.5-3B | 3B (base) + LoRA | variable | variable, generalmente sin benchmarks | depende del autor | Hugging Face |

## Limitaciones y advertencias
- No hay licencia declarada en la ficha; el uso comercial queda sujeto a la licencia del modelo base (Qwen/Qwen2.5-3B-Instruct) y a cualquier termino que el autor pudiera anadir.
- No existen datos de entrenamiento ni hiperparametros: no se puede reproducir el fine-tuning ni auditar posibles sesgos introducidos.
- Repositorio sin descargas ni "likes" y con tamano 0.0 GB registrado: conviene verificar que los pesos del adaptador estan realmente presentes antes de su uso.
- Sin benchmarks propios: el rendimiento real del adaptador frente al modelo base no esta medido.
- Riesgo de alucinacion heredado del modelo base, sin mitigaciones documentadas.
- El cambio de identidad a "NEXA IA" puede degradar la adherencia a instrucciones del sistema o introducir respuestas sesgadas hacia esa marca.
- Idioma declarado solo espanol: no hay pruebas de que las capacidades multilingues del modelo base se conserven tras el fine-tuning.

## Enlaces
- Repositorio de Hugging Face: https://huggingface.co/00Max0013/NEXA-1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Libreria PEFT: https://huggingface.co/docs/peft
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
