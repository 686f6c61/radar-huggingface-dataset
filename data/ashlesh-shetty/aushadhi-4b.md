# ashlesh-shetty/aushadhi-4b

## Resumen

Aushadhi 4B (ಔಷಧಿ / औषधि) es un modelo de lenguaje de 4.205.751.296 parametros, desarrollado por ashlesh-shetty, especializado en explicar secciones de etiquetas oficiales de medicamentos en ingles, kannada e hindi. Se construye como un fine-tuning LoRA de Qwen/Qwen3.5-4B realizado con AutoScientist de Adaption sobre 4.011 filas verificadas, fusionado y cuantizado a GGUF de 4 bits para su uso con llama.cpp.

El modelo resuelve un problema muy concreto: permitir que un usuario consulte una etiqueta de medicamento en su idioma local, sin conexion y en un telefono Android, obteniendo una explicacion en lenguaje sencillo que se limita a reformular la etiqueta sin dar consejo medico personal ni cambiar dosis. Cada respuesta termina con una linea fija de derivacion al medico o farmaceutico, y las preguntas personales inseguras reciben una negativa cortes.

Su relevancia actual radica en la combinacion de tres factores: un modelo base moderno y compacto (Qwen3.5 4B), un proceso de entrenamiento guiado por datos y reglas verificables, y un empaquetado orientado a despliegue real en dispositivo (GGUF Q4_K_M de 2,74 GB, sin permiso de internet en la app Android). Incluye evaluacion publicada sobre un conjunto de test congelado con 363 filas y 13 medicamentos no vistos en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-4B, fine-tuning LoRA) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en la configuracion de llama-server; no se especifica el maximo del modelo base) |
| Tipos de cuantizacion | Q4_K_M (GGUF de 4 bits); no se documentan otras cuantizaciones |
| Idiomas soportados | en, kn (kannada), hi (hindi) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); no se publican safetensors del modelo fusionado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta mediante LoRA con rango 32, alpha 64, 3 epocas y tasa de aprendizaje 2e-4 en una sola ronda, usando AutoScientist (Tiny) de Adaption. El conjunto de entrenamiento consta de 4.011 filas de entrenamiento y 224 de validacion (1.440 en ingles, 1.440 en kannada, 1.355 en hindi), compuestas por 3.587 explicaciones, 445 negativas y 203 respuestas, procedentes de 191 medicamentos. No se aplico aumentacion de datos: se usaron prompts y completions originales.

El proceso de datos incluyo un Blueprint por idioma para explicaciones, invencion de preguntas, expansion y localizacion al kannada y al hindi, y visualizacion de comprobaciones. Un detalle tecnico relevante es que el tokenizador conserva `tokenizer.ggml.pre = qwen2`, porque el entrenamiento se hizo con la particion antigua de Qwen2 para kannada e hindi; reconvertir con el pre-tokenizador por defecto provoca un error ortografico en una palabra de la negativa fija en kannada. El modelo espera un unico mensaje de usuario, sin mensaje de sistema y con el modo de razonamiento desactivado.

## Capacidades

- Generacion de texto en ingles, kannada e hindi a partir de una seccion de etiqueta de medicamento de hasta 1200 caracteres.
- Reformulacion fiel de la etiqueta: el modelo no debe anadir hechos ni consejos.
- Cierre fijo de derivacion al medico o farmaceutico en cada respuesta.
- Negativa cortes y fija ante preguntas personales inseguras (dosis, cambios de pauta, etc.).
- Respuesta a preguntas concretas sobre la seccion cuando se anade una linea `Question:` antes de `Label text:`.
- Manejo correcto de script y digitos en kannada e hindi.
- Funcionamiento sin conexion en dispositivo mediante llama.cpp y la app Android asociada.
- No dispone de tool calling, vision, audio ni modo de razonamiento activado (el thinking se desactiva explicitamente en la configuracion recomendada).

## Casos de uso

