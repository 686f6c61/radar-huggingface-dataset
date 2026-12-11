# binga/qwen3-4b-cyber-auth-rl

## Resumen

Qwen3-4B cyber-auth RL es un adaptador LoRA sobre el modelo Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario binga en Hugging Face. Su proposito es muy concreto: dado un documento de politica de autorizacion escrito en OpenFGA o Cedar y una peticion de acceso, el modelo debe razonar sobre las reglas y responder con un veredicto binario, ALLOW o BLOCK. Es, por tanto, un modelo especializado en tareas de autorizacion (authorization) dentro del ambito de la ciberseguridad, no un modelo de proposito general.

El adaptador se entreno con GRPO online (un algoritmo de aprendizaje por refuerzo con verificacion de recompensa, RLVR) mediante la herramienta Halo 1.3.0, para la competicion White Circle Halo. El checkpoint publicado corresponde al paso 40 de entrenamiento. Sobre el modelo base Qwen3-4B-Instruct-2507, de 4.000 millones de parametros y licencia Apache-2.0, el adaptador anade un ajuste fino de bajo rango (LoRA r32) que mejora ligeramente la precision en la tarea de autorizacion respecto al modelo base cuando se le pide razonar antes de responder.

La relevancia de esta ficha es acotada: se trata de un experimento de investigacion con un conjunto de evaluacion pequeno (1.375 elementos de test) y una mejora sobre el modelo base que el propio autor califica de no significativa estadisticamente. Resulta util como referencia para quienes trabajen en verificacion de politicas de autorizacion con modelos de lenguaje o en tecnicas de RLVR, pero no como un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (r32, alpha 64, modulos q/k/v/o) |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Instruct-2507); el adaptador LoRA anade un numero no especificado de parametros entrenables |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos safetensors del adaptador; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen/Qwen3-4B-Instruct-2507 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros. El ajuste consiste en un LoRA de rango 32 y alpha 64 sobre las proyecciones q, k, v y o. El entrenamiento se realizo con GRPO online a traves de Halo 1.3.0 (`grpo/online.py`), con una funcion de recompensa binaria: se otorga 1 si el contenido del ultimo bloque `\boxed{}` coincide con la etiqueta del motor de autorizacion y 0 en caso contrario. Se usaron 8 respuestas por prompt y 64 respuestas por paso, con un maximo de 4.096 tokens por respuesta, learning rate 2e-5 y 40 pasos en total. El entrenamiento se ejecuto en 2 GPU H100 sobre Modal (entrenador mas servidor de rollout vLLM de Halo), con unos 2,5 minutos por paso.

Los datos de entrenamiento son 2.506 prompts con etiquetas de motor, balanceados 50/50 entre ALLOW y BLOCK, procedentes de las filas de veredicto de `train/sft_balanced_v9` del dataset adityakm24/cyber-auth-halo-dataset, y publicados en la carpeta `rl/` de binga/cyber-auth-qwen3-4b-train. La evaluacion se hizo sobre Egbertjing/authorizationpairs, con comprobacion de fuga: no se encontraron identificadores ni entradas de evaluacion en los prompts de entrenamiento. No se mencionan datos sobre volumen total de tokens, composicion completa del dataset ni tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Razonamiento sobre politicas de autorizacion: lee documentos OpenFGA o Cedar junto con una peticion de acceso y emite un veredicto ALLOW o BLOCK.
- Generacion de texto conversacional (pipeline text-generation), heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento en cadena antes de responder, con respuesta final en formato de caja (`\boxed{}`), que es el formato con el que se entreno y evaluo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Verificacion de politicas de autorizacion en pipelines de CI/CD: el adaptador puede integrarse como paso de validacion que, dado un cambio en una politica OpenFGA o Cedar y una peticion de ejemplo, comprueba si el veredicto esperado (ALLOW o BLOCK) se mantiene, ayudando a detectar regresiones en la configuracion de permisos.
- Asistencia a equipos de seguridad en la revision de politicas: dado un documento de politica y una peticion concreta, el modelo razona sobre las reglas y propone un veredicto que el revisor humano puede contrastar, reduciendo el tiempo de analisis manual.
- Generacion de casos de prueba para motores de autorizacion: a partir de politicas existentes, el modelo puede ayudar a razonar sobre que peticiones deberian permitirse o bloquearse, sirviendo de base para construir baterias de tests.
- Formacion y evaluacion de analistas: como herramienta didactica que explica el razonamiento detras de un veredicto de autorizacion, util para entrenar a personal en la lectura de politicas OpenFGA y Cedar.
- Investigacion en RLVR y verificacion de recompensa: el adaptador y su codigo de reproduccion (en el dataset binga/cyber-auth-qwen3-4b-train) sirven como ejemplo practico de entrenamiento GRPO con recompensa binaria verificable sobre tareas de autorizacion.
- Clasificacion binaria de peticiones de acceso en entornos controlados: con el prompt de razonamiento y respuesta en caja, el modelo puede emplearse como clasificador ALLOW/BLOCK en un prototipo, siempre con supervision humana y validacion previa en el dominio concreto de despliegue.
- Comparacion de estrategias de prompting: al existir resultados con respuesta directa y con razonamiento, el modelo es util para estudiar el impacto del razonamiento explicito (cadena de pensamiento) en tareas de verificacion de politicas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto AuthorizationPairs (1.794 elementos: dev 419, test 1.375), decodificacion greedy, una respuesta por elemento:

