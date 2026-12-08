# jsbaicenter/JSBAI-Coder-4B-NVFP4

## Resumen

JSBAI-Coder-4B-NVFP4 es la variante cuantizada en NVFP4 (W4A4) de un modelo de codificacion agentica de 4.000 millones de parametros desarrollado por el James Silberrad Brown Center for Artificial Intelligence (JSBCAI) de la San Diego State University. Parte de Qwen3.5-4B y se ha afinado para investigar errores, editar ficheros, ejecutar comandos y verificar sus propias correcciones dentro de repositorios reales, una tarea que hasta ahora requeria modelos de 27B parametros o mas. El autor ha renombrado el modelo a Aztec-Coder-4B-NVFP4 y mantiene este repositorio por continuidad.

La innovacion principal es el binomio tamano-rendimiento: con unos 3.070 millones de parametros reales en safetensors y un peso de repositorio de 5,2 GB, el modelo declara resolver el 38,0% de 121 errores no vistos en un subconjunto de 32 instancias, frente al 10,1% del modelo base. La cuantizacion NVFP4 aplica 4 bits tanto a pesos como a activaciones (group size 16, calibrada con 512 muestras de la distribucion de entrenamiento) mediante NVIDIA ModelOpt, lo que reduce la huella a unos 5 GB de VRAM.

El modelo es relevante porque demuestra que el ciclo agentico completo (leer codigo, parchear, ejecutar tests, iterar) puede ejecutarse en hardware de consumo, con licencia Apache 2.0 y compatibilidad con vLLM. El coste es una perdida notable de capacidad de codificacion frente a la version BF16, que el propio autor documenta con transparencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 3.073.289.216 (segun safetensors; denominado comercialmente 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (`max_model_len=131072` en el ejemplo de vLLM) |
| Tipos de cuantizacion | NVFP4 W4A4 (4 bits pesos y activaciones, group size 16); variante W4A16 en desarrollo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion ModelOpt), libreria transformers |
| Modelo base | Qwen/Qwen3.5-4B |
| Dataset de post-entrenamiento | nvidia/Nemotron-Post-Training-Dataset-v2 |
| Tamano del repositorio | 5,2 GB |
| Descargas / likes | 28 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only heredado de Qwen3.5-4B, con plantilla de chat Qwen3.5, pensamiento intercalado entre llamadas a herramientas (parser `qwen3` en vLLM) y formato de tool-call `qwen3_coder`. El post-entrenamiento se organizo en tres fases. Primero, destilacion de semillas: GLM-5.3, un modelo abierto de 744B, genero aproximadamente 1.875 trayectorias de codificacion, cada una verificada ejecutando la suite de tests real antes de aceptarla, para ensenar el formato del ciclo agentico. Segundo, aprendizaje por refuerzo sobre 237 problemas de ingenieria de software seleccionados por dificultad intermedia, con 145 lotes de GRPO on-policy en los que solo las soluciones que hacian pasar los tests ocultos generaban senal de entrenamiento; esta fase no uso datos estaticos. Tercero, comprobaciones de generalizacion en cada frontera de etapa sobre problemas no vistos.

La cuantizacion NVFP4 se aplico con NVIDIA ModelOpt en modo W4A4, calibrada con 512 muestras de la distribucion de entrenamiento, y requiere `quantization="modelopt"` en vLLM. El autor publica ademas un protocolo de descontaminacion segun el cual ningun problema de los benchmarks se solapa con los datos de entrenamiento, y anuncia una cabeza de decodificacion especulativa MTP para acelerar la inferencia.

## Capacidades

- Razonamiento agentico de codigo: explora un repositorio, localiza el fallo, escribe un parche y ejecuta los tests para autoverificarse.
- Razonamiento intercalado entre llamadas a herramientas (etiquetas think), similar a modelos de razonamiento de mayor tamano.
- Tool calling y function calling con el formato `qwen3_coder`.
- Ejecucion de comandos en terminal dentro de contenedores sandbox.
- Instrucciones estructuradas y salidas con formato controlado, heredadas del dataset Nemotron.
- Conversacion multi-turno con contexto de hasta 131.072 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Reparacion automatica de errores en CI: el modelo recibe el fallo de un job, clona el repositorio en un contenedor, reproduce el error, aplica un parche y valida con la suite de tests antes de abrir un pull request.
- Asistente de terminal en el portatil del desarrollador: con unos 5 GB de VRAM cabe en una GPU de consumo y puede ejecutarse en local con vLLM u Ollama para tareas de diagnostico sin enviar codigo a la nube.
- Triaje de issues en proyectos open source: clasifica el problema, localiza los ficheros implicados y propone una reproduccion minima con comandos ejecutables.
- Migraciones y refactorizaciones acotadas: dado un contexto de 131k tokens, puede cargar varios modulos y aplicar cambios consistentes verificando la compilacion y los tests tras cada edicion.
- Generacion de tests de regresion: tras corregir un bug, el modelo puede escribir casos que fallen con el codigo original y pasen con el parche, cerrando el ciclo de verificacion.
- Agente de soporte tecnico para equipos internos: interpreta trazas de error y logs largos, consulta herramientas internas mediante function calling y devuelve un diagnostico con pasos reproducibles.
- Evaluacion de pipelines agenticos en investigacion: al ser un modelo pequeno y abierto con protocolo de descontaminacion publicado, sirve como banco de pruebas reproducible para estudiar RL sobre tareas de SWE.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. El test de generalizacion usa 121 errores no vistos; el valor marcado con asterisco corresponde a 12/32 en un subconjunto de 32 instancias.

