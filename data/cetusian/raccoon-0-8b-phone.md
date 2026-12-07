# cetusian/raccoon-0.8b-phone

## Resumen

mantix-0.8b es un adaptador LoRA de PEFT entrenado sobre el modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario cetusian bajo licencia Apache 2.0. Su proposito concreto es convertir peticiones en lenguaje natural de un usuario de movil en llamadas a funciones (function calling) exactas sobre un conjunto cerrado de siete herramientas: linterna, ajustes de Wi-Fi, calendario, mapas, correo, contactos y otras. El modelo esta pensado para ejecutarse en dispositivo (on-device), sin necesidad de una ida y vuelta al servidor.

El entrenamiento se realizo con GRPO (Group Relative Policy Optimization) sobre el dataset google/mobile-actions, que contiene 8.693 peticiones de entrenamiento. Segun la model card, se dieron 20 pasos de GRPO en una unica GPU L40S durante aproximadamente 60 minutos, con LoRA de rango 16, 32 peticiones por paso y 8 rollouts por peticion. El objetivo era corregir el fallo principal del modelo base: cuando una peticion pedia dos acciones, el modelo base solo ejecutaba una.

La relevancia de este modelo esta en su tamano (0,8 mil millones de parametros) y su enfoque en una tarea acotada de agente movil. El autor declara una mejora de exact match del 74,2% al 85,3% sobre las 961 peticiones del split de evaluacion, lo que lo convierte en un candidato para capas de comandos por voz o intents de aplicaciones en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 hybrid: 24 capas en ritmo 3:1 (18 gated DeltaNet + 6 full attention), ancho 1024 |
| Parametros totales | 0,8 mil millones (modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen3.5) |
| Idiomas soportados | ingles (en) segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); modelo base en safetensors |
| Libreria | peft |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Dataset de entrenamiento | google/mobile-actions (CC-BY-4.0), 8.693 peticiones |
| Metodo de entrenamiento | GRPO con LoRA r16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-0.8B, una arquitectura hibrida que combina 18 capas de gated DeltaNet (memoria recurrente rapida) con 6 capas de atencion completa, en un ritmo 3:1 y con ancho de 1024. Esta mezcla busca reducir el coste computacional de la atencion en contextos largos manteniendo capacidad de recuperacion de informacion. El adaptador LoRA tiene rango 16 y se entrena con GRPO, un algoritmo de aprendizaje por refuerzo que optimiza directamente una recompensa definida por el autor.

La recompensa utilizada es la regla de exact match de Google: cada nombre de funcion y cada argumento deben coincidir en orden, o la recompensa es cero. El entrenamiento duro 20 pasos con 32 peticiones por paso y 8 rollouts por peticion, con respuestas de hasta 256 tokens y el modo de razonamiento (thinking) desactivado. El autor senala que un entrenamiento mas largo (40 pasos) obtuvo peor resultado (83,8%), por lo que recomienda quedarse en el paso 20. Todo el kit de entrenamiento (configuraciones, entorno, recompensa y guia) esta publicado en la documentacion del motor surogate.

## Capacidades

- Generacion de llamadas a funciones (function calling) para un conjunto cerrado de siete herramientas de movil: linterna, ajustes de Wi-Fi, calendario, mapas, correo, contactos y otras.
- Resolucion de peticiones multi-accion: el modelo aprendio a completar ambas mitades de comandos del tipo "haz x y luego y", que es donde el modelo base fallaba.
- Extraccion de entidades y argumentos a partir de lenguaje natural, incluyendo localizaciones y nombres propios dentro de la peticion.
- Integracion con el formato de chat de Qwen mediante `apply_chat_template` con el parametro `tools=`.
- Modo de razonamiento desactivado por defecto (`enable_thinking=False`), lo que reduce latencia en inferencia.
- Capacidad multilingue limitada: la model card solo declara ingles.
- No se declaran capacidades de vision, audio, codigo general ni matematicas fuera del ambito de la tarea.

## Casos de uso

