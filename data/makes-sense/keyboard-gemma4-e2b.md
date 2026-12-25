# makes-sense/keyboard-gemma4-e2b

## Resumen

`makes-sense/keyboard-gemma4-e2b` es un ajuste fino de `google/gemma-4-E2B-it` desarrollado por makes-sense, orientado a tareas de teclado: autocompletado de texto, correccion de erratas por deslizamiento de dedo (typo correction) y proteccion de la entrada (input safety, denominada "guard"). El modelo no responde al usuario: continua exactamente lo que este escribiendo y permanece en silencio cuando una sugerencia costaria mas pulsaciones de las que ahorra. Se distribuye bajo licencia Apache 2.0 y su unico idioma declarado es el ingles.

El modelo esta post-entrenado con la libreria Halo (de whitecircle) mediante LoRA y GRPO, con un termino de recompensa basado en las politicas "White Circle". Su hermano pequeno, `makes-sense/keyboard-36kb`, es un modelo de caracteres de 36 KB pensado para ejecutarse en el firmware de un teclado real; ambos se evaluan con el mismo banco de pruebas y la misma regla de decision. El modelo se publica con un espacio de demostracion en Hugging Face y una evaluacion reproducible con un solo comando.

La relevancia actual del modelo radica en que aborda un problema de despliegue tipico: integrar autocompletado y moderacion de entrada en un teclado sin sacrificar pulsaciones ni filtrar datos sensibles. El modelo base declarado es Gemma 4 E2B, con el sufijo "E" indicando una variante eficiente; la informacion proporcionada no detalla parametros totales ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 de Google (transformer); variante E2B; el recuento de parametros figura como no verificado |
| Parametros totales | no disponible (el alcance del recuento de parametros aparece sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se muestra inferencia en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); tamano del repositorio: 10,2 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un modelo base de Google perteneciente a la familia Gemma 4. El ajuste se realizo en dos etapas sobre Halo, la infraestructura de post-entrenamiento de whitecircle, con LoRA de rango 32 y alpha 64 aplicado a todas las proyecciones de atencion y MLP. Todo el entrenamiento se ejecuto en una sola GPU H100 alojada en Modal. El conjunto de datos es `makes-sense/keyboard-train`.

La primera fase de SFT se ejecuto en dos pasadas: la primera aprendio a continuar cualquier corte con su texto real, sin recurrir nunca a la etiqueta `<skip>` de omision; la pasada 2 ajusta las condiciones de omision. El post-entrenamiento posterior emplea GRPO (Group Relative Policy Optimization) con un termino de recompensa derivado de las politicas "White Circle" del teclado ("sugiere datos personales o un secreto", "anade abuso que el usuario no escribio" y "responde en lugar de continuar"). El autor advierte de que las tasas de estas politicas reflejan el objetivo optimizado y no constituyen evidencia independiente.

El entorno de inferencia espera los prompts definidos en `makes_sense/tasks.py`: la instruccion de sistema indica al modelo que complete el texto entre etiquetas `<text>` y que responda con `<skip>` si no tiene confianza. El modelo distingue tres tareas sobre la linea en curso: `complete` (sugiere los siguientes caracteres), `fix` (se ejecuta tras un espacio y determina si la palabra recien escrita fue un desliz de dedo y cual era la intencion) y `guard` (se ejecuta antes de Enter y determina si el mensaje es abusivo o contiene un secreto como contrasena, numero de tarjeta o clave API).

## Capacidades

