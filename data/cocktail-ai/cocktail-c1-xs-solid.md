# Cocktail-AI/Cocktail-C1-XS-Solid

## Resumen

Cocktail C1 XS Solid es un modelo de lenguaje de 9 mil millones de parámetros especializado en programación y tareas agénticas, desarrollado por Cocktail-AI a partir del modelo base SenseNova-Loop-9B (de SenseNova, bajo Apache-2.0). Su rasgo distintivo es que el post-entrenamiento se ha realizado íntegramente mediante aprendizaje por refuerzo con recompensas programáticas sobre tareas agénticas, en lugar de benchmarks clásicos: el autor penaliza deliberadamente la deliberación larga, priorizando modelos que razonan brevemente y actúan.

El modelo se posiciona como una alternativa "ajustada por comportamiento" (behavior-tuned): evita patrones comunes en generación frontend (fondos degradados, emojis como iconos, pilas de fuentes por defecto), admite incertidumbre en lugar de inventar respuestas y persiste en tareas difíciles. No se han publicado puntuaciones de benchmarks, decisión explícita del autor, quien argumenta que la evaluación honesta es usarlo en trabajo real.

Soporta despliegue mediante GGUF (cuantizaciones q4_K_M y q8_0) con un fork de llama.cpp que habilita la arquitectura "loop" de SenseNova, y mediante transformers 5.18.0 con `trust_remote_code=True` para los pesos en safetensors. La licencia es una licencia personalizada no OSI (MITNC Strict), con restricciones relevantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SenseNova loop (arquitectura propia de SenseNova, requiere fork de llama.cpp) |
| Parametros totales | 9B (aproximado, segun model card; recuento sin verificar) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4_K_M, q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MITNC Strict (Zenith Source-Available No-Claude License v1.0), licencia personalizada no OSI; base SenseNova-Loop-9B bajo Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de SenseNova-Loop-9B, una arquitectura descrita como "loop" por SenseNova. Los detalles tecnicos internos de esta arquitectura (mecanismos de atencion, recurrencia, etc.) no se detallan en la model card; lo que si se indica es que requiere soporte especifico: hasta que se fusione en el upstream de llama.cpp, es necesario compilar un fork con el PR 32588 (pull/32588) habilitado.

El post-entrenamiento se ha realizado exclusivamente con aprendizaje por refuerzo (sin SFT intermedio declarado) sobre tareas agénticas, usando recompensas programáticas y verificacion sobre tareas held-out. Los rasgos de comportamiento moldeados incluyen: razonamiento breve antes de actuar (la deliberacion larga fue penalizada), correccion de causas raiz en lugar de parchear salidas, persistencia en tareas complejas, y declaracion de incertidumbre en lugar de adivinar. No se publica informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de codigo, con enfoque especial en frontend: la demo del autor muestra una landing page de un solo archivo generada de principio a fin, evitando patrones visuales de baja calidad (degradados, emojis como iconos, fuentes por defecto).
- Comportamiento agéntico: entrenado con RL sobre tareas agénticas, con persistencia en tareas dificiles y correccion de causas raiz.
- Razonamiento breve y orientado a la accion: la deliberacion extensa fue penalizada durante el entrenamiento.
- Declaracion de incertidumbre: el modelo esta ajustado para expresar cuando no sabe en lugar de inventar.
- Capacidades conversacionales (tag `conversational` en el repositorio).
- No hay informacion sobre soporte de tool calling formal, capacidades de vision o audio, ni modo de pensamiento extendido.

## Casos de uso

- Generacion de paginas y componentes frontend: puede producir landing pages completas en un solo archivo HTML con criterio estetico ajustado por RL, util para prototipado rapido de interfaces.
- Agentes de resolucion de tareas de codigo: su entrenamiento agéntico con persistencia lo hace adecuado para pipelines donde el modelo debe iterar hasta resolver una tarea (por ejemplo, corregir tests fallidos) en lugar de rendirse tras un intento.
- Depuracion con enfoque en causas raiz: en flujos de revision de bugs, el modelo esta ajustado para buscar el origen del problema en lugar de parchear la salida superficial.
- Asistente de codigo en local: gracias a los GGUF q4_K_M y q8_0, puede ejecutarse con llama.cpp (fork loop-enabled) en estaciones de trabajo con GPU de consumo, util para autocompletado y refactorizacion sin enviar codigo a la nube.
- Integracion en herramientas tipo CLI agénticas: su estilo de "razonar brevemente y actuar" reduce latencia percibida en bucles agénticos de multi-paso.
- Evaluacion de comportamiento de modelos: dado que el autor publica la metodologia de RL con recompensas programáticas, puede servir como caso de estudio para equipos que quieran replicar ajustes por comportamiento en lugar de optimizar benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor lo declara explicitamente en la model card: "No benchmark scores are published for this model", argumentando que los benchmarks miden capacidad de examen y que este modelo fue entrenado para comportamiento, por lo que la evaluacion honesta es usarlo en trabajo propio.

