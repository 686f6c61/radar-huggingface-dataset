# Abdullahhehe/cpt-final

## Resumen
Abdullahhehe/cpt-final es un modelo de lenguaje basado en Qwen2.5-0.5B (505 millones de parametros, transformer decoder-only) sometido a preentrenamiento continuado (continual pre-training) sobre texto en urdu (80 %) con replay en ingles (20 %). Lo ha desarrollado Abdullahhehe como proyecto de la asignatura CS 417 (Large Language Models) y su objetivo es mejorar la competencia del modelo base en urdu sin destruir demasiado su rendimiento en ingles.

El entrenamiento abarca 120 millones de tokens con fine-tuning completo, tasa de aprendizaje 3e-5 con decaimiento coseno hasta el 10 %, pasos de 65 536 tokens en dos GPU T4. Los pesos se publican en la subcarpeta `merged/` en formato safetensors fp32 y licencia Apache-2.0.

Es relevante porque demuestra el efecto de un preentrenamiento continuado bilingue sobre un modelo pequeno de 0.5B: el BPB en urdu baja de 1.419 a 0.769 mientras la perplejidad en ingles solo empeora ligeramente (de 14.38 a 15.10). Es un checkpoint base (sin ajuste para chat), pensado para continuación de texto en urdu o como punto de partida para fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 0,5B (505 millones, heredados de Qwen2.5-0.5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el entrenamiento usa pasos de 65 536 tokens) |
| Tipos de cuantizacion | No disponible en la model card; los pesos se publican en fp32 |
| Idiomas soportados | Urdu (ur) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (fp32), subcarpeta `merged/` |
| Tamano del repo | 118,6 GB |
| Modelo base | Qwen/Qwen2.5-0.5B |

## Arquitectura y entrenamiento
El modelo conserva la arquitectura original de Qwen2.5-0.5B: un transformer decoder-only denso con atencion estandar. El unico cambio respecto al base es el preentrenamiento continuado sobre una mezcla bilingue de 120 millones de tokens (80 % urdu, 20 % replay de ingles). Se hizo fine-tuning completo (no LoRA ni congelado de capas) con tasa de aprendizaje 3e-5, decaimiento coseno hasta el 10 % del valor inicial, y pasos de 65 536 tokens ejecutados en dos T4.

No se menciona en la documentacion el uso de RLHF, DPO ni tecnicas como decodificacion especulativa. El proyecto tambien entrena dos variantes de SFT (sft-direct y sft-cpt) cuyos resultados se incluyen en la evaluacion comparativa, aunque el checkpoint publicado como `cpt-final` corresponde al modelo base preentrenado.

## Capacidades
- Generacion y continuación de texto en urdu e ingles.
- Razonamiento ligero y conocimiento general (evaluado con ARC-Easy y HellaSwag).
- Modelo base: no incluye ajuste conversacional ni etiquetas think.
- No hay soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (vision, audio) ni de otro tipo.
- Capacidad bilingue asimetrica: mucho mejor en urdu gracias al 80 % de datos en ese idioma.

## Casos de uso
- Continuación de texto en urdu: dado un prefijo en urdu, el modelo completa el texto de forma coherente, con mejor perplejidad que el Qwen2.5-0.5B original (BPB 0.769 frente a 1.419).
- Punto de partida para fine-tuning en tareas de urdu: al ser un checkpoint base ya adaptado al idioma, un ingeniero puede aplicar SFT o LoRA para clasificacion, resumen o extraccion de datos en un coste menor que partiendo del base en ingles.
- Procesamiento de documentos bilingues en entornos con recursos muy limitados: el modelo cabe en CPU o GPU consumer, lo que permite inferencia on-device en aplicaciones que trabajen con texto mixto urdu/ingles.
- Prototipado de asistentes de escritura en urdu: para autocompletado o sugerencias de texto en editores o formularios, usando la ventana de generacion del modelo.
- Investigacion sobre olvido catastrofico (catastrophic forgetting): la comparativa publicada entre base, direct-SFT y cpt-SFT sirve como referencia academica para estudiar el compromiso entre mejora en un idioma y degradacion en otro.
- Generacion de datos sinteticos en urdu: puede producir pares de texto para entrenar modelos mas pequenos o para validar conjuntos de evaluacion, aunque con verificacion manual por riesgo de alucinacion.

## Benchmarks y rendimiento

