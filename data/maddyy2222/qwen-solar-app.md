# maddyy2222/qwen-solar-app

## Resumen

Surya 4B es un ajuste fino experimental del modelo Qwen3-4B-Instruct-2507, publicado por el usuario maddyy2222 en Hugging Face bajo el identificador `maddyy2222/qwen-solar-app`. El modelo está especializado en la lectura de tablas meteorológicas mensuales y en responder preguntas sobre datos de proyectos solares a partir de la evidencia proporcionada en el propio prompt. No se trata de un modelo de propósito general, sino de una adaptación orientada a un dominio muy concreto: la interpretación de series de datos climáticos procedentes de fuentes como NASA POWER.

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507, un transformer denso de 4.022.468.096 parámetros con licencia Apache 2.0. El ajuste se realizó mediante QLoRA con cuantización NF4 durante una única época, sobre 200 ejemplos de entrenamiento y 40 de validación, con rango 8, alpha 16 y dropout 0.05. Posteriormente, las 144 actualizaciones de proyecciones de atención se fusionaron en pesos F16 antes de cuantizar el modelo a Q4_K_M en formato GGUF.

Su relevancia es limitada pero específica: demuestra un flujo de trabajo completo de ajuste fino ligero sobre un modelo pequeño, con cuantización posterior para despliegue local en CPU o GPU de gama media. El modelo se distribuye principalmente como archivo GGUF para su uso con llama.cpp y llama-server, y su autor advierte explícitamente de que puede malinterpretar tablas y citar pasajes que contradicen su propia respuesta, por lo que requiere verificación humana en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens en la configuracion de ejemplo (llama-server con `-c 4096`); el maximo del modelo base no se especifica en la informacion disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); pesos F16 fusionados antes de la cuantizacion |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 2,5 GB); no se listan safetensors en la informacion disponible |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parametros. Sobre esa base se aplico un ajuste fino supervisado mediante QLoRA con cuantizacion NF4: una sola epoca, 200 ejemplos de entrenamiento y 40 de validacion, todos ellos tablas meteorologicas mensuales de NASA POWER. La configuracion LoRA empleo rango 8, alpha 16 y dropout 0.05. Tras el entrenamiento, se fusionaron 144 actualizaciones de proyecciones de atencion en los pesos F16 del modelo base y, a continuacion, se cuantizo el resultado a Q4_K_M para su distribucion como GGUF.

No se menciona en la informacion disponible el uso de RLHF, DPO ni ninguna otra fase de alineacion adicional sobre el adaptador. Tampoco se detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de la fuente (NASA POWER) y el numero de ejemplos. La innovacion tecnica destacable es el propio pipeline de ajuste ligero y cuantizacion, no una arquitectura nueva: el modelo conserva la estructura y las capacidades del Qwen3-4B-Instruct-2507 original, con una especializacion inducida por el adaptador.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3-4B-Instruct-2507.
- Lectura e interpretacion de tablas meteorologicas mensuales cuando los datos se incluyen en el prompt.
- Respuesta a preguntas sobre proyectos solares a partir de la evidencia suministrada en el contexto.
- Capacidad de citar pasajes de la evidencia proporcionada (el autor menciona comprobaciones de citas en la aplicacion Surya Atlas).
- Soporte de modo de razonamiento del modelo base: la configuracion de ejemplo usa `--reasoning off`, lo que implica que el modelo base dispone de etiquetas think que pueden activarse o desactivarse.
- Capacidades de tool calling, function calling y agentes multi-paso: no se documentan en la informacion disponible para este ajuste concreto.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Capacidades de vision o audio: no disponibles en este modelo (es text-generation).

## Casos de uso

- Consulta de series meteorologicas mensuales: el modelo recibe una tabla de datos de NASA POWER en el prompt y responde preguntas sobre meses concretos, valores maximos o medias, aprovechando su especializacion en ese formato tabular.
- Asistencia en evaluacion de proyectos solares: dado un conjunto de mediciones y pasajes de evidencia, el modelo extrae y cita los datos relevantes para apoyar una decision tecnica, con verificacion humana posterior.
- Prototipado de asistentes de dominio climatico: al ser un GGUF de 2,5 GB, permite desplegar un asistente local en una estacion de trabajo sin GPU dedicada para pruebas de concepto.
- Generacion de resumenes de informes meteorologicos: el modelo puede condensar tablas mensuales en texto explicativo, siempre que se le proporcionen los datos en el contexto.
- Educacion y demostracion de ajuste fino: sirve como ejemplo reproducible de un pipeline QLoRA + fusion + cuantizacion GGUF sobre un modelo de 4B, util para investigadores que quieran replicar la metodologia.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente con llama-server, los datos climaticos o de proyecto no salen del equipo, lo que encaja en entornos con restricciones de confidencialidad.
- Integracion en aplicaciones de escritorio o embebidas: el tamano del GGUF y la compatibilidad con llama.cpp permiten incorporarlo en herramientas ligeras que necesiten interpretar tablas meteorologicas sin conexion.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). La unica evaluacion disponible es una comprobacion textual propia:

