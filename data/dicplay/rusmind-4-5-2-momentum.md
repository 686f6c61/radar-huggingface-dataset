# DICPlay/RusMind-4.5.2-Momentum

## Resumen

RusMind 4.5.2 Momentum es un modelo de lenguaje ligero especializado en ruso e ingles, desarrollado por DICPlay dentro de su familia RusMind de "IA nacional" rusa. Se distribuye principalmente en formato GGUF para ejecucion en dispositivo (on-device), sin conexion a internet, en portatiles, ordenadores de sobremesa y telefonos moviles. El modelo parte de google/gemma-4-E2B-it y ha sido ajustado para tareas en ruso, con enfasis declarado en cultura y regiones de Rusia, razonamiento, humor y comprension de matices linguisticos.

La arquitectura es de tipo Mixture of Experts (MoE) heredada de la base Gemma 4 E2B: cuenta con aproximadamente 4.650 millones de parametros totales, de los cuales solo unos 2.000 millones se activan por token, lo que explica su vocacion de inferencia rapida en hardware modesto. El repositorio ocupa 9,3 GB e incluye pesos cuantizados en GGUF compatibles con llama.cpp, LM Studio y Ollama.

El modelo es relevante en el ecosistema rusoparlante porque, segun la model card, compite en el benchmark independiente MERA v2 con modelos de mayor tamano (T-lite de T-Bank, Gemma 4 E4B de Google, Qwen3.5-9B de Alibaba, A-Vibe de Avito), situandose primero en cultura y regiones de Rusia y en tareas centradas en el ser humano dentro de la categoria de hasta 5.000 millones de parametros. Su licencia es propietaria (rusmind-license), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de Gemma 4 E2B |
| Parametros totales | 4.647.450.147 |
| Parametros activos | ~2.000 millones (segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones no detalladas en la informacion disponible) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | rusmind-license (propietaria, marcada como "other") |
| Formato de pesos | GGUF |
| Modelo base | google/gemma-4-E2B-it |
| Tamano del repositorio | 9,3 GB |
| Descargas | 1.260 |
| Libreria | gguf (llama.cpp) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con 4.650 millones de parametros totales y aproximadamente 2.000 millones activos por token, heredada del diseno de Gemma 4 E2B de Google. Esta configuracion permite que la inferencia sea considerablemente mas barata que la de un modelo denso del mismo tamano total, lo que habilita su ejecucion en CPU, en navegador y en telefonos moviles. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El ajuste posterior sobre la base Gemma 4 E2B-it se ha orientado a mejorar tareas en ruso: la version 4.5.2 declara mejoras en logica, adivinanzas, humor, antonimos y en el cumplimiento de requisitos creativos de longitud (numero de parrafos, puntos o palabras), asi como mayor precision en preguntas historicas con deteccion de errores en el enunciado. No se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con soporte multi-turno.
- Razonamiento y resolucion de logicas, adivinanzas y tareas de sentido opuesto (antonimos).
- Comprension de humor, personajes y matices culturales rusos.
- Seguimiento de instrucciones complejas con restricciones de formato y longitud.
- Tareas de cultura y geografia de Rusia, incluyendo historia y correccion de errores factuales en la pregunta.
- Correccion ortografica y de puntuacion en ruso (puntuacion de 0,719 declarada en la model card).
- Llamada a herramientas (tool calling o function calling), segun la model card.
- Ejecucion on-device y offline, sin conexion a internet.
- No se declaran capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Asistentes conversacionales offline en ruso: el modelo puede desplegarse en un portatil o telefono mediante llama.cpp u Ollama, gestionando dialogos multi-turno sin conexion, util para entornos con conectividad limitada o requisitos de privacidad.
- Correccion de textos en ruso: dado su rendimiento declarado en ortografia y puntuacion, encaja en herramientas de edicion y revision de documentos para redaccion profesional.
- Educacion y tutoria en historia y cultura rusa: puede responder preguntas historicas, detectar errores en el enunciado y ofrecer explicaciones breves con fechas clave.
- Generacion de contenido creativo con restricciones de formato: redaccion de textos con numero exacto de parrafos, puntos o palabras, aprovechando su ajuste en instrucciones de longitud.
- Atencion al cliente en dispositivos de bajo consumo: al activar solo unos 2.000 millones de parametros por token, puede integrarse en terminales modestos para respuestas frecuentes en ruso.
- Agentes ligeros con tool calling: su soporte declarado de llamada a funciones permite integrarlo en flujos de automatizacion que consulten APIs o bases de datos locales.
- Prototipado rapido en investigacion: su formato GGUF y su tamano de 9,3 GB permiten experimentar en estaciones de trabajo sin GPU dedicada de gama alta.

