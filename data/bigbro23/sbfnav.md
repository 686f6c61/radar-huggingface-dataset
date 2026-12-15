# BigBro23/SBFNav

## Resumen

SBFNav es un modelo de navegación aérea guiada por lenguaje desarrollado por Haotian Xu, Yue Hu, Zhengqiu Zhu, Yong Zhao, Wenguan Wang y Quanjun Yin, presentado en el artículo "Map the Possibilities: Spatial Belief Fields for Language-Goal Aerial Navigation" (AAAI 2027). No es un modelo de lenguaje generativo, sino una política de navegación que predice un campo espacial de localizaciones objetivo plausibles ("spatial belief field") condicionado por una instrucción en lenguaje natural en el entorno de referencia CityNav.

El modelo parte del checkpoint `google/siglip-base-patch16-224` y conserva congelados sus codificadores de texto y de recortes de imagen. Sobre esa base, la política puntúa candidatos combinando apariencia local, geometría relativa y tokens de la instrucción, y ejecuta un movimiento acotado hacia el waypoint seleccionado antes de actualizar su mapa de planificación. El repositorio pesa aproximadamente 0,4 GB e incluye el diccionario de estado completo de PyTorch (`sbfnav.pt`) junto con el fichero de configuración `sbfnav.yaml`.

Su relevancia actual reside en que aborda la navegación aérea basada en lenguaje desde una formulación de campo de creencias espaciales en lugar de clasificación directa de acciones, una línea de trabajo activa en robótica y agentes encarnados. Es un modelo de nicho, con escasa adopción pública (0 descargas y 0 likes en el momento de la consulta) y pensado para evaluación sobre el benchmark CityNav.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de navegación sobre codificadores SigLIP congelados (texto y recortes de imagen) con campo de creencias espaciales; detalles internos del módulo de puntuación no disponibles |
| Parametros totales | no disponible (el repo ocupa 0,4 GB e incluye los codificadores SigLIP base congelados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precisión original) |
| Idiomas soportados | no disponibles (instrucciones de navegación en lenguaje natural; idioma no especificado) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`sbfnav.pt`, diccionario de estado completo) y configuración YAML (`sbfnav.yaml`) |

## Arquitectura y entrenamiento

SBFNav se construye sobre `google/siglip-base-patch16-224`, cuyos codificadores de texto y de recortes de imagen se mantienen congelados en el checkpoint. La política predice un campo espacial de localizaciones objetivo plausibles en CityNav: para cada candidato combina tres señales (apariencia local del recorte, geometría relativa y tokens de la instrucción) y selecciona el waypoint mejor puntuado. A continuación ejecuta un movimiento acotado hacia ese waypoint y actualiza su mapa de planificación, en un bucle de percepción-planificación-acción.

El modelo se evalúa sobre CityNav, en particular sobre el conjunto `citynav_test_unseen.json` según el comando de evaluación incluido en la model card. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá de la formulación de campo de creencias espaciales.

## Capacidades

- Navegación aérea guiada por instrucciones en lenguaje natural en el entorno CityNav.
- Predicción de un campo de creencias espaciales con localizaciones objetivo plausibles.
- Puntuación de candidatos combinando apariencia local, geometría relativa y tokens de instrucción.
- Planificación iterativa: selección de waypoint, ejecución de un movimiento acotado y actualización del mapa.
- Codificación de texto e imagen mediante SigLIP congelado.
- No dispone de generación de texto libre, tool calling, function calling, modo de razonamiento ni capacidades multimodales de audio o vídeo según la información disponible.

## Casos de uso

- Evaluación comparativa en CityNav: ejecutar `sbfnav-eval` sobre `citynav_test_unseen.json` para medir el rendimiento de la política en episodios no vistos y compararla con otras políticas de navegación aérea.
- Investigación en navegación guiada por lenguaje: usar el campo de creencias espaciales como componente de referencia en experimentos sobre planificación basada en instrucciones.
- Planificación de waypoints en drones simulados: integrar la política en un bucle de control que seleccione un waypoint y ejecute un movimiento acotado antes de replanificar.
- Búsqueda de objetivos descritos en lenguaje natural en entornos aéreos: aprovechar la puntuación de candidatos por apariencia y geometría para localizar objetivos especificados textualmente.
- Base para fine-tuning en dominios aéreos propios: reutilizar los codificadores SigLIP congelados y adaptar la política a nuevos mapas o instrucciones.
- Docencia y reproducción de resultados: el repositorio incluye el estado completo y la configuración, lo que facilita reproducir la evaluación del artículo en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB, por lo que la inferencia en precisión original debería caber holgadamente en GPU de consumo, aunque no se indica el pico de memoria.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del checkpoint (0,4 GB), aunque no se especifican modelos concretos.
- Opciones de despliegue: paquete fuente de SBFNav con el comando `sbfnav-eval`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo se apoya en `google/siglip-base-patch16-224`, pero no se han publicado comparativas de rendimiento con otras políticas de navegación aérea guiada por lenguaje.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SBFNav | Política de navegación aérea guiada por lenguaje | no disponible | no disponible | Apache 2.0 | Hugging Face (BigBro23/SBFNav) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ámbito muy restringido: el modelo está diseñado específicamente para navegación aérea en CityNav y no es un modelo de propósito general.
- Adopción mínima: 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- Documentación escasa: no se detallan parámetros totales, contexto, datos de entrenamiento ni resultados de benchmarks en la información disponible.
- Riesgo de generalización limitada: al evaluarse sobre CityNav, el rendimiento fuera de ese entorno o con instrucciones en otros idiomas no está caracterizado.
- Idiomas soportados no especificados: no hay garantía de funcionamiento con instrucciones en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base SigLIP tiene su propia licencia que conviene revisar antes de redistribuir.
- Dependencia de código externo: la inferencia requiere el paquete fuente de SBFNav, no incluido en el repositorio de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/BigBro23/SBFNav
- Modelo base SigLIP: https://huggingface.co/google/siglip-base-patch16-224
