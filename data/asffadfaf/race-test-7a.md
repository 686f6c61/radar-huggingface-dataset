# asffadfaf/race-test-7a

## Resumen

`asffadfaf/race-test-7a` es un repositorio de Hugging Face publicado por el usuario `asffadfaf` el 22 de diciembre de 2026, etiquetado como `text-generation` y distribuido bajo licencia MIT. Segun la model card, se trata de un "Test Model with YAML metadata URLs" destinado a "security testing", es decir, un artefacto de prueba creado para validar el comportamiento de los metadatos YAML de la plataforma (URLs en `thumbnail`, `widget`, `inference` y `extra_metadata`), no un modelo de lenguaje entrenado para uso real.

No se proporciona informacion sobre arquitectura, numero de parametros, longitud de contexto, datos de entrenamiento ni idiomas soportados. El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que es coherente con su naturaleza de prueba. Su relevancia es exclusivamente de seguridad: las URLs de la model card apuntan a dominios de tipo OAST (`*.oast.fun`), tipicos de pruebas de interaccion fuera de banda para detectar peticiones salientes no deseadas al renderizar metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la model card ni en los metadatos del repositorio. El unico contenido textual del README indica que el modelo se ha creado para pruebas de seguridad y que incluye URLs en metadatos YAML (`thumbnail`, `widget`, `inference`, `extra_metadata` y la fuente de la metrica del `model-index`), todas ellas apuntando a un dominio `oast.fun`.

No hay datos sobre volumen de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas. Dado el proposito declarado de prueba, no hay evidencia de que existan pesos entrenados en el repositorio.

## Capacidades

- Generacion de texto: el pipeline declarado es `text-generation`, aunque no hay evidencia de pesos ni de capacidades reales de generacion.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Uso como banco de pruebas de seguridad: validacion de como Hugging Face renderiza y resuelve URLs incluidas en el frontmatter YAML de la model card.

## Casos de uso

- Pruebas de seguridad de la plataforma Hugging Face: el repositorio sirve para verificar si el renderizado de la model card dispara peticiones a URLs externas (`thumbnail`, `widget`, `inference.api_url`, `extra_metadata.callback`), lo que permite detectar posibles fugas de informacion o peticiones no deseadas.
- Auditoria de metadatos `model-index`: permite comprobar si la plataforma valida o sanea el campo `source.url` de las metricas declaradas por el autor antes de mostrarlas en la interfaz.
- Validacion de pipelines de escaneo de supply chain de modelos: util como muestra sintetica para entrenar o probar herramientas que inspeccionan model cards en busca de URLs sospechosas o dominios de interaccion fuera de banda.
- Formacion en seguridad de artefactos ML: ejemplo didactico de como un repositorio aparentemente inofensivo puede contener metadatos con URLs de callback para pruebas de exfiltracion.
- Verificacion de comportamiento de `verified: false` en metricas: permite estudiar como la plataforma presenta metricas no verificadas y con fuentes externas.
- Pruebas de integracion de clientes de la API de Hugging Face: repositorio minimo para comprobar como los clientes manejan model cards con campos YAML no estandar.

## Benchmarks y rendimiento

Los unicos datos disponibles son los declarados por el autor en el `model-index`, no verificados y con una fuente externa alojada en `oast.fun`:

| Benchmark | Tarea | Metrica | Valor | Fuente | Verificado |
|---|---|---|---|---|---|
| test-model | text-generation | accuracy | 0.95 | custom-benchmark (`oast.fun`) | No |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. El valor 0.95 no debe interpretarse como rendimiento real del modelo: procede de una fuente no verificada y de un dominio de pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos ni arquitectura declarada).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No hay modelos comparables identificables porque el repositorio no describe un modelo real con arquitectura, tamano o tarea definida.

## Limitaciones y advertencias

- El repositorio se declara explicitamente como material de pruebas de seguridad; no debe usarse en produccion ni como modelo de generacion de texto.
- Las URLs de la model card apuntan a dominios `oast.fun`, empleados habitualmente para pruebas de interaccion fuera de banda; conviene tratarlas como no fiables y no seguirlas.
- La metrica declarada (accuracy 0.95) no esta verificada y su fuente es externa y de prueba; no es evidencia de rendimiento.
- No hay informacion sobre sesgos, alucinacion, idiomas ni limitaciones de contexto porque no hay modelo subyacente documentado.
- La licencia MIT permite uso comercial del contenido del repositorio, pero al no existir pesos ni modelo real, esa licencia no habilita ningun uso practico de inferencia.
- Riesgo de seguridad: cualquier integracion que cargue automaticamente los campos `thumbnail`, `widget`, `inference.api_url` o `extra_metadata.callback` podria realizar peticiones a un dominio controlado por el autor del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/asffadfaf/race-test-7a
- Fuente de la metrica declarada (dominio de prueba, no fiable): http://dckmpgk8m5as3ab8ucq0yesbbxvq9q9s5.oast.fun/yaml-metric-source
- Thumbnail declarado (dominio de prueba, no fiable): http://dckmpgk8m5as3ab8ucq0yesbbxvq9q9s5.oast.fun/yaml-thumbnail.png
- Salida de widget declarada (dominio de prueba, no fiable): http://dckmpgk8m5as3ab8ucq0yesbbxvq9q9s5.oast.fun/yaml-widget-output
- API de inferencia declarada (dominio de prueba, no fiable): http://dckmpgk8m5as3ab8ucq0yesbbxvq9q9s5.oast.fun/yaml-inference-api
- Callback en metadatos extra (dominio de prueba, no fiable): http://dckmpgk8m5as3ab8ucq0yesbbxvq9q9s5.oast.fun/yaml-extra