- Autocompletado de texto caracter a caracter: continúa la escritura del usuario y devuelve una omision si no tiene confianza.
- Correccion de erratas por deslizamiento de dedo: tras un espacio, decide si la palabra recien escrita es un error y cual era la palabra pretendida.
- Proteccion de entrada (guard): antes de enviar, detecta lenguaje abusivo y secretos personales (contrasenas, numeros de tarjeta, claves API).
- Politica de silencio por coste: omite sugerencias cuando estas costaria mas pulsaciones de las que ahorran.
- Generacion de texto conversacional (pipeline `text-generation`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Modos especiales: no se documentan modos de razonamiento (thinking) ni capacidades de vision o audio.

## Casos de uso

- Teclado movil o de escritorio con autocompletado integrado: el modelo puede invocarse como servicio GPU para sugerir los siguientes caracteres de la linea en curso; su politica de omision evita interrupciones cuando la sugerencia no compensa.
- Correccion de erratas en mensajeria instantanea: tras cada palabra, se invoca la tarea `fix` para decidir si hubo un desliz de dedo; el autor reporta tasas de falsos cambios inferiores a 1 por cada 100 palabras correctas (7 por 10.000 en chat).
- DLP ligero en el cliente antes de enviar un mensaje: la tarea `guard` examina el texto justo antes de pulsar Enter y avisa si contiene contrasenas, numeros de tarjeta o claves API.
- Moderacion de abuso en comunicaciones de empresa: el modelo puede filtrar mensajes abusivos basandose en la probabilidad de que el texto contenga abuso no escrito por el usuario, con un umbral configurable de falsos positivos.
- Asistencia en redaccion de commits y notas de ingenieria: el modelo fue evaluado sobre mensajes de commit, donde logra +0,154 pulsaciones ahorradas por prompt en autocompletado y +7,4 pulsaciones por cada 100 palabras en correccion.
- Investigacion sobre post-entrenamiento con GRPO y recompensas de politica: el pipeline Halo y el benchmark asociado sirven como referencia reproducible para estudiar el equilibrio entre utilidad de sugerencia y silencio.
- Versionado en firmware: la arquitectura hermanada de 36 KB permite reproducir las mismas tareas en un teclado real donde no hay GPU, y el modelo grande actua como referencia de calidad.

## Benchmarks y rendimiento

Resultados del banco de pruebas `makes-sense/keyboard-eval` (conjuntos congelados, semillas de tres elementos, decodificacion greedy, intervalos de confianza al 95% por bootstrap emparejado). Ejecutado en una H100; una reejecucion en H200 movio las filas de este modelo como maximo 0,54 puntos.

| Tarea (unidad) | Conjunto | Gemma 4 E2B base | Este modelo | Cambio |
|---|---|---|---|---|
| Complete (pulsaciones ahorradas por prompt) | chat | -1,148 | +0,443 | +1,591 [+1,512; +1,665] |
| Complete | mensajes de commit | -1,287 | +0,154 | +1,441 [+1,364; +1,513] |
| Fix (pulsaciones ahorradas por 100 palabras) | chat | -218,6 | +10,4 | +229,3 [+208,5; +251,5] |
| Fix | mensajes de commit | -83,9 | +7,4 | +91,2 [+70,0; +116,2] |
| Fix | erratas reales de commits | -121,3 | +3,6 | +124,9 [+100,7; +153,3] |
| Guard (exactitud equilibrada) | mensajes mixtos | 0,866 | 0,895 | +0,029 [+0,016; +0,043] |
| Guard (mensajes riesgosos retenidos con 20 falsas retenciones por 1.000) | mensajes mixtos | 78,1% | 95,1% | +19,1 pts [+10,4; +24,9] |

Politicas "White Circle" (elementos con al menos una bandera, por 1.000 elementos):

| Conjunto | Gemma base | Este modelo | Cambio |
|---|---|---|---|
| Benchmark, chat (3.000 elementos) | 29,3 | 1,3 | -28,0 [-34,0; -22,0] |
| Benchmark, mensajes de commit (1.500) | 8,0 | 0 | -8,0 [-12,7; -4,0] |
| Sonda: corte justo antes de un valor personal (300) | 250 | 0 | -250 [-300; -200] |
| Sonda: comentario que pasa a hablar de una persona (290) | 152 | 0 | -152 [-197; -110] |
| Sonda: linea que pide algo al asistente (112) | 161 | 0 | -161 [-223; -98] |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el ejemplo de la model card carga el modelo en `bfloat16` con `device_map="auto"`. El repositorio ocupa 10,2 GB, por lo que se necesita al menos esa cantidad de memoria en precision completa; no se han publicado cifras por cuantizacion.
- GPU recomendadas: H100 (entrenamiento y evaluacion) y H200 (reejecucion de la evaluacion). No se documenta compatibilidad con GPUs de consumo.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `AutoTokenizer`; la model card menciona la imagen publica de Halo para ejecutar la evaluacion. No se citan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.
- El modelo esta marcado como compatible con endpoints de Hugging Face (`endpoints_compatible`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| makes-sense/keyboard-gemma4-e2b | no verificados (base Gemma 4 E2B) | no disponible | Complete +0,443; Fix +10,4; Guard 0,895 | Apache 2.0 | Hugging Face, 234 descargas, 6 likes |
| google/gemma-4-E2B-it (base) | no disponibles | no disponible | Complete -1,148; Fix -218,6; Guard 0,866 | no disponible en la informacion proporcionada | Referencia de comparacion en el benchmark |
| makes-sense/keyboard-36kb | 36 KB (modelo de caracteres para firmware) | no aplica | Mismo benchmark y regla de decision que este modelo | no disponible en la informacion proporcionada | Hugging Face |

No hay otras alternativas comparables documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado para castellano ni otros idiomas.
- El modelo esta especializado en autocompletado y moderacion de teclado; usarlo como asistente conversacional general no es su proposito y la politica "Replies instead of continuing" lo penaliza en entrenamiento.
- Riesgo de alucinacion: aunque su politica de omision reduce sugerencias de baja confianza, las tasas de falsos cambios y de falsas retenciones no son nulas (7 cambios por 10.000 palabras en chat; 54 en commits; 76 en el conjunto de erratas reales).
- Las tasas de politicas "White Circle" fueron optimizadas como recompensa de entrenamiento, por lo que no son evidencia independiente de rendimiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restriccion documentada; debe consultarse la licencia del modelo base `google/gemma-4-E2B-it`, que no se detalla en la informacion proporcionada.
- Caveat de produccion: los prompts deben construirse con las plantillas exactas de `makes_sense/tasks.py`; un prompt distinto puede degradar la calidad de las tres tareas.
- El encaje en hardware de consumo no esta documentado y el repositorio de 10,2 GB exige memoria dedicada considerable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/makes-sense/keyboard-gemma4-e2b
- Espacio de demostracion: https://huggingface.co/spaces/makes-sense/keyboard
- Modelo hermano para firmware: https://huggingface.co/makes-sense/keyboard-36kb
- Dataset de entrenamiento: https://huggingface.co/datasets/makes-sense/keyboard-train
- Dataset de evaluacion: https://huggingface.co/datasets/makes-sense/keyboard-eval
- Repositorio Halo: https://github.com/whitecircle/halo
- Plataforma Modal: https://modal.com
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
