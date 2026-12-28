# dakeldani/Qwen4-35B-A3B-filibustero-LEGACY

## Resumen

Qwen4-35B-A3B-filibustero-LEGACY es un derivado del modelo MoE Qwen/Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos) desarrollado por el usuario dakeldani. El modelo ha sido sometido a una abliteracion (reduccion de rechazos en la banda de capas 17 a 28) seguida de un ajuste fino con LoRA SFT orientado a la comprension y documentacion de COBOL de mainframe: genera documentacion en lenguaje natural y especificaciones de programa para codigo COBOL sin documentar.

El modelo no esta pensado para la conversion de COBOL a lenguajes modernos, sino exclusivamente para tareas de documentacion y explicacion. Hereda del modelo base una arquitectura MoE de 40 capas con atencion hibrida, 256 expertos con top-8, vocabulario de 248.320 tokens y una ventana de contexto de 1 millon de tokens, con soporte de MTP y n-gram. Se distribuye en safetensors con cuantizacion FP8 y licencia Apache-2.0.

Su relevancia actual radica en la modernizacion de sistemas legacy: muchas organizaciones mantienen aplicaciones COBOL criticas sin documentacion, y este derivado ofrece una via para generar especificaciones legibles sin salir de un modelo de pesos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer, 40 capas, atencion hibrida, 256 expertos top-8 |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | FP8 (E4M3 dinamica 128x128, sin fusionar por experto); KV cache FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Arquitectura MoE del modelo base Qwen/Qwen4-35B-A3B: 40 capas con atencion hibrida, 256 expertos con top-8, vocabulario de 248.320 tokens, ventana de contexto de 1M tokens y decodificacion MTP con n-gram. El derivado aplica primero una abliteracion (banda 17-28) para reducir rechazos y despues un LoRA SFT sobre writers y expertos compartidos (160 objetivos), con r=16, alpha=32, dropout 0,05, learning rate 3e-5, 1 epoca, acumulacion de gradientes 16, secuencia 512 con troceado por parrafos, perdida solo en tokens de completado, weight decay anclado diferenciable de 10,0 y semilla 42.

El conjunto de entrenamiento consta de 360 filas: 324 de documentacion y 36 de repeticion (10%). Las semillas son 849 archivos COBOL de 23 repositorios publicos (568 MIT, 281 Apache-2.0), fuera del conjunto de evaluacion. Las filas de documentacion se sintetizaron y filtraron con verificacion estatica y de compilacion (324 retenidas de 333 sintetizadas). La fila de repeticion procede de fuentes Apache-2.0 de aritmetica general. Las semillas, filas sintetizadas y mezcla de entrenamiento no se redistribuyen con el modelo. No se realizo verificacion de ejecucion de las filas de entrenamiento, solo en el conjunto retenido.

## Capacidades

- Generacion de documentacion en lenguaje natural y especificaciones de programa para COBOL de mainframe sin documentar.
- Comprension de codigo COBOL: identificacion de flujo de programa, estructuras de datos y logica de negocio.
- Razonamiento y generacion de texto general (heredados del modelo base, con repeticion aritmetica).
- Razonamiento aritmetico y cadenas de calculo (evaluado en el conjunto de calidad).
- Razonamiento multi-paso y seguimiento de estado (evaluado en el conjunto de calidad).
- Capacidades multilingues: no disponible (los idiomas no estan declarados).
- Modo de razonamiento (thinking): el modelo base lo soporta; la evaluacion se realizo con reasoning off.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Documentacion de aplicaciones COBOL sin documentar: introducir un programa legado y obtener una especificacion de programa y documentacion en lenguaje natural para auditorias o transferencia de conocimiento.
- Revision de codigo legacy en proyectos de mantenimiento: el modelo explica el flujo y la logica de negocio de rutinas COBOL antes de modificarlas.
- Formacion de nuevos desarrolladores: generar explicaciones didacticas de programas COBOL complejos para incorporar personal unfamiliar con mainframe.
- Analisis de impacto previo a migraciones: producir documentacion de los programas COBOL como paso previo a una migracion, sin que el modelo realice la conversion en si.
- Inventario tecnico automatizado: procesar lotes de programas COBOL y generar fichas describiendo proposito, entradas, salidas y dependencias.
- Soporte a equipos de calidad y auditoria: generar especificaciones que sirvan de base para casos de prueba y revisiones de cumplimiento.
- Evaluacion comparativa en LegacyCodeBench: usar el modelo como referencia en pruebas de documentacion de codigo legacy (200 tareas COBOL, MIT/CC-BY-4.0).
- Generacion asistida de documentacion bajo demanda en un flujo de trabajo interno, dado que el contexto de 1M tokens permite incluir programas extensos completos.

## Benchmarks y rendimiento