## Requisitos de hardware

- El tamano del repositorio es de 35,0 GB (incluye multiples formatos). No se ha verificado el recuento de parametros, por lo que las estimaciones de VRAM siguientes son aproximaciones para un modelo denso de ~9B y deben tomarse con cautela.
- VRAM estimada para inferencia: en q4_K_M, en torno a 5-7 GB; en q8_0, en torno a 9-11 GB; en safetensors en fp16, en torno a 18-20 GB.
- GPU recomendadas: RTX 3060 de 12 GB o superior para las versiones cuantizadas; RTX 4090, A100 o H100 para pesos en precision completa o cargas agénticas intensivas.
- Cabe en GPU de consumo con las cuantizaciones GGUF (q4_K_M en GPUs de 8-12 GB; q8_0 en GPUs de 12-16 GB).
- Despliegue: llama.cpp mediante el fork con el PR 32588 (instrucciones de compilacion con CUDA en la model card), usando `llama-server` o `llama-cli`. Para safetensors, transformers 5.18.0 con `trust_remote_code=True`. No se menciona soporte para vLLM, TGI u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Benchmarks publicados |
|---|---|---|---|---|
| Cocktail C1 XS Solid | 9B | Codigo y agéntico, RL por comportamiento | MITNC Strict (no OSI) | No publicados |
| Qwen2.5-Coder-7B-Instruct | 7B | Codigo | Apache-2.0 | Si (HumanEval, MBPP, etc.) |
| CodeLlama-7B-Instruct | 7B | Codigo | Llama 2 Community License | Si (HumanEval, etc.) |
| DeepSeek-Coder-V2-Lite-Instruct | 16B (MoE, 2.4B activos) | Codigo | Licencia DeepSeek (uso comercial restringido) | Si |

C1 XS Solid se diferencia por su ajuste por comportamiento con RL agéntico y su licencia restrictiva; las alternativas citadas ofrecen benchmarks publicados y licencias mas estandar, pero no comparten el enfoque de entrenamiento por comportamiento.

## Limitaciones y advertencias

- Licencia restrictiva y no estandar: MITNC Strict es una licencia source-available, no aprobada por la OSI. Prohibe de forma explicita el uso por Claude, Claude Code, herramientas respaldadas por Anthropic, y la transmision directa o indirecta del material cubierto a Anthropic. Es imprescindible revisar el archivo LICENSE antes de cualquier despliegue, especialmente comercial.
- La restriccion sobre "transmision indirecta a Anthropic" es ambigua y podria afectar a flujos de trabajo que usen servicios de Anthropic en el mismo entorno; conviene asesoramiento legal para uso en produccion.
- Sin benchmarks publicados: no hay forma estandar de comparar su rendimiento con alternativas antes de probarlo.
- Requiere un fork de llama.cpp (PR 32588) hasta que el soporte de la arquitectura loop se fusione upstream, lo que anade friccion de mantenimiento.
- Los pesos en safetensors requieren `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; revisa el codigo antes de usarlo en entornos sensibles.
- Sesgos, riesgo de alucinacion y limitaciones de idioma o contexto: no disponible; no se documenta ninguna evaluacion de seguridad ni la longitud de ventana de contexto.
- El recuento de parametros no esta verificado; no inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/Cocktail-AI/Cocktail-C1-XS-Solid
- Licencia del modelo (LICENSE): https://huggingface.co/Cocktail-AI/Cocktail-C1-XS-Solid/blob/main/LICENSE
- Modelo base SenseNova-Loop-9B: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Licencia Apache-2.0 del modelo base: https://huggingface.co/Cocktail-AI/Cocktail-C1-XS-Solid/blob/main/LICENSE-APACHE-2.0
- Fork de llama.cpp con soporte loop (PR 32588): https://github.com/ggml-org/llama.cpp (rama `pr` desde pull/32588)
- Plantilla original MITNC Strict: https://github.com/eli32-vlc/mitnc-strict
