# axetechnologies/README

## Resumen

AXE Technologies es una empresa que desarrolla ingeniería agéntica sobre hardware propio y publica pesos abiertos para ejecutar sus agentes sin salir del perímetro del usuario. Su repositorio de Hugging Face (`axetechnologies/README`) no contiene un modelo entrenado, sino una model card corporativa que describe su catálogo de modelos y su enfoque de despliegue. El contenido es fundamentalmente descriptivo y comercial: no incluye arquitectura detallada, datos de entrenamiento ni resultados de evaluación.

El catálogo que menciona la model card incluye Operative 1 (35B, derivado de Qwen4-35B-A3B, abliterado y ajustado para despliegue, descrito como privado y en staging), Operative Vision 1, apodado Galileo (visión on-device, aún no publicado), Casanova 1.0 (modelo general fusionado de 32B en formato MLX) y Analyst 0.6B (router de dominio de consultoría, fine-tune de Qwen3-0.6B). Ninguno de estos artefactos está disponible en este repositorio, por lo que la ficha no puede documentar pesos, tokenizador ni configuración de inferencia.

La relevancia de esta entrada es limitada para quien busque un modelo listo para usar: funciona como índice del ecosistema de AXE y como declaración de intenciones sobre pesos abiertos, infraestructura propietaria y atribución a los modelos base. Cualquier evaluación técnica rigurosa requerirá acudir a los repositorios específicos de cada modelo cuando se publiquen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no describe arquitectura; los modelos citados se basan en Qwen4-35B-A3B y Qwen3-0.6B) |
| Parametros totales | no disponible (se citan 35B para Operative 1, 32B para Casanova 1.0 y 0.6B para Analyst) |
| Parametros activos | no disponible (Operative 1 deriva de un modelo A3B, pero no se confirma el número de parámetros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (Casanova 1.0 se distribuye en formato MLX, según la model card) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible para este repositorio; Casanova 1.0 se menciona en formato MLX |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura del repositorio, que es una model card corporativa sin pesos asociados. Respecto a los modelos citados, la model card indica que Operative 1 es un derivado "abliterated" y ajustado para despliegue de Qwen4-35B-A3B, lo que sugiere una arquitectura de mezcla de expertos heredada del modelo base, aunque no se confirma el número de expertos ni los parámetros activos. Casanova 1.0 se describe como un modelo general "fusionado" de 32B en MLX, término que habitualmente indica una combinación de pesos o de capas, pero no se detalla el procedimiento. Analyst 0.6B es un fine-tune de Qwen3-0.6B orientado a enrutamiento en el dominio de consultoría.

No hay datos sobre volumen de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se documenta el proceso de "abliteration" ni sus implicaciones sobre el comportamiento del modelo. Toda esta información deberá consultarse en las model cards específicas de cada release cuando estén disponibles.

## Capacidades

- Generación de texto y razonamiento: la model card describe Operative 1 como "flagship reasoning engine", sin detallar tareas concretas ni métricas.
- Ingeniería agéntica: el producto Operator se presenta como un ingeniero agéntico para terminal, móvil y web, lo que implica soporte de ejecución de comandos y flujos multi-paso, aunque no se documenta el soporte técnico de tool calling en los pesos.
- Visión on-device: Operative Vision 1 (Galileo) se anuncia como modelo de visión para el parque de dispositivos, aún no publicado.
- Enrutamiento de dominio: Analyst 0.6B se describe como un router rápido para el dominio de consultoría, orientado a clasificar o derivar peticiones.
- Modelo general fusionado: Casanova 1.0 se presenta como modelo general de 32B, sin detallar capacidades específicas.
- Multilingüismo: no disponible.
- Modo de razonamiento explícito: no disponible.

## Casos de uso

- Despliegue de agentes de ingeniería en infraestructura propia: el enfoque de AXE está pensado para que el código no salga del perímetro del cliente; un equipo podría ejecutar Operator y los pesos asociados en servidores internos para tareas de refactorización y automatización de terminal.
- Enrutamiento de consultas en atención especializada: Analyst 0.6B, por su tamaño y su orientación a dominio de consultoría, encajaría como clasificador previo que derive peticiones al modelo grande adecuado con latencia baja.
- Inferencia local en hardware Apple: Casanova 1.0 en formato MLX está pensado para ejecutarse en equipos con chip de Apple, útil para prototipos y desarrollo sin GPU dedicada.
- Evaluación de modelos abliterados: Operative 1, derivado de Qwen4-35B-A3B, permitiría a investigadores estudiar el efecto de la abliteración sobre la adherencia a instrucciones y la seguridad, siempre que se publique.
- Visión embebida en flotas de dispositivos: Operative Vision 1 apunta a procesamiento de imagen on-device, adecuado para escenarios con requisitos de privacidad y conectividad intermitente.
- Integración en pipelines internos de CI/CD: si los pesos se publican con soporte de tool calling, podrían integrarse en tareas de revisión de código y generación de parches dentro de la red corporativa.
- Sustitución de proveedores cloud por modelos autoalojados: el discurso de AXE sobre pesos abiertos e infraestructura propia encaja en organizaciones con requisitos regulatorios de residencia de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para este repositorio. Como referencia orientativa, un modelo denso de 32B en FP16 requiere del orden de 64 GB de VRAM, y uno de 35B con parámetros activos reducidos (MoE) puede requerir menos, pero no se confirman los detalles de Operative 1.
- GPU recomendadas: no disponible. Para modelos de esa escala se suelen emplear A100 80 GB, H100 o configuraciones multi-GPU; no hay confirmación por parte del autor.
- Compatibilidad con GPU de consumo: no disponible. Casanova 1.0 en MLX apunta a Apple Silicon, no a GPU NVIDIA de consumo.
- Opciones de despliegue: no disponible. La model card menciona infraestructura propietaria y no detalla vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| axetechnologies/README (este repositorio) | no disponible | no disponible | no disponible | Solo model card corporativa | No contiene pesos |
| Qwen3-0.6B (base de Analyst) | 0,6B | no disponible en esta ficha | no disponible en esta ficha | Público en Hugging Face | Modelo base del que deriva Analyst 0.6B |
| Qwen4-35B-A3B (base de Operative 1) | 35B (MoE, activos no confirmados) | no disponible en esta ficha | no disponible en esta ficha | No confirmado en esta ficha | Modelo base del que deriva Operative 1 |

No se dispone de datos suficientes para comparar rendimiento, contexto o licencia de los modelos de AXE con alternativas de la misma categoría.

## Limitaciones y advertencias

- Este repositorio no contiene un modelo: es una model card corporativa, por lo que no puede descargarse ni ejecutarse.
- No se especifica licencia, lo que impide determinar si el uso comercial está permitido.
- No hay información sobre sesgos, alucinación, idiomas soportados ni limitaciones de contexto.
- Los modelos citados (Operative 1, Operative Vision 1, Casanova 1.0, Analyst 0.6B) no están disponibles en este repositorio; algunos se describen como privados o en staging.
- La naturaleza "abliterated" de Operative 1, si se confirma, puede implicar una reducción de los mecanismos de rechazo y requiere evaluación de seguridad antes de usarlo en producción.
- La infraestructura de serving y el agente Operator son propietarios, lo que limita la portabilidad del stack aunque los pesos sean abiertos.
- No hay garantías de soporte, mantenimiento ni actualizaciones documentadas para los artefactos publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/axetechnologies/README
- Producto Operator: https://0perator.co
- Cloud de Operator: https://0perator.cloud
- Bots de Operator: https://0perator.bot
- Sitio corporativo: https://axe.onl
