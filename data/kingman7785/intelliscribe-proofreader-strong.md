# kingman7785/intelliscribe-proofreader-strong

## Resumen
intelliscribe-proofreader-strong es un modelo de corrección de textos en inglés obtenido a partir de `facebook/bart-large` (12 capas de encoder y 3 de decoder) mediante fine-tuning, con la tarea concreta de devolver el texto recibido corregido modificando únicamente errores reales. Lo desarrolla el usuario de Hugging Face kingman7785 como pieza de la aplicación IntelliScribe, orientada a la revisión de redacciones escolares. Destaca por su formato de distribución: tres ficheros ONNX en int8 (embed, encoder y decoder) que suman unos 322 MB y permiten ejecutar la inferencia en el navegador con ONNX Runtime Web sobre WebAssembly, de modo que el texto del estudiante no sale del dispositivo.

El modelo está entrenado exclusivamente con datos sintéticos: texto limpio procedente de la partición de validación de C4 `en` (licencia ODC-BY 1.0) al que se inyectaron errores con scripts propios y con `HuggingFaceTB/SmolLM2-360M`, y correcciones generadas por Gemma 4 26B y por un `Qwen/Qwen2.5-1.5B-Instruct` ajustado por el autor. No se empleó redacción real de estudiantes. Es relevante como ejemplo de modelo compacto, cuantizado y de ejecución local para corrección de estilo, y también por sus limitaciones documentadas: sólo inglés, dependencia de código de aplicación propio para cargar los pesos y métricas medidas únicamente sobre los conjuntos de prueba del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART encoder-decoder (transformer seq2seq), base `facebook/bart-large` |
| Parametros totales | No disponible como cifra en la model card; usa los pesos de `facebook/bart-large` (del orden de 400 millones, no confirmado en la ficha) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Int8 (exportación ONNX int8 de encoder y decoder); embed exportado en ONNX sin indicación de cuantización |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`embed.onnx`, `encoder_int8.onnx`, `decoder_int8.onnx`) y trazas JSON de tokenizador |

Ficheros distribuidos: `config.json`, `tokenizer.json` (3,6 MB), `tokenizer_config.json`, `onnx/embed.onnx` (51,7 MB), `onnx/encoder_int8.onnx` (167,1 MB) y `onnx/decoder_int8.onnx` (103,5 MB). Tamaño total del repositorio: 0,3 GB.

## Arquitectura y entrenamiento
La arquitectura es la de `facebook/bart-large`: un transformer encoder-decoder con 12 capas en el encoder y 3 en el decoder, reutilizada tal cual y adaptada mediante fine-tuning generativo para reescribir un pasaje con las correcciones aplicadas. No se especifican en la información disponible detalles de la configuración del decoder, el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO. Tras el ajuste, el modelo se exportó a ONNX en el cual se cuantizó a int8 el encoder y el decoder, lo que reduce el tamaño de los pesos a los 167,1 MB y 103,5 MB indicados.

Los datos de entrenamiento combinan tres fuentes: texturas limpias de C4 `en` (partición de validación, ODC-BY 1.0) con errores inyectados por código propio y por un `SmolLM2-360M` entrenado para inducir fallos; correcciones producidas por Gemma 4 26B y por un `Qwen2.5-1.5B-Instruct` ajustado por el autor; y párrafos de estilo estudiantil redactados por modelos teachers (Gemma 4 E4B y `Qwen2.5-14B-Instruct`). No se usó redacción real de alumnos. En producción, el modelo no actúa solo: la aplicación envía un pasaje corto cada vez, compara la salida contra una copia del texto original, aplica los propios filtros de seguridad, prioriza las sugerencias del comprobador basado en reglas en caso de solapamiento y solicita al estudiante que acepte cada cambio con un clic.

## Capacidades
- Generación de texto correctivo en inglés: devuelve una copia corregida del pasaje de entrada.
- Corrección ortográfica y gramatical en inglés, con el modo de cada sugerencia controlado por la aplicación y un ajuste de "calmness" (en los tests se usó -2).
- División de la salida en sugerencias palabra a palabra frente al texto original para la aplicación de cambios discretos.
- Ejecución local en navegador con ONNX Runtime Web sobre WebAssembly; el texto no se envía a servidores.
- No soporta tool calling, function calling ni razonamiento multi-paso; no se documentan capacidades de visión, audio ni modo de razonamiento.
- Funciona como parte de la aplicación IntelliScribe, que aporta un comprobador basado en reglas y filtros de seguridad.

## Casos de uso
- Revisión de redacciones escolares en el aula: el modelo corrige párrafos cortos en inglés y la aplicación muestra sugerencias que el alumno acepta o rechaza, con la ventaja de que el texto no abandona el dispositivo.
- Corrección en el navegador sin conexión a internet: al ejecutarse con ONNX Runtime Web sobre WebAssembly, puede integrarse en herramientas web que revisan textos sin enviar datos a un servidor ni requerir GPU.
- Revisión previa de copia redactada en inglés: para detectar errores ortográficos y gramaticales en correos, trabajos o notas antes de enviarlos, siempre que se combine con un comprobador de reglas.
- Integración en una pasarela educativa de bajo coste: el tamaño total de 0,3 GB permite descargar los pesos una vez y reutilizarlos en múltiples sesiones sin coste de API.
- Revisión de traducciones o textos de alumnos no nativos en inglés: al estar entrenado con errores inyectados sintéticamente y en un inglés de nivel escolar, se orienta a errores frecuentes de aprendices.
- Evaluación de modelos de corrección locales: sirve como línea base reproducible (conjuntos de prueba propios y métricas publicadas) para comparar otras aproximaciones de proofreading en el navegador.
- Filtro de mayor fiabilidad sobre sugerencias automáticas: se puede usar la salida del modelo como candidata y descartar reescrituras innecesarias con heurísticas o un comprobador de reglas, aprovechando su tendencia documentada a corregir de más.

