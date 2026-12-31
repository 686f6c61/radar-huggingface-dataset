# jke-kang/showme-1.5b-v6-gguf

## Resumen

ShowMe-1.5B-v6 GGUF es una versión cuantizada en Q8_0 para CPU del modelo ShowMe-1.5B-v6 de Null Labs, desarrollada por el usuario jke-kang y publicada en Hugging Face. Se trata de un modelo de lenguaje pequeño de 1.543.714.304 parámetros orientado a proponer cálculos de hoja de cálculo: el modelo sugiere formulas y programas en JSON a partir de tablas pequeñas, y puede reintentar cuando se le proporciona un contraejemplo (unas pocas filas, el cálculo erróneo y el valor esperado).

El modelo deriva de Qwen2.5-Coder-1.5B-Instruct y está pensado como servicio de generación de sugerencias, no como verificador: la salida es JSON con lecturas y programas, no una formula de Excel ejecutable ni una respuesta validada. Su relevancia práctica radica en que permite ejecutar la inferencia completamente en CPU mediante llama.cpp con una latencia mediana de 10,09 segundos por llamada de respaldo en un AMD Ryzen 9 9900X con cuatro hilos, lo que lo hace útil como componente local de un pipeline de reparación de formulas.

La model card es explícita sobre el alcance: tablas pequeñas y una sola respuesta cada vez, con un lenguaje de formulas limitado a agregados, estadísticas agrupadas, filtros, aritmética y algunas búsquedas de valor único. El modelo puede emitir JSON inválido, programas no soportados o sugerencias inapropiadas en lugar de abstenerse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen2 (Qwen2.5-Coder-1.5B-Instruct), derivado por cuantización a GGUF |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | No especificada en la model card; el ejemplo de despliegue usa `-c 8192` |
| Tipos de cuantizacion | Q8_0 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `showme-1.5b-v6-q8_0.gguf`, 1.646.572.864 bytes) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-Coder-1.5B-Instruct, sobre el que Null Labs realizó ajuste con datos sintéticos para la tarea de proponer cálculos de hoja de cálculo (los detalles de entrenamiento sintético están en la model card del modelo padre, `jke-kang/showme-1.5b-v6`). Esta versión GGUF no incorpora entrenamiento adicional: se generó convirtiendo los pesos fusionados en fp16 (paso 247, `job_166` / `job_174`) con `convert_hf_to_gguf.py` de llama.cpp en el commit `6a1e889f728c662bff50916d71152465b059c69f` (`job_180`) usando `--outtype q8_0`.

La innovación funcional no está en la arquitectura sino en el protocolo de interacción: el modelo acepta un contraejemplo (filas de ejemplo, cálculo erróneo y valor objetivo) y devuelve un array JSON de lecturas y programas. En el flujo de ShowMe 0.4.0 se usa como respaldo cuando la búsqueda local de edición de formulas no encuentra nada, ejecutando una respuesta greedy más dos muestreadas.

## Capacidades

- Generación de sugerencias de formulas y programas de hoja de cálculo en formato JSON (agregados, estadísticas agrupadas, filtros, aritmética y búsquedas de valor único).
- Reintento dirigido por contraejemplo: el modelo puede corregir una propuesta cuando se le muestran filas donde la respuesta debería ser distinta.
- Modo conversacional (etiqueta `conversational` en el modelo), con API compatible con `/v1/chat/completions`.
- Despliegue en CPU mediante llama.cpp, con soporte de `llama-server`.
- Capacidad de abstención parcial: puede devolver `[]` cuando no propone nada.
- Integración como respaldo neuronal experimental en la API Python de ShowMe 0.4.0, no activado por defecto en navegador ni CLI.
- No se documentan capacidades de visión, audio, tool calling nativo ni razonamiento multi-paso general.

## Casos de uso

- Reparación local de formulas en hojas de cálculo: el modelo recibe las filas de un contraejemplo y propone una formula corregida que reproduce el valor esperado; es adecuado porque su salida estructurada en JSON se integra directamente en el pipeline de ShowMe.
- Asistente offline de formulas para usuarios de escritorio: al ejecutarse en CPU con llama.cpp, puede ofrecer sugerencias en máquinas sin GPU, con 10,09 segundos de mediana por llamada de respaldo en un Ryzen 9 9900X con cuatro hilos.
- Generación de alternativas cuando la búsqueda determinista falla: en ShowMe 0.4.0 se invoca solo si la búsqueda local de edición de formulas no encuentra nada, aportando una segunda vía de propuesta.
- Prototipado de pipelines de análisis de tablas pequeñas: sirve para generar candidatos de agregados y filtros en formato JSON que luego se validan y ejecutan en un motor propio.
- Componente de respaldo en herramientas de análisis de datos conversacionales: el modelo asume el papel de generador de hipótesis de cálculo cuando el solver simbólico se queda sin solución.
- Evaluación de investigación sobre reparación con contraejemplos: su protocolo de "probar, mostrar contraejemplo, reintentar" ofrece un banco de pruebas reproducible para estudiar reparación guiada por ejemplos en modelos pequeños.
- Despliegue local en máquina monousuario de confianza: con `llama-server` en `127.0.0.1` y sin autenticación, encaja en escenarios de desarrollo y pruebas personales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

