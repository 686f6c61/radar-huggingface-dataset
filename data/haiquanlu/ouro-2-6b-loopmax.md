# haiquanlu/Ouro-2.6B-LoopMax

## Resumen

Ouro-2.6B-LoopMax es un drafter de decodificacion especulativa disenado especificamente para el modelo Ouro-2.6B de ByteDance, un transformer con arquitectura de bucles (looped transformer) que reutiliza su pila de capas varias veces por token. Lo desarrolla Haiquan Lu (junto con Zigeng Chen y Xinchao Wang) y se publica bajo licencia Apache-2.0. El modelo resuelve un problema concreto: acelerar la inferencia de los looped transformers sin sacrificar la fidelidad de la salida, aprovechando que el propio modelo objetivo puede actuar como borrador de si mismo.

La innovacion central es que el drafter reutiliza los pesos congelados de Ouro-2.6B y su cache KV del prefijo del ultimo bucle, y solo entrena sus propias proyecciones de atencion (805,3 M de parametros). Propone bloques de 16 tokens en una sola pasada por la pila de capas, y una pasada superficial del objetivo (1 de 4 bucles) valida cada bloque y permite al drafter extenderlo, de modo que una pasada a profundidad completa verifica varios bloques a la vez. En decodificacion greedy, el objetivo a profundidad completa decide cada token, garantizando equivalencia con la generacion autoregresiva.

El resultado reportado es una aceleracion media de 9,36x sobre decodificacion autoregresiva en una NVIDIA H200, con una longitud media de aceptacion (tau) de 14,82. Es relevante porque demuestra que la decodificacion especulativa puede adaptarse a arquitecturas no convencionales como los looped transformers, donde los drafters genericos no encajan bien.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (drafter de decodificacion especulativa sobre Ouro-2.6B) |
| Parametros totales | 805,3 M (solo proyecciones de atencion propias; reutiliza pesos congelados de Ouro-2.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 1,6 GB; formato inferido del ecosistema Transformers) |

## Arquitectura y entrenamiento

El drafter se apoya en la arquitectura de Ouro-2.6B, un looped transformer que ejecuta su pila de capas cuatro veces por token (cuatro bucles). LoopMax explota esta estructura: el drafter reutiliza los pesos congelados del objetivo y la cache KV del prefijo del ultimo bucle, y solo mantiene sus propias proyecciones de atencion (805,3 M de parametros). Propone un bloque de 16 tokens en una unica pasada por la pila de capas. Despues, una pasada superficial del objetivo (1 de los 4 bucles) comprueba cada bloque y permite al drafter extenderlo, de forma que una sola pasada a profundidad completa verifica varios bloques simultaneamente. Bajo decodificacion greedy, el objetivo a profundidad completa decide cada token, lo que preserva la salida exacta del modelo original.

El entrenamiento se realizo durante una epoca (21.975 actualizaciones con tamano de batch global de 64) sobre conversaciones del dataset Open-PerfectBlend cuyas respuestas fueron regeneradas por Ouro-2.6B, usando la receta configs/ouro-2.6b.yaml del repositorio. El modelo objetivo permanece congelado durante todo el entrenamiento. El drafter se entrena contra una revision concreta de Ouro-2.6B (1ed04250da1a9936042725d302e81c8fa2ab5abd), que se descarga automaticamente al usar el drafter.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa para Ouro-2.6B, con bloques de 16 tokens propuestos por pasada.
- Verificacion exacta bajo decodificacion greedy: el objetivo a profundidad completa decide cada token, por lo que la salida coincide con la del modelo base.
- Reutilizacion de pesos congelados y cache KV del ultimo bucle del objetivo, lo que reduce el coste de memoria y entrenamiento del drafter.
- Integracion con Transformers mediante la libreria loopmax y con SGLang 0.5.23 para despliegue en servidor.
- Generacion de texto (pipeline text-generation) heredada del modelo base Ouro-2.6B.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Aceleracion de inferencia en produccion de Ouro-2.6B: desplegar el drafter junto al modelo base para reducir la latencia de generacion hasta 9,36x de media, manteniendo la salida identica bajo decodificacion greedy. Adecuado para servicios con alto volumen de peticiones.
- Razonamiento matematico de alto throughput: el modelo reporta aceleraciones de 10,10x en GSM8K, 8,84x en MATH-500 y 9,50x en AIME25, por lo que encaja en pipelines de evaluacion o generacion masiva de soluciones matematicas.
- Generacion de codigo a gran escala: con 14,32x en HumanEval y 7,05x en MBPP, es util en entornos de autocompletado o generacion de tests donde el cuello de botella es la latencia del modelo base.
- Servicio de chat multi-turno: con 5,60x en MT-Bench, permite servir conversaciones interactivas con Ouro-2.6B reduciendo el coste por token generado en infraestructura con GPU H200.
- Evaluacion de razonamiento en benchmarks: acelerar la ejecucion de suites como BBH (10,15x) en procesos de evaluacion continua de modelos o experimentos de investigacion.
- Despliegue en SGLang para serving concurrente: el script serve_sglang.sh permite levantar el drafter junto al objetivo con hasta 16 peticiones concurrentes, adecuado para entornos de produccion con SGLang 0.5.23.
- Investigacion sobre decodificacion especulativa en arquitecturas no convencionales: sirve como referencia reproducible para adaptar tecnicas de speculative decoding a looped transformers.

