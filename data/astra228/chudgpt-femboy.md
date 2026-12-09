# Astra228/ChudGPT-Femboy

## Resumen

ChudGPT-Femboy es un modelo de lenguaje experimental entrenado desde cero por el desarrollador independiente Astra228 (perfil de Hugging Face `Astra228`). Se presenta como un modelo de arquitectura propia y tokenizador BPE propio de 8.192 tokens, orientado a generar respuestas con una personalidad caracterizada de "femboy/catboy" (orejas, cola, acciones escénicas y emojis como ficción de personaje). El checkpoint publicado es la iteración P100 de un proceso de desarrollo que ha pasado por al menos diez versiones comparadas.

El modelo es deliberadamente pequeño: 32.843.136 parámetros totales según los tensores safetensors del repositorio (la model card cita 29.697.408 parámetros para el checkpoint de origen, cifra que no coincide con el recuento real de pesos). No es un modelo de propósito general ni compite con LLM modernos: es un experimento de entrenamiento from scratch con un pipeline de chat de escritorio incluido (Tkinter, inferencia local en CUDA o CPU).

Es relevante ahora únicamente como caso de estudio de entrenamiento desde cero a pequeña escala y de publicación de artefactos experimentales con evaluación honesta: el propio autor advierte que el modelo no ha superado la aceptación de conversación/memoria, que las respuestas suelen ser incoherentes y que la puntuación de la versión anterior no aplica. No debe confundirse con un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de arquitectura propia (custom), entrenado from scratch; detalles de capas y atencion no disponibles |
| Parametros totales | 32.843.136 (recuento real de safetensors); la model card cita 29.697.408 para el checkpoint de origen |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (tokenizador BPE de 8.192 tokens de vocabulario, no de contexto) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en fp32/fp16 segun export; sin GGUF publicado) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible; la model card indica que no se concede licencia adicional y que hay que contactar con el autor para reutilizacion |
| Formato de pesos | safetensors (export verificado tensor a tensor contra el checkpoint original); PyTorch |
| Tamano del repositorio | 0,3 GB |
| Tokenizador | BPE propio de 8.192 tokens |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La model card describe un modelo de lenguaje neuronal de arquitectura propia ("custom-architecture"), entrenado desde cero y no derivado de un transformer preentrenado de terceros. No se especifican el numero de capas, dimensiones ocultas, mecanismo de atencion ni funcion de activacion. El tokenizador es un BPE propio con vocabulario de 8.192 tokens, lo que confirma que el pipeline completo (tokenizacion, modelo y decodificacion) es original del autor.

No hay informacion publica sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni tecnicas de alineacion. El autor indica que la procedencia de los datos de entrenamiento no constituye una auditoria exhaustiva de derechos de terceros y que los datos crudos no se redistribuyen. La exportacion a safetensors se verifico tensor a tensor contra el checkpoint de origen (SHA256 `d8e0d070a605a4c596fff4dfdd1db9e2d8098c3a4688ed3e62fda447c9daa497`), y solo se exportan tensores de inferencia y archivos de aplicacion portables; los estados de optimizador, claves de servicio, logs privados y datasets crudos quedan excluidos.

## Capacidades

- Generacion de texto en ingles con un estilo de personaje definido (tono jugueton, "femboy/catboy", acciones en italica y emojis).
- Auto-presentacion estilizada: la introduccion con estilo puede estar memorizada, segun el autor.
- Chat multi-turno local mediante la aplicacion de escritorio incluida (burbujas de mensaje, acciones en italica, emojis, mensajes multilinea e historial de conversacion en proceso).
- Inferencia en terminal (`run.py`) con modo interactivo o respuesta unica por `--message`.
- Ejecucion en CUDA si esta disponible, con fallback a CPU.
- No soporta tool calling ni function calling de forma documentada.
- No soporta agentes ni razonamiento multi-paso de forma fiable.
- No soporta vision, audio ni modo thinking.
- Multilingue: solo ingles; no hay evidencia de capacidades en castellano.

## Casos de uso

