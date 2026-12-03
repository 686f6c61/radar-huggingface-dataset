# khalifadione/neralia-detector

## Resumen

Neralia Detector es un modelo de detección de objetos orientado a la identificación de elementos de interfaz web (campos de formulario, botones, enlaces, casillas, menús y hasta 41 clases distintas). Lo desarrolla el usuario khalifadione y se publica bajo el identificador khalifadione/neralia-detector. Su propósito es servir como apoyo visual a un agente de pruebas web automatizado, actuando como respaldo cuando el árbol DOM no proporciona información suficiente para localizar un elemento.

El modelo se basa en RF-DETR Nano y se ha entrenado desde cero, sin pesos preentrenados, sobre un conjunto de 8.000 páginas web completamente sintéticas generadas y etiquetadas de forma automática por un navegador, con un total de 380.658 elementos anotados. El entrenamiento se realizó en dos etapas (512 px y luego 768 px) sobre una GPU portátil de 6 GB.

Es relevante por su enfoque metodológico: demuestra el desfase entre el rendimiento sobre datos sintéticos (mAP@50 de 0,975) y el rendimiento sobre web real (28 % de elementos correctamente identificados y 49 % localizados en 9 sitios nunca vistos). El repositorio contiene únicamente la descripción del método; los pesos y el dataset no se publican.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RF-DETR Nano (transformer de detección de objetos) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | francés (fr) |
| Licencia | all-rights-reserved (otros, todos los derechos reservados) |
| Formato de pesos | no disponible (los pesos no se publican) |

## Arquitectura y entrenamiento

El modelo emplea RF-DETR en su variante Nano, un detector basado en transformer con mecanismo DETR (Detection Transformer). Se entrenó desde cero, sin inicialización con pesos preentrenados, lo que implica que todas las representaciones visuales se aprendieron exclusivamente a partir del corpus sintético.

Los datos de entrenamiento consisten en 8.000 páginas web generadas de forma íntegramente sintética por un navegador, con etiquetado automático, sumando 380.658 elementos anotados en 41 clases. No se utilizaron capturas de sitios reales. El entrenamiento se estructuró en dos fases de resolución progresiva: primero a 512 px y después a 768 px, ejecutadas en una GPU portátil con 6 GB de memoria. No se dispone de información sobre el número de tokens, composición detallada del dataset ni sobre técnicas de alineación como RLHF o DPO, que no aplican a un detector de objetos.

## Capacidades

- Detección de objetos en capturas de páginas web, con 41 clases de elementos de interfaz: campos, botones, enlaces, casillas, menús, entre otros.
- Localización de elementos mediante cajas delimitadoras (bounding boxes) para su uso como respaldo visual en agentes de prueba web.
- Funcionamiento sobre imágenes de páginas renderizadas, independientemente de la estructura del DOM.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; el modelo se concibe como componente de percepción dentro de un agente externo.
- Capacidades multilingües: limitadas al francés como idioma declarado; no se documenta soporte de otros idiomas.
- Capacidades especiales: no se documentan modos de razonamiento, visión adicional ni audio.

## Casos de uso

- Automatización de pruebas de interfaz web: el modelo actúa como respaldo visual cuando el DOM no expone selectores estables, permitiendo localizar botones o campos por su apariencia en la captura de pantalla.
- Rellenado de formularios en pipelines de QA: detección de campos de entrada y casillas para que un agente de pruebas interactúe con ellos cuando los atributos HTML son ambiguos o dinámicos.
- Verificación visual de despliegues: comparación de la presencia y posición de elementos clave de la interfaz tras un cambio de versión, usando las cajas detectadas como referencia.
- Extracción de estructura de páginas no accesibles por API: identificación de menús, enlaces y botones en capturas de sitios cuyo contenido no está disponible mediante scraping estructurado.
- Investigación sobre brecha sim-to-real: el modelo y su metodología sirven como caso de estudio para medir la degradación de detectores entrenados con datos sintéticos al aplicarse sobre web real.
- Prototipado de asistentes de navegación: integración como módulo de percepción en agentes que necesitan comprender la disposición visual de una página antes de decidir una acción.

## Benchmarks y rendimiento

| Conjunto de evaluación | Métrica | Resultado |
|---|---|---|
| Páginas generadas (validación) | mAP@50 | 0,975 |
| Páginas generadas (validación) | mAP@50:95 | 0,872 |
| 9 sitios reales nunca vistos | Elementos correctamente identificados | 28 % |
| 9 sitios reales nunca vistos | Elementos correctamente localizados | 49 % |

No se han publicado resultados comparativos frente a otros detectores en la información disponible. El propio autor advierte que la puntuación sobre páginas generadas sobreestima de forma notable el rendimiento sobre web real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento se realizó en una GPU de 6 GB, lo que sugiere que la inferencia en la variante Nano es viable en hardware de gama media.
- GPU recomendadas: no disponibles; por el tamaño de la variante Nano, cabría esperar compatibilidad con GPU consumer, aunque no se confirma en la documentación.
- ¿Cabe en GPU consumer? Probable, dado el perfil de entrenamiento en 6 GB, pero no confirmado para inferencia.
- Opciones de despliegue: no disponibles (los pesos no se publican, por lo que no es posible desplegar el modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros detectores de elementos de interfaz web ni con otras variantes de RF-DETR, y los pesos no se publican, lo que impide una evaluación directa.

## Limitaciones y advertencias

- Brecha sim-to-real severa: el rendimiento cae del 0,975 de mAP@50 en datos sintéticos al 28 % de identificación correcta en sitios reales, lo que limita su uso en producción sin un ajuste adicional.
- Pesos y dataset no publicados: el repositorio solo contiene la descripción del método, por lo que el modelo no es utilizable directamente.
- Licencia all-rights-reserved: no se permite uso comercial ni redistribución sin autorización expresa del autor.
- Sesgos potenciales derivados del corpus sintético: al no haberse entrenado con sitios reales, puede no generalizar a patrones de diseño, idiomas o convenciones no representados en las páginas generadas.
- Cobertura lingüística limitada al francés, lo que restringe su aplicación a interfaces en otros idiomas.
- Riesgo de falsos positivos y negativos en elementos con apariencia atípica o en páginas con estilos muy distintos a los del generador sintético.
- No se documentan mecanismos de calibración de confianza ni umbrales recomendados para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khalifadione/neralia-detector
- Documento de método (referenciado en la model card): neralia_detector_methode.pdf
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