## Benchmarks y rendimiento

Aceleracion sobre decodificacion autoregresiva y longitud media de aceptacion (tau), con decodificacion greedy en Transformers sobre una NVIDIA H200:

| Benchmark | Aceleracion | tau |
|---|---|---|
| GSM8K | 10,10x | 14,82 |
| MATH-500 | 8,84x | 14,82 |
| AIME25 | 9,50x | 14,82 |
| HumanEval | 14,32x | 14,82 |
| MBPP | 7,05x | 14,82 |
| BBH | 10,15x | 14,82 |
| MT-Bench | 5,60x | 14,82 |
| Media | 9,36x | 14,82 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval en precision, etc.) en la informacion disponible; las cifras anteriores miden exclusivamente aceleracion de inferencia, no precision del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo del drafter ocupa 1,6 GB y debe sumarse a la memoria necesaria para Ouro-2.6B (2,6 B de parametros) mas la cache KV.
- GPU recomendadas: los resultados se midieron en una NVIDIA H200; no se documentan pruebas en otras GPU.
- Cabe en GPU consumer: no disponible (no se especifica).
- Opciones de despliegue: Transformers mediante la libreria loopmax (loopmax-generate o la clase LoopMax), y SGLang 0.5.23 mediante scripts/serve_sglang.sh.
- Latencia y throughput: aceleracion media de 9,36x sobre decodificacion autoregresiva con tau de 14,82; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Aceleracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ouro-2.6B-LoopMax | Drafter especulativo para looped transformer | 805,3 M (propias) | no disponible | 9,36x media | Apache-2.0 | Hugging Face |
| Drafters especulativos genericos (p. ej. EAGLE, Medusa) | Drafter especulativo para transformers estandar | variable | no disponible | no disponible | variable | Hugging Face |
| Ouro-2.6B (modelo base) | Looped transformer | 2,6 B | no disponible | 1x (autoregresivo) | Apache-2.0 | Hugging Face |

No se dispone de datos publicados en la informacion proporcionada para comparar LoopMax con otros drafters especulativos sobre las mismas cargas de trabajo; la comparativa con EAGLE y Medusa se indica como no disponible.

## Limitaciones y advertencias

- El drafter solo funciona junto con Ouro-2.6B en la revision concreta contra la que fue entrenado (1ed04250da1a9936042725d302e81c8fa2ab5abd); usar otra revision puede degradar la aceptacion o romper la equivalencia.
- La equivalencia exacta con la salida del modelo base solo esta garantizada bajo decodificacion greedy; con muestreo no se documenta el comportamiento.
- Las aceleraciones reportadas se midieron en una unica NVIDIA H200 con Transformers; el rendimiento en otras GPU o backends puede diferir.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma especificas del drafter; hereda los del modelo base Ouro-2.6B, no detallados en la informacion disponible.
- No se especifican tipos de cuantizacion soportados ni longitud de contexto, lo que limita la planificacion de despliegues con requisitos de memoria ajustados.
- El repo tiene 0 descargas y 4 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de entrenamiento (Open-PerfectBlend) antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/haiquanlu/Ouro-2.6B-LoopMax
- Modelo base: https://huggingface.co/ByteDance/Ouro-2.6B
- Paper: https://arxiv.org/abs/2612.11533
- Codigo: https://github.com/haiquanlu/LoopMax
- Pagina del proyecto: https://haiquanlu.github.io/LoopMax/
- Coleccion de drafters: https://huggingface.co/collections/haiquanlu/loopmax
- Dataset de entrenamiento: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Receta de entrenamiento: https://github.com/haiquanlu/LoopMax/blob/main/configs/ouro-2.6b.yaml