| Benchmark | Qwen3.5-4B (base) | Aztec-Coder-4B (BF16) | Aztec-Coder-4B-NVFP4 |
|---|---|---|---|
| Generalization test (121 bugs no vistos, verificados con tests) | 10,1% | 82,9% | 38,0%* |
| Live-60 (60 tareas reales resueltas end-to-end en contenedores) | 15,0% | 21,7% | 15,0% |
| IFEval (instruction-following) | 84,66 | 87,21 | 86,37 |
| MMLU-Pro | 64,0% | 70,0% | 66,85% |
| Terminal-Bench 1.0 (core, 80 tareas) | 33,8% | 33,8% | 18,8% |

La cuantizacion conserva la adherencia a instrucciones a menos de un punto del BF16, pero reduce la capacidad de codificacion: Live-60 cae de 21,7% a 15,0% y Terminal-Bench de 33,8% a 18,8%. El propio autor recomienda el BF16 cuando la calidad es prioritaria.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5 GB para la variante NVFP4 W4A4, segun el autor.
- GPU de consumo: cabe en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) siempre que el runtime soporte NVFP4; las GPU Ada Lovelace y posteriores son las candidatas naturales.
- GPU de datacenter: A100, H100 y L40S para despliegues con mayor concurrencia; el soporte de NVFP4 esta mas optimizado en Blackwell.
- Despliegue: vLLM con `quantization="modelopt"` y `max_model_len=131072` es la via documentada; llama.cpp, Ollama y TGI no estan confirmados para este formato en la informacion disponible.
- Muestreo recomendado: temperatura 1.0, top_p 0.95.
- Latencia y throughput: no disponibles. El autor anuncia una cabeza MTP de decodificacion especulativa para mejorar la velocidad, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Codificacion agentica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aztec-Coder-4B-NVFP4 | 3,07B reales (4B nominal) | 131.072 | 38,0% en subconjunto de generalizacion; 15,0% en Live-60 | Apache 2.0 | Hugging Face, vLLM |
| Qwen3.5-4B (base) | 4B | no disponible | 10,1% en el mismo test; 15,0% en Live-60 | Apache 2.0 | Hugging Face |
| Aztec-Coder-4B BF16 | 4B | 131.072 | 82,9% en el test; 21,7% en Live-60 | Apache 2.0 | Hugging Face |
| Modelos agenticos de 27B+ citados por el autor | 27B o mas | no disponible | referencia de la categoria segun el autor | variable | variable |

La comparacion con modelos de 27B o superiores no puede cuantificarse porque la model card no aporta cifras concretas de esos sistemas.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: la capacidad de generalizacion cae aproximadamente a la mitad respecto al BF16 y Terminal-Bench baja 15 puntos; para produccion con requisitos altos debe preferirse el BF16.
- Conocimiento limitado: un modelo de 4B tiene la base de conocimiento de un 4B; hechos poco frecuentes y razonamiento de dominio extremo siguen favoreciendo a modelos mayores.
- Bucle agentico optimizado para contenedores sandbox: otros entornos de despliegue no han sido probados.
- Seguridad heredada del modelo base: la fase de RL se optimizo para resolver tests, no para alineamiento, por lo que los comportamientos de seguridad no se reforzaron especificamente.
- Riesgo de alucinacion en APIs, rutas de ficheros y comandos no presentes en el repositorio; la verificacion con tests reales es imprescindible.
- Idiomas soportados no documentados; no se garantiza un rendimiento uniforme fuera del ingles tecnico.
- Requiere soporte de NVFP4 en el runtime; sin el, el modelo no es utilizable directamente.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el repositorio ha sido renombrado, lo que puede romper referencias fijadas por ID.
- Trazas de entrenamiento generadas por un modelo de terceros (GLM-5.3): conviene revisar las condiciones de uso de esos datos en despliegues comerciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jsbaicenter/JSBAI-Coder-4B-NVFP4
- Nuevo repositorio (Aztec-Coder-4B-NVFP4): https://huggingface.co/jsbaicenter/Aztec-Coder-4B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de post-entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- NVIDIA ModelOpt: https://github.com/NVIDIA/Model-Optimizer
