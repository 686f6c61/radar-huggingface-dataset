# hazyp/inkling-2-mini-lens-v3

## Resumen

Inkling 2 Mini Lens v3 es un conjunto de pesos publicado por el usuario hazyp bajo licencia MIT, concebido como una solución para el reto Looped Lens Challenge asociado al modelo `thinkingmachines/Inkling-2-Mini`. No se trata de un modelo de lenguaje completo entrenado desde cero, sino de un conjunto de "traductores" de representaciones internas (lenses) que se aplican sobre las activaciones de un modelo base de tipo looped transformer para extraer predicciones de logits en distintas "visitas" o pasadas internas.

La propuesta técnica combina dos mecanismos: por un lado, traductores de bajo rango con compuerta diagonal que preservan la norma RMS en cada visita (`z * (1 + d_gate) + (z @ P) @ Q.T + b`), y por otro, un Jacobian Lens de rango completo con base PCA de 512 componentes aplicado en las visitas 44, 45 y 46, complementado con un logit lens convencional en la visita 47. La combinación se realiza mediante promediado de probabilidades sobre la misma visita y posición.

La relevancia de esta publicación es acotada y muy específica: se trata de un artefacto de investigación para un reto concreto, con datos de entrenamiento estrictamente sintéticos y sin métricas de rendimiento publicadas en la información disponible. El repositorio aparece vacío (0.0 GB) en el momento de la consulta, sin descargas ni interacciones, lo que sugiere que los pesos podrían no estar efectivamente alojados o que el artefacto es meramente declarativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Traductores de bajo rango con compuerta diagonal preservadores de norma RMS por visita, combinados con Jacobian Lens de rango completo (base PCA top-512) y logit lens |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los datos de entrenamiento incluyen prompts multilingües, pero no se especifican idiomas) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio figura con 0.0 GB) |

## Arquitectura y entrenamiento

La arquitectura descrita no es la de un transformer generativo al uso, sino la de un conjunto de adaptadores de interpretabilidad. Cada visita (identificada como 36, 44, 45, 46 y 47) dispone de un traductor de bajo rango que transforma la activación `z` mediante la expresión `z * (1 + d_gate) + (z @ P) @ Q.T + b`, donde `d_gate` es una compuerta diagonal y `P`, `Q` son matrices de proyección de bajo rango. El término multiplicativo `(1 + d_gate)` preserva la norma RMS de la activación original, lo que evita desviaciones de escala entre visitas.

En las visitas 44, 45 y 46 se añade un Jacobian Lens de rango completo construido sobre una base PCA de las 512 componentes principales, y en la visita 47 se emplea un logit lens convencional. La combinación de las predicciones de ambos mecanismos se hace por promediado de probabilidades en la misma visita y posición. El entrenamiento se realizó exclusivamente con datos sintéticos generados offline: preguntas y completaciones, razonamiento multi-hop, prompts multilingües, aritmética y corrección de erratas, con solapamiento nulo declarado respecto a las preguntas del reto. No se especifican número de tokens, composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Extracción de predicciones de logits en visitas internas intermedias de un modelo looped transformer (visitas 36, 44, 45, 46 y 47).
- Interpretabilidad de representaciones internas mediante lenses de bajo rango y de rango completo.
- Preservación de la norma RMS de las activaciones durante la transformación, lo que facilita la comparabilidad entre visitas.
- Combinación probabilística de dos mecanismos de lens (low-rank y Jacobian) en una misma visita y posición.
- Manejo declarado de prompts multilingües, aritméticos, multi-hop y de corrección de erratas en el conjunto de entrenamiento sintético.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido (thinking mode).
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación en interpretabilidad de modelos looped: el artefacto permite inspeccionar cómo evoluciona la predicción de logits a lo largo de las visitas internas de `Inkling-2-Mini`, lo que resulta útil para estudiar la dinámica de cómputo recurrente.
- Reproducción del Looped Lens Challenge: sirve como referencia para participantes que quieran comparar su propia implementación de lenses contra una solución publicada con visitas y combinación de mecanismos definidas.
- Análisis de preservación de norma en adaptadores: el diseño con compuerta diagonal y factor `(1 + d_gate)` puede reutilizarse como plantilla para construir transformaciones que no alteren la escala de las activaciones.
- Estudio de combinación de lenses de distinto rango: la mezcla por promediado de probabilidades entre low-rank y Jacobian Lens top-512 es un caso concreto para evaluar estrategias de ensamblado de predicciones internas.
- Evaluación de datos sintéticos para entrenamiento de adaptadores: el uso declarado de preguntas sintéticas offline sin solapamiento con el conjunto del reto sirve como ejemplo de protocolo de generación de datos para tareas de interpretabilidad.
- Docencia y experimentación con logit lens: el artefacto puede emplearse en entornos académicos para ilustrar cómo se extraen predicciones de capas intermedias y cómo se comparan con la salida final del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, ya que no se especifica el tamaño de los pesos ni del modelo base sobre el que operan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del tamaño del modelo base `Inkling-2-Mini`, que no se detalla.
- Opciones de despliegue: no disponible; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Nota: el repositorio figura con un tamaño de 0.0 GB, por lo que la disponibilidad efectiva de los pesos no puede confirmarse a partir de la información proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (lenses o adaptadores de interpretabilidad para modelos looped) con parámetros, contexto o licencia verificables.

## Limitaciones y advertencias

- El artefacto está diseñado específicamente para el reto `thinkingmachines/Inkling-2-Mini`; no es un modelo de propósito general y no puede usarse como modelo generativo autónomo.
- El repositorio aparece con tamaño 0.0 GB, 0 descargas y 0 likes, lo que impide verificar que los pesos estén realmente disponibles.
- No se documentan sesgos conocidos, pero al entrenarse con datos sintéticos generados offline, la distribución de esos datos condiciona el comportamiento del adaptador y puede no reflejar distribuciones reales.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto, pero las predicciones extraídas por los lenses pueden ser incorrectas o poco calibradas, especialmente en visitas tempranas.
- No se especifican los idiomas cubiertos ni las limitaciones de contexto del modelo base.
- La licencia MIT permite uso comercial, pero al ser un artefacto de investigación sin métricas publicadas, no se recomienda su uso en producción sin una evaluación propia.
- No se detalla si los datos sintéticos de entrenamiento incluyen contenido sensible ni cómo se filtraron.

## Enlaces

- [Hugging Face: hazyp/inkling-2-mini-lens-v3](https://huggingface.co/hazyp/inkling-2-mini-lens-v3)
- Modelo base del reto: `thinkingmachines/Inkling-2-Mini` (referenciado en la model card; no se proporciona URL directa en la información disponible)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
