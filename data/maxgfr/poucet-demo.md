# maxgfr/poucet-demo

## Resumen

Poucet-30 demo build es una compilación exploratoria del modelo de lenguaje Poucet-30, desarrollado por maxgfr en el contexto del proyecto neoteny. Se trata de un modelo pequeño de aproximadamente 29,9 millones de parámetros, construido sobre una arquitectura tipo Llama y entrenado sobre el dataset BabyLM-2026-Strict, Wikipedia y un mundo generado propio (neoteny-world). Su propósito no es la generación de texto convencional, sino la investigación en memoria episódica, aprendizaje continuo y autodestilación en modelos de lenguaje de escala reducida.

La relevancia de esta demo radica en que implementa un mecanismo de memoria episódica basada en "pebbles" (unidades de memoria direccionables) que permite al modelo recordar hechos introducidos por el visitante durante una sesión, corregirlos y responder preguntas sobre ellos. El modelo se ejecuta íntegramente en el navegador mediante WebAssembly y cuantización GGUF, lo que lo convierte en un caso de estudio sobre inferencia local de bajo coste y sobre cómo un modelo de 30 millones de parámetros puede gestionar memoria de trabajo sin reentrenamiento.

Esta compilación concreta parte del modelo canónico maxgfr/poucet (semilla 0, paso 6.000) y se entrena 3.000 pasos adicionales sobre la misma mezcla de datos más líneas escritas tal como las teclearía un visitante. No forma parte del pre-registro experimental y no se leen sobre ella las puertas del experimento original. Los idiomas soportados se limitan al inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tag `llama`), con memoria episódica externa basada en pointer-network |
| Parámetros totales | 29.893.120 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q8_0 (usado en la evaluación); safetensors en fp32 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Llama de 29,9 millones de parámetros, según la etiqueta `llama` de la model card. Sobre esta base se añade un mecanismo de memoria episódica descrito en los tags como `pointer-network` y `episodic-memory`: los hechos que el visitante introduce se almacenan como "pebbles" direccionables, y el modelo los recupera mediante un umbral de similitud coseno (τ_open) que decide si una consulta puede leerse de la memoria o debe responderse con "does not know yet". Este mecanismo se complementa con etiquetas como `neoteny`, `continual-learning` y `self-distillation`, que describen el marco experimental del proyecto.

El entrenamiento parte del modelo canónico maxgfr/poucet (semilla 0, paso 6.000) y añade 3.000 pasos sobre la misma mezcla de datos (BabyLM-2026-Strict, Wikipedia y neoteny-world) más líneas tecleadas al estilo de un visitante. La model card indica que la compilación se leyó como archivos Q8_0 dequantizados a fp32. No se detalla en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es el uso de un umbral bilateral (τ_open 0.594) elegido sobre dev para equilibrar la lectura de hechos declarados frente a la abstención en hechos nunca declarados, en lugar de la regla unilateral pre-registrada (0.870 en esta compilación).

## Capacidades

- Generación de texto en inglés y respuesta a preguntas de formato corto (open-book EM).
- Memoria episódica de sesión: recuerda hechos introducidos como líneas tecleadas y los recupera mediante direccionamiento por similitud coseno.
- Corrección de hechos: responde con el valor corregido en el 57,5% de las preguntas sobre un hecho que el visitante rectificó después.
- Abstención explícita: responde "does not know yet" en el 83,3% de las preguntas sobre hechos nunca declarados.
- Razonamiento de mundo generado: alta precisión en el mundo de desarrollo (G0 open-book EM 85,9%) y en el canon cerrado (94,3%).
- Competencia lingüística básica en inglés: BLiMP 70,5% sobre 67.000 pares.
- Ejecución en navegador vía WebAssembly y GGUF, sin servidor.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Demostración educativa de memoria episódica en el navegador: la página de neoteny carga esta compilación por defecto y permite al visitante introducir hechos y comprobar cómo el modelo los recuerda o se abstiene, sin instalar nada ni enviar datos a un servidor.
- Investigación en aprendizaje continuo de bajo coste: el modelo sirve como banco de pruebas para estudiar cómo un transformer de 30 millones de parámetros integra información nueva en memoria externa sin reentrenamiento, con métricas de acierto y abstención ya definidas.
- Estudio de calibración de umbrales de recuperación: los valores τ_open, ε, R y E_cap documentados en `gates.demo.yaml` permiten reproducir experimentos sobre el equilibrio entre lectura y abstención en sistemas de memoria direccionable.
- Prototipado de asistentes con memoria de sesión en entornos restringidos: al ejecutarse en WebAssembly, encaja en aplicaciones web que necesitan recordar datos del usuario durante una visita sin backend ni conexión.
- Evaluación de cuantización GGUF Q8_0 en modelos pequeños: la model card reporta lecturas sobre archivos Q8_0 dequantizados a fp32, lo que permite comparar el impacto de la cuantización en un modelo de 30 millones de parámetros.
- Docencia sobre arquitecturas transformer de escala reducida: el repositorio de 0,3 GB y la licencia Apache 2.0 facilitan su uso en cursos y talleres donde no hay GPU disponible.
- Investigación sobre alucinación controlada: el contraste entre respuestas correctas, respuestas con etiqueta de hablante ("*CHI:") y abstención permite estudiar modos de fallo en modelos pequeños con memoria externa.

## Benchmarks y rendimiento