| Modelo | Urdu BPB ↓ | English PPL ↓ | ARC-Easy | HellaSwag | Judge overall (1-10) | Language consistency |
|---|---|---|---|---|---|---|
| Qwen2.5-0.5B (base) | 1.427 | 13.70 | 0.595 | 0.496 | 2.59 | 0.75 |
| Qwen2.5-0.5B-Instruct | 1.458 | 14.56 | 0.606 | 0.510 | 3.08 | 0.85 |
| cpt-final (este modelo) | 0.767 | 14.42 | 0.614 | 0.488 | - | - |
| sft-direct (este proyecto) | 1.256 | 15.58 | 0.562 | 0.501 | 4.11 | 1.00 |
| sft-cpt (este proyecto) | 0.848 | 16.25 | 0.607 | 0.472 | 4.88 | 1.00 |

En la validacion interna al final del entrenamiento, el autor reporta Urdu BPB 0.769 (frente a 1.419 del base) y perplejidad en ingles de 15.10 (frente a 14.38 en un subconjunto de 200 documentos). Los jueces de la evaluacion final fueron claude-opus-5.5 y gpt-oss-120b en modo ciego y anonimizado; los intervalos de confianza estan en el informe del proyecto.

## Requisitos de hardware
- VRAM para inferencia en fp32: aproximadamente 2 GB por copia de pesos de 0,5B; con cuantizacion a 8 bits o 4 bits (aplicada por el usuario, no publicada) baja a 0,5-1 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas; las T4 usadas para entrenar ya son suficientes, y tambien cabe en RTX 3060/4060 o superiores.
- Cabe en GPU consumer y tambien en CPU con llama.cpp u Ollama (convertiendo a GGUF).
- Opciones de despliegue: transformers (ejemplo en la model card), vLLM, TGI, llama.cpp y Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma urdu | Contexto | Urdu BPB | English PPL | Licencia |
|---|---|---|---|---|---|---|
| cpt-final | 0,5B | Si (80 % entrenamiento) | No disponible | 0.767 | 14.42 | Apache-2.0 |
| Qwen2.5-0.5B base | 0,5B | No (ingles principalmente) | 32K en la familia Qwen2.5, no confirmado en card | 1.427 | 13.70 | Apache-2.0 |
| Qwen2.5-0.5B-Instruct | 0,5B | No | Mismo que base | 1.458 | 14.56 | Apache-2.0 |
| sft-cpt (mismo proyecto) | 0,5B | Si | No disponible | 0.848 | 16.25 | Apache-2.0 |

La ventaja de cpt-final frente al base de Qwen es una reduccion de cerca del 46 % en BPB de urdu, a costa de una degradacion de ~5 % en perplejidad inglesa. Frente a las variantes SFT del mismo proyecto, cpt-final conserva mejor el ingles y es la opcion adecuada para continuar preentrenamiento; sft-cpt obtiene mejor consistencia de idioma (1.00) pero mayor perplejidad en ingles.

## Limitaciones y advertencias
- Riesgo alto de alucinacion: el autor advierte explicitamente de que el modelo afirma hechos erroneos con frecuencia.
- Los resumenes y traducciones pueden desviarse del texto fuente.
- No es un modelo chat: no tiene ajuste conversacional ni etiquetas think; usarlo como asistente requiere SFT adicional.
- Compromiso bilingue: el rendimiento en ingles empeora respecto al base (perplejidad 15.10 frente a 14.38 en validacion interna), por lo que no es recomendable para tareas que dependan del rendimiento en ingles del base original.
- La evaluacion de jueces no se reporta para cpt-final (dashes en la tabla), de modo que no hay metrica de calidad percibida para este checkpoint.
- Tamano del repo de 118,6 GB para un modelo de 0,5B es inusualmente grande (probablemente por material adicional como checkpoints intermedios); hay que verificar antes de descargar.
- Licencia Apache-2.0: permite uso comercial y modificacion siempre que se respeten las atribuciones y el aviso de licencia.
- No se documenta la longitud de contexto efectiva empleada en inferencia; la ventana maxima heredada de Qwen2.5 (32K) no esta confirmada por el autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Abdullahhehe/cpt-final
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio de Qwen2.5 en GitHub: https://github.com/QwenLM/Qwen2.5
- Documentacion de transformers (carga de modelos con subcarpeta): https://huggingface.co/docs/transformers
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
