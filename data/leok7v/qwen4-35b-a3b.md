# leok7v/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Qwen (Alibaba Cloud) que combina un tronco híbrido con bloques de atención dispersa y capas Gated DeltaNet. Con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, está diseñado para ofrecer un equilibrio entre capacidad y eficiencia computacional, con un contexto de entrenamiento de 1.048.576 tokens y capacidades multimodales (image-text-to-text). El repositorio analizado es un re-host en formato GGUF del trabajo de Unsloth, publicado por el usuario leok7v bajo licencia Apache 2.0.

La versión concreta de este repositorio empaqueta en un único archivo `.ggxf` (GGUF extendido) la red cuantizada en UD-Q4_K_M, la tabla de n-gramas en IQ4_NL, la cabeza de borrador DFlash en Q8_0 y el codificador visual en BF16. Este empaquetado está pensado para la aplicación ChatOKF, una app de chat en Swift que ejecuta modelos GGUF sobre Metal en macOS e iOS, y no es compatible con llama.cpp estándar debido a los tensores adicionales.

Su relevancia actual radica en dos factores: la inclusión de una tabla de n-gramas de 20.500 millones de valores que reduce drásticamente la perplejidad (de 30,78 a 4,60 en las pruebas del autor) y la decodificación especulativa mediante la cabeza DFlash, que eleva el throughput de decodificación de 52 a 67 tokens por segundo en contexto largo sobre un MacBook Pro M5 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con tronco híbrido: 40 bloques de hidden 2048, en diez grupos de tres bloques Gated DeltaNet y uno de atención dispersa; 8 de 256 expertos por token más un experto compartido; hyper-connections de rango 256 con 4 flujos residuales |
| Parametros totales | 35.000 millones (aproximado, según denominación del modelo) |
| Parametros activos | Aproximadamente 3.000 millones por token (denominación A3B) |
| Longitud de contexto | 1.048.576 tokens (entrenado); atención dispersa más allá de 2051 posiciones leyendo los 512 mejores bloques de 4 claves |
| Tipos de cuantizacion | UD-Q4_K_M (red), IQ4_NL (tabla de n-gramas), Q8_0 (cabeza DFlash), BF16 (codificador visual); el archivo contiene 591 tensores F32, 462 Q8_0, 134 BF16, 66 Q5_K, 48 Q4_K, 16 IQ4_XS, 8 Q6_K, 1 F16 y 1 IQ4_NL |
| Idiomas soportados | Inglés (según la model card del re-host) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF extendido (`.ggxf`), 36.514.889.728 bytes, 1327 tensores, alineación de 16 KB |

## Arquitectura y entrenamiento

Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con un tronco híbrido que alterna bloques Gated DeltaNet (tres por cada grupo) con un bloque de atención dispersa. Cada token se enruta a 8 de 256 expertos, además de un experto compartido, y el residual se organiza en 4 flujos mediante hyper-connections de rango 256. La atención utiliza un indexador que, más allá de la posición 2051, selecciona los 512 mejores bloques de 4 claves para limitar el coste computacional en contextos largos. El vocabulario es de 248.320 tokens.

Una innovación destacable es la integración de una tabla de n-gramas de 160 millones de filas (20.500 millones de valores en IQ4_NL, 11,5 GB del archivo), organizada en 16 cabezas de unos 10 millones de filas cada una, cuyas filas se suman en la capa 1 a partir de un hash de los últimos tokens. Según el autor del re-host, sin esta tabla la perplejidad de un texto de prueba pasa de 4,60 a 30,78, por lo que es un componente esencial. Además, el bloque 40 actúa como capa MTP (multi-token prediction) integrada, y la cabeza DFlash de Unsloth (81 tensores, 431 MB en Q8_0) habilita decodificación especulativa por bloques. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el codificador visual BF16 de 334 tensores.
- Razonamiento multi-paso y modo de pensamiento (thinking mode), evidenciado por el turno con thinking ejecutado en la app ChatOKF.
- Decodificación especulativa con la cabeza DFlash, que acelera la generación.
- Uso de tabla de n-gramas para mejorar la predicción local de tokens.
- Capacidades de búsqueda web y llamadas a herramientas en el contexto de la app ChatOKF (turno con web search call, park y resume de conversación).
- Soporte de vídeo en el contexto de la aplicación (según las pruebas del autor).
- Idioma: inglés como único idioma declarado en la model card del re-host.

## Casos de uso