- Capa de comandos por voz en dispositivo: el modelo recibe la transcripcion de voz a texto y devuelve las llamadas a funciones sin necesidad de un servidor intermedio, gracias a su tamano de 0,8B y a la posibilidad de ejecutarse con el motor surogate o con transformers + peft.
- Intents de aplicaciones moviles: se puede reentrenar el adaptador sobre la lista de funciones propia de una aplicacion y unos miles de peticiones, siguiendo el kit publicado por el autor, para obtener un clasificador de intenciones con salida estructurada.
- Domotica y control de dispositivos: el mismo esquema de function calling se puede adaptar a herramientas de hogar conectado (luces, termostatos, rutinas) sustituyendo el conjunto de funciones y el dataset.
- Asistentes multi-paso en apps de mapas y calendario: el modelo resuelve peticiones que combinan dos acciones, como activar la linterna y mostrar una ubicacion en el mapa, lo que permite flujos de agente sencillos sin orquestador externo.
- Prototipado rapido de agentes de bajo coste: al ser un adaptador LoRA sobre un base pequeno, permite iterar sobre la recompensa y el dataset con un solo GPU (el autor uso una L40S durante una hora).
- Evaluacion de pipelines de function calling: sirve como referencia para medir la calidad de exact match en tareas de llamadas a funciones con argumentos estrictos, ya que el autor publica el split de evaluacion y las metricas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Modelo | Dataset | Metrica | Resultado |
|---|---|---|---|
| Qwen3.5-0.8B (base) | google/mobile-actions eval (961 peticiones) | exact match | 74,2% |
| mantix-0.8b (paso 20) | google/mobile-actions eval (961 peticiones) | exact match | 85,3% |
| mantix-0.8b (paso 40) | google/mobile-actions eval (961 peticiones) | exact match | 83,8% |
| Qwen3.5-0.8B (base), comprobacion externa | primeras 48 peticiones held-out | exact match | 72,9% |
| mantix-0.8b, comprobacion externa | primeras 48 peticiones held-out | exact match | 89,6% |

La comprobacion externa se realizo con transformers + peft estandar. El autor indica que se corrigieron 8 casos y no se rompio ninguno. La decodificacion fue greedy, con el mismo prompt y presupuesto que en entrenamiento, y una sola ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo base (0,8B) se puede inferir en GPUs de consumo, pero el autor no publica cifras.
- GPU recomendadas: el autor entreno en una NVIDIA L40S; para inferencia no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 0,8B, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: transformers + peft (ejemplo en la model card), o `surogate serve Qwen/Qwen3.5-0.8B` con el adaptador cargado en tiempo de ejecucion. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

El autor publica una flota de adaptadores sobre el mismo modelo base, lo que permite comparar dentro de la misma familia:

| Modelo | Unidad | Tarea | Antes → despues | Estado |
|---|---|---|---|---|
| pocket-atlas-0.8b | ct-00 | explicar cualquier cosa offline | no disponible | el mayor |
| corvex-0.8b | ct-08 | aritmetica de cuenta atras | 1% → 69,5% | activo |
| mantix-0.8b | ct-08 | peticiones de movil → function calls | 74,2% → 85,3% | activo |
| sentrikat-0.8b | ct-08 | guardia de politica de contenido | 54,4% → 78,1% | activo |
| spinnex-0.8b | ct-08 | documentos → json | 67,6% → 87,8% | activo |
| octorig-2b | ct-20 | agente sobre servidor MCP | 48,4% → 81,5% | activo |
| sonorca-2b | ct-20 | investigacion profunda offline | 26,0% → 63,6% F1 | activo |

No se dispone de comparaciones con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El conjunto de herramientas esta limitado a las siete del dataset google/mobile-actions; anyadir una herramienta nueva requiere nuevas filas de entrenamiento.
- Las fechas se interpretan de forma relativa a la fecha incluida en el system prompt del dataset, lo que puede producir errores fuera de ese contexto.
- La metrica de exact match es estricta: una palabra extra en un argumento cuenta como fallo, por lo que el rendimiento en produccion puede ser inferior al reportado si el formato de salida no se controla.
- Los resultados provienen de una sola ejecucion y una sola semilla; no hay validacion cruzada.
- El modelo solo declara soporte de ingles.
- Riesgo de alucinacion en argumentos no presentes en la peticion, especialmente en nombres propios o localizaciones.
- El autor no documenta sesgos especificos; al ser un adaptador sobre Qwen3.5-0.8B, hereda los sesgos del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el dataset google/mobile-actions es CC-BY-4.0 y conviene revisar sus terminos para usos derivados.
- El modo de razonamiento debe permanecer desactivado (`enable_thinking=False`) para reproducir los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cetusian/raccoon-0.8b-phone
- Model card de referencia citada: https://huggingface.co/cetusian/mantix-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/google/mobile-actions
- Motor surogate: https://github.com/invergent-ai/surogate
- Documentacion del kit de entrenamiento: https://docs.surogate.ai/engine/examples/kits/phone/
- Perfil del autor: https://huggingface.co/cetusian
- Adaptadores relacionados: https://huggingface.co/cetusian/pocket-atlas-0.8b, https://huggingface.co/cetusian/corvex-0.8b, https://huggingface.co/cetusian/sentrikat-0.8b, https://huggingface.co/cetusian/spinnex-0.8b, https://huggingface.co/cetusian/octorig-2b, https://huggingface.co/cetusian/sonorca-2b
