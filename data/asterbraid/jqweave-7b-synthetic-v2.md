# asterbraid/jqweave-7b-synthetic-v2

## Resumen

Jqweave 7B Synthetic v2 es un ajuste fino mediante LoRA de Qwen/Qwen2.5-Coder-7B-Instruct, desarrollado por asterbraid, especializado en traducir peticiones en ingles de procesamiento de JSON, junto con un ejemplo representativo de entrada, a un comando `jq` ejecutable. El adaptador se ha fusionado en pesos estandar de Transformers para permitir inferencia local y sin conexion, sin necesidad de clave de API.

El modelo resuelve un problema muy acotado: generar comandos `jq` correctos y validos a partir de lenguaje natural y datos JSON de ejemplo, con un contrato de salida estricto (un unico comando `jq` sin nombre de fichero, tuberias de shell, Markdown ni explicaciones). Su relevancia radica en que, pese a ser un modelo de 7.615 millones de parametros, alcanza un 100 % de validez y correccion en el conjunto de test sintetico de 3.900 filas, frente al 12,7 % de validez y el 9,1 % de correccion de su modelo base.

La version v2 amplia el entrenamiento con 6.000 filas adicionales y 600 de validacion repartidas en 30 familias generales de `jq` (recursion, agrupacion, extraccion con expresiones regulares, reestructuracion de objetos, ordenacion, formateo y matematicas), mejorando la generalizacion en el conjunto de desafio externo de 30 tareas originales (de 16/30 a 26/30 en correctas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-Coder-7B-Instruct, ajuste LoRA fusionado) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (longitud maxima de secuencia en entrenamiento: 1024) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF); pesos completos en safetensors |
| Idiomas soportados | en (solo ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-7B-Instruct, un transformer denso de 7.615 millones de parametros con licencia Apache-2.0. Sobre el se aplico un ajuste LoRA de rango 32, alpha 64 y dropout 0,05 dirigido a las proyecciones de atencion y MLP; el adaptador se fusiono posteriormente en los pesos estandar de Transformers. El entrenamiento uso una epoca, decaimiento coseno, tasa de aprendizaje 5e-05, tamano de lote efectivo 64 y longitud maxima de secuencia 1024. La optimizacion se hizo en FP32 con AdamW no fusionado y normalizacion de gradiente maxima de 0,5, exportando finalmente en BF16.

Los datos provienen del dataset asterbraid/jqweave-data: 37.200 filas de entrenamiento y 3.900 de validacion, mas 6.000 filas de entrenamiento y 600 de validacion anadidas en v2 para 30 familias generales de `jq`. Cada comando de referencia del dataset se ejecuto sobre dos entradas con `jq` 1.6, de modo que las etiquetas estan verificadas por ejecucion. No se menciona el uso de RLHF ni DPO. La configuracion completa esta en `training_config.json`.

## Capacidades

- Generacion de comandos `jq` a partir de una peticion en ingles y un JSON de ejemplo representativo.
- Contrato de salida estricto: un unico comando `jq` sin nombre de fichero, tuberia de shell, Markdown ni explicacion.
- Cobertura de 39 familias de tareas en el conjunto sintetico y de 30 familias generales (recursion, agrupacion, extraccion con regex, reestructuracion de objetos, ordenacion, formateo y matematicas).
- Ejecucion verificada: las etiquetas de entrenamiento se validaron ejecutando cada comando con `jq` 1.6 sobre dos entradas.
- Inferencia local y sin conexion, sin clave de API.
- Distribucion en Transformers, GGUF (Q4_K_M y Q8_0) y Ollama.
- CLI incluido con guarda de seguridad (`jqweave.execution.run_jq`) que rechaza nombres de fichero, opciones adicionales, modulos y acceso al entorno.
- No dispone de tool calling, modo thinking, vision, audio ni capacidades de agente multietapa documentadas.

## Casos de uso

- Automatizacion de tuberias de datos: el modelo genera el comando `jq` intermedio de un pipeline a partir de la descripcion de la transformacion y un JSON de muestra, eliminando la necesidad de escribir filtros manualmente en scripts de extraccion.
- Asistentes de terminal: integrado en una herramienta de linea de comandos que traduce "extrae el campo name" y un JSON pegado a un comando `jq` listo para ejecutar con `--run` y la guarda de seguridad.
- Ensenanza de `jq`: genera comandos de referencia con salida verificada sobre las dos entradas, utiles para explicar la sintaxis de filtros, recursion, agrupacion o regex.
- Procesamiento de registros JSON en lote: dado un ejemplo de fila, construir el filtro de reestructuracion o filtrado comun (por ejemplo, seleccion de campos, ordenacion o calculo de puntuaciones) para aplicar sobre ficheros JSONL.
- Generacion de codigo en pipelines de CI/CD: produce comandos `jq` reproducibles para validar o transformar artefactos JSON de compilacion, al ser ejecutables sin dependencias externas mas alla de `jq`.
- Prototipado offline en entornos air-gapped: al ser un modelo de 7B con pesos fusionados en safetensors y GGUF, puede desplegarse sin conexion en estaciones locales para generar filtros `jq` sin exponer datos a APIs externas.
- Evaluacion comparativa de modelos de codigo: como referencia de un ajuste fino verificado por ejecucion frente a su base, util en estudios de especializacion de modelos pequenos.

## Benchmarks y rendimiento

Generacion voraz, una prediccion por fila. **Valido** significa que `jq` ejecuta el comando sobre la entrada primaria; **correcto** exige igualdad exacta de salida en la entrada primaria y la segunda.

| Modelo | Test valido | Test correcto |
|---|---:|---:|
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | 12,7 % (496/3900) | 9,1 % (354/3900) |
| Jqweave 7B Synthetic v2 | 100,0 % (3900/3900) | 100,0 % (3900/3900) |

El split de test contiene 3.900 filas generadas por gramatica de las mismas 39 familias que el entrenamiento, con registros aleatorios distintos; mide comportamiento en distribucion, no competencia real amplia.

Conjunto de desafio externo (30 tareas sinteticas originales fuera de las familias de la gramatica original):

| Modelo | Sintetico valido | Sintetico correcto | Desafio valido | Desafio correcto |
|---|---:|---:|---:|---:|
| Jqweave 7B Synthetic, Transformers | 3900/3900 | 3900/3900 | 24/30 | 16/30 |
| Jqweave 7B Synthetic, Q4_K_M | 3900/3900 | 3900/3900 | 26/30 | 16/30 |
| Jqweave 7B Synthetic v2, Transformers | 3900/3900 | 3900/3900 | 29/30 | 26/30 |
| Jqweave 7B Synthetic v2, Q4_K_M | 3900/3900 | 3900/3900 | 30/30 | 27/30 |

Q8_0 se ofrece para mayor precision, pero su precision no se ha evaluado por separado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion. Un modelo de 7.615 millones de parametros ocupa aproximadamente 4-5 GB en Q4_K_M y 7,6 GB en Q8_0 por tamano de pesos, mas overhead de contexto.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- GPU de consumo: el repositorio incluye build Q4_K_M que paso una comprobacion de generacion real, lo que indica viabilidad en GPUs de consumo modernas, pero no se especifica modelo concreto.
- Despliegue: Transformers (paquete `jqweave` con Python 3.10+ y `jq`), llama.cpp (`llama-server -m jqweave-7b-synthetic-v2.Q4_K_M.gguf --host 127.0.0.1 --port 8080`) y Ollama (`ollama create jqweave-7b-synthetic-v2 -f Modelfile`, con instrucciones en `OLLAMA.md`). Tambien etiquetado para text-generation-inference y endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea jq | Licencia |
|---|---|---|---:|---|
| Jqweave 7B Synthetic v2 | 7.615.616.512 | no disponible | 100,0 % correcto en test sintetico; 26/30 correcto en desafio | Apache-2.0 |
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | ~7.6B (no exacto en la informacion) | no disponible | 9,1 % correcto en test sintetico | Apache-2.0 |
| Jqweave 7B Synthetic (v1) | no disponible | no disponible | 100,0 % correcto en test sintetico; 16/30 correcto en desafio | Apache-2.0 |

No se han identificado otros modelos especializados en generacion de `jq` en la informacion disponible.

## Limitaciones y advertencias

- Solo ingles y una unica entrada `jq`; no admite nombres de fichero, modulos, acceso al entorno ni entradas adicionales.
- El conjunto de test es sintetico y en distribucion; no establece precision general en el mundo real.
- Las salidas pueden ser sensibles a la redaccion de la peticion; conviene ser explicito con operaciones, campos y valores.
- Riesgo de sesgo: no se documentan sesgos especificos, pero al tratarse de un modelo de codigo entrenado con datos sinteticos, no hay garantia de cobertura de casos edge reales.
- Riesgo de alucinacion controlado por la naturaleza acotada de la tarea, pero un comando valido puede implementar la peticion equivocada; se recomienda revisar manualmente los comandos generados.
- La guarda de seguridad (`run_jq`) aplica limites de CPU, memoria, tamano de fichero y tiempo, pero no sustituye a la revision humana.
- Licencia Apache-2.0 para codigo y pesos fusionados; los datos de entrenamiento son CC-BY-4.0, por lo que se exige atribucion a Asterbraid al redistribuirlos.
- El modelo base Qwen2.5-Coder-7B-Instruct introduce sus propias limitaciones (contexto y sesgos) no descritas en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/jqweave-7b-synthetic-v2
- Dataset: https://huggingface.co/datasets/asterbraid/jqweave-data
- Demo (Space): https://huggingface.co/spaces/asterbraid/jqweave-7b-synthetic-v2-demo
- Repositorio del modelo (clone): https://huggingface.co/asterbraid/jqweave-7b-synthetic-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