- Asistente conversacional de contexto largo: con 1.048.576 tokens de ventana, el modelo puede mantener conversaciones o procesar documentos extensos (informes, expedientes, bases de código) sin truncamiento, usando la atención dispersa para mantener el coste bajo en posiciones lejanas.
- Aplicaciones de chat en dispositivos Apple: integrado en ChatOKF sobre Metal en macOS e iOS, permite ejecutar un MoE de 35B en un MacBook Pro M5 Max de 48 GB con throughput de 55 a 66 tokens por segundo con la cabeza DFlash y el sampler.
- Análisis de documentos con imágenes: el codificador visual BF16 permite procesar capturas, diagramas o páginas escaneadas junto con texto, adecuado para tareas de extracción y resumen multimodal.
- Generación asistida con decodificación especulativa: la cabeza DFlash eleva la decodificación de 52 a 67 tokens/s en contexto largo y de 72 a 99 tokens/s en contexto corto, útil en aplicaciones interactivas donde la latencia percibida importa.
- Procesamiento de vídeo en el contexto de la app: el autor reporta un turno con vídeo, lo que habilita casos de descripción o análisis de contenido audiovisual en local.
- Búsqueda web aumentada: el turno con web search call en ChatOKF demuestra integración con herramientas externas para respuestas actualizadas, aprovechando el contexto largo para acumular resultados.
- Despliegue como snapshot fijo: al ser un único archivo con hashes verificados y tensores byte-idénticos a los de Unsloth, sirve como referencia reproducible en pipelines de evaluación o archivado a largo plazo.

## Benchmarks y rendimiento

El autor del re-host proporciona mediciones de velocidad en un MacBook Pro M5 Max de 48 GB (2026-12-11, greedy), no benchmarks de calidad tipo MMLU o HumanEval:

| Medición | ChatOKF | llama.cpp |
|---|---|---|
| Prompt de 512 tokens | 173 ms, 2960 tokens/s | no medido |
| Prompt de 8940 tokens | 3668 ms, 2437 tokens/s | 1927 tokens/s |
| Decodificación tras 8940 tokens | 52 tokens/s | 68,5 tokens/s |
| Igual con cabeza DFlash | 67 tokens/s | no medido |
| Decodificación tras prompt corto | 72 tokens/s | no medido |
| Igual con cabeza DFlash | 99 tokens/s | no medido |

llama.cpp es mainline en `d3178706c` con Metal, medido el 2026-12-10 sobre los archivos upstream sin cabeza de borrador. Los tokens greedy de ChatOKF coinciden con los de llama.cpp durante 24 tokens tras el prompt de 8940 tokens. En la app, con cabeza DFlash y sampler, se alcanzaron de 55 a 66 tokens/s en turnos guionizados. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo completo ocupa 36,5 GB; se midió en un MacBook Pro M5 Max con 48 GB de memoria unificada. No se midió en equipos con menos de 48 GB.
- GPU recomendadas: no hay datos específicos para A100, H100 o RTX 4090 en la información proporcionada; el entorno medido es Apple Silicon (Metal).
- Cabe en GPU de consumo: no confirmado; el tamaño del archivo (36,5 GB) supera la VRAM de la mayoría de GPU consumer de 24 GB, aunque la naturaleza MoE y la lectura parcial de la tabla de n-gramas (16 filas por token, la mayor parte permanece en disco) podrían permitir configuraciones con offload no documentadas.
- Opciones de despliegue: ChatOKF (Swift, Metal, macOS e iOS) es el entorno soportado para el archivo `.ggxf`. llama.cpp no carga el archivo con tensores extra; para llama.cpp deben usarse los archivos upstream de Unsloth.
- Latencia y throughput: prefill de 2437 a 2960 tokens/s; decodificación de 52 a 99 tokens/s según contexto y uso de la cabeza DFlash, en M5 Max de 48 GB.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni especificaciones de modelos alternativos comparables (mismo tamaño o misma tarea) para establecer una comparativa rigurosa. Los modelos de referencia citados son el propio Qwen4-35B-A3B original y su cuantización UD-Q4_K_M de Unsloth, que comparten arquitectura y pesos; las diferencias se limitan al empaquetado en un único archivo, la alineación a 16 KB y la inclusión conjunta de tabla de n-gramas, cabeza DFlash y codificador visual. Cualquier comparación con otros MoE de la familia Qwen o de otros fabricantes requeriría datos no disponibles.

## Limitaciones y advertencias

- El archivo `.ggxf` no carga en llama.cpp estándar por contener tensores adicionales (cabeza DFlash y codificador visual); para ese runtime deben usarse los archivos upstream de Unsloth.
- La tabla de n-gramas no puede omitirse: sin ella la perplejidad medida sube de 4,60 a 30,78, y representa 11,5 GB del archivo.
- Solo se declara soporte de inglés en la model card del re-host; el rendimiento en otros idiomas no está documentado.
- No se han publicado mediciones en iPhone ni en Mac con menos de 48 GB de memoria; el rendimiento en esos entornos es desconocido.
- No hay datos de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible, por lo que no puede evaluarse su precisión relativa.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad ni de sesgos.
- Este repositorio es un re-host no autoritativo: el autor indica explícitamente que no es la fuente oficial y remite a Qwen y Unsloth para la model card completa y las evaluaciones.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los repositorios upstream (Qwen y Unsloth) para los componentes originales.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación comunitaria del empaquetado.

## Enlaces

- Repositorio del re-host: https://huggingface.co/leok7v/Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Aplicación ChatOKF: https://github.com/leok7v/ChatOKF