Los datos proceden de la model card y comparan la compilación demo con el modelo canónico maxgfr/poucet. Las lecturas se hicieron sobre archivos Q8_0 dequantizados a fp32.

| Medida | Base canónica | Demo build |
|---|---|---|
| Sonda de visitante M6 (314 ítems, open-book EM, day path) | 0,0% | 8,6% |
| Misma sonda sin τ_open | 0,0% | 15,9% |
| Misma sonda con un pebble enseñado por hecho, sin τ_open | 0,3% | 20,7% |
| Misma sonda con memoria desactivada | 0,0% | 0,3% |
| Marcos de test de visitante (30 visitas, 595 preguntas, open-book EM, day path) | 0,2% | 41,8% |
| Mismos marcos sin τ_open / con pebbles enseñados sin τ_open | 0,2% / 0,2% | 44,5% / 55,5% |
| Mismos marcos con memoria desactivada | 0,2% | 1,8% |
| Preguntas sobre hecho corregido (120): valor corregido | 0,0% | 57,5% |
| Preguntas sobre hechos nunca declarados (240): "does not know yet" | 87,5% | 83,3% |
| Mismas preguntas: lectura de otro pebble | 0,0% | 9,6% |
| Respuestas mostradas con etiqueta de hablante ("*CHI:") | 100% (se muestra respuesta en 9,4% de las preguntas) | 0% |
| Control de mundo dev (80 hechos, day path) | 3,8% | 67,5% |
| G0 open-book EM, mundo dev, store de 2.048 (closed book) | 84,4% (1,0%) | 85,9% (0,8%) |
| Canon EM (closed book, 512 hechos) | 93,4% | 94,3% |
| BLiMP (67.000 pares) | 70,1% | 70,5% |
| Perplejidad humana, memoria desactivada (262.144 tokens dev) | 50,5 | 55,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q8_0 (modelo de 29,9 millones de parámetros); el repositorio completo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 1-2 GB de VRAM; también funciona en CPU.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090) y en iGPU modernas; el caso de uso principal es la ejecución en navegador vía WebAssembly.
- Opciones de despliegue: transformers (librería declarada), llama.cpp/Ollama mediante el archivo GGUF, y el runtime WebAssembly del proyecto neoteny para el navegador. La model card menciona `text-generation-inference` en los tags.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Poucet-30 demo build | 29,9 M | no disponible | Apache 2.0 | Memoria episódica, ejecución en navegador |
| Poucet-30 canónico (maxgfr/poucet) | ~29,9 M (no confirmado) | no disponible | Apache 2.0 | Base pre-registrada del experimento |
| BabyLM-2026-Strict (referencia de dataset) | no aplica | no aplica | no disponible | Corpus de entrenamiento de referencia |

No se dispone en la información proporcionada de resultados de benchmarks de modelos alternativos de la misma categoría para establecer una comparativa cuantitativa. Los únicos datos comparables son los del modelo base canónico, incluidos en la tabla de benchmarks.

## Limitaciones y advertencias

- Compilación exploratoria fuera del pre-registro `prereg-v1`: no se leen sobre ella las puertas del experimento y no debe citarse como resultado confirmado.
- El modelo solo soporta inglés; no hay capacidades multilingües documentadas.
- Rendimiento bajo en la sonda M6 de ítems libres (8,6% en day path): el direccionamiento falla en muchos casos y el umbral τ_open descarta el 65% de las cosines correctas.
- Riesgo de lectura cruzada: en el 9,6% de las preguntas sobre hechos nunca declarados, el modelo responde con información de otro pebble en lugar de abstenerse.
- La regla unilateral τ_open original se derivó sobre una muestra nula contaminada; los valores corregidos (0,694 en la base canónica, 0,681 en esta compilación) difieren de los publicados.
- Los demás parámetros del día (ε, R, E_cap) se derivaron con lecturas bloqueadas por ese umbral y, al recalcularse sobre una muestra limpia, fallan la puerta W3 en dev y bajan una pregunta en la sonda.
- La perplejidad humana empeora 4,5 puntos respecto a la base canónica (55,0 frente a 50,5).
- El modo chat (`?mode=chat`) mejora un 13,3% las preguntas del test de visitante, pero reduce "does not know yet" en 2,5 puntos en preguntas nunca declaradas.
- Licencia Apache 2.0 permite uso comercial, pero el estado exploratorio y las limitaciones de idioma y memoria desaconsejan su uso en producción sin validación adicional.
- No se documentan sesgos específicos, pero al entrenarse sobre BabyLM y Wikipedia en inglés, cabe esperar los sesgos propios de esas fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxgfr/poucet-demo
- Modelo base canónico: https://huggingface.co/maxgfr/poucet
- Demo en navegador: https://maxgfr.github.io/neoteny/
- Space de Hugging Face: https://huggingface.co/spaces/maxgfr/poucet
- Repositorio del proyecto neoteny: https://github.com/maxgfr/neoteny
- Issue de la demo build: https://github.com/maxgfr/neoteny/issues/24
- Issues posteriores al cierre: https://github.com/maxgfr/neoteny/issues/47 y https://github.com/maxgfr/neoteny/issues/48
- Documentación de la build: `docs/DEMO-BUILD.md` (en el repositorio)
- Documentación de host: `docs/HOST.md` (en el repositorio)
- Dataset de entrenamiento principal: https://huggingface.co/datasets/BabyLM-community/BabyLM-2026-Strict
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset del mundo generado: https://huggingface.co/datasets/maxgfr/neoteny-world
