# BlackwellBoy/Qwen4-35B-A3B-Mix-DFlash2

## Resumen

Qwen4-35B-A3B-Mix-DFlash2 es un modelo borrador (*drafter*) para decodificacion especulativa, disenado para acelerar la inferencia de un modelo principal Qwen4-35B-A3B. Lo publica el usuario de Hugging Face BlackwellBoy y no es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo grande verifica, de modo que la generacion completa resulte mas rapida sin alterar la salida final.

Tecnicamente es un *merge* por promedio aritmetico de pesos (50/50, sin entrenamiento adicional) de dos drafters ya existentes: BlackwellBoy/Qwen4-35B-A3B-BE-DFlash2 y dari-ai/Qwen4-35B-A3B-DFlash2-Agent, ambos ajustados a partir de RadixArk/Qwen4-35B-A3B-Dflash2. El repositorio ocupa 0,8 GB y contiene 395.158.784 parametros, coherente con un modelo auxiliar pequeno frente a los 35B del modelo objetivo.

Su relevancia es practica: la decodificacion especulativa es una de las tecnicas mas extendidas para reducir la latencia de modelos grandes, y este drafter esta pensado para el stack qwengine y el perfil de codificacion de Optimus Crime sobre una RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (drafter DFlash2 para decodificacion especulativa) |
| Parametros totales | 395.158.784 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un drafter DFlash2, una arquitectura auxiliar cuyo proposito es predecir varios tokens futuros que el modelo principal valida en paralelo dentro de un esquema de decodificacion especulativa. No se dispone de detalles sobre el numero de capas, dimensiones ocultas ni mecanismo de atencion en la informacion proporcionada.

No ha habido entrenamiento para producir este checkpoint: los pesos son el promedio aritmetico al 50 % de dos drafters derivados, a su vez, de RadixArk/Qwen4-35B-A3B-Dflash2. El autor indica explicitamente que el unico cambio aplicado a los pesos es esa media. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Prediccion de tokens candidatos para decodificacion especulativa junto a un modelo principal Qwen4-35B-A3B.
- No genera texto de forma autonoma: el autor advierte que "no puede escribir por si solo".
- No se documentan capacidades de razonamiento, codigo, matematicas, vision ni tool calling, al ser un modelo auxiliar.
- No se documenta soporte multilingue ni modo *thinking*.
- Integracion prevista con el motor qwengine y con el perfil de codificacion de Optimus Crime.

## Casos de uso

- Aceleracion de inferencia de Qwen4-35B-A3B: el drafter propone secuencias de tokens que el modelo principal verifica en una sola pasada, reduciendo el numero de pasos de decodificacion necesarios y, con ello, la latencia por token.
- Despliegue del perfil de codificacion de Optimus Crime: el script de instalacion descarga este modelo y configura el entorno completo sobre una RTX 5090, por lo que sirve como pieza por defecto de ese stack.
- Servidores de generacion de codigo en produccion: al combinarse con el modelo principal reduce el tiempo de respuesta en tareas de autocompletado y generacion de codigo, donde la latencia percibida es critica.
- Ajuste fino de la velocidad de un endpoint existente: al ser un merge de dos drafters con sesgos distintos (uno orientado a agentes), permite comparar el rendimiento del promedio frente a cada componente sin reentrenar nada.
- Evaluacion comparativa de drafters: sirve como punto de referencia intermedio entre los dos modelos base para medir tasas de aceptacion de tokens especulativos.
- Investigacion sobre merging de pesos en modelos auxiliares: al ser un promedio puro sin entrenamiento, es un caso de estudio limpio del efecto del *model soup* en drafters de decodificacion especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a la seccion del README de Optimus Crime para ver las velocidades medidas del conjunto completo y los casos en los que resulta mas lento, pero no se incluyen cifras en la model card.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 0,8 GB en safetensors, por lo que la inferencia del drafter requiere del orden de 1 GB o menos, dependiendo de la cuantizacion.
- GPU recomendadas: el autor ha probado el conjunto sobre una RTX 5090; al ser un modelo auxiliar pequeno, cabe en practicamente cualquier GPU consumer moderna.
- Cabe en GPU consumer: si, incluida la propia RTX 5090 y tarjetas de gama media, aunque el requisito dominante es el del modelo principal Qwen4-35B-A3B.
- Opciones de despliegue: el autor solo ha probado qwengine junto con los pesos de Optimus Crime; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor remite a las mediciones del repositorio Optimus Crime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Mix-DFlash2 | 395.158.784 | no disponible | apache-2.0 | Merge 50/50 de dos drafters, sin entrenamiento |
| BlackwellBoy/Qwen4-35B-A3B-BE-DFlash2 | no disponible | no disponible | apache-2.0 | Componente del merge |
| dari-ai/Qwen4-35B-A3B-DFlash2-Agent | no disponible | no disponible | apache-2.0 | Componente del merge, orientado a agentes |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | apache-2.0 | Modelo origen del que derivan ambos drafters |

## Limitaciones y advertencias

- No es un modelo autonomo: sin un modelo principal Qwen4-35B-A3B que verifique sus propuestas no produce salida util.
- Solo se ha probado con qwengine y con los pesos de Optimus Crime; el comportamiento con otros motores de inferencia no esta validado.
- Al ser un promedio de pesos sin entrenamiento, no hay garantia de que la tasa de aceptacion sea superior a la de cualquiera de sus dos componentes por separado.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos; estos dependen en ultima instancia del modelo principal.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base en la cadena de derivacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del rendimiento declarado.
- No se dispone de informacion sobre cuantizaciones compatibles ni sobre el impacto del drafter en la calidad de la salida final.

## Enlaces

- Hugging Face: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-Mix-DFlash2
- Componente 1: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE-DFlash2
- Componente 2: https://huggingface.co/dari-ai/Qwen4-35B-A3B-DFlash2-Agent
- Modelo origen: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Optimus Crime: https://github.com/Blackwellboy/qwen4-optimus-crime
- Perfil de codificacion y mediciones: https://github.com/Blackwellboy/qwen4-optimus-crime#the-coding-profile-optional