- Estudio de entrenamiento from scratch a escala pequena: util como referencia didactica para comparar un pipeline propio (tokenizador BPE de 8.192 tokens, export safetensors, app de chat) frente a modelos preentrenados, sin esperar calidad conversacional.
- Prototipado de personajes conversacionales con estetica concreta: la app de escritorio permite iterar sobre el tono y las "acciones" del personaje en local, sin servidor ni API, util para validar mecanicas de UI (burbujas, italicas, emojis) antes de invertir en un modelo mayor.
- Pruebas de interfaz de chat local: el codigo de `chat.py` sirve como base para experimentar con Tkinter, gestion de historial en memoria y carga/descarga del modelo al cerrar la ventana.
- Evaluacion de robustez de modelos pequenos: el autor publica `evaluation_summary.json` con 380 turnos generados en un test por lotes; sirve para estudiar fallos tipicos (incoherencia, perdida de memoria de nombres, mal uso de acciones y emojis) en modelos de menos de 50 M de parametros.
- Demostracion de inferencia en CPU: al caber holgadamente en cualquier equipo, permite ensenar el ciclo completo de carga de pesos safetensors y generacion autoregresiva sin GPU.
- Reproducibilidad de artefactos: el SHA256 del checkpoint y la verificacion tensor a tensor facilitan ejercicios de auditoria de exportaciones y de preservacion de revisiones en el Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor aporta unicamente diagnosticos internos no estandar: comparacion de diez versiones con 380 turnos generados en un test por lotes propio, con resultados agregados en `evaluation_summary.json`. La model card afirma explicitamente que el modelo no ha superado la aceptacion de conversacion/memoria y que las puntuaciones del checkpoint antiguo no aplican al actual.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 32,8 M de parametros (unos 131 MB de pesos) mas overhead de activaciones y tokenizador; en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquiera con CUDA compatible con la build de PyTorch instalada; no requiere A100, H100 ni RTX 4090. Funciona en CPU.
- Cabe en GPU consumer: si, en cualquier modelo (GTX 10xx en adelante, RTX 20xx/30xx/40xx) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: aplicacion de escritorio propia (`python chat.py`, Tkinter) y CLI (`python run.py --device cuda|cpu`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; al ser una arquitectura custom, no es un `AutoModel` de Transformers.
- Latencia y throughput: no disponibles de forma medida; por el tamano del modelo se espera generacion en tiempo real en CPU moderna y muy rapida en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No hay modelos directamente comparables publicados con la misma combinacion de arquitectura custom, tokenizador propio y proposito de personaje. Como referencias de escala (modelos pequenos de generacion de texto en ingles), se puede situar frente a alternativas estandar, aunque la comparacion no es equivalente porque ChudGPT no usa la arquitectura Llama ni el ecosistema Transformers:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ChudGPT-Femboy (P100) | 32,8 M | no disponible | no disponible (contactar con el autor) | safetensors + codigo PyTorch propio | Hugging Face, descarga manual |
| SmolLM-135M (HuggingFaceTB) | 135 M | 2.048 tokens | Apache 2.0 | safetensors, GGUF | Hub, Transformers, llama.cpp |
| Qwen2.5-0.5B | 494 M | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Hub, Transformers, vLLM, Ollama |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Apache 2.0 | safetensors, GGUF | Hub, Transformers, llama.cpp |

La comparacion es solo orientativa en escala: los tres alternativos estan preentrenados sobre corpus masivos, soportan Transformers y tienen benchmarks publicados; ChudGPT-Femboy no ofrece ninguno de esos elementos y su calidad conversacional es, segun el autor, insuficiente.

## Limitaciones y advertencias

- El autor declara que el modelo es experimental y que no ha pasado la aceptacion de conversacion/memoria; las respuestas suelen ser incoherentes y fallan en correcciones y memoria de nombres.
- Uso de acciones y emojis incorrecto o fuera de contexto; el "meowing" no generaliza de forma fiable.
- La auto-presentacion estilizada puede estar memorizada, lo que infla la percepcion de calidad en primeras impresiones.
- Riesgo alto de alucinacion en contenido, codigo y matematicas; el autor pide verificacion independiente de las salidas.
- Solo ingles; sin capacidades multilingues demostradas.
- Licencia no disponible: no se concede permiso adicional de reutilizacion; hay que contactar con el autor. No apto para uso comercial sin autorizacion expresa.
- No es un `AutoModel` de Transformers ni un Space de Hugging Face: requiere descargar el repositorio y ejecutar codigo Python propio; conviene revisar el codigo antes de ejecutarlo.
- La procedencia de los datos de entrenamiento no ha sido auditada frente a derechos de terceros; los datos crudos no se redistribuyen.
- Las puntuaciones de versiones anteriores no son extrapolables al checkpoint P100.
- El historial de chat no se guarda en disco y se pierde al cerrar la ventana; no hay servidor, API ni integracion con Discord.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Astra228/ChudGPT-Femboy
- Perfil del autor: https://huggingface.co/Astra228
- Repositorio clonable (Git LFS): https://huggingface.co/Astra228/ChudGPT-Femboy (instrucciones `git clone` en la model card)
- Archivo de evaluacion agregada: `evaluation_summary.json` dentro del repositorio del modelo
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
