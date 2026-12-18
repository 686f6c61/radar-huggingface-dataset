# FoxlightAI/qwen4-35b-a3b-mtp

## Resumen

FoxlightAI/qwen4-35b-a3b-mtp es un artefacto auxiliar de decodificacion especulativa (MTP sidecar) derivado de Qwen/Qwen4-35B-A3B. No es un modelo independiente: contiene unicamente las cabezas de prediccion multi-token (multi-token-prediction, MTP) que el runtime Skulk carga junto al modelo objetivo para acelerar la inferencia mediante decodificacion especulativa. El autor es FoxlightAI, que lo publica a traves de su herramienta skulk-weights-publisher 0.1.0.

El repositorio ocupa 1,7 GB y almacena las cabezas en precision completa (bf16, sin cuantizar), una decision deliberada porque la precision del drafter determina la tasa de aceptacion de los tokens propuestos. Al estar separado del modelo base, un unico sidecar sirve para todas las cuantizaciones del objetivo Qwen/Qwen4-35B-A3B, lo que simplifica el despliegue en pipelines con distintas configuraciones de precision.

Su relevancia es operativa: permite reducir la latencia de generacion del modelo base sin modificar sus pesos ni reentrenar, siempre que se use el runtime Skulk. No aporta capacidades nuevas de generacion, razonamiento o vision por si mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de prediccion multi-token (MTP) para decodificacion especulativa; arquitectura interna del modelo base no disponible |
| Parametros totales | No disponible (el repo ocupa 1,7 GB en bf16; el desglose de parametros de las cabezas no se publica) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen4-35B-A3B, cuyo valor no se indica en la informacion proporcionada) |
| Tipos de cuantizacion | No aplica al sidecar: se distribuye en bf16 sin cuantizar; sirve para todas las cuantizaciones del modelo objetivo |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 (heredada sin cambios del modelo base) |
| Formato de pesos | safetensors (archivo mtp.safetensors) |

## Arquitectura y entrenamiento

El artefacto es un sidecar de decodificacion especulativa: un conjunto de cabezas MTP extraidas del modelo Qwen/Qwen4-35B-A3B (revision c93e56b88723044caa5fb44d752795e41f7a0cc8) mediante skulk-weights-publisher 0.1.0. Durante la inferencia, el runtime Skulk carga estas cabezas junto al modelo objetivo y las usa como drafter: proponen varios tokens candidatos por paso y el modelo base los verifica en paralelo, aceptando los que coinciden con su distribucion. El resultado es una reduccion de la latencia por token sin alterar la salida del modelo objetivo.

No se dispone de informacion sobre el proceso de entrenamiento de las cabezas (datos, numero de tokens, objetivo de entrenamiento) ni sobre innovaciones adicionales mas alla del propio mecanismo MTP. El sidecar se mantiene en bf16 sin cuantizar porque, segun la model card, la precision del drafter condiciona la tasa de aceptacion; por eso se publica un sidecar por modelo base en lugar de uno por cuantizacion.

## Capacidades

- No genera texto por si mismo: es un componente auxiliar que acelera la decodificacion del modelo Qwen/Qwen4-35B-A3B.
- Decodificacion especulativa multi-token: propone varios tokens por paso para que el modelo objetivo los verifique.
- Compatibilidad con todas las cuantizaciones del modelo objetivo, al estar separado de sus pesos.
- Integracion con el runtime Skulk: se descarga automaticamente desde el catalogo de Skulk Weights Publisher mediante el shard downloader.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues propias; todas ellas dependen exclusivamente del modelo base.
- No incluye modo de razonamiento ni etiquetas think propias.

## Casos de uso

- Servicio de inferencia de baja latencia con Qwen/Qwen4-35B-A3B: cargar el sidecar en Skulk junto al modelo objetivo para reducir el tiempo por token en cargas interactivas, donde la latencia percibida es critica.
- Despliegue multi-cuantizacion: mantener un unico sidecar en el registro de artefactos y reutilizarlo con las distintas versiones cuantizadas del modelo base (por ejemplo, bf16, fp8 o int4), evitando duplicar artefactos por configuracion.
- Generacion de codigo en produccion: acelerar la salida de un asistente de codigo basado en Qwen4-35B-A3B, donde las respuestas largas y estructuradas se benefician de la decodificacion especulativa.
- Chatbots multi-turno: reducir la latencia en conversaciones con historial largo, siempre que el modelo base este desplegado en Skulk con este sidecar.
- Evaluacion comparativa de runtimes: medir la ganancia de throughput de la decodificacion especulativa frente a la decodificacion autoregresiva estandar en el mismo hardware.
- Pipelines de generacion por lotes: aumentar el numero de tokens por segundo en tareas de resumen o extraccion de informacion, donde el coste por token es el factor dominante.
- Integracion en el catalogo Skulk: usar el shard downloader para aprovisionar automaticamente el sidecar en entornos de despliegue reproducibles, fijando la revision del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de aceptacion del drafter, ganancias de throughput ni comparativas con otros metodos de decodificacion especulativa.

## Requisitos de hardware

- VRAM adicional: el sidecar ocupa 1,7 GB en disco en bf16; la VRAM necesaria para cargarlo es del mismo orden, sumada a la del modelo objetivo Qwen/Qwen4-35B-A3B.
- GPU recomendadas: no disponibles en la informacion proporcionada; dependen del modelo base y de su cuantizacion.
- GPU de consumo: no se puede determinar si cabe en GPU de consumo sin conocer el requisito de VRAM del modelo base.
- Opciones de despliegue: runtime Skulk (unico soportado segun la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la ganancia depende de la tasa de aceptacion del drafter y del hardware.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros sidecars MTP ni de metodos alternativos de decodificacion especulativa (por ejemplo, drafters independientes o decodificacion especulativa con n-gramas) para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo independiente: no puede cargarse ni ejecutarse por si solo; requiere Qwen/Qwen4-35B-A3B y el runtime Skulk.
- Dependencia de runtime: la model card solo menciona Skulk como consumidor; no se documenta compatibilidad con otros motores de inferencia.
- Revision fijada: el sidecar se extrajo de una revision concreta del modelo base (c93e56b88723044caa5fb44d752795e41f7a0cc8); cambios posteriores en el modelo objetivo podrian afectar a la tasa de aceptacion.
- Sin datos de rendimiento: no hay tasas de aceptacion ni ganancias de latencia publicadas, por lo que el beneficio real debe medirse en el entorno de despliegue.
- Sin informacion sobre sesgos, alucinacion o limitaciones de idioma propias; estas dependen del modelo base.
- Licencia apache-2.0 heredada del modelo base; para uso comercial deben revisarse los terminos completos en la model card de Qwen/Qwen4-35B-A3B.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria publica.

## Enlaces

- Hugging Face: https://huggingface.co/FoxlightAI/qwen4-35b-a3b-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Skulk: https://github.com/Foxlight-Foundation/Skulk