| Prueba | Resultado | Umbral / referencia |
|---|---|---|
| LegacyCodeBench (media / aprobadas) | 87,08 / 194 | >86,89 / >187; baseline 86,89 / 187 |
| Conjunto de documentacion retenido (8 programas) | 82,09 | >81,92; baseline 81,92 |
| Retencion minima de coseno | 0,991023 | >=0,985 |
| KL al modelo original | 0,189636 | <=0,20; baseline 0,113770 |

Parametros de evaluacion: temperatura 0,0, top_p 1,0, max_tokens 16384, razonamiento desactivado. No se ejecuto una bateria estandar de evaluacion LLM.

Rendimiento medido sobre el artefacto FP8 (KV cache FP8, contexto 1M):

| Concurrencia | Decode tok/s | TTFT ms | tok/s agregados |
|---|---|---|---|
| 1 | 58,07 | 39,5 | 58,07 |
| 4 | 29,70 (mediana 29,78) | 222,1 | 115,63 |

| Contexto (tokens) | Prefill tok/s |
|---|---|
| 4.096 | 5.757,5 |
| 8.192 | 5.389,3 |
| 16.384 | 5.318,5 |
| 32.768 | 5.195,7 |
| 65.536 | 5.000,7 |

Calidad (suite por defecto; QA, razonamiento, cadena aritmetica, seguimiento de estado, GSM8K, MMLU; concurrencia 4):

| Categoria | Aprobadas | Porcentaje |
|---|---|---|
| QA | 145/150 | 96,7 |
| Razonamiento | 200/200 | 100 |
| Cadena aritmetica | 200/200 | 100 |
| Seguimiento de estado | 178/200 | 92,7 |
| GSM8K | 187/188 | 99,5 |
| MMLU | 246/285 | 86,6 |
| Total | — | 95,9 |

## Requisitos de hardware

- VRAM estimada: con 35B totales en FP8, aproximadamente 35 GB de pesos mas KV cache FP8; el repositorio ocupa 61,0 GB. Para contexto de 1M tokens el KV cache escala de forma significativa.
- GPU recomendadas: A100/H100 de 80 GB para servido FP8 con contexto largo; multiples GPU para el contexto maximo.
- Cabe en GPU de consumo: no en consumer GPU tipicas de 24 GB con FP8 completo; requeriria cuantizacion adicional y no se documentan formatos GGUF en el repositorio.
- Opciones de despliegue: transformers con el artefacto safetensors FP8; el modelo base es compatible con endpoints y vLLM/TGI para MoE, aunque no se documenta explicitamente en la ficha.
- Latencia y throughput: 58,07 tok/s de decode a concurrencia 1, 115,63 tok/s agregados a concurrencia 4, TTFT de 39,5 ms a concurrencia 1 y 222,1 ms a concurrencia 4; prefill de 5.757,5 tok/s a 4.096 tokens y 5.000,7 tok/s a 65.536 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-filibustero-LEGACY | 35B totales / 3B activos | 1M | LegacyCodeBench 87,08; calidad 95,9 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | 1M | Baseline LegacyCodeBench 86,89; KL al original 0,189636 | Apache-2.0 | Hugging Face |
| Alternativas de documentacion COBOL | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo con rechazos reducidos (abliterated): el comportamiento de seguridad y rechazo se modifico en la banda 17-28 y no corresponde al perfil de seguridad estandar de Qwen4. Usar con precaucion.
- Conjunto de entrenamiento pequeno: 324 filas de documentacion, solo LoRA, 1 epoca. La generalizacion fuera de los repositorios de entrenamiento no esta probada.
- Secuencia 512 con troceado por parrafos: se descartaron 237 filas con prompt demasiado largo (0 tokens supervisados).
- No se materializo division train/val durante el entrenamiento.
- No se realizo verificacion de ejecucion de las filas de entrenamiento; los predicados de referencia del conjunto retenido son 14/20.
- No se ejecuto una bateria estandar de evaluacion LLM.
- La calidad de la documentacion generada puede estar sesgada hacia el estilo de los repositorios de semillas (849 archivos COBOL de 23 repositorios publicos).
- Riesgo de alucinacion en documentacion generada: al ser texto sintetizado y verificado solo por compilacion/estatica en entrenamiento, conviene revisar las especificaciones generadas.
- No esta indicado para conversion de COBOL a lenguajes modernos ni para usos fuera de documentacion/explicacion.
- Los idiomas soportados no estan declarados; la cobertura multilingue es incierta.
- Licencia Apache-2.0 heredada del modelo base, con atribucion a Qwen; consultar LICENSE y NOTICE en el repositorio.
- No se redistribuyen las semillas ni las filas de entrenamiento, lo que limita la reproduccion exacta del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dakeldani/Qwen4-35B-A3B-filibustero-LEGACY
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de semillas citado (Apache-2.0): https://huggingface.co/datasets/cesare-montresor/DeepMind-Mathematics-Dataset
- Repositorio de semillas citado (Apache-2.0): https://huggingface.co/datasets/ChristophSchuhmann/basic-math-problems-with-step-by-step-solutions
