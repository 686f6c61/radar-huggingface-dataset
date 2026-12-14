# easyminnn/univtac-insert-hdmi-pt40k-roi-crop-v2-preserve-s4-bs256-5k

## Resumen

`univtac-insert-hdmi-pt40k-roi-crop-v2-preserve-s4-bs256-5k` es un checkpoint de pesos de política (policy weights) publicado por el usuario `easyminnn` en Hugging Face. Por su nomenclatura y por los metadatos de la model card, se trata de un modelo de robótica manipulativa entrenado dentro del framework Cosmos (repositorio `cosmos-framework`, rama `alin-dev`), orientado a tareas de inserción de conectores HDMI con señal táctil ("univtac", "tactile-wam"). El sufijo del nombre describe la configuración del entrenamiento: dataset de pretraining de 40k episodios, recorte ROI, preservación de 4 canales, batch size 256 y 5k iteraciones.

El artefacto publicado contiene únicamente los pesos finales de la política con media móvil exponencial (EMA) en formato bf16 y torch DCP, sin estado del optimizador. No es un modelo de lenguaje: no procesa texto ni dispone de ventana de contexto lingüística, sino que actúa como controlador visuo-táctil para un brazo robótico en una tarea concreta de ensamblaje.

La relevancia de esta ficha es acotada: se trata de un checkpoint de investigación con cero descargas y cero likes en el momento de la consulta, sin model card descriptiva más allá de la procedencia del entrenamiento. No hay información pública sobre arquitectura interna, licencia ni idiomas. Se documenta aquí lo que puede inferirse de los metadatos, marcando explícitamente como "no disponible" todo lo que no consta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (integrado en Cosmos framework, rama `alin-dev`; política robótica visuo-táctil) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible; pesos publicados en bf16 |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | no disponible |
| Formato de pesos | torch DCP (distributed checkpoint), bf16, solo pesos EMA de política |

## Arquitectura y entrenamiento

No se dispone de detalles públicos sobre la arquitectura interna del modelo. La model card indica que los pesos fueron escritos por el componente `FinalEMAWeights` del framework Cosmos en la ruta `iter_000005000/model`, lo que sugiere un entrenamiento por imitación o aprendizaje por refuerzo con política parametrizada y media móvil exponencial de los pesos para estabilizar la inferencia. El nombre del checkpoint ("tactile-wam") apunta a un modelo de acción mundial (world action model) con entrada táctil, y "roi-crop-v2-preserve-s4" sugiere un preprocesado de imagen basado en recorte de región de interés con preservación de 4 canales.

Los datos de entrenamiento corresponden a un dataset de pretraining de 40k episodios (`pt40k`) de la tarea de inserción de HDMI, con batch size 256 y 5.000 iteraciones. La model card referencia el comando de lanzamiento (`launch_info.yaml`) y la configuración (`config.yaml`) en el directorio de ejecución original, que no está incluido en el repositorio de Hugging Face. No consta información sobre número de tokens, composición del dataset, ni uso de RLHF o DPO.

## Capacidades

- Control robótico para tareas de inserción de conectores HDMI, presumiblemente con señal visual y táctil combinada.
- Política de acción condicionada por observaciones (visión y tacto), no generación de texto.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni razonamiento multi-paso en el sentido de los LLM.
- Capacidades multilingües: no aplica.
- No consta modo de razonamiento explícito ni capacidades de audio.

## Casos de uso

- Investigación en manipulación robótica de precisión: el checkpoint sirve como punto de partida o referencia para experimentos de inserción de conectores en entornos simulados o reales, dado que está entrenado específicamente para esa tarea.
- Reproducción de experimentos del framework Cosmos: al estar asociado a un commit concreto (`b903e790b5e76ecc11e06003b60994137860e930`) y a una configuración de entrenamiento, permite reproducir la evaluación de la política en las mismas condiciones.
- Evaluación de preprocesado ROI con preservación de canales: el sufijo `roi-crop-v2-preserve-s4` indica una variante de preprocesado que puede compararse contra otras variantes del mismo autor.
- Baseline para aprendizaje por imitación en ensamblaje: útil como referencia de rendimiento frente a políticas entrenadas con otros recortes o números de canales.
- Estudio de estabilización con EMA: los pesos publicados son la media móvil exponencial final, lo que permite analizar el efecto del promediado en la robustez de la política.
- Integración en pipelines de simulación a realidad: si el modelo generaliza, podría desplegarse en un banco de pruebas físico de inserción HDMI, aunque no hay evidencia publicada de ello.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 32,0 GB, lo que da una cota superior del espacio en disco necesario para cargar los pesos, pero no de la VRAM en inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repositorio (32 GB) sugiere que no cabe en GPUs de consumo de gama media sin cuantización o sin cargar solo parte de los pesos.
- Opciones de despliegue: no disponible; al ser un checkpoint torch DCP de un framework de investigación (Cosmos), el despliegue requeriría el código del repositorio `cosmos-framework` en la rama y commit indicados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables publicados con la misma tarea, framework y configuración de entrenamiento en la información proporcionada.

## Limitaciones y advertencias

- La model card no describe la arquitectura, el rendimiento ni las condiciones de uso; solo indica la procedencia de los pesos.
- Licencia no especificada: no puede asumirse uso comercial permitido.
- El checkpoint contiene solo pesos EMA de política, sin estado del optimizador, por lo que no es reanudable para continuar el entrenamiento tal cual.
- Está especializado en una única tarea (inserción de HDMI) y no es un modelo de propósito general.
- No hay información sobre sesgos, alucinación (concepto no aplicable a una política robótica, pero sí a posibles fallos de generalización) ni limitaciones de idioma.
- El repositorio tiene cero descargas y cero likes, sin validación externa de la comunidad.
- El uso en producción requeriría validación física exhaustiva: una política entrenada en un entorno concreto puede no transferir a otras cámaras, iluminaciones o brazos robóticos.
- La fecha de creación indicada (2026-12-14) es futura respecto a la fecha habitual de consulta, lo que conviene verificar antes de citar el recurso.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-insert-hdmi-pt40k-roi-crop-v2-preserve-s4-bs256-5k
- Repositorio de código referenciado en la model card: github.com/jiminlx/cosmos-framework (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`)
- No se han encontrado papers, blogs, demos ni otros repositorios en la información disponible.