## Benchmarks y rendimiento
Los únicos resultados publicados son los de los conjuntos de prueba propios de IntelliScribe (`npm run bench:all` en el repositorio de IntelliScribe), con el comprobador basado en reglas delante del modelo y un ajuste de "calmness" de -2:

| Métrica | Resultado |
|---|---|
| Errores plantados detectados | 86,8 % de 553 errores en 4 conjuntos ciegos de párrafos |
| Correcciones correctas sobre los detectados | 80,1 % |
| Frases correctas difíciles modificadas | 3 de 98 |
| Frases correctas cotidianas modificadas | 18 de 638 y 0 de 80 |

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros) ni comparaciones con otros productos; los autores indican expresamente que estas cifras no constituyen una comparación con otros sistemas.

## Requisitos de hardware
- Inferencia en CPU: el caso habitual de uso es ONNX Runtime Web sobre WebAssembly en el procesador del navegador, sin GPU.
- Huella de memoria: los tres ficheros ONNX suman unos 322 MB (0,3 GB de repositorio), por lo que el consumo de memoria se sitúa en la misma franja más las estructuras de ejecución.
- Cableado en GPU dedicada: al estar los pesos en int8 y pesar unos 322 MB, cabe holgadamente en cualquier GPU con más de 1 GB de VRAM (por ejemplo, GPU integradas o delegados WebGPU/WebGL donde estén disponibles). No se documentan GPU concretas recomendadas.
- Opciones de despliegue: el autor indica que los tres ficheros ONNX se cargan con código propio de IntelliScribe y que no es un pipeline de transformers.js listo para usar. Esto implica que la integración exige escribir la lógica de carga del encoder y decoder por separado.
- Latencia y throughput: no disponibles; la aplicación procesa un pasaje corto cada vez, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| intelliscribe-proofreader-strong | No confirmados; base `facebook/bart-large` (encoder 12 / decoder 3) | No disponible | proofreading en inglés con ONNX int8 en el navegador | Apache-2.0 | Repositorio de 0,3 GB; requiere código propio de IntelliScribe |
| `facebook/bart-large` | Orden de 400 millones (no confirmado en la ficha) | No disponible | modelo base de generación texto-texto | Apache-2.0 | Disponible en Hugging Face; requiere exportación y cuantización para navegador |
| `HuggingFaceTB/SmolLM2-360M` | 360 millones | No disponible | decoder causal; usado como generador de errores sintéticos en el entrenamiento | Apache-2.0 | Disponible en Hugging Face |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1,5 mil millones | No disponible | instrucciones generales; ajustado por el autor para generar correcciones | Apache-2.0 | Disponible en Hugging Face |

No hay métricas comparativas publicadas entre estos modelos en la tarea de proofreading.

## Limitaciones y advertencias
- Sólo inglés: no se declara soporte de otros idiomas, por lo que no debe usarse para textos en castellano u otras lenguas.
- No disponible la longitud de contexto: la aplicación envía un pasaje corto cada vez, por lo que no se espera manejo de documentos largos.
- Alucinación y sobrecorrección: los propios autores reconocen que el modelo deja pasar errores y a veces propone cambios innecesarios; en sus pruebas modificó 18 de 638 frases correctas cotidianas y 3 de 98 frases correctas difíciles.
- Datos 100 % sintéticos: sin redacción real de estudiantes, el dominio de especialización puede no cubrir variantes de escritura del mundo real ni estilos alejados del entorno escolar simulado.
- Dependencia de filtrado externo: el rendimiento publicado presupone un comprobador basado en reglas y filtros de seguridad de la aplicación, que además resuelven solapamientos; usarlo aislado puede dar resultados peores.
- Integración no estándar: los tres ficheros ONNX no forman un pipeline de transformers.js; requieren la lógica de carga propia de IntelliScribe, por lo que la reproducción fuera de esa aplicación exige desarrollo adicional.
- Licencia Apache-2.0: permite uso comercial con atribución. El autor pide mantener los créditos de la sección "Licence" de la model card al redistribuir.
- Procedencia y madurez inciertas: el modelo tiene 0 descargas y 0 me gusta en Hugging Face, se publicó el 27 de diciembre de 2026 y la documentación de entrenamiento (tokens, composición, técnicas) es limitada.
- Métricas autoinformadas: los resultados provienen de los conjuntos de prueba del propio autor y no se han verificado externamente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kingman7785/intelliscribe-proofreader-strong
- Modelo base: https://huggingface.co/facebook/bart-large
- `HuggingFaceTB/SmolLM2-360M`: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- `Qwen/Qwen2.5-1.5B-Instruct`: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- `Qwen/Qwen2.5-14B-Instruct`: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Repositorio de IntelliScribe (mencionado en la model card, sin URL directa): no disponible
- Resultado de búsqueda web (no relacionado con el modelo): https://xix.ai/ainews/build-strong-bank-statement-visa-applications.html