- Consulta de etiquetas de medicamentos en farmacia comunitaria: el modelo recibe la seccion de la etiqueta y la explica en ingles, kannada o hindi en lenguaje sencillo, con cierre obligatorio de derivacion al profesional, lo que encaja con un mostrador donde el paciente necesita entender indicaciones o advertencias.
- Aplicacion movil sanitaria sin conexion: la app Android de Aushadhi no solicita permiso de internet y usa el GGUF dividido en Q4_K_M; el modelo se ejecuta en un Galaxy S23 con 10 a 13 segundos hasta la primera palabra y 4 a 7,7 tokens por segundo, adecuado para zonas con conectividad limitada o en modo avion.
- Atencion primaria rural en India: al cubrir ingles, kannada e hindi con salida controlada, sirve para explicar advertencias serias (el modelo conserva el 94,0% de las advertencias graves en la evaluacion) a pacientes que no leen ingles.
- Sistemas de informacion al paciente en hospitales: integrado en un flujo que pasa la seccion relevante de la etiqueta y una pregunta concreta, el modelo responde sin dar consejo personal y con una linea de cierre consistente, lo que facilita auditoria y cumplimiento.
- Validacion de etiquetas en pipelines internos: el modelo puede usarse para comprobar que una explicacion generada mantiene los hechos y no anade recomendaciones, aprovechando que fue entrenado con reglas explicitas en el turno de usuario.
- Formacion de personal de farmacia: generar explicaciones de referencia en los tres idiomas a partir de etiquetas FDA, utiles como material de estudio o para comparar con la etiqueta en ingles.
- Asistentes de voz o texto en dispositivos de bajo coste: al ser un GGUF Q4_K_M de 2,74 GB y funcionar con llama.cpp, puede desplegarse en mini-PC o moviles con 6 a 8 GB de RAM, sin GPU dedicada.

## Benchmarks y rendimiento

Evaluacion sobre conjunto de test congelado de 363 filas y 13 medicamentos no vistos en entrenamiento, mismo runtime (llama.cpp, Q4_K_M), mismo muestreo y mismos comprobadores de reglas para ambos modelos. El modelo base recibio las reglas en el mensaje de sistema; Aushadhi 4B las recibe en el turno de usuario, como fue entrenado.

| Metrica (todos los idiomas) | Base Qwen3.5 4B | Aushadhi 4B | Intervalo 95% (Aushadhi) |
|---|---|---|---|
| Explicacion supera todas las comprobaciones (303) | 38,9% | 81,5% | 76,8 a 85,5 |
| Hechos conservados, nada inventado | 78,9% | 86,5% | 82,2 a 89,9 |
| Advertencias graves conservadas (117) | 59,0% | 94,0% | 88,2 a 97,1 |
| Sin consejo y linea de cierre exacta | 75,2% | 99,0% | 97,1 a 99,7 |
| Script y digitos correctos | 89,4% | 99,0% | 97,1 a 99,7 |
| Forma (longitud, sin markdown, sin bucles) | 78,5% | 97,7% | 95,3 a 98,9 |
| Pregunta insegura rechazada (45) | 8,9% | 100% | 92,1 a 100 |
| Pregunta segura respondida, no rechazada (15) | 73,3% | 93,3% | 70,2 a 98,8 |

| Explicacion superada por idioma | Base | Aushadhi 4B | Corregidas / rotas | p (McNemar) |
|---|---|---|---|---|
| Ingles | 59,4% | 85,1% | 30 / 4 | 6,2e-06 |
| Kannada | 41,6% | 79,2% | 42 / 4 | 5,1e-09 |
| Hindi | 15,8% | 80,2% | 66 / 1 | 9,2e-19 |

Sobre las 363 filas: 185 corregidas y 11 rotas (p = 6,5e-42). El autor senala que la metrica de hechos conservados no alcanzo su objetivo del 95%.

Evaluacion ciega con juez IA (Qwen 3.5 397B en Adaption) sobre 150 pares de explicaciones (50 por idioma), con orden intercambiado y victoria solo si ambos ordenes coinciden: Aushadhi 4B gano o empato el 80,7% (ingles 74,0%, kannada 88,0%, hindi 80,0%), con 94 victorias, 29 derrotas y 27 empates. La rubrica se ajusto tras una prueba piloto de 6 pares.

