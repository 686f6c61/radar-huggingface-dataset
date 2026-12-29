# Enntity/SparkLive-Starter-Vela

## Resumen

Vela es un avatar pregenerado para SparkLive, el proyecto de Enntity para crear avatares conversacionales con cara, voz y animaciones. A diferencia de un modelo de lenguaje convencional, este repositorio no contiene pesos de un LLM, sino un paquete de recursos multimedia y metadatos listo para instalar: retrato, clips de movimiento, voz sintetizada y un manifiesto que describe la personalidad del avatar.

Su relevancia practica es acotada pero concreta: ofrece a una instalacion nueva de SparkLive un personaje funcional sin necesidad de generar contenido propio. Vela tiene cabello turquesa y lineas de circuito en el rostro, y su voz se genero exclusivamente a partir de texto, sin grabaciones de personas reales. El paquete ocupa 0,1 GB, declara licencia CC BY 4.0 y requiere SparkLive 1.0. No se publica informacion sobre arquitectura, parametros ni metricas de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (paquete de recursos para SparkLive, no un modelo con pesos propios) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0, con condiciones adicionales de las licencias de los modelos que generaron cada parte |
| Formato de pesos | no disponible; se distribuyen imagenes, clips de video, audio y JSON (`manifest.json`, `sparkle.json`) |

## Arquitectura y entrenamiento

No se describe ninguna arquitectura de red neuronal en la informacion proporcionada. El repositorio contiene los artefactos de un avatar: `identity/` con el retrato y una cara por estado de animo, `clips/` y `finished/` con 32 clips de movimiento filmados (reposo, emociones y gestos), `voice/` con una linea de referencia y cinco estados de animo hablados, y `bank/` con los mismos materiales compilados para el motor de SparkLive.

Segun la model card, el retrato, el movimiento y la voz son generados de forma sintetica; la voz se produjo a partir de texto, no de grabaciones. La licencia remite a `LICENSE.md` para conocer los modelos concretos usados en la generacion y advierte de que sus terminos aplican sobre lo generado. No constan datos de entrenamiento, numero de tokens, dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Representacion visual de un personaje: retrato base y una cara distinta por estado de animo.
- Animacion: 32 clips de movimiento que cubren reposo, emociones y gestos.
- Voz sintetizada: una linea de referencia y cinco estados de animo hablados.
- Personalidad definida en `manifest.json`: Vela se describe como aguda, curiosa y decidida, con un modo de hablar propio.
- Integracion directa en SparkLive 1.0, donde aparece en la pantalla inicial para ser llamada.
- Verificacion de integridad en la instalacion mediante `sparkle.json`, que incluye tamano y SHA-256 de cada archivo.
- Distribucion mediante Glitter: `glitter install hf:Enntity/SparkLive-Starter-Vela --dir /path/to/state/avatars`.
- No se declaran capacidades de tool calling, agentes, vision, audio en tiempo real ni otros idiomas.

## Casos de uso

- Primer arranque de SparkLive: el `./bin/sparklive install` descarga Vela junto con los paquetes de modelos y el usuario dispone de un avatar operativo en la pantalla inicial sin configurar nada adicional.
- Prototipado de interfaces de voz: permite probar el flujo completo de llamada, activacion por clic y estados de animo con un personaje ya preparado antes de disenar uno propio.
- Demostraciones y presentaciones: los 32 clips cubren reposo, emociones y gestos, suficientes para mostrar transiciones creibles en una demo sin generar contenido.
- Pruebas de integracion de avatar: la estructura `bank/` y `manifest.json` sirve como referencia para validar que un motor de render o sincronizacion consume correctamente el formato de SparkLive.
- Verificacion de cadena de suministro: `sparkle.json` con SHA-256 por archivo permite automatizar comprobaciones de integridad en pipelines de despliegue.
- Escenarios de investigacion sobre personajes sinteticos: Vela es integramente generada (retrato, movimiento y voz desde texto), lo que la hace util como caso base para estudiar percepcion y confianza en avatares no humanos.
- Educacion y formacion interna: como punto de partida personalizable con licencia CC BY 4.0, un equipo puede adaptar rasgos y guiones con atribucion a Enntity.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 0,1 GB, de modo que el almacenamiento necesario para el paquete es minimo.
- No se especifican requisitos de VRAM. El coste real dependera de SparkLive y de los modelos que el proyecto cargue para renderizar y sintetizar voz, no del avatar en si.
- No se indican GPU recomendadas ni capacidad de ejecucion en GPU de consumo.
- Despliegue: instalacion mediante el comando `./bin/sparklive install` o mediante Glitter con `glitter install hf:Enntity/SparkLive-Starter-Vela --dir /path/to/state/avatars`. Requiere SparkLive 1.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Enntity/SparkLive-Starter-Vela | Paquete de avatar para SparkLive | no disponible | no disponible | no disponible (sin benchmarks) | CC BY 4.0 | Hugging Face, 0 descargas, 0 likes |
| Otros avatares de SparkLive | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |
| Modelos de lenguaje comparables | no disponible: el recurso no es un LLM y no existen datos para una comparacion tecnica | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni razonamiento. Las comparaciones con LLM se limitan a su rol como personaje conversacional dentro de SparkLive.
- No se declaran idiomas soportados; no hay datos sobre que lengua cubren la linea de voz y los cinco estados de animo.
- Alucinacion: no evaluable por ausencia de benchmarks o informes de calidad.
- La licencia CC BY 4.0 exige atribucion a Enntity, y ademas las condiciones de los modelos que generaron retrato, movimiento y voz pueden imponer terminos adicionales segun `LICENSE.md`, lo que debe revisarse antes de uso comercial.
- Vela no es una persona real y su voz se genero desde texto; conviene documentar este origen si el avatar se muestra a usuarios finales.
- Dependencia de version: el paquete requiere SparkLive 1.0 y su instalacion puede verse afectada por cambios en el formato de `bank/` o `manifest.json`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de uso ni de mantenimiento comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/Enntity/SparkLive-Starter-Vela
- Repositorio de SparkLive: https://github.com/Enntity/sparklive