| Evaluacion | Surya 4B (ajustado) | Qwen3-4B-Instruct-2507 sin ajustar |
|---|---|---|
| 30 prompts meteorologicos de 2025 retenidos: respuestas que coinciden con el conjunto de meses esperado y contienen el valor esperado | 13 | 9 |
| 30 preguntas de Surya Atlas: superacion de las comprobaciones de citas y numeros de la aplicacion | 29 | 29 |

El propio autor advierte que la comprobacion textual puede omitir explicaciones validas y aceptar numeros mal colocados, y que la revision manual detecto errores sobre P90 y la inclinacion por defecto de los paneles. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 2,5 GB, por lo que la inferencia completa en GPU requiere alrededor de 3-4 GB de VRAM incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para carga completa en GPU; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sin problema.
- Compatibilidad con GPU de consumo: si, cabe en GPUs de consumo modernas con 4 GB o mas de VRAM; tambien puede ejecutarse parcialmente en GPU con `-ngl` reducido o enteramente en CPU.
- Opciones de despliegue: llama.cpp y llama-server (comando de ejemplo del autor: `llama-server -m surya-4b-Q4_K_M.gguf --host 127.0.0.1 --port 8091 -c 4096 -ngl 99 -np 1 --reasoning off`). No se documentan otros runners en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Especializacion |
|---|---|---|---|---|---|
| Surya 4B (este modelo) | 4.022.468.096 | 4096 en configuracion de ejemplo | Apache 2.0 | GGUF Q4_K_M | Tablas meteorologicas y proyectos solares |
| Qwen3-4B-Instruct-2507 | Aproximadamente 4.000 millones | No disponible en la informacion | Apache 2.0 | Safetensors y GGUF | Proposito general, instrucciones |
| Qwen3-4B (variante base) | Aproximadamente 4.000 millones | No disponible en la informacion | Apache 2.0 | Safetensors y GGUF | Proposito general |

La comparativa se limita al modelo base y su variante sin ajustar, ya que no se dispone de datos de otros modelos especializados en meteorologia o energia solar en la informacion proporcionada. Frente al Qwen3-4B-Instruct-2507 sin ajustar, Surya 4B mejora ligeramente en la comprobacion textual de 30 prompts meteorologicos (13 frente a 9) pero no muestra diferencias en las 30 preguntas de Surya Atlas (29 frente a 29). El resto de alternativas comparables no esta disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion y errores de lectura de tablas: el autor advierte explicitamente de que el modelo puede malinterpretar tablas y citar un pasaje que contradice su respuesta.
- La evaluacion es muy limitada: 30 prompts meteorologicos y 30 preguntas de Surya Atlas, con una comprobacion textual que puede omitir explicaciones validas y aceptar numeros mal colocados.
- La revision manual detecto errores concretos sobre P90 y sobre la inclinacion por defecto de los paneles solares, lo que indica fragilidad en conceptos tecnicos del dominio.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, aunque al derivar de Qwen3-4B-Instruct-2507 hereda los del modelo base.
- Limitacion de idioma: solo ingles segun la etiqueta del repositorio; no se garantiza un rendimiento correcto en castellano.
- Limitacion de contexto: la configuracion de ejemplo usa 4096 tokens; tablas meteorologicas extensas pueden superar esa ventana si no se trocean.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor recomienda verificar las afirmaciones contra la evidencia suministrada, lo que implica supervision humana en produccion.
- El modelo es experimental y cuenta con 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse que las herede de forma fiable del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maddyy2222/qwen-solar-app
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Fuente de datos meteorologicos citada: NASA POWER (https://power.larc.nasa.gov/)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio de llama.cpp para ejecutar el GGUF: https://github.com/ggerganov/llama.cpp
