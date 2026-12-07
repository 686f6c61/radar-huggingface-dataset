# bubskee/inkling-skeleton-lens

## Resumen

inkling-skeleton-lens es un artefacto de interpretabilidad mecanicista publicado por el usuario bubskee sobre el modelo base thinkingmachines/Inkling-2-Mini. No se trata de un modelo generativo al uso, sino de una "lente" (lens) entrenada para leer y manipular representaciones internas de un transformer con bucles (looped transformer). El repositorio se enmarca en el denominado looped-lens-challenge y lleva asociadas las etiquetas mechanistic-interpretability, steering, ndif y lens, lo que indica que su propósito es el análisis de circuitos y la direccionalidad de activaciones, no la inferencia de texto convencional.

El paquete pesa 6,7 GB, coherente con un conjunto de pesos de sonda o diccionarios de direcciones superpuestos al modelo base, más que con un checkpoint completo. El acceso está restringido (gated) en Hugging Face y requiere aceptar condiciones antes de la descarga. La licencia declarada es MIT, aunque conviene verificar las condiciones del modelo base, ya que la licencia del artefacto no necesariamente cubre los pesos subyacentes de Inkling-2-Mini.

Por su naturaleza, este artefacto es relevante para investigadores que trabajan en interpretabilidad de arquitecturas con cómputo recurrente, donde la noción de profundidad efectiva y la reutilización de bloques complican las técnicas de lensing clásicas. No hay información pública sobre el pipeline, los idiomas soportados ni resultados de evaluación en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente de interpretabilidad sobre transformer con bucles (looped transformer); arquitectura del artefacto no disponible en detalle |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 6,7 GB; probable safetensors, sin confirmar) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del artefacto. Por las etiquetas (looped-transformer, lens, looped-lens-challenge) cabe inferir que se trata de una sonda o conjunto de direcciones entrenadas para interrogar las activaciones de un transformer que reutiliza bloques en múltiples iteraciones (looping). Este tipo de arquitecturas comparte parámetros a lo largo de pasos recurrentes, de modo que las técnicas de lensing por capa deben adaptarse para distinguir el paso de bucle del índice de capa.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.) más allá de la propia naturaleza del artefacto de interpretabilidad. Toda esta sección debe considerarse no disponible a falta de la model card completa.

## Capacidades

- Lectura de representaciones internas: el artefacto está diseñado para inspeccionar activaciones del modelo base Inkling-2-Mini, no para generar texto de forma autónoma.
- Steering: la etiqueta steering sugiere que permite aplicar direcciones de control sobre las activaciones para modular el comportamiento del modelo base.
- Análisis de transformers con bucles: orientado a estudiar cómo evolucionan las representaciones a lo largo de los pasos recurrentes.
- Integración con NDIF: la etiqueta ndif apunta a compatibilidad con la infraestructura National Deep Inference Fabric para ejecutar experimentos de interpretabilidad a distancia.
- Participación en el looped-lens-challenge: el artefacto está pensado como contribución a un reto de investigación comparativa de lentes.
- Generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes y capacidades multilingües: no disponibles para este artefacto; dependen del modelo base y no se documentan aquí.

## Casos de uso

- Investigación en interpretabilidad mecanicista: usar la lente para proyectar activaciones de Inkling-2-Mini en un espacio legible y estudiar qué direcciones codifican conceptos concretos a lo largo de los bucles.
- Análisis de circuitos recurrentes: comparar cómo cambia la representación entre el primer y el enésimo paso de bucle para identificar qué información se refina y cuál se descarta.
- Steering controlado en experimentos: aplicar las direcciones aprendidas para inducir o suprimir comportamientos en el modelo base y medir el efecto con métricas de evaluación.
- Reproducción de experimentos del looped-lens-challenge: servir como referencia o baseline para otros equipos que compitan en el mismo reto.
- Auditoría de sesgos internos: inspeccionar direcciones asociadas a atributos sensibles para diagnosticar sesgos latentes antes de desplegar el modelo base.
- Docencia y formación: ilustrar en cursos de interpretabilidad cómo se construye y valida una lente sobre una arquitectura no estándar.
- Desarrollo de herramientas de depuración: integrar la lente en pipelines internos que monitoricen la evolución de activaciones durante la inferencia del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo ocupa 6,7 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos del artefacto, además de la memoria requerida por el modelo base Inkling-2-Mini.
- GPU recomendadas: no disponibles; dependerán del tamaño del modelo base y del modo de carga de la lente.
- Cabe en GPU de consumo: probablemente sí para el artefacto en solitario (6,7 GB), pero el modelo base condiciona el requisito total; sin datos confirmados.
- Opciones de despliegue: no disponibles; al ser un artefacto de interpretabilidad, el despliegue típico sería mediante scripts de PyTorch y la infraestructura NDIF, no mediante vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada artefactos comparables de la misma categoría (lentes sobre transformers con bucles) con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Naturaleza no generativa: no debe emplearse como modelo de lenguaje; su función es analítica sobre el modelo base.
- Dependencia del modelo base: cualquier resultado depende de la versión exacta de thinkingmachines/Inkling-2-Mini; cambios en el base pueden invalidar la lente.
- Licencia: el artefacto es MIT, pero la licencia del modelo base puede imponer restricciones adicionales para uso comercial; verificar antes de producción.
- Sesgos y alucinación: no aplicables directamente al artefacto, pero las conclusiones extraídas de él heredan los sesgos del modelo base.
- Idiomas y contexto: no documentados; no asumir cobertura multilingüe ni una ventana de contexto concreta.
- Madurez: cero descargas y cero likes en el momento de la consulta, lo que sugiere un artefacto reciente y sin validación comunitaria amplia.
- Documentación escasa: sin model card detallada, pipeline ni métricas publicadas; el uso en producción exigiría una validación propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bubskee/inkling-skeleton-lens
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Infraestructura NDIF: https://ndif.us
- Looped-lens-challenge: no disponible (no se ha encontrado URL en la información proporcionada)
