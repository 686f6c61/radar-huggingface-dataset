# JoTalbot/ua-legal-lm

## Resumen

ua-legal-lm es un modelo de lenguaje en ucraniano entrenado desde cero por el usuario JoTalbot, orientado al dominio juridico de Ucrania. Se ha entrenado exclusivamente con datos abiertos de caracter legal publicados de forma legal, segun indica la model card, y se distribuye en un repositorio de apenas 0,2 GB, lo que sugiere un modelo de pequeno tamano.

El modelo se presenta como un "legal-LM" nativo en ucraniano (codigo de idioma `uk`), entrenado durante 600 pasos con una perdida de validacion de 4,5521 (perplejidad aproximada de 94,8). No se especifican arquitectura, numero de parametros ni longitud de contexto en la informacion disponible.

Su relevancia es limitada pero concreta: cubre un nicho poco atendido (lenguaje juridico ucraniano) con datos abiertos y anonimizados, y puede servir como base experimental para tareas de procesamiento de lenguaje natural legal en ucraniano. El repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ucraniano (uk) |
| Licencia | no disponible |
| Formato de pesos | no disponible (tamano del repo: 0,2 GB) |

## Arquitectura y entrenamiento

La model card indica que el modelo se entrena "desde cero" (from-scratch) sobre datos abiertos de caracter legal de Ucrania, procedentes de los datasets `JoTalbot/ua-edrsr` (registro estatal de decisiones judiciales) y `JoTalbot/ua-open-data`. No se detalla la arquitectura interna (transformer, MoE, SSM u otra), ni el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de ajuste como RLHF o DPO.

Los unicos datos de entrenamiento publicados son: 600 pasos de entrenamiento y una perdida de validacion de 4,5521, equivalente a una perplejidad aproximada de 94,8, con fecha de actualizacion del 2 de octubre de 2026. La model card declara que solo se emplean datos abiertos publicados legalmente y que se ha preservado la anonimizacion de las fuentes.

## Capacidades

- Generacion de texto en ucraniano, presumiblemente orientada al dominio juridico.
- Entrenamiento sobre corpus legales ucranianos (decisiones judiciales y datos abiertos).
- Capacidad multilingue: no disponible; el modelo declara unicamente el idioma ucraniano.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento (etiquetas think): no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Clasificacion de documentos judiciales: el modelo puede emplearse como base para categorizar resoluciones del registro estatal de decisiones judiciales (EDRSR) por materia o tipo de procedimiento, aprovechando el dominio legal ucraniano del corpus de entrenamiento.
- Busqueda semantica en corpus legales: generar representaciones o continuaciones sobre textos legales ucranianos para apoyar sistemas de recuperacion de jurisprudencia.
- Asistencia a la redaccion de borradores legales: completar o sugerir fragmentos de texto juridico en ucraniano en entornos de apoyo a profesionales del derecho.
- Extraccion y normalizacion de entidades legales: identificar partes, articulos o referencias normativas en documentos ucranianos como paso previo a pipelines de analisis.
- Investigacion academica en PLN legal ucraniano: servir como punto de partida (baseline) para experimentos de modelado de lenguaje en un idioma y dominio con pocos recursos publicos.
- Prototipado de asistentes de consulta normativa: integrar el modelo en demos de preguntas y respuestas sobre normativa ucraniana, siempre con revision humana dada la ausencia de datos de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion de 4,5521 (perplejidad aproximada de 94,8) tras 600 pasos de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio (0,2 GB) sugiere que el modelo puede cargarse en GPU de consumo, pero no se confirma el numero de parametros ni el formato de pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable por el tamano del repositorio, sin datos confirmados.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; no se especifica el formato de pesos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (modelos legales en ucraniano entrenados desde cero) en la informacion disponible.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si se permite el uso comercial; debe consultarse al autor antes de cualquier despliegue en produccion.
- Entrenamiento muy corto (600 pasos) y perplejidad elevada (aproximadamente 94,8), lo que indica una calidad de generacion limitada y un riesgo alto de texto incoherente o alucinaciones.
- Sin datos de arquitectura, parametros ni contexto: imposible estimar con precision el alcance de las tareas que puede resolver.
- Cobertura linguistica restringida al ucraniano; no hay evidencia de capacidades en otros idiomas.
- Ausencia de benchmarks publicados: no existe evaluacion objetiva de calidad en tareas legales.
- Riesgo de sesgos derivados del corpus de decisiones judiciales y datos abiertos utilizados, no analizados en la model card.
- Repositorio sin descargas ni likes: no hay evidencia de uso comunitario ni de validacion externa.
- Aunque la model card declara anonimizacion de fuentes, no se documenta el procedimiento de verificacion; en aplicaciones legales reales debe revisarse el cumplimiento normativo.

## Enlaces

- Hugging Face: https://huggingface.co/JoTalbot/ua-legal-lm
- Dataset EDRSR: https://huggingface.co/datasets/JoTalbot/ua-edrsr
- Dataset de datos abiertos: https://huggingface.co/datasets/JoTalbot/ua-open-data