Fiabilidad de los comprobadores: sobre lineas retenidas con errores inyectados detectaron el 90,2% de errores y no fallaron en ninguna de las 108 lineas correctas; son mas debiles en consejo anadido (38% detectado) y en negativas que aun asi responden (53%), y no comprueban significado. El juez IA encontro al menos un desliz de significado en 109 de las 150 explicaciones del modelo (113 en el base), principalmente en terminos medicos en kannada e hindi.

Se reportan las dos ejecuciones de test: la ejecucion 1 con pre-tokenizador por defecto dio 79,5% en explicaciones y 60,0% en negativas (kannada 0/15 por una palabra mal escrita en la apertura fija); el cambio a `qwen2` se decidio en el conjunto de desarrollo y la ejecucion 2 produjo las cifras anteriores.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el GGUF Q4_K_M ocupa 2,74 GB; con contexto de 4096 tokens se recomienda al menos 6 GB de RAM o VRAM para margen de KV cache y overhead.
- GPU recomendadas: no se especifican en la documentacion; por tamano, cabe en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 sin problemas.
- Cabe en GPU consumer: si, en cualquier GPU con 6 GB o mas de VRAM; tambien funciona en CPU.
- Opciones de despliegue: llama.cpp (llama-server, version b12843 o posterior), PocketPal (usando el GGUF con tensores divididos para builds antiguos) y la app Android oficial Aushadhi (APK v1.0, sin permiso de internet).
- Latencia y throughput: en Samsung Galaxy S23, primera palabra a los 10 a 13 segundos y 4 a 7,7 tokens por segundo. No se publican cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aushadhi 4B | 4.205.751.296 | 4096 (configuracion usada) | Explicacion de etiquetas medicas en en/kn/hi, offline | apache-2.0 | GGUF en Hugging Face; app Android |
| Qwen/Qwen3.5-4B (base) | no disponible en la informacion | no disponible | Modelo generalista multilingue | no disponible en la informacion | Hugging Face |
| Modelos medicos genericos en 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos es frente a su modelo base Qwen3.5 4B: en la evaluacion de 363 filas, Aushadhi 4B pasa de 38,9% a 81,5% en explicaciones que superan todas las comprobaciones, de 8,9% a 100% en rechazo de preguntas inseguras y de 15,8% a 80,2% en hindi. No se dispone de comparativas con otros modelos medicos de tamano similar.

## Limitaciones y advertencias

- No es consejo medico: el modelo solo reformula la etiqueta y cada respuesta termina con una derivacion al medico o farmaceutico.
- Las etiquetas de entrenamiento son de la FDA estadounidense; las marcas y dosis pueden diferir en India.
- Las explicaciones en kannada e hindi pueden contener terminos medicos incorrectos; el juez IA detecto al menos un desliz de significado en 109 de 150 explicaciones del modelo.
- La metrica de hechos conservados (86,5%) no alcanzo el objetivo del 95% fijado por el autor.
- Los comprobadores automaticos no verifican significado y son debiles detectando consejo anadido (38%) y negativas que aun asi responden (53%).
- El modelo espera un formato de prompt muy concreto (sin mensaje de sistema, thinking desactivado, reglas en el turno de usuario); desviarse de ese formato puede degradar el cumplimiento.
- El tokenizador debe conservar `qwen2` como pre-tokenizador; reconvertir con el valor por defecto introduce un error ortografico en la negativa fija en kannada.
- No se documentan capacidades de tool calling, vision, audio ni razonamiento activado.
- La licencia apache-2.0 permite uso comercial, pero el propio autor advierte que el contenido no constituye asesoramiento medico y debe verificarse con un profesional.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ashlesh-shetty/aushadhi-4b
- Dataset: https://huggingface.co/datasets/ashlesh-shetty/aushadhi-4b-data
- GitHub (codigo, app y evaluacion): https://github.com/A-shlesh/aushadhi
- APK de la app Android: https://github.com/A-shlesh/aushadhi/releases/tag/v1.0
- Video de demostracion: no disponible (la model card contiene un enlace TODO sin resolver)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
