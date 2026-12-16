# namuguru/graft-400m-skew-6k

## Resumen

`namuguru/graft-400m-skew-6k` es un artefacto de investigación publicado en Hugging Face por el usuario `namuguru`, etiquetado como crosscoder y sparse autoencoder (SAE) orientado a interpretabilidad y dinámica de entrenamiento. No se trata de un modelo de lenguaje generativo, sino de un componente de análisis que, por su nombre y tamaño de repositorio (0,9 GB), parece corresponder a un crosscoder entrenado sobre representaciones de un modelo base de aproximadamente 400 millones de parámetros, con una configuración de sesgo ("skew") y un presupuesto o paso de entrenamiento asociado a "6k".

El interés de este tipo de artefactos radica en que permiten descomponer activaciones internas de redes neuronales en características dispersas y comparar representaciones entre modelos o capas, lo cual es relevante para equipos que investigan alineamiento, monitorización de características y dinámica de entrenamiento. La información pública disponible es muy limitada: no hay pipeline declarado, no se especifican idiomas y la licencia figura como "other" con acceso restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (según etiquetas del repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje con contexto declarado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible (tamaño de repo: 0,9 GB) |

## Arquitectura y entrenamiento

Las etiquetas del repositorio indican que se trata de un crosscoder y un sparse autoencoder, dos técnicas habituales en interpretabilidad mecanicista. Un crosscoder entrena codificadores dispersos sobre activaciones de uno o varios modelos para identificar características compartidas o específicas entre ellos; un SAE descompone activaciones en una base sobredimensionada y dispersa de características interpretables. El sufijo "400m" sugiere que el artefacto se entrena sobre representaciones de un modelo de unos 400 millones de parámetros, y "skew-6k" apunta a una variante con sesgo y a un presupuesto o paso de entrenamiento de 6.000 iteraciones o 6.000 características, aunque no se detalla en la información disponible.

No se han publicado en la información proporcionada datos sobre el número de tokens de entrenamiento, la composición del dataset (más allá de la referencia `dataset:namuguru/canopy-crosscoder`), el uso de RLHF/DPO ni innovaciones técnicas concretas como decodificación especulativa o atención lineal. Tampoco se especifica la función de pérdida, la tasa de dispersión objetivo ni la arquitectura exacta del codificador.

## Capacidades

- Extracción y descomposición de características dispersas a partir de activaciones internas de un modelo base.
- Análisis comparativo de representaciones entre modelos o capas (propósito habitual de un crosscoder).
- Estudio de dinámica de entrenamiento, según la etiqueta `training-dynamics`.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: no se declaran modos de pensamiento, visión ni audio.

## Casos de uso

- Interpretabilidad de características: usar el crosscoder para descomponer activaciones de un modelo de 400M y localizar características asociadas a conceptos concretos, lo que facilita auditar comportamientos internos antes de desplegar el modelo.
- Comparación entre checkpoints: entrenar o aplicar el artefacto sobre dos versiones de un modelo para identificar qué características cambian durante el entrenamiento, útil en estudios de dinámica de entrenamiento.
- Monitorización de alineamiento: emplear las características extraídas como señales de alerta en pipelines de evaluación interna, detectando activaciones anómalas en dominios sensibles.
- Investigación académica en SAEs: servir como referencia reproducible para comparar variantes de crosscoders con sesgo ("skew") frente a configuraciones sin sesgo.
- Análisis de sesgos representacionales: inspeccionar qué características se activan ante estímulos demográficos o de dominio, como paso previo a mitigaciones.
- Desarrollo de herramientas de depuración: integrar el crosscoder en un cuaderno de análisis para visualizar características activas por capa y por token, apoyando la depuración de modelos pequeños.
- Estudio de transferencia entre modelos: aprovechar la naturaleza de crosscoder para medir cuántas características son compartidas entre un modelo de 400M y otro de tamaño similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,9 GB, por lo que la carga de pesos en memoria sería del orden de 1 GB en precisión nativa, aunque no se especifica el formato.
- GPU recomendadas: no disponible; por el tamaño del artefacto, cabría en GPUs consumer con al menos 4 GB de VRAM, pero no hay datos oficiales.
- Cabe en consumer GPU: probablemente sí (RTX 3060 o superior), sin confirmación del autor.
- Opciones de despliegue: no se declaran; al no ser un modelo generativo, no aplican vLLM, llama.cpp, Ollama ni TGI de forma estándar. Se requeriría un script de carga propio (por ejemplo, PyTorch) para inspeccionar los pesos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado artefactos comparables en la información recibida, y las etiquetas del repositorio no permiten identificar alternativas concretas con datos verificables.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede bloquear el uso automatizado en CI.
- Licencia "other": no se detallan los términos; hay que revisar el acuerdo de acceso antes de cualquier uso comercial o redistribución.
- Información técnica muy escasa: no se especifican arquitectura exacta, hiperparámetros, dataset ni métricas, lo que dificulta evaluar la calidad del artefacto.
- No es un modelo de lenguaje: no debe esperarse generación de texto, tool calling ni capacidades conversacionales.
- Riesgo de alucinación: no aplica en el sentido habitual, pero las interpretaciones derivadas de las características extraídas pueden ser erróneas si el SAE no está bien calibrado.
- Sin datos de sesgo ni de cobertura lingüística: no se puede garantizar un comportamiento equitativo en dominios sensibles.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación ni de reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/graft-400m-skew-6k
- Dataset referenciado en etiquetas: https://huggingface.co/datasets/namuguru/canopy-crosscoder
