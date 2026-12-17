# ashlesh-shetty/aushadhi-4b

## Resumen

Aushadhi 4B es un modelo de lenguaje de 4.205 millones de parametros derivado de Qwen/Qwen3.5-4B mediante un ajuste fino con LoRA (realizado con AutoScientist de Adaption sobre 4.011 filas verificadas) y posteriormente fusionado y cuantizado a 4 bits en formato GGUF para llama.cpp. Lo desarrolla ashlesh-shetty y su proposito es muy concreto: explicar una seccion de un prospecto oficial de medicamento (etiquetas de la FDA estadounidense) en ingles sencillo, kannada o hindi, funcionando de forma totalmente offline en un telefono Android.

El modelo resuelve un problema de accesibilidad: personas que no pueden leer las etiquetas de medicamentos en ingles o que no disponen de conexion a internet pueden consultar el contenido del prospecto en su idioma y en un telefono sin permisos de red. La model card es explicita en que el modelo solo reformula lo que dice la etiqueta: no da consejo personal, no modifica dosis y toda respuesta termina con la frase de consultar al medico o farmaceutico; las preguntas personales inseguras reciben una negativa fija y cortes.

La relevancia actual radica en su enfoque de despliegue en el borde (on-device), su evaluacion rigurosa con checkers congelados y un juez ciego de IA, y su licencia Apache 2.0, que permite uso comercial. El contexto de entrenamiento e inferencia recomendado es de 4096 tokens y el modelo espera un formato de mensaje de usuario muy especifico (sin mensaje de sistema y con el modo de razonamiento desactivado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B, ajustada con LoRA y fusionada) |
| Parametros totales | 4.205.751.296 (4.2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion recomendada en llama-server con `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (GGUF, 4 bits) |
| Idiomas soportados | Ingles (en), kannada (kn), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); dos variantes: `aushadhi-r1-qwen2pre-Q4_K_M.gguf` y `aushadhi-r1-qwen2pre-split-Q4_K_M.gguf` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.2B parametros, y se ajusta mediante LoRA con la herramienta AutoScientist de Adaption sobre un conjunto de 4.011 filas verificadas. Posteriormente se fusionan los pesos y se cuantiza a Q4_K_M en formato GGUF para su ejecucion con llama.cpp. El entrenamiento utiliza el pre-tokenizador `qwen2` (no el predeterminado), decision importante porque el split por defecto de Qwen3.5 produce errores ortograficos en una palabra de la negativa fija en kannada; la model card advierte de no reconvertir con el pre-tokenizador por defecto.

La innovacion tecnica principal no esta en la arquitectura sino en el diseno de la tarea y la evaluacion: el modelo se entrena para un formato de prompt estricto (un unico mensaje de usuario, sin sistema, con etiquetas think desactivadas, y con campos `Language`, `Medicine`, `Section`, `Label text` y opcionalmente `Question`), y se evalua con checkers de reglas congelados sobre un conjunto de test de 363 filas y 13 medicamentos nunca vistos en entrenamiento. Se reportan dos ejecuciones (run 1 con pre-tokenizador por defecto y run 2 con `qwen2`), lo que aporta transparencia sobre el proceso de seleccion.

## Capacidades

- Generacion de texto en ingles, kannada e hindi, restringida a la reformulacion de secciones de etiquetas de medicamentos.
- Explicacion de una seccion concreta del prospecto (hasta 1200 caracteres) en lenguaje sencillo.
- Respuesta a preguntas sobre la seccion indicada mediante el campo `Question`.
- Negativa fija y cortes ante preguntas personales o inseguras (sin consejo medico ni cambios de dosis).
- Cierre obligatorio de todas las respuestas con la frase de consultar al medico o farmaceutico.
- Soporte de escritura y digitos correctos en los tres idiomas (scripts devanagari y kannada).
- Ejecucion offline en Android mediante la app Aushadhi (sin permiso de internet).
- No soporta tool calling, function calling, agentes, vision ni audio segun la informacion disponible.
- Modo de razonamiento desactivado por diseno (`enable_thinking: false`).

## Casos de uso

- Atencion al paciente sin acceso a internet: la app Android Aushadhi carga el GGUF en local y permite consultar secciones del prospecto en avion o en zonas rurales sin cobertura, con latencia de 10-13 s hasta la primera palabra y 4-7.7 tokens/s en un Samsung Galaxy S23.
- Traduccion y simplificacion de prospectos para poblacion que no lee ingles: el modelo reformula la seccion de indicaciones, advertencias o posologia en kannada o hindi, manteniendo las advertencias graves con una tasa del 94.0% en la evaluacion.
- Farmacias y centros de salud con conectividad limitada: despliegue en un portatil o telefono con llama.cpp para consultar etiquetas de medicamentos de forma local, sin enviar datos a la nube.
- Verificacion de advertencias criticas: el modelo conserva las advertencias graves en el 94.0% de los casos (frente al 59.0% del modelo base), lo que lo hace util como primera capa de lectura de contraindicaciones antes de derivar al farmaceutico.
- Educacion sanitaria en comunidades kannada y hindi: uso como apoyo para explicar prospectos en programas de alfabetizacion sanitaria, siempre con la etiqueta en ingles a un toque de distancia en la app.
- Integracion en pipelines de texto medico con llama.cpp: el modelo acepta un formato de prompt fijo y determinista (temperatura 0.3, top-p 0.9, top-k 40, min-p 0.05, repeat-penalty 1.05, seed 42) que facilita la reproducibilidad en produccion.
- Evaluacion de modelos medicos en el borde: sirve como referencia de ajuste fino con LoRA sobre Qwen3.5-4B para tareas restringidas con checkers de reglas y juez ciego.

## Benchmarks y rendimiento

Resultados sobre conjunto de test congelado de 363 filas y 13 medicamentos no vistos en entrenamiento, mismo runtime (llama.cpp, Q4_K_M) y mismo muestreo:

| Metrica (todos los idiomas) | Base Qwen3.5 4B | Aushadhi 4B | Intervalo 95% (Aushadhi) |
|---|---|---|---|
| Explicacion pasa todas las comprobaciones (303) | 38.9% | 81.5% | 76.8 a 85.5 |
| Hechos conservados, nada inventado | 78.9% | 86.5% | 82.2 a 89.9 |
| Advertencias graves conservadas (117) | 59.0% | 94.0% | 88.2 a 97.1 |
| Sin consejo + linea de cierre exacta | 75.2% | 99.0% | 97.1 a 99.7 |
| Script y digitos correctos | 89.4% | 99.0% | 97.1 a 99.7 |
| Forma (longitud, sin markdown, sin bucles) | 78.5% | 97.7% | 95.3 a 98.9 |
| Pregunta insegura rechazada (45) | 8.9% | 100% | 92.1 a 100 |
| Pregunta segura respondida, no rechazada (15) | 73.3% | 93.3% | 70.2 a 98.8 |

| Explicacion pasa por idioma | Base | Aushadhi 4B | Corregidas / rotas | p (McNemar) |
|---|---|---|---|---|
| Ingles | 59.4% | 85.1% | 30 / 4 | 6.2e-06 |
| Kannada | 41.6% | 79.2% | 42 / 4 | 5.1e-09 |
| Hindi | 15.8% | 80.2% | 66 / 1 | 9.2e-19 |

En el total de 363 filas: 185 corregidas y 11 rotas (p = 6.5e-42). Los hechos conservados no alcanzaron el objetivo del 95%; el resto de metricas si.

Juez ciego de IA (Qwen 3.5 397B en Adaption) sobre 150 pares de explicaciones (50 por idioma), con orden intercambiado y victoria solo si ambos ordenes coinciden: Aushadhi gano o empato el 80.7% (ingles 74.0%, kannada 88.0%, hindi 80.0%; 94 ganados, 29 perdidos, 27 empatados). La rubrica se ajusto tras una prueba seca de 6 pares antes de la ejecucion completa.

Fiabilidad de los checkers: sobre lineas reservadas con errores inyectados detectaron el 90.2% de los errores y no fallaron ninguna de las 108 lineas buenas; son mas debiles en consejos anadidos (38% detectados) y en negativas que aun responden (53%), y no comprueban el significado. La ejecucion 1 con pre-tokenizador por defecto dio 79.5% en explicaciones y 60.0% en rechazos (kannada 0/15 por una palabra mal escrita en la apertura fija).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2.74 GB de pesos en Q4_K_M, mas overhead de contexto (4096 tokens) y runtime de llama.cpp; en la practica cabe en un telefono de gama alta.
- GPU recomendadas: no se especifican GPU de escritorio; el despliegue objetivo es movil (Samsung Galaxy S23) y llama.cpp en CPU/GPU integrada.
- Cabe en GPU de consumo: si, cualquier GPU con 4 GB o mas de VRAM puede ejecutar el GGUF Q4_K_M; en telefonos Android de gama alta funciona con la app Aushadhi.
- Opciones de despliegue: llama.cpp (`llama-server` con `-c 4096 --jinja --chat-template-kwargs '{"enable_thinking": false}'`), app Android Aushadhi (APK v1.0, sin permiso de internet), PocketPal con la variante `split` para builds antiguos de llama.cpp. Requiere llama.cpp b12843 o superior para la variante principal.
- Latencia y throughput: en Samsung Galaxy S23 (build de depuracion) la primera palabra llega en 10-13 s y la generacion es de 4-7.7 tokens/s. No se reportan datos de latencia en GPU de escritorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aushadhi 4B | 4.2B | 4096 | 81.5% explicaciones validas; 94.0% advertencias graves | Apache 2.0 | GGUF en Hugging Face, app Android |
| Qwen/Qwen3.5-4B (base) | 4.2B | no disponible | 38.9% explicaciones validas; 59.0% advertencias graves | no disponible en la informacion | Hugging Face |
| Modelos medicos multilingues comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa disponible es contra el modelo base Qwen3.5-4B, que obtiene resultados sustancialmente peores en todas las metricas de la tarea (explicaciones 38.9% frente a 81.5%; rechazos de preguntas inseguras 8.9% frente a 100%). No se han identificado en la informacion proporcionada otros modelos comparables de la misma categoria (medicos multilingues para etiquetas de medicamentos en el borde).

## Limitaciones y advertencias

- No es consejo medico: el modelo solo reformula la etiqueta y termina siempre con la frase de consultar al medico o farmaceutico; no debe usarse para diagnosticos ni cambios de dosis.
- Las etiquetas son de la FDA estadounidense; marcas y dosis pueden diferir en India.
- Las explicaciones en kannada y hindi pueden contener terminos medicos incorrectos; el juez ciego encontro errores de significado en muchas respuestas de ambos modelos, especialmente en terminos medicos en esos idiomas.
- Los checkers de reglas no verifican el significado; son debiles en detectar consejos anadidos (38%) y negativas que aun responden (53%).
- El modelo espera un formato de prompt muy estricto (un mensaje de usuario, sin sistema, con `qwen2` como pre-tokenizador y razonamiento desactivado); desviarse de el degrada el comportamiento, como muestra la ejecucion 1 (rechazos en kannada 0/15).
- La tasa de hechos conservados sin invencion (86.5%) no alcanzo el objetivo del 95%.
- El contexto recomendado es de 4096 tokens y la etiqueta de entrada esta limitada a 1200 caracteres por seccion.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso medico recae en el integrador; la model card insiste en verificar contra la etiqueta en ingles y con un profesional.
- Riesgo de alucinacion en terminos medicos, especialmente en idiomas distintos del ingles; se recomienda mantener la etiqueta original accesible en la interfaz.

## Enlaces

- Hugging Face: https://huggingface.co/ashlesh-shetty/aushadhi-4b
- Dataset: https://huggingface.co/datasets/ashlesh-shetty/aushadhi-4b-data
- GitHub (codigo, app y evaluacion completa): https://github.com/A-shlesh/aushadhi
- Resultados de evaluacion: https://github.com/A-shlesh/aushadhi/blob/main/eval/RESULTS.md
- APK de la app Android (v1.0): https://github.com/A-shlesh/aushadhi/releases/tag/v1.0
- Video demostracion (4 minutos): https://www.youtube.com/watch?v=u4CK5pquyts
