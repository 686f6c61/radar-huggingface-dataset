# GMAX-MINI/gmax-mini-2b

## Resumen

GMAX-Mini 2B es un modelo de lenguaje de 2.000 millones de parametros, publicado por el usuario GMAX-MINI (Abdo) y afinado a partir del modelo base Qwen/Qwen3.5-2B-Base. Su proposito es ofrecer un asistente conversacional cotidiano que habla arabe egipcio coloquial (no arabe estandar moderno) e ingles, escribe codigo funcional en Python, JavaScript, PHP, Java, C++ y SQL, y responde preguntas generales con frases completas en lugar de respuestas telegraficas.

La version publicada el 26 de diciembre de 2026 se centra en conversacion cotidiana: las respuestas en arabe e ingles son mas largas y especificas que en la version anterior, a costa de una ligera perdida de precision en algunos prompts de respuesta corta y explicacion de codigo. El modelo no requiere system prompt: el comportamiento esta incorporado en los pesos, y responde identificandose como GMAX-Mini.

Es relevante por su enfoque en un nicho poco cubierto (arabe egipcio coloquial conversacional) con una huella muy reducida: los pesos cuantizados ocupan entre 1,29 GB y 2,01 GB, lo que permite ejecutarlo en CPU o en GPU de consumo. Se distribuye bajo licencia Apache 2.0, con pesos en safetensors (bf16) y GGUF (Q4_K_M y Q8_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer con proyecciones de tipo Mamba, segun la model card) |
| Parametros totales | 2B (el recuento de parametros de la ficha no esta verificado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 2.048 tokens (valor usado en el ejemplo de llama-server con `-c 2048`; 1.024 durante el entrenamiento) |
| Tipos de cuantizacion | bf16, Q8_0, Q4_K_M |
| Idiomas soportados | arabe (ar, con foco en arabe egipcio coloquial) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B-Base, una arquitectura de texto con proyecciones de estilo Mamba junto a mecanismos de atencion. El ajuste se realizo con LoRA de rango 16 aplicado a las proyecciones q/k/v/o, a las proyecciones MLP y a las proyecciones de tipo Mamba, en fp16, y posteriormente se fusiono en los pesos del modelo base. Los GGUF se cuantizaron a partir de ese modelo fusionado. El entrenamiento es SFT (supervised fine-tuning) sobre 17.212 filas: 15.759 del lanzamiento anterior, 1.438 nuevas (conversacion cotidiana egipcia e inglesa, respuestas extensas, codigo en mas lenguajes, ejemplos resueltos y respuestas a preguntas reales de uso) y 15 correcciones puntuales. No se indica el uso de RLHF ni DPO.

El dataset incluye categorias de aritmetica y razonamiento, codigo en Python y otros lenguajes, explicacion de codigo, tareas con texto en el prompt, hechos generales en arabe e ingles, conversacion cotidiana, identidad, respuestas calibradas de "no lo se" y chat multi-turno. El entrenamiento se hizo en 2 epocas, con batch efectivo 32 (micro-batch 2, acumulacion de gradiente 8), en 2x Tesla T4, 1.076 pasos de optimizador y unos 5.386 segundos (aprox. 90 minutos), con perdida final de 0,503. La model card indica que el modelo admite un modo de razonamiento controlable mediante etiquetas think (`enable_thinking`), que conviene desactivar para respuestas cortas y activar para aritmetica de varios pasos.

## Capacidades

- Generacion de texto conversacional en arabe egipcio coloquial e ingles, con respuestas de frase completa.
- Generacion de codigo funcional en Python, JavaScript, PHP, Java, C++ y SQL.
- Explicacion de codigo.
- Aritmetica y razonamiento con ejemplos resueltos; razonamiento multi-paso si se activa el modo think.
- Tareas con texto en el prompt (text-in-prompt).
- Chat multi-turno.
- Identidad propia consistente: se presenta como GMAX-Mini y atribuye su entrenamiento a Abdo.
- Respuestas calibradas de "no lo se" en lugar de invenciones (forman parte del entrenamiento).
- No requiere system prompt.
- No se documentan capacidades de vision, audio, tool calling ni function calling.

## Casos de uso

- Asistente conversacional en arabe egipcio: atencion a usuarios que escriben en dialecto egipcio, gracias al ajuste especifico sobre arabe coloquial en lugar de arabe estandar moderno. Es el eje del modelo.
- Generacion de codigo ligera: scripts y funciones en Python, JavaScript, PHP, Java, C++ o SQL para utilidades y prototipos, ejecutables en CPU con Q4_K_M (1,29 GB) en entornos sin GPU.
- Explicacion de codigo para formacion o soporte: el modelo documenta fragmentos de codigo en arabe o ingles, util en material didactico o revision de codigo de bajo riesgo.
- Aprendizaje de idiomas y traduccion informal: practica conversacional en ingles o arabe egipcio con respuestas completas y multi-turno.
- Tutor de aritmetica paso a paso: activando el modo think se pueden resolver problemas aritmeticos de varios pasos con razonamiento visible.
- Asistente de escritorio o movil offline: con Q4_K_M (1,29 GB, ~2 GB de RAM) o Q8_0 (2,01 GB, ~3 GB de RAM) se puede desplegar con llama.cpp u Ollama sin conexion.
- Ejemplos resueltos y preguntas frecuentes: para bots de ayuda sencillos en arabe/ingles que necesitan respuestas concretas y frases completas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye, en su lugar, una suite propia de 110 prompts (11 categorias de 10) ejecutada sobre Q4_K_M con llama-server, 1 hilo de CPU, decodificacion greedy, temperatura 0 y modo think desactivado:

| Version | Pasa / parcial / falla |
|---|---|
| Lanzamiento anterior (re-evaluado con la misma rubrica) | 97 / 5 / 8 |
| Lanzamiento actual | 92 / 8 / 10 |

Desglose por categoria del lanzamiento actual:

| Categoria | Pasa / parcial / falla |
|---|---|
| Identidad, ingles | 10 / 0 / 0 |
| Identidad, arabe | 10 / 0 / 0 |
| Saludos y charla | 8 / 1 / 1 |
| Hechos, arabe | 9 / 0 / 1 |
| Hechos, ingles | 10 / 0 / 0 |
| Codigo, Python | 8 / 2 / 0 |
| Codigo, otros lenguajes | 9 / 1 / 0 |
| Explicacion de codigo | 8 / 2 / 0 |
| Multi-turno | 0 / 2 / falla no desglosado en la informacion disponible |

La model card advierte que la puntuacion 108/2/0 del lanzamiento anterior era demasiado generosa y que, al re-evaluar las respuestas almacenadas con una rubrica unica, el bloque multi-turno anterior fallaba 8 de 10 prompts. Los datos de eval/ contienen las respuestas crudas y los informes de entrenamiento por version.

## Requisitos de hardware

- VRAM estimada (bf16/transformers): unos 5 GB.
- RAM estimada: ~3 GB con Q8_0 (2,01 GB) y ~2 GB con Q4_K_M (1,29 GB).
- GPU recomendadas: Tesla T4 (usadas para el entrenamiento); cualquiera con 5 GB o mas de VRAM para el bf16. No se documenta el uso de A100/H100.
- Cabe en GPU de consumo: si, con Q4_K_M o Q8_0 (cualquier GPU con >=2-3 GB), y en bf16 con 5 GB o mas.
- Opciones de despliegue: llama.cpp (build 1.2.0-dev probado), llama-server con endpoint compatible con OpenAI `/v1/chat/completions`, Ollama, y transformers (subcarpeta `bf16`). No se documenta vLLM ni TGI.
- Latencia y throughput: no se han publicados datos; las pruebas se hicieron con decodificacion greedy en 1 hilo de CPU, temperatura 0 y modo think desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| GMAX-Mini 2B | 2B | 2.048 (ejemplo llama-server) | Apache 2.0 | ar (egipcio), en | HF: GMAX-MINI/gmax-mini-2b |
| Qwen/Qwen3.5-2B-Base (modelo base) | 2B | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face (referenciado como base) |
| Otros modelos 2B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos 2B en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: 10 de 110 prompts fallan en la suite propia y 1 prompt de hechos en arabe inventa o yerra; en temas fuera del dataset de ajuste el riesgo es mayor.
- Sesgos conocidos: no se documentan; el dataset es propio y pequeno (17.212 filas), lo que puede derivar en sesgos hacia el estilo de Abdo y su arabe egipcio.
- Limitacion de idioma: foco en arabe egipcio coloquial e ingles; no se garantiza arabe estandar moderno ni otros idiomas.
- Contexto reducido: entrenamiento con secuencia maxima 1.024 y ejemplo de despliegue con `-c 2048`; conversaciones largas superan el limite.
- Los archivos `model.safetensors` de la raiz, la carpeta `v4/`, `staging_*` y los logs de `eval/` son material antiguo, no del lanzamiento actual; descargar `bf16/` o los GGUF para usar la version nueva.
- Los nombres de GGUF se mantienen igual que en versiones previas: quien los descargo antes debe volver a descargarlos para obtener los pesos nuevos.
- El recuento de parametros de la ficha no esta verificado; no inferir tamano de pesos ni VRAM a partir de el.
- Para respuestas cortas es necesario desactivar el modo think (`chat_template_kwargs: {"enable_thinking": false}`), o el presupuesto de tokens se consume en razonamiento oculto.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantias de calidad; el propio autor rebaja la puntuacion de su lanzamiento anterior y reconoce una ligera perdida de precision en respuestas cortas y explicacion de codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GMAX-MINI/gmax-mini-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base (referencia de la model card)
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp (probado con build 1.2.0-dev)
- Ollama (mencionado para ejecutar los GGUF): https://ollama.com
