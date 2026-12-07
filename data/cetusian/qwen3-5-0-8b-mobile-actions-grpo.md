# cetusian/qwen3.5-0.8b-mobile-actions-grpo

## Resumen

mantix-0.8b es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario cetusian bajo el identificador cetusian/qwen3.5-0.8b-mobile-actions-grpo. Su proposito concreto es convertir peticiones en lenguaje natural procedentes de un telefono ("enciende la linterna y muestrame la biblioteca en el mapa") en llamadas a funciones exactas sobre un conjunto cerrado de siete herramientas moviles: linterna, ajustes de Wi-Fi, calendario, mapa, correo, contactos y alguna mas. Resuelve el problema clasico de los modelos pequenos en function calling: ejecutar solo la primera accion de una peticion compuesta o perder atributos del argumento.

El modelo se entrena con GRPO (Group Relative Policy Optimization) sobre el dataset google/mobile-actions, con 8.693 peticiones de entrenamiento y una particion de evaluacion de 961 peticiones retenidas. La receta es deliberadamente ligera: 20 pasos de GRPO, LoRA con rango 16, 32 peticiones por paso con 8 rollouts cada una, respuestas de hasta 256 tokens y modo de razonamiento desactivado. Todo el entrenamiento cupo en una sola GPU L40S en aproximadamente 60 minutos.

La relevancia actual esta en la viabilidad de ejecutar un modelo de 0,8 mil millones de parametros con capacidades de function calling fiable en el propio dispositivo, sin ida y vuelta al servidor. El salto declarado es de 74,2 % a 85,3 % de exact match sobre las 961 peticiones retenidas, con una comprobacion externa en transformers + peft que reporta 72,9 % a 89,6 % sobre las primeras 48 peticiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Qwen3.5 (frame DA-24): 24 capas en ritmo 3:1, 18 capas gated DeltaNet (memoria recurrente rapida) + 6 capas de atencion completa, ancho 1024 |
| Parametros totales | 0,8 mil millones (modelo base Qwen/Qwen3.5-0.8B); el adaptador LoRA anade un numero reducido de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (segun la model card); el resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en el formato que publique Qwen |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura hibrida con 24 capas organizadas en un ritmo 3:1: 18 capas gated DeltaNet, que actuan como memoria recurrente de ejecucion rapida, y 6 capas de atencion completa, que aportan la mirada profunda sobre el contexto. El ancho oculto es de 1024. Sobre esta base, el adaptador LoRA de rango 16 se entrena con GRPO, un algoritmo de aprendizaje por refuerzo que optimiza contra una recompensa verificable en lugar de contra pares de referencia supervisados.

La recompensa es la regla de exact match de Google: cada nombre de funcion y cada argumento, en orden, deben coincidir, o la recompensa es cero. No hay credito parcial. El entrenamiento usa 32 peticiones por paso con 8 rollouts cada una, respuestas de hasta 256 tokens y thinking desactivado, durante 20 pasos. El dataset google/mobile-actions (cc-by-4.0) aporta 8.693 peticiones de entrenamiento. La innovacion destacable no es arquitectonica sino de receta: el motor surogate (apache-2.0) permite colocalizar entrenador e inferencia en la misma GPU, de modo que el ciclo completo de GRPO se ejecuta en una sola tarjeta L40S en aproximadamente una hora. La model card reporta que un entrenamiento mas largo (paso 40) obtuvo 83,8 %, inferior al paso 20, lo que sugiere sobreentrenamiento sobre la recompensa estricta.

## Capacidades

- Generacion de llamadas a funciones (function calling) sobre un conjunto cerrado de siete herramientas moviles: linterna, ajustes de Wi-Fi, calendario, mapa, correo, contactos y otras.
- Resolucion de peticiones compuestas de multiples pasos: el modelo aprendio a ejecutar ambas mitades de "haz x y luego y", que es donde los modelos pequenos suelen detenerse tras la primera accion.
- Preservacion de atributos en los argumentos: incorpora modificadores como la ciudad ("The Wandering Page bookstore in Brooklyn") en lugar de descartarlos.
- Generacion de texto en ingles (unico idioma declarado en la model card).
- Integracion con la plantilla de chat de Qwen mediante el parametro tools= de apply_chat_template, con enable_thinking=False.
- Despliegue en dispositivo (on-device) por su tamano de 0,8 mil millones de parametros.
- No se declaran capacidades de vision, audio, agentes multi-turno generales ni razonamiento explicito con etiquetas think (de hecho, el entrenamiento usa thinking desactivado).

## Casos de uso

- Capa de comandos de voz en el dispositivo: la entrada de speech-to-text se convierte directamente en llamadas a funciones sin viaje al servidor; el tamano de 0,8 mil millones de parametros permite ejecutarlo en un telefono y la latencia no depende de la red.
- Domotica y app intents: el mismo esquema se reentrena sobre la lista de funciones propia del producto con unos miles de peticiones, gracias a la receta GRPO abierta y al kit publicado.
- Comandos compuestos que se completan: peticiones del tipo "enciende la linterna y muestrame la biblioteca en el mapa" se resuelven con ambas llamadas, lo que evita flujos de usuario a medias.
- Asistentes de mapas y navegacion: el modelo preserva la localidad en la consulta (por ejemplo, incluye "Brooklyn" en la busqueda del mapa), lo que mejora la precision de la geolocalizacion.
- Gestion de calendario y correo por voz: las peticiones de creacion de eventos o envio de mensajes se traducen en llamadas con argumentos exactos, sin necesidad de un LLM de mayor tamano.
- Ajustes del sistema por comando natural: activar o desactivar Wi-Fi, linterna u otros ajustes mediante lenguaje natural, con una tasa de acierto declarada del 85,3 % en exact match sobre el conjunto de evaluacion.
- Prototipado de function calling en entornos con recursos limitados: el kit de surogate permite reconstruir el entrenamiento en una sola GPU consumer o de gama profesional en aproximadamente una hora, util para equipos que quieran validar su propio conjunto de herramientas antes de escalar.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card. La metrica es exact match estricto sobre las 961 peticiones retenidas de google/mobile-actions, con decodificacion greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecucion.