| Modelo | Prompt | Global | Dev | Test |
|---|---|---|---|---|
| Base | respuesta directa | 68,6% | 68,3% | 68,7% |
| Base | razonamiento, respuesta en caja | 79,4% | 83,8% | 78,0% |
| RL paso 20 | razonamiento, respuesta en caja | 79,8% | 84,0% | 78,5% |
| Este adaptador (paso 40) | razonamiento, respuesta en caja | 80,4% | 85,7% | 78,8% |

El autor senala que el prompt de razonamiento aporta la mayor parte de la mejora (+10,8 puntos) y que el RL anade +1,0 punto adicional, mejora que aun no es estadisticamente significativa (prueba pareada: 121 corregidos, 103 empeorados, z = 1,2), aunque crece del paso 20 al paso 40. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3-4B-Instruct-2507. En precision completa (fp16/bf16) se estiman en torno a 8-9 GB para los pesos, mas el coste de la cache KV segun contexto; con cuantizacion de 4 bits (GGUF Q4) podria reducirse a unos 2,5-3 GB, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: el entrenamiento se realizo en 2 GPU H100. Para inferencia, una GPU con al menos 12-16 GB de VRAM (por ejemplo RTX 4080, RTX 4090, A10, L4) deberia bastar en fp16 con contexto moderado.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 12 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) usando cuantizacion, aunque no se aportan mediciones concretas.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base Qwen/Qwen3-4B-Instruct-2507 junto con el adaptador (por ejemplo con la libreria peft de Hugging Face). Para servir en produccion se puede combinar con vLLM (usado por Halo para el rollout), TGI o llama.cpp/Ollama tras fusionar o convertir los pesos, aunque no se documentan procedimientos especificos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en AuthorizationPairs (global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-4B cyber-auth RL, paso 40) | 4.000 M (base) + LoRA | no disponible | 80,4% | Apache-2.0 | Hugging Face (binga) |
| Qwen3-4B-Instruct-2507 (base, con prompt de razonamiento) | 4.000 M | no disponible | 79,4% | Apache-2.0 | Hugging Face (Qwen) |
| Qwen3-4B cyber-auth SFT (binga/qwen3-4b-cyber-auth-sft) | 4.000 M (base) + LoRA | no disponible | no disponible en la informacion proporcionada | no disponible | Hugging Face (binga) |
| RL paso 20 (checkpoint intermedio del mismo entrenamiento) | 4.000 M (base) + LoRA | no disponible | 79,8% | Apache-2.0 | Hugging Face (binga) |

No se dispone de comparaciones con otros modelos especializados en autorizacion o verificacion de politicas en la informacion proporcionada.

## Limitaciones y advertencias

- Mejora marginal y no significativa: el autor reconoce que la ganancia del RL sobre el modelo base con prompt de razonamiento (+1,0 punto) no es estadisticamente significativa (z = 1,2), por lo que el adaptador no puede presentarse como una mejora solida.
- Conjunto de evaluacion pequeno: la evaluacion se apoya en 1.375 elementos de test de un unico dataset (AuthorizationPairs), lo que limita la generalizacion de los resultados.
- Dominio muy restringido: el modelo solo se ha entrenado para emitir ALLOW o BLOCK sobre politicas OpenFGA y Cedar; fuera de ese formato o de esa tarea su comportamiento no esta validado.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede razonar de forma incorrecta sobre reglas de politica y emitir un veredicto equivocado con aparente seguridad; no debe usarse como unico mecanismo de decision en sistemas de control de acceso.
- Idiomas: no se especifican los idiomas soportados; el entrenamiento y la evaluacion parecen centrados en ingles, por lo que el rendimiento en castellano u otros idiomas no esta verificado.
- Formato de respuesta: el entrenamiento y la evaluacion dependen de que la respuesta final vaya en un bloque `\boxed{}`; otros formatos de salida pueden degradar el rendimiento.
- Licencia: Apache-2.0, igual que el modelo base, lo que permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.
- Madurez: se trata de un experimento de competicion (White Circle Halo) con 0 descargas y 0 me gusta en el momento de la consulta, sin senales de adopcion ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/binga/qwen3-4b-cyber-auth-rl
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Copia del modelo base por el autor: https://huggingface.co/binga/Qwen3-4B-Instruct-2507
- Adaptador SFT alternativo: https://huggingface.co/binga/qwen3-4b-cyber-auth-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/binga/cyber-auth-qwen3-4b-train
- Dataset de origen: https://huggingface.co/datasets/adityakm24/cyber-auth-halo-dataset
- Dataset de evaluacion: https://huggingface.co/datasets/Egbertjing/authorizationpairs
- Registro de evaluaciones: https://huggingface.co/datasets/binga/cyber-auth-qwen3-4b-eval-runs
