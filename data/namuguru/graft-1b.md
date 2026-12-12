# namuguru/graft-1b

## Resumen

Graft-1b es un artefacto de investigación publicado por el usuario namuguru en Hugging Face, etiquetado como crosscoder y sparse autoencoder (SAE) orientado a interpretabilidad y dinámica de entrenamiento. No se trata de un modelo de lenguaje generativo al uso, sino de una herramienta de análisis: un crosscoder entrenado sobre las activaciones internas de modelos de lenguaje para descomponerlas en características dispersas y comparables entre distintas redes o checkpoints. El repositorio ocupa 4,8 GB y está vinculado al dataset `namuguru/canopy-crosscoder`.

La relevancia de este tipo de artefactos radica en que los crosscoders permiten estudiar cómo evolucionan las representaciones internas durante el entrenamiento y cómo se alinean las características entre modelos de distinta inicialización o escala. Sin embargo, la información pública disponible es mínima: no se especifican parámetros del modelo subyacente, arquitectura concreta, idiomas ni resultados de evaluación. El acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.

Dado que la model card no aporta especificaciones técnicas detalladas, esta ficha refleja únicamente lo verificable desde los metadatos y marca explícitamente como "no disponible" todo aquello que no puede confirmarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (según tags del repositorio); arquitectura del modelo analizado no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada, acceso gated) |
| Formato de pesos | no disponible (el repo contiene 4,8 GB de artefactos; formato concreto no especificado) |

## Arquitectura y entrenamiento

Los tags del repositorio identifican el artefacto como un crosscoder y un sparse autoencoder. Un crosscoder es una extensión de los SAE tradicionales que se entrena de forma conjunta sobre las activaciones de dos o más modelos (o dos checkpoints del mismo modelo), de modo que las características aprendidas quedan alineadas entre ambas redes. Esto permite comparar representaciones, detectar características compartidas y estudiar la dinámica de entrenamiento a lo largo del tiempo.

El dataset asociado es `namuguru/canopy-crosscoder`, presumiblemente el corpus de activaciones empleado para el entrenamiento. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el modelo o modelos de origen cuyas activaciones se capturaron, la anchura del diccionario de características, la tasa de dispersión (L1) ni si se aplicaron técnicas de regularización específicas. Tampoco se documenta el proceso de evaluación de las características aprendidas.

## Capacidades

- Análisis de interpretabilidad: descomposición de activaciones en características dispersas mediante un crosscoder.
- Comparación entre modelos o checkpoints: alineación de características entre dos redes entrenadas conjuntamente.
- Estudio de dinámica de entrenamiento: seguimiento de la evolución de características a lo largo de checkpoints (según el tag `training-dynamics`).
- No es un modelo generativo: no se documenta capacidad de generación de texto, razonamiento, código, matemáticas ni visión.
- Soporte de tool calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación en interpretabilidad mecanística: usar el crosscoder para descomponer activaciones de un transformer y obtener un diccionario de características interpretables que permita auditar qué representaciones internas codifican conceptos concretos.
- Comparación de representaciones entre checkpoints: analizar cómo cambian las características a lo largo del entrenamiento, identificando cuándo emergen determinadas representaciones (por ejemplo, capacidades lingüísticas o de razonamiento).
- Detección de características compartidas entre modelos: alinear dos redes de distinta inicialización para identificar representaciones universales frente a las específicas de cada entrenamiento.
- Auditoría de seguridad de modelos: localizar características asociadas a comportamientos indeseados (toxicidad, sesgo, jailbreak) para su monitorización o supresión.
- Estudio de transferencia entre escalas: comparar las características de un modelo pequeño con las de uno mayor para entender qué representaciones se conservan al escalar.
- Docencia y formación en interpretabilidad: servir como ejemplo práctico de entrenamiento de un crosscoder sobre activaciones reales, con un dataset asociado reproducible.
- Base para experimentos de steering: emplear las direcciones de características aprendidas para modificar el comportamiento del modelo subyacente en inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 4,8 GB, por lo que el almacenamiento necesario es de al menos ese tamaño.
- GPU recomendadas: no disponible. Depende del tamaño del crosscoder y del modelo subyacente cuyas activaciones se analicen.
- Cabe en GPU de consumo: probablemente sí para el propio crosscoder (4,8 GB de artefactos), pero el modelo subyacente a analizar puede requerir hardware mayor; no confirmado.
- Opciones de despliegue: no se documentan (no hay pipeline definido en Hugging Face; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/graft-1b | Crosscoder / SAE | no disponible | no disponible | other (gated) | Restringida |
| Alternativas de crosscoders públicos | Crosscoder / SAE | no disponible | no disponible | variable | no disponible |
| Alternativas de SAE públicos | Sparse autoencoder | no disponible | no disponible | variable | no disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face; no es de descarga libre.
- Licencia "other": no se especifican los términos exactos, por lo que el uso comercial no está garantizado y debe revisarse la licencia completa antes de cualquier aplicación.
- Documentación insuficiente: no se detallan arquitectura, hiperparámetros, modelo subyacente ni metodología de evaluación, lo que dificulta la reproducibilidad.
- Sin métricas de calidad: no hay benchmarks que permitan evaluar la fidelidad o interpretabilidad de las características aprendidas.
- Riesgo de sobreinterpretación: las características de un SAE o crosscoder no siempre corresponden a conceptos humanos claros; pueden existir características polisémicas o muertas.
- Sesgos heredados: cualquier sesgo presente en el modelo o modelos de origen cuyas activaciones se capturaron se reflejará en las características aprendidas.
- Idiomas: no se especifica qué lenguas cubre el artefacto.
- No apto para producción generativa: no es un modelo de lenguaje y no debe emplearse como tal.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/graft-1b
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