| Modelo / paso | Exact match (961 retenidas) |
|---|---|
| Qwen3.5-0.8B base | 74,2 % |
| mantix-0.8b, paso 20 (publicado) | 85,3 % |
| mantix-0.8b, paso 40 (entrenamiento mas largo) | 83,8 % |

Comprobacion externa reportada en la model card: con transformers + peft sobre las primeras 48 peticiones retenidas, el modelo base obtiene 72,9 % y el adaptador 89,6 % (8 corregidas, 0 rotas). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0,8 mil millones de parametros, en bfloat16 el modelo base ocupa aproximadamente 1,6 GB de pesos, y en cuantizaciones de 8 o 4 bits baja a rangos de 0,8-0,4 GB, a lo que se suma la memoria de activaciones y cache KV.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA L40S; para inferencia basta una GPU consumer moderna, aunque no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU consumer: si, por el tamano de 0,8 mil millones de parametros; el modelo esta disenado explicitamente para ejecucion en dispositivo (on-device).
- Opciones de despliegue: transformers + peft (carga del adaptador sobre el base), y el motor surogate con `surogate serve Qwen/Qwen3.5-0.8B` cargando el adaptador en tiempo de ejecucion. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el entrenamiento completo (20 pasos de GRPO) tardo aproximadamente 60 minutos en una L40S, pero no se reportan cifras de inferencia.

## Comparativa con modelos similares

La model card incluye una flota de unidades del mismo autor sobre la misma base Qwen3.5-0.8B, lo que permite una comparacion directa de tareas y mejoras declaradas.

| Modelo | Parametros | Tarea | Antes → despues | Estado |
|---|---|---|---|---|
| mantix-0.8b (este) | 0,8 B | peticiones de telefono → llamadas a funciones | 74,2 % → 85,3 % exact match | activo |
| corvex-0.8b | 0,8 B | aritmetica de cuenta atras | 1 % → 69,5 % | activo |
| sentrikat-0.8b | 0,8 B | guardia de politica de contenido | 54,4 % → 78,1 % | activo |
| spinnex-0.8b | 0,8 B | documentos → JSON | 67,6 % → 87,8 % | activo |
| octorig-2b | 2 B | agente sobre servidor MCP | 48,4 % → 81,5 % | activo |
| sonorca-2b | 2 B | investigacion profunda offline | 26,0 % → 63,6 % F1 | activo |
| pocket-atlas-0.8b | 0,8 B | explicar cualquier cosa, offline | no disponible | el veterano |

Frente a modelos de proposito general de mayor tamano no se ofrecen comparaciones en la informacion disponible. La comparacion mas justa es contra el propio modelo base Qwen3.5-0.8B sin adaptador, que obtiene 74,2 % en la misma evaluacion.

## Limitaciones y advertencias

- Conjunto de herramientas cerrado: solo cubre las siete herramientas del dataset google/mobile-actions; una herramienta nueva requiere nuevas filas de entrenamiento.
- Fechas relativas: las fechas se interpretan respecto a la fecha que aparece en el system prompt del dataset, lo que puede producir errores fuera de ese contexto.
- Metrica estricta: el exact match considera incorrecto un argumento con una sola palabra de mas, de modo que la tasa real de utilidad percibida puede diferir del 85,3 % reportado.
- Una sola ejecucion y una sola semilla: no hay intervalos de confianza ni repeticiones que confirmen la estabilidad del resultado.
- El paso 40 obtuvo peor resultado que el paso 20 (83,8 % frente a 85,3 %), lo que indica que mas entrenamiento no mejora y puede sobreajustar a la recompensa.
- Idioma: solo se declara ingles; el comportamiento en castellano no esta documentado.
- Riesgo de alucinacion: no se reporta evaluacion especifica; al ser un modelo de 0,8 mil millones de parametros, la generacion fuera del dominio de function calling sera limitada.
- Licencia apache-2.0 en el adaptador, pero conviene verificar la licencia del modelo base Qwen3.5-0.8B para uso comercial en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El adaptador no incluye el modelo base; es necesario descargar Qwen/Qwen3.5-0.8B por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cetusian/qwen3.5-0.8b-mobile-actions-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/google/mobile-actions
- Motor surogate: https://github.com/invergent-ai/surogate
- Documentacion del kit de telefono: https://docs.surogate.ai/engine/examples/kits/phone/
- Perfil del autor: https://huggingface.co/cetusian
- Unidades relacionadas: https://huggingface.co/cetusian/pocket-atlas-0.8b, https://huggingface.co/cetusian/corvex-0.8b, https://huggingface.co/cetusian/sentrikat-0.8b, https://huggingface.co/cetusian/spinnex-0.8b, https://huggingface.co/cetusian/octorig-2b, https://huggingface.co/cetusian/sonorca-2b
