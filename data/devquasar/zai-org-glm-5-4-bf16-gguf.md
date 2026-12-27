# DevQuasar/zai-org.GLM-5.4-BF16-GGUF

## Resumen

DevQuasar/zai-org.GLM-5.4-BF16-GGUF es la version cuantizada a formato GGUF del modelo GLM-5.4 de zai-org, publicada por el usuario DevQuasar el 24 de diciembre de 2026. El repositorio ofrece cuantizaciones derivadas del checkpoint BF16 original y anade un codificador de vision independiente en un fichero `mmproj` de 1,3 GB, de modo que el modelo puede procesar imagenes ademas de texto.

El modelo base tiene 743.377.032.194 parametros segun los metadatos del Hub y admite entradas de imagen y texto (`image-text-to-text`). El repositorio completo ocupa 2282,2 GB, lo que refleja la publicacion conjunta de multiples cuantizaciones de un modelo de ese tamano. Las cuantizaciones se generaron con `imatrix`, un metodo que calibra los rangos de cuantizacion con datos representativos para reducir la perdida de calidad.

Su relevancia practica radica en que permite ejecutar un modelo de 743 mil millones de parametros en hardware local mediante llama.cpp. El soporte para GLM-5.4 se integro en la rama master de llama.cpp el 24 de diciembre de 2026 (PR #35707); las versiones anteriores, como la v1.2.0, no son compatibles y hay que compilar desde master o usar una release posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo Transformer para imagen-texto; la model card no detalla la arquitectura interna) |
| Parametros totales | 743.377.032.194 |
| Parametros activos | no disponible (los metadatos no confirman si es MoE, aunque la model card usa `--cpu-moe`, lo que sugiere expertos mezclados) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 16384`) |
| Tipos de cuantizacion | GGUF con imatrix; en la model card se mencionan Q4_K_M y Q4; el repositorio incluye cuantizaciones divididas en 33 ficheros en el caso de Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones) y mmproj F16 para vision; modelo base en BF16 |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Lo que si indica es que el modelo es multimodal: el codificador de vision se distribuye en un fichero aparte, `mmproj-zai-org.GLM-5.4.f16.gguf` (1,3 GB), compatible con todas las cuantizaciones del repositorio. Sin ese fichero, el modelo funciona solo con texto.

El ejemplo de despliegue de llama-server utiliza la opcion `--cpu-moe`, que mantiene los expertos en RAM del sistema y deja el resto en GPU. Esto indica que la arquitectura tiene componentes de tipo MoE, pero no se especifican el numero de expertos, los parametros activos ni la estrategia de enrutamiento. Las cuantizaciones se generaron con `imatrix`, lo que implica una calibracion con datos representativos para minimizar el error de cuantizacion en modelos grandes.

## Capacidades

- Generacion de texto conversacional y multimodal (imagen + texto como entrada).
- Procesamiento de imagenes mediante el `mmproj` F16 separado; sin el, solo texto.
- Capacidad de generar codigo, demostrada en el ejemplo de la model card: generacion en un solo intento ("zero shot") de un HTML que renderiza un pulsar ultrarrealista, con la cuantizacion Q4.
- Compatibilidad con endpoints: el repositorio esta marcado como `endpoints_compatible`.
- Uso con plantilla de chat Jinja (`--jinja` en llama-server), lo que sugiere soporte de conversacion multi-turno.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modos especiales (thinking, audio, etc.): no disponible.

## Casos de uso

- Ejecucion local de un modelo de 743 mil millones de parametros: con llama.cpp y cuantizaciones Q4, se puede cargar en un servidor con suficiente RAM y GPU, usando `--cpu-moe` para mantener los expertos en memoria del sistema y el resto en GPU. Adecuado para equipos que quieren probar un modelo frontier sin depender de APIs externas.
- Generacion de paginas web y visualizaciones interactivas: el ejemplo de la model card demuestra la generacion en un solo intento de un HTML completo que renderiza un pulsar ultrarrealista. Sirve como punto de partida para maquetacion, demos o prototipos visuales.
- Analisis de imagenes en local: con el fichero `mmproj` F16 de 1,3 GB, el modelo recibe imagenes y texto, lo que permite tareas de descripcion, extraccion de informacion o preguntas sobre imagenes sin enviar datos a terceros.
- Servidor de chat privado: llama-server con `--jinja` y una ventana de 16384 tokens en el ejemplo permite desplegar asistencia conversacional interna con la plantilla de chat correcta.
- Experimentacion con cuantizaciones: el repositorio publica varias cuantizaciones (Q4_K_M en 33 ficheros, Q4, entre otras), lo que facilita comparar calidad y tamano para elegir el compromiso adecuado en hardware concreto.
- Integracion en pipelines de investigacion: el formato GGUF permite usar el modelo desde llama.cpp y herramientas compatibles para evaluar su comportamiento en tareas especificas lanzadas desde scripts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en concreto. Con 743,377 mil millones de parametros, una cuantizacion de 4 bits ronda los 370-400 GB de pesos; a 16 bits serian aproximadamente 1,5 TB. La model card indica usar `--cpu-moe` si el modelo completo no cabe en las GPU, manteniendo los expertos en RAM del sistema.
- GPU recomendadas: no se especifican. Por tamano, se requeririan configuraciones multigrafica o nodos con decenas o cientos de GB de VRAM; no cabe en ninguna GPU de consumo individual.
- ¿Cabe en GPU de consumo? No, el modelo completo no. El ejemplo de despliegue presupone un servidor con RAM abundante y una o varias GPU de alta capacidad.
- Opciones de despliegue: llama.cpp (imprescindible compilar desde master o posterior al 24 de diciembre de 2026, o usar una release posterior a la v1.2.0), llama-server, con el `mmproj` para vision. El formato GGUF es compatible con las herramientas de llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| GLM-5.4 (BF16) | 743,377 M | no disponible | no disponible | safetensors/BF16 | Checkpoint original de zai-org |
| DevQuasar/zai-org.GLM-5.4-BF16-GGUF (esta ficha) | 743,377 M | no disponible | no disponible | GGUF + mmproj F16 | Cuantizaciones con imatrix; vision opcional |
| Modelos alternativos de tipo frontier | no disponible | no disponible | no disponible | no disponible | No se ha proporcionado informacion sobre alternativas comparables |

La informacion proporcionada solo permite comparar el modelo original de zai-org con esta version cuantizada. No hay datos de otros modelos en el material disponible.

## Limitaciones y advertencias

- Licencia no disponible en los metadatos del repositorio; antes de uso comercial hay que consultar la licencia del modelo base zai-org/GLM-5.4.
- El modelo requiere una version reciente de llama.cpp: el soporte se integro en master el 24 de diciembre de 2026 y la release v1.2.0 no es compatible.
- El codificador de vision esta en un fichero `mmproj` aparte de 1,3 GB; sin el, el modelo solo procesa texto.
- Riesgo de alucinacion inherente a modelos generativos de gran tamano; la model card no documenta evaluaciones de fidelidad.
- Sesgos, idiomas soportados y calidad en lenguas distintas del ingles: no disponible.
- El repositorio ocupa 2282,2 GB; el almacenamiento y las descargas parciales (cuantizaciones divididas en 33 ficheros) exigen planificacion de infraestructura.
- No hay resultados de benchmarks que respalden las afirmaciones de calidad de las cuantizaciones mas alla del ejemplo Q4 mostrado en la model card.
- El despliegue con `--cpu-moe` requiere RAM del sistema suficiente para los expertos; el rendimiento dependera de la velocidad de memoria y del ancho de banda del sistema, no solo de la GPU.

## Enlaces

- Repositorio GGUF: https://huggingface.co/DevQuasar/zai-org.GLM-5.4-BF16-GGUF
- Modelo base BF16: https://huggingface.co/zai-org/GLM-5.4-BF16
- Modelo base GLM-5.4: https://huggingface.co/zai-org/GLM-5.4
- Pull request de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35707
- Sitio del autor de las cuantizaciones: https://devquasar.com
- Demo del ejemplo Q4 (GIF): https://cdn-uploads.huggingface.co/production/uploads/64e6d37e02dee9bcb9d9fa18/m60FRExfHc6NErrrAeh-r.gif
