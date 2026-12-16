# Enwove/flyx-drafters

## Resumen

`Enwove/flyx-drafters` es un repositorio de metadatos publicado por Enwove que no contiene pesos de ningun modelo, sino un indice (`drafters.json`) de modelos "drafter" compatibles con flyx, una herramienta de decodificacion especulativa. El indice asocia cada modelo base (`base_model`) con el repositorio del drafter correspondiente y el tipo de drafter que flyx debe usar para ejecutarlo.

El objetivo es acelerar la inferencia mediante decodificacion especulativa sin alterar la salida del modelo base: segun la model card, con cada drafter la salida es identica byte a byte a la de la decodificacion normal, pero mas rapida. flyx lee este indice, muestra en su panel los drafters disponibles para un modelo base ordenados por la velocidad observada en las ejecuciones del propio usuario, y no publica cifras de velocidad propias.

Su relevancia es practica y acotada: no es un modelo generativo, sino un componente de infraestructura para quien quiera desplegar decodificacion especulativa con flyx sobre modelos como Qwen3-8B. La informacion disponible no incluye arquitectura, tamano, contexto ni benchmarks del propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de metadatos, sin pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no aplica: el repositorio no contiene pesos |

## Arquitectura y entrenamiento

El repositorio no aloja ningun modelo entrenado. Su contenido es un fichero `drafters.json` con un campo `version` y una lista `drafters`, donde cada entrada declara tres campos: `base` (el modelo para el que se hizo el drafter, tal como lo nombra su model card en `base_model`), `repo` (el repositorio del drafter en el Hub) y `kind` (la palabra que acepta flyx en `--drafter`: `dflash2`, `dflash`, `dspark` o `dspine`; cada build de flyx solo ofrece los tipos que puede ejecutar).

El ejemplo incluido en la model card asocia `Qwen/Qwen3-8B` con el repositorio `deepseek-ai/dspark_qwen3_8b_block7` y el tipo `dspark`. No se documentan datos de entrenamiento, proceso de destilacion ni detalles tecnicos de los drafters referenciados, ya que viven en sus propios repositorios.

## Capacidades

- Indice de drafters para decodificacion especulativa: declara que drafter corresponde a cada modelo base.
- Compatibilidad verificada con flyx: la model card afirma que los drafters listados producen la misma salida que la decodificacion normal, byte a byte.
- Clasificacion por tipo de drafter (`dflash2`, `dflash`, `dspark`, `dspine`) para que flyx seleccione el ejecutor adecuado.
- Ordenacion por velocidad en el panel de flyx, basada en las ejecuciones del propio usuario, no en cifras del autor.
- No ofrece generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues propias: no es un modelo.

## Casos de uso

- Acelerar la inferencia de Qwen3-8B en produccion: flyx lee `drafters.json`, identifica `deepseek-ai/dspark_qwen3_8b_block7` como drafter de tipo `dspark` y lo usa para decodificar de forma especulativa manteniendo la salida identica.
- Despliegue de servicios de chat de baja latencia: al reducir el numero de pasos de decodificacion por token generado, se disminuye la latencia percibida en respuestas largas sin cambiar el modelo servido.
- Evaluacion comparativa de drafters: el panel de flyx ordena los drafters disponibles segun la velocidad medida en las ejecuciones del usuario, lo que permite elegir el mas rapido en un hardware concreto.
- Integracion en pipelines de inferencia existentes: el fichero JSON actua como catalogo que flyx consulta para resolver el drafter correcto segun el modelo base cargado.
- Gestion de flotas con varios modelos base: un unico indice puede declarar drafters para distintos modelos, simplificando la configuracion de entornos con multiples despliegues.
- Auditoria de fidelidad de salida: la garantia de salida byte a byte frente a decodificacion normal permite adoptar la aceleracion en casos donde la reproducibilidad exacta es requisito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que flyx no ofrece cifras de velocidad propias y que la ordenacion de drafters se basa en las mediciones del usuario.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del modelo base (por ejemplo, Qwen3-8B) y del drafter concreto, no de este repositorio.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: flyx (herramienta del autor, https://github.com/enwove/flyx), que carga el indice `drafters.json` y ejecuta el drafter indicado.
- Latencia y throughput: no se publican cifras; la model card solo afirma que la decodificacion es mas rapida que la decodificacion normal.

## Comparativa con modelos similares

| Aspecto | Enwove/flyx-drafters | Repositorios de drafters individuales (p. ej. deepseek-ai/dspark_qwen3_8b_block7) | Modelos base (p. ej. Qwen/Qwen3-8B) |
|---|---|---|---|
| Tipo | Indice de metadatos | Pesos de un drafter | Modelo generativo completo |
| Parametros | no disponible (sin pesos) | no disponible | no disponible en esta ficha |
| Contexto | no disponible | no disponible | no disponible en esta ficha |
| Licencia | Apache 2.0 | no disponible | no disponible en esta ficha |
| Funcion | Catalogo para flyx | Acelerar decodificacion de un base concreto | Generacion de texto |

No se dispone de datos suficientes para comparar rendimiento con alternativas.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no puede usarse por si solo para inferencia.
- La utilidad depende por completo de flyx y de que el build instalado soporte el `kind` declarado (`dflash2`, `dflash`, `dspark`, `dspine`).
- La lista de drafters incluida en el ejemplo es minima (una entrada para Qwen3-8B); no se documenta cuantos drafters contiene el indice real.
- No se publican cifras de velocidad ni benchmarks; la afirmacion de aceleracion es cualitativa.
- La garantia de salida byte a byte es una afirmacion del autor en la model card, no verificada de forma independiente en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial del repositorio, pero no cubre los drafters referenciados, cuyas licencias deben comprobarse en sus propios repositorios.
- Sin informacion sobre idiomas, sesgos o riesgo de alucinacion porque no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/Enwove/flyx-drafters
- Repositorio flyx: https://github.com/enwove/flyx
- Drafter de ejemplo citado en la model card: https://huggingface.co/deepseek-ai/dspark_qwen3_8b_block7
- Modelo base de ejemplo citado en la model card: https://huggingface.co/Qwen/Qwen3-8B