Datos de rendimiento y diagnóstico publicados en la model card:

| Medicion | Resultado |
|---|---|
| Latencia de una llamada de respaldo (greedy + dos extra, incluye procesamiento de prompt, generación, parseo y filtrado) | Mediana de 10,09 segundos en AMD Ryzen 9 9900X, Linux, 4 hilos, llama.cpp b13747 (más de 60 llamadas de desarrollo, `job_180`, ShowMe `789116b`) |
| Reparación local + respaldo GGUF en 52 preguntas de desarrollo seleccionadas (donde ShowMe-1.5B-v5 falló y 7B-v5 acertó) | 36 respuestas correctas sobre la tabla completa, 5 respuestas distintas y 11 sin respuesta |

La propia model card advierte de que este diagnóstico no es un conjunto de test retenido ni una estimación de precisión extremo a extremo, e incluye 9 casos sin sugerencias iniciales que no son alcanzables en el navegador.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo previsto; el archivo Q8_0 ocupa 1.646.572.864 bytes (aproximadamente 1,65 GB) y la model card propone `--n-gpu-layers 0` para ejecución íntegra en CPU.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU.
- Cabe en GPU de consumo por tamaño (1,65 GB de pesos), aunque no hay datos publicados de rendimiento en GPU para esta versión.
- Opciones de despliegue: llama.cpp (comando de ejemplo con `llama-server -c 8192 -np 1 -t 4 --n-gpu-layers 0`, versión b13747) y API experimental de ShowMe 0.4.0 en Python 3.12 con `llama-server` en el `PATH`.
- Latencia: mediana de 10,09 segundos por llamada de respaldo en Ryzen 9 9900X con 4 hilos; el rendimiento depende de la caché de prompt del servidor, el hardware y la longitud de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShowMe-1.5B-v6 GGUF (este) | 1.543.714.304 | No especificada (ejemplo con `-c 8192`) | Sugerencias de cálculo en hojas de cálculo, Q8_0 para CPU | Apache 2.0 | Hugging Face, llama.cpp |
| ShowMe-1.5B-v6 (base) | No disponible | No disponible | El mismo enfoque, pesos originales sin cuantizar | Apache 2.0 | Hugging Face (`jke-kang/showme-1.5b-v6`) |
| Qwen2.5-Coder-1.5B-Instruct | 1.500 millones (aproximado, no confirmado en la información) | No disponible | Modelo general de código del que deriva | Apache 2.0 | Hugging Face (`Qwen/Qwen2.5-Coder-1.5B-Instruct`) |
| ShowMe-7B-v5 (referenciado en el diagnóstico) | No disponible | No disponible | Mismo dominio, mayor tamaño | No disponible | Referenciado en la model card, sin enlace |

## Limitaciones y advertencias

- La salida del modelo es JSON, no una formula de Excel ni una respuesta verificada; la petición por sí sola no parsea, comprueba, ejecuta ni aclara las sugerencias.
- Puede emitir JSON inválido, programas no soportados o sugerencias inapropiadas en lugar de abstenerse.
- Una sugerencia puede encajar con todos los casos de prueba y aun así ser incorrecta con datos cambiados; hay que comprobar el significado y probar casos adicionales antes de confiar en ella.
- El lenguaje de formulas es limitado (agregados, estadísticas agrupadas, filtros, aritmética y algunas búsquedas de valor único); algunas preguntas no son expresables.
- El alcance es de tablas pequeñas y una respuesta cada vez.
- El tokenizador, la cuantización y el runtime pueden afectar las predicciones; no se deben trasladar afirmaciones de precisión de otros backends.
- El servidor de ejemplo es un servicio local sin autenticación: usarlo solo con archivos de confianza en una máquina monousuario y detenerlo con Ctrl-C antes de continuar; el servidor recibe prompts y datos y puede registrarlos o almacenarlos en caché.
- La API neuronal de respaldo en Python es experimental y no es una característica por defecto del navegador ni de la CLI.
- El diagnóstico de las 52 preguntas no es un test retenido ni una estimación de precisión extremo a extremo; incluso acertar la respuesta publicada puede ocurrir por una razón equivocada.
- Riesgos de sesgo: no documentados en la información disponible.
- Idiomas soportados: no disponibles; la model card no detalla cobertura idiomática.
- Licencia Apache 2.0: se deben consultar LICENSE y NOTICE para atribución y modificaciones.

## Enlaces

- Repositorio Hugging Face de esta versión GGUF: https://huggingface.co/jke-kang/showme-1.5b-v6-gguf
- Modelo padre: https://huggingface.co/jke-kang/showme-1.5b-v6
- Modelo de origen: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Space de ShowMe: https://huggingface.co/spaces/jke-kang/showme
- Release de llama.cpp b13747: https://github.com/ggml-org/llama.cpp/releases/tag/b13747
