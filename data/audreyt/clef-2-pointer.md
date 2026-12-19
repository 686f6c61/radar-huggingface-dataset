# audreyt/clef-2-pointer

## Resumen

`audreyt/clef-2-pointer` es un conjunto de cabezas de extracción de información (pointer heads) publicadas por audreyt que se acoplan al modelo base `Cloudflare/clef-2` en precisión BF16. No es un modelo completo: el repositorio no contiene pesos del backbone, sino checkpoints en formato `.npz` (entre 81.956 y 162.196 parámetros) más un parche que añade el endpoint `POST /v1/clairic` al servidor nativo Metal de Splash. La tarea que resuelve es la extracción literal de texto, números, fechas y horas de un documento, devolviendo un span del texto de entrada o una abstención explícita.

Su relevancia es doble. Por un lado, demuestra una arquitectura de cabezas ligeras entrenadas sobre características congeladas del backbone, con un decodificador conjunto de span y ausencia en la versión v2. Por otro, reporta resultados medidos sobre 1.400 campos de test independientes: el checkpoint `v2-50k` obtiene 1.358 aciertos (97,00%) y una cobertura del 71,93% con umbral de confianza 0,8, con un rendimiento equilibrado entre inglés (669/700) y mandarín (689/700). El despliegue está orientado exclusivamente a Apple Silicon mediante Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas pointer sobre el backbone `Cloudflare/clef-2` congelado (BF16); decodificador conjunto de span y ausencia en v2, puntuaciones separadas de inicio, fin y presencia en v1 |
| Parametros totales | 162.196 (v2-50k, v2-10k, v2-distilled); 81.956 (v1). El backbone no se incluye en el repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el backbone se usa en BF16 y las cabezas se cargan desde ficheros `.npz` |
| Idiomas soportados | Inglés (en) y chino mandarín (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.npz` para las cabezas; parche `splash-pointer.patch` para el servidor. El backbone `Cloudflare/clef-2` se descarga por separado en BF16 |

## Arquitectura y entrenamiento

La propuesta separa el backbone de la tarea de extracción. `Cloudflare/clef-2` se ejecuta congelado en BF16 y las cabezas consumen características capturadas en atención nativa. La versión v1 usa tres puntuaciones independientes (inicio, fin y presencia); la v2 sustituye ese esquema por un decodificador conjunto que puntúa spans completos y la ausencia en una sola pasada. El parche añade `POST /v1/clairic` al servidor Metal de Splash y comparte un único worker de Clef-2 con el endpoint de decisión `POST /v1/systemone`.

El checkpoint `v2-50k` se entrenó con 50.000 notas sintéticas (25.000 por idioma, 153.910 campos), que incluyen las 10.000 notas del entrenamiento anterior más 40.000 nuevas. Las etiquetas combinan anotación autoral con respuestas de Clairic en Workers AI; para texto repetido y campos ausentes se usó directamente la ocurrencia o ausencia autoral. Las características de entrenamiento se capturaron en CUDA (38.400 notas) y Metal (1.600). Se seleccionó la época 3 y temperatura 0,95 sobre 600 notas de validación separadas, y la cabeza se congeló antes del test. El checkpoint `v2-distilled` es experimental y se entrenó con solo 272 notas sintéticas supervisadas por Clairic open-weight.

## Capacidades

- Extracción literal de spans de texto, números, fechas y horas a partir de un documento y una definición de campos con instrucciones en lenguaje natural.
- Abstención explícita: devuelve `null` cuando el campo no está presente, en lugar de forzar una respuesta.
- Procesamiento de varios campos en una sola pasada sobre el mismo texto.
- Soporte bilingüe inglés y mandarín, con rendimiento prácticamente simétrico en el test (669/700 en inglés frente a 689/700 en mandarín para v2-50k).
- Endpoint de decisión complementario (`POST /v1/systemone`) para tareas de clasificación, como distinguir facturas pagadas de no pagadas.
- Integración con servidor nativo Metal en macOS, con captura de atención nativa y tests contra Splash PR #1190.
- No dispone de generación libre de texto, razonamiento multi-paso, tool calling, visión ni audio: la salida es un span o una abstención.

## Casos de uso

- Extracción de campos estructurados en facturas y recibos: definir campos como fecha, importe o número de factura y obtener el span literal con offsets Unicode, lo que permite enlazar cada valor con su posición en el documento original.
- Procesamiento de notas de reunión en inglés y mandarín: el modelo está entrenado específicamente con notas sintéticas bilingües y devuelve valores como el nombre del anfitrión o el título del taller, como muestra el ejemplo de la model card.
- Alimentación de pipelines de citación verificable: al devolver offsets en puntos de código Unicode con fin exclusivo, el resultado puede usarse como cita comprobable, aunque la model card advierte de revisar las posiciones cuando el texto se repite.
- Clasificación documental combinada con extracción: el endpoint `/v1/systemone` resuelve decisiones binarias (por ejemplo, factura pagada o no) mientras `/v1/clairic` extrae los campos, compartiendo un único worker de Clef-2.
- Automatización de formularios en macOS: el despliegue nativo en Metal con `--expert-memory 16G` permite servir el modelo en local en Apple Silicon sin infraestructura GPU externa.
- Detección de campos ausentes en contratos o expedientes: la abstención explícita evita rellenar con valores inventados, algo crítico en flujos donde un campo vacío tiene significado legal.
- Evaluación de cabezas alternativas: el repositorio incluye cuatro checkpoints con el mismo formato v2, lo que permite comparar configuraciones (50k, 10k, distilled) sustituyendo el fichero en `SPLASH_CLEF_POINTER_HEAD`.

## Benchmarks y rendimiento

Resultados sobre 1.400 campos de test independientes (280 notas sintéticas no vistas, mitad en inglés y mitad en mandarín, cuatro campos presentes y uno ausente por nota, características BF16 Metal idénticas para las cuatro cabezas):

| Cabeza | Correctos /1.400 | Inglés /700 | Mandarín /700 | Rellenos erróneos /280 ausentes | Perdidos /1.120 presentes | Correctos / aceptados | Cobertura | Valor repetido /154 | Ocurrencia exacta /154 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| v1 | 1305 | 647 | 658 | 19 | 11 | 883/907 | 64,79% | 128 | 75 |
| v2-distilled | 1233 | 635 | 598 | 22 | 107 | 840/871 | 62,21% | 153 | 87 |
| v2-10k | 1351 | 672 | 679 | 18 | 15 | 965/981 | 70,07% | 148 | 92 |
| v2-50k | 1358 | 669 | 689 | 9 | 20 | 992/1007 | 71,93% | 150 | 97 |

Datos adicionales del checkpoint `v2-50k`: de las 1.007 respuestas no nulas con confianza al menos 0,8, 992 fueron correctas (98,51%). Los aciertos incluyen abstenciones correctas. La cobertura mide respuestas aceptadas sobre el total de 1.400 campos. El 50K rellenó la mitad de campos ausentes de forma incorrecta respecto al 10K, pero perdió cinco respuestas presentes más. En texto repetido encontró las palabras correctas 150 veces de 154, pero eligió la ocurrencia exacta solo 97 veces.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: la model card indica que se necesitan al menos 107 GiB para el modelo original `Cloudflare/clef-2` más espacio para la compilación. El servidor se lanza con `--expert-memory 16G`.
- GPU: el despliegue documentado es exclusivamente Apple Silicon con Metal, macOS 26.4 o posterior, Xcode, la toolchain de Metal y Python 3.12–3.14. No hay instrucciones para CUDA, A100, H100 ni RTX 4090, aunque las características de entrenamiento se capturaron parcialmente en CUDA (38.400 notas).
- Consumer GPU: no hay soporte documentado para GPU de consumo NVIDIA o AMD.
- Opciones de despliegue: servidor nativo Metal de Splash (PR #1190, commit `1a2ca4565a88d4638ab3a340cdff802d781f232e`) con el parche `splash-pointer.patch`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. YASAKANI PR #96 tampoco carga estas cabezas por sí solo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `audreyt/clef-2-pointer` (v2-50k) | 162.196 (cabeza) + backbone Clef-2 | No disponible | 97,00% en 1.400 campos de test propios | Apache 2.0 | Hugging Face, requiere descargar `Cloudflare/clef-2` aparte |
| `audreyt/clef-2-pointer` (v1) | 81.956 (cabeza) | No disponible | 93,21% en el mismo test | Apache 2.0 | Incluido en el mismo repositorio |
| `Cloudflare/clef-2` | No disponible en la información proporcionada | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face, revisión `0fe0dd34811ce7402715d7f37ea48ae3147394df` |
| Clairic (Workers AI) | No disponible | No disponible | Usado como supervisor en el entrenamiento de v2-50k y v2-10k | No disponible | Workers AI (endpoint gestionado) |

Los benchmarks de la tabla de rendimiento son internos del propio autor y no son directamente comparables con métricas estándar de extracción de información. No se dispone de comparativas con bibliotecas de extracción de spans (por ejemplo, modelos de question answering extractivo) en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene los pesos del backbone ni conversión a YASAKANI; el checkpoint original `Cloudflare/clef-2` es obligatorio y ocupa al menos 107 GiB.
- El despliegue está restringido a Apple Silicon con macOS 26.4 o posterior; no hay ruta documentada para Linux, CUDA ni GPU de consumo.
- Texto repetido: el modelo localiza las palabras correctas 150 de 154 veces, pero solo elige la ocurrencia exacta 97 veces; la model card recomienda verificar las posiciones de origen antes de usarlas como citas.
- Fallos conocidos en producción: el 50K se abstuvo al pedir la segunda mención del nombre de un facilitador en inglés y al extraer la palabra "paid" de una factura, pese a que el endpoint de decisión sí distinguía facturas pagadas de no pagadas.
- La versión `v2-distilled` es experimental, entrenada con solo 272 notas, y muestra un rendimiento claramente inferior (1.233/1.400, con 107 respuestas presentes perdidas).
- Un valor `null` significa abstención: no se acepta una respuesta de tipo `guess`.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: el diseño mitiga la invención mediante abstención explícita, pero el 50K aún produjo 9 rellenos erróneos en 280 campos ausentes.
- Cobertura limitada: solo el 71,93% de los campos reciben respuesta aceptada con el umbral de confianza 0,8; el resto queda sin cubrir.
- Licencia Apache 2.0 para las cabezas, pero el uso comercial depende también de la licencia del backbone `Cloudflare/clef-2`, no disponible en la información proporcionada.
- Los benchmarks son internos, sobre datos sintéticos generados por el propio autor, y no se han validado de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/audreyt/clef-2-pointer
- Modelo base: https://huggingface.co/Cloudflare/clef-2/tree/0fe0dd34811ce7402715d7f37ea48ae3147394df
- Splash PR #1190: https://github.com/incoai/splash/pull/1190
- Splash (repositorio): https://github.com/incoai/splash
- YASAKANI PR #96: https://github.com/yasakani-dev/yasakani/pull/96
- Clairic en Workers AI: https://developers.cloudflare.com/workers-ai/models/clairic/
