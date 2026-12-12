# AndrPixel/Ministral-3-14B-Instruct-2512-GGUF-mirror

## Resumen

Ministral-3-14B-Instruct-2512 es un modelo de lenguaje de tipo instructivo desarrollado por Mistral AI, distribuido originalmente en formato GGUF bajo licencia Apache 2.0. Esta ficha describe el repositorio espejo `AndrPixel/Ministral-3-14B-Instruct-2512-GGUF-mirror`, que contiene una copia byte a byte del fichero `Ministral-3-14B-Instruct-2512-Q4_K_M.gguf` publicado por `mistralai` en la revision `74fac473c43357d7fb2671713608183cc72496d0`, con SHA-256 verificado e identico al original.

El modelo cuenta con 13.506.073.600 parametros (aproximadamente 13,5 mil millones) y esta orientado a tareas conversacionales e instructivas. El repositorio espejo no anade modificaciones tecnicas: su unico proposito declarado es servir como fuente de descarga para pruebas de una aplicacion de servidor de IA, y no constituye una publicacion oficial del desarrollador.

Dado que la model card del espejo no incluye informacion tecnica adicional (arquitectura, contexto, datos de entrenamiento o benchmarks), los apartados siguientes reflejan unicamente los datos disponibles en la informacion proporcionada, marcando explicitamente como "no disponible" todo aquello que no se ha podido verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Mistral AI, familia Ministral) |
| Parametros totales | 13.506.073.600 (13,5 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero incluido en el espejo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna, el proceso de entrenamiento ni los datos utilizados en la informacion disponible. El repositorio espejo no incluye detalles tecnicos mas alla de la identificacion del modelo base (`mistralai/Ministral-3-14B-Instruct-2512-GGUF`) y del fichero concreto replicado (`Ministral-3-14B-Instruct-2512-Q4_K_M.gguf`).

El unico dato verificable sobre el proceso de distribucion es que se trata de una cuantizacion Q4_K_M, un esquema de cuantizacion de 4 bits por peso con mezcla de precisiones (algunas capas en 5 o 6 bits) habitual en el ecosistema GGUF para reducir el tamano del modelo manteniendo una calidad razonable. El repositorio ocupa 8,2 GB, coherente con un modelo de 13,5 B parametros cuantizado a 4 bits.

## Capacidades

- Generacion de texto conversacional e instructivo, segun la designacion "Instruct" del modelo base.
- Etiqueta `conversational` en el repositorio, lo que indica orientacion a dialogos multi-turno.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere integracion con infraestructura de inferencia estandar.
- Capacidades adicionales (codigo, matematicas, tool calling, agentes, vision, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo: el fichero GGUF Q4_K_M de 8,2 GB puede cargarse con llama.cpp u Ollama en equipos con 12-16 GB de RAM/VRAM, permitiendo prototipado sin infraestructura cloud.
- Pruebas de integracion de aplicaciones de servidor de IA: el proposito declarado del espejo es servir de fuente de descarga para la aplicacion "Мой сервер с ИИ", por lo que encaja como modelo de referencia en entornos de test.
- Asistentes conversacionales autoalojados: al ser un modelo instructivo con licencia Apache 2.0, puede integrarse en chatbots internos sin restricciones de uso comercial derivadas de la licencia.
- Evaluacion comparativa de cuantizaciones: al disponer del SHA-256 del fichero original, permite verificar la integridad de la descarga y comparar el comportamiento de Q4_K_M frente a otras cuantizaciones del mismo modelo base.
- Educacion e investigacion: el formato GGUF y la licencia permisiva facilitan su uso en cursos y experimentos academicos sobre inferencia de LLM en hardware de consumo.
- Pipeline de CI para validacion de modelos: el hash documentado permite automatizar comprobaciones de integridad en procesos de empaquetado o distribucion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 8-10 GB para el fichero Q4_K_M de 8,2 GB, mas overhead de contexto y cache KV.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, una GPU consumer con 12 GB o mas (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) seria suficiente para el fichero Q4_K_M, aunque este dato no esta confirmado por el autor.
- Cabe en GPU consumer: previsiblemente si, en modelos con 12 GB o mas de VRAM, aunque no se ha verificado en la informacion disponible.
- Opciones de despliegue: llama.cpp y Ollama son compatibles por el formato GGUF; vLLM y TGI no se confirman en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El repositorio es un espejo no oficial: no debe citarse como publicacion del desarrollador ni asumirse que recibe actualizaciones o soporte de Mistral AI.
- Solo se distribuye la cuantizacion Q4_K_M; no hay versiones en otros formatos o precisiones en este repositorio.
- La model card no documenta sesgos, riesgos de alucinacion ni limitaciones de idioma; se desconoce el comportamiento real en estos aspectos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del repositorio original en la revision indicada, ya que el espejo la hereda.
- El modelo base puede haber sido actualizado o retirado desde la revision `74fac473c43357d7fb2671713608183cc72496d0`; el espejo queda congelado en esa instantanea.
- No se dispone de informacion sobre el contexto maximo soportado, lo que impide garantizar conversaciones de contexto largo.

## Enlaces

- Repositorio espejo: https://huggingface.co/AndrPixel/Ministral-3-14B-Instruct-2512-GGUF-mirror
- Modelo base original: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-GGUF
- Revision referenciada: `74fac473c43357d7fb2671713608183cc72496d0`
- SHA-256 del fichero replicado: `824e0f3373e69b84f2cae46fdcb9bd1ebc6ab3bfc7acc125d818b7b8178cc613`