## Benchmarks y rendimiento

La model card no publica resultados numericos especificos del modelo 4.5.2 Momentum en MERA v2; las cifras citadas corresponden a otros miembros de la familia (Vspyshka 4.7 con 0,191, Sokol 4.7 con 0,279). Para Momentum solo se declaran posiciones relativas (primero en cultura y regiones de Rusia y en tareas centradas en el ser humano dentro de la categoria de hasta 5.000 millones de parametros).

| Benchmark | RusMind 4.5.2 Momentum | Notas |
|---|---|---|
| MERA v2 (puntuacion global) | no disponible | Solo se declara posicion relativa por categoria |
| Cultura y regiones de Rusia | primero hasta 5.000 M | Segun model card |
| Tareas centradas en el ser humano | primero hasta 5.000 M | Segun model card |
| Correccion ortografica y de puntuacion | 0,719 | Dato declarado en la model card |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo MoE de 4.650 millones de parametros en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 3 a 4 GB, pero este dato no esta confirmado por el autor.
- GPU recomendadas: no especificadas; el modelo esta disenado para ejecucion en CPU (llama.cpp) y en dispositivos moviles.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 6-8 GB de VRAM o mas, aunque el fabricante no lo confirma.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama, y endpoints compatibles (tag endpoints_compatible).
- Latencia y throughput: no disponibles; la model card afirma que "vuela" en navegador y telefono gracias a los ~2.000 millones de parametros activos, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MERA v2 | Licencia | Formato |
|---|---|---|---|---|---|
| RusMind 4.5.2 Momentum | 4.650 M totales / ~2.000 M activos | no disponible | no disponible (top en subcategorias hasta 5.000 M) | rusmind-license (propietaria) | GGUF |
| T-lite (T-Bank) | ~8.000 M | no disponible | 0,130 (segun model card de la familia) | no disponible | no disponible |
| Gemma 4 E4B (Google) | ~8.000 M | no disponible | 0,170 (segun model card de la familia) | Gemma license | no disponible |
| Qwen3.5-9B (Alibaba) | ~9.000 M | no disponible | 0,186 (segun model card de la familia) | no disponible | no disponible |

Las cifras de MERA v2 de los competidores proceden de la propia model card de DICPlay y corresponden a otros modelos de la familia RusMind, no al 4.5.2 Momentum; deben tomarse con cautela.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar ajustado sobre datos rusos, puede reflejar sesgos culturales y geograficos de esa procedencia.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la model card menciona correccion de errores historicos, pero no garantiza exactitud factual.
- Limitaciones de contexto e idioma: solo se declaran ruso e ingles; la longitud de contexto no esta especificada, lo que dificulta planificar usos con documentos largos.
- Licencia: rusmind-license es propietaria y marcada como "other"; el uso comercial requiere contactar con el autor para obtener licencia de organizacion.
- Produccion: no hay benchmarks estandar publicados del modelo concreto, ni datos de latencia o throughput; conviene validar el rendimiento en el caso de uso antes de desplegarlo.
- Versionado: la model card recomienda migrar a RusMind 4.7 Momentum, lo que sugiere que la 4.5.2 puede quedar sin soporte.
- Modelo base: hereda las limitaciones de Gemma 4 E2B-it, incluida su politica de uso.

## Enlaces

- Hugging Face: https://huggingface.co/DICPlay/RusMind-4.5.2-Momentum
- Demo y sitio oficial: https://rusmind.ru
- Benchmark MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Version recomendada RusMind 4.7 Momentum: https://huggingface.co/DICPlay/RusMind-4.7-Momentum
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Familia RusMind (Zernyshko): https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Familia RusMind (Malysh): https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Familia RusMind (Vspyshka): https://huggingface.co/DICPlay/RusMind-Vspyshka-4.7
- Familia RusMind (Sokol): https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Familia RusMind (Znanie): https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
