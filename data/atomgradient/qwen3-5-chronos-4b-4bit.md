# AtomGradient/Qwen3.5-Chronos-4B-4bit

## Resumen

Qwen3.5-Chronos-4B-4bit es una adaptacion cuantizada a 4 bits de los pesos de Qwen/Qwen3.5-4B, publicada por el usuario AtomGradient. El paquete no es un modelo entrenado desde cero, sino un empaquetado de inferencia orientado a ejecucion local en Apple Metal y CPU con extensiones SIMD, distribuido con el SDK `chronos-infer` en su version 0.6.16. Su proposito es ofrecer generacion de texto de un modelo de 4B de parametros en entornos on-device con huella de memoria reducida.

El repositorio ocupa 5,4 GB e incluye pesos en formato safetensors cuantizados a 4 bits, un manifiesto con tamanos y sumas SHA-256, y ficheros puente `.v9rk` para funciones opcionales de memoria de Chronos. La model card es muy escueta: no documenta composicion del dataset, proceso de entrenamiento, idiomas soportados ni licencia, y la informacion disponible no permite verificar el rendimiento del modelo.

Es relevante ahora porque ilustra una tendencia practica: la redistribucion de modelos base populares en formatos cuantizados y empaquetados para backends concretos (en este caso Apple Silicon), con el objetivo de simplificar el despliegue local sin depender de infraestructura cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de Qwen/Qwen3.5-4B; no se detalla en la model card) |
| Parametros totales | no disponible (el nombre del repo indica 4B, dato no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (safetensors 4-bit) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (4-bit), con ficheros puente `.v9rk` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni el proceso de entrenamiento. Lo unico documentado es que el paquete adapta los pesos de Qwen/Qwen3.5-4B para un backend concreto: Apple Metal y CPU SIMD, mediante el runtime `chronos-infer==0.6.16`. No se indica numero de tokens de entrenamiento, composicion del dataset, ni si hubo fases de RLHF o DPO.

La innovacion tecnica del paquete es de despliegue, no de modelado: la cuantizacion a 4 bits en safetensors, el manifiesto con checksums SHA-256 para verificar la integridad de los ficheros y los ficheros puente `.v9rk` que habilitan funciones opcionales de memoria de Chronos. La API de inferencia expone un parametro `disable_thinking` en `LLMSession.open`, lo que sugiere que el modelo base dispone de un modo de razonamiento con etiquetas think, aunque la model card no lo detalla.

## Capacidades

- Generacion de texto en local mediante el SDK `chronos-infer` (metodo `generate` con control de `max_new_tokens`).
- Formateo de prompts mediante `format_capsule_prompt`, con soporte de instrucciones de sistema opcionales.
- Modo de razonamiento desactivable mediante el parametro `disable_thinking` en la apertura de sesion.
- Ejecucion en Apple Metal y CPU con extensiones SIMD.
- Funciones opcionales de memoria de Chronos a traves de los ficheros puente `.v9rk`.
- Soporte de tool calling, agentes, vision, audio y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes locales en Mac con Apple Silicon: el paquete esta pensado para ejecutarse sobre Metal y CPU SIMD, de modo que un equipo de sobremesa o portatil puede servir un modelo de 4B sin GPU dedicada ni conexion a la nube, usando `chronos-infer` como runtime.
- Prototipado de aplicaciones de texto en Python: la API `LLMSession` permite abrir el modelo desde una carpeta local, formatear el prompt y generar respuestas con un limite de tokens, lo que simplifica la integracion en scripts y notebooks de investigacion.
- Evaluacion de estrategias de cuantizacion: al ser una adaptacion 4-bit de un modelo base conocido, sirve para comparar calidad y velocidad frente a los pesos originales en el mismo hardware.
- Despliegue en entornos con conectividad limitada: al descargarse el repositorio completo con `hf download` y conservar el layout de carpetas, el modelo puede operar completamente offline una vez descargado.
- Verificacion de integridad en pipelines de distribucion: el manifiesto con tamanos y SHA-256 permite comprobar que los ficheros de pesos no se han corrompido durante la descarga o el empaquetado.
- Experimentacion con memoria persistente: los ficheros `.v9rk` habilitan funciones opcionales de memoria de Chronos, utiles para prototipos de conversaciones con estado entre sesiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 5,4 GB, que incluye pesos safetensors 4-bit, manifiesto y ficheros `.v9rk`. La VRAM o memoria unificada necesaria para inferencia no esta documentada; el dato de parametros del recuento no esta verificado y no debe usarse para estimar el consumo.
- Backends soportados: Apple Metal y CPU con extensiones SIMD.
- GPU recomendadas: no disponible. El paquete esta orientado a hardware Apple; no se mencionan GPU NVIDIA ni AMD.
- Opciones de despliegue: SDK `chronos-infer==0.6.16` (instalacion via pip) y descarga con `hf download`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-Chronos-4B-4bit | no disponible (nombre sugiere 4B) | no disponible | 4-bit safetensors | no disponible | Hugging Face, runtime `chronos-infer` |
| Qwen/Qwen3.5-4B | no disponible en esta ficha | no disponible | pesos originales | no disponible en esta ficha | Hugging Face (modelo base referenciado) |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card no documenta la licencia del paquete ni la del modelo base; antes de un uso comercial es imprescindible consultar `NOTICE.md` y la licencia de Qwen/Qwen3.5-4B.
- No se especifican los idiomas soportados; el comportamiento multilingue no puede asumirse.
- No hay datos de benchmarks, por lo que no se puede cuantificar la perdida de calidad introducida por la cuantizacion a 4 bits.
- El paquete depende de un runtime concreto (`chronos-infer==0.6.16`) y de backends Apple Metal / CPU SIMD; no hay evidencia de portabilidad a otros entornos.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni el consumo de memoria.
- El repositorio tiene 17 descargas y 0 likes, por lo que no existe validacion comunitaria significativa.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-4B-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Aviso de atribucion de pesos: NOTICE.md dentro del repositorio
