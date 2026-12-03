# Lord-H4D3ZS/mellum21-neon-moe-lora

## Resumen

mellum21-neon-moe-lora es un adaptador LoRA publicado por el usuario Lord-H4D3ZS sobre el modelo base JetBrains/Mellum2.1-12B-A2.5B-Thinking, un transformer de tipo mezcla de expertos (MoE) con 12.000 millones de parametros totales y 2.500 millones de parametros activos por token, desarrollado por JetBrains y orientado a razonamiento con modo thinking. El adaptador anade un ajuste fino adicional sobre ese modelo base y se distribuye en formato safetensors con licencia Apache 2.0.

El repositorio contiene unicamente el adaptador (2,7 GB), no los pesos completos, y el autor remite explicitamente a una version fusionada y cuantizada en GGUF publicada como Lord-H4D3ZS/mellum21-neon-moe para uso directo. Por tanto, este artefacto esta pensado para desarrolladores que necesitan aplicar el ajuste sobre el modelo base original mediante PEFT, por ejemplo para seguir entrenando o para integrarlo en un pipeline propio de fusion y cuantizacion.

La relevancia del modelo es limitada por su difusion muy reducida (11 descargas y 1 like en el momento de la consulta) y por la ausencia de documentacion tecnica sobre el dataset de ajuste, los hiperparametros del LoRA o las capacidades resultantes. La model card es minima y no aporta informacion sobre evaluacion, idiomas ni sesgos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer MoE JetBrains/Mellum2.1-12B-A2.5B-Thinking |
| Parametros totales | 12B en el modelo base; tamano del adaptador no disponible |
| Parametros activos | 2,5B en el modelo base (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para el adaptador; el autor publica una build GGUF cuantizada en el repo mellum21-neon-moe |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA); GGUF en el repo fusionado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre JetBrains/Mellum2.1-12B-A2.5B-Thinking, un modelo de arquitectura transformer con mezcla de expertos que activa aproximadamente 2.500 millones de parametros de un total de 12.000 millones, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. El sufijo "Thinking" del modelo base indica un entrenamiento orientado a razonamiento explicito, presumiblemente con etiquetas think, aunque la informacion proporcionada no detalla el proceso de alineacion (RLHF, DPO) ni el volumen de tokens de entrenamiento.

Sobre el adaptador en si no se dispone de informacion sobre el dataset de ajuste, el rango del LoRA, los modulos objetivo, la tasa de aprendizaje ni el numero de pasos. El autor solo documenta el uso mediante `peft.PeftModel.from_pretrained` seguido de `merge_and_unload()`, lo que sugiere un adaptador estandar compatible con la libreria PEFT. No se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.) en la model card.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Mellum2.1-12B-A2.5B-Thinking, orientado a tareas de razonamiento con modo thinking.
- Modo thinking: el modelo base incorpora etiquetas think para razonamiento explicito, aunque el adaptador no documenta cambios en este comportamiento.
- Codigo: el modelo base esta desarrollado por JetBrains, lo que sugiere orientacion a tareas de programacion, si bien no se confirma en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio): no disponible.

## Casos de uso

- Fusion y cuantizacion a GGUF: el flujo documentado permite cargar el adaptador con PEFT, fusionarlo con `merge_and_unload()` y exportarlo a GGUF para inferencia en llama.cpp u Ollama, replicando la build publicada por el autor.
- Ajuste continuado (continued fine-tuning): al ser un adaptador separable, se puede usar como punto de partida para entrenar variantes adicionales sobre el modelo base sin duplicar los 12B de pesos.
- Investigacion sobre adaptadores LoRA en arquitecturas MoE: util para estudiar como afecta un ajuste de bajo rango a la seleccion de expertos y al enrutamiento en un modelo MoE de 12B/2,5B activos.
- Despliegue en entornos con VRAM limitada: al combinarse con el modelo base MoE y cuantizacion, permite ejecutar un modelo de 12B con solo 2,5B activos en GPUs de gama consumer, siempre que se use la build GGUF.
- Evaluacion comparativa de variantes: permite contrastar el comportamiento del modelo base frente a la version ajustada en tareas de razonamiento y generacion de codigo, aunque no hay benchmarks publicados para guiar la comparacion.
- Integracion en pipelines de PEFT: util en entornos que ya gestionan adaptadores LoRA de forma dinamica (carga en caliente, multiples adaptadores sobre un mismo base) para experimentar con estilos o dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador solo ocupa 2,7 GB en disco; para inferencia hay que sumar el modelo base. Con cuantizacion de 4 bits, un MoE de 12B totales requiere aproximadamente 7-8 GB de VRAM para los pesos, mas overhead de contexto y cache KV.
- GPU recomendadas: para el modelo base en precision completa, A100 40/80 GB o H100; con cuantizacion 4-bit, RTX 3090, RTX 4090, RTX 4080 o GPUs con 12-16 GB de VRAM.
- Cabe en GPU consumer: si, en configuracion cuantizada (RTX 3090/4090 con 24 GB, o GPUs de 16 GB con cuantizacion agresiva), usando la build GGUF publicada por el autor.
- Opciones de despliegue: llama.cpp, Ollama y otros runners GGUF para la version fusionada; vLLM o TGI para el modelo base en precision completa o FP8/AWQ; PEFT + transformers para cargar y fusionar el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mellum21-neon-moe-lora (este) | 12B base + LoRA | 2,5B | no disponible | Apache 2.0 | Hugging Face, 11 descargas |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking (base) | 12B | 2,5B | no disponible | no disponible | Hugging Face |
| mellum21-neon-moe (fusionado GGUF del mismo autor) | 12B | 2,5B | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Documentacion minima: la model card no describe el dataset de ajuste, los hiperparametros del LoRA ni las capacidades resultantes, lo que impide evaluar su calidad de forma rigurosa.
- Difusion muy baja: 11 descargas y 1 like, sin senales de validacion por parte de la comunidad.
- Riesgo de alucinacion: inherente al modelo base y no cuantificado para el adaptador.
- Sesgos: no documentados; al desconocerse los datos de ajuste no se puede evaluar que sesgos introduce el adaptador.
- Idiomas: no se especifican los idiomas soportados, ni en el base ni en el adaptador.
- Contexto: se desconoce la longitud de contexto efectiva, lo que limita su uso en tareas de contexto largo.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base JetBrains/Mellum2.1-12B-A2.5B-Thinking antes de desplegar en produccion.
- Recomendacion del autor: usar la build fusionada mellum21-neon-moe en lugar del adaptador salvo que se necesite especificamente el adaptador.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Lord-H4D3ZS/mellum21-neon-moe-lora
- Build fusionada y cuantizada GGUF: https://huggingface.co/Lord-H4D3ZS/mellum21-neon-moe
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
