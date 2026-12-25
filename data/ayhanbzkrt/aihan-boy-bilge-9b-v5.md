# ayhanbzkrt/aihan-boy-bilge-9b-v5

## Resumen

aihan-boy-bilge-9b-v5 es un adaptador LoRA (PEFT) en safetensors que se monta sobre el modelo base BILGEM-AI/Bilge-9B-base, desarrollado por el usuario ayhanbzkrt. Su proposito declarado es el ajuste del modelo base para tareas de alfabetizacion informacional (information literacy) siguiendo el marco ACRL, con enfasis en generacion aumentada por recuperacion (RAG) y en la capacidad de abstenerse de responder cuando la evidencia disponible no basta.

El modelo esta especializado exclusivamente en turco (codigo de idioma `tr`) y su repo ocupa 0,1 GB, lo que confirma que se distribuye unicamente el adaptador y no los pesos completos del modelo de 9.000 millones de parametros. Es relevante para desarrolladores que construyen asistentes documentales en turco con requisitos estrictos de citacion y rechazo controlado de preguntas fuera de alcance, aunque su adopcion esta limitada por el acceso restringido (gated) y la licencia comunitaria especifica.

No se dispone de informacion publicada sobre numero de tokens de entrenamiento, composicion del dataset ni resultados de evaluacion en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (QLoRA) sobre transformer BILGEM-AI/Bilge-9B-base |
| Parametros totales | No disponible para el adaptador; el modelo base es de 9B segun su denominacion |
| Parametros activos | No disponible (no consta que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenamiento QLoRA; cuantizaciones de inferencia del adaptador no disponibles |
| Idiomas soportados | Turco (`tr`) |
| Licencia | bilge-community-license-1.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador de bajo rango (LoRA) entrenado con QLoRA sobre BILGEM-AI/Bilge-9B-base, un modelo de 9.000 millones de parametros. La libreria declarada es `peft` y los pesos se sirven en `safetensors`; el repo de 0,1 GB corresponde al conjunto de matrices del adaptador, no a los pesos base. Para inferencia es necesario cargar el modelo base y aplicar el adaptador.

Los tags indican que el ajuste se oriento a information literacy conforme al marco ACRL, con enfasis en RAG y en abstention (rechazo explicito de responder). No se han publicado detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset, el rango y alpha del LoRA, ni si hubo fases de RLHF o DPO. Tampoco consta la implementacion de tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en turco con especializacion en alfabetizacion informacional y evaluacion de fuentes.
- Respuestas orientadas a RAG: interpretacion de contexto recuperado y atribucion a las fuentes proporcionadas.
- Abstencion controlada: el ajuste busca que el modelo decline responder cuando la evidencia recuperada es insuficiente, en lugar de alucinar.
- Razonamiento multi-paso limitado al dominio documental, segun los tags de entrenamiento.
- Soporte de tool calling y function calling: no consta en la informacion disponible.
- Capacidades de vision y audio: no disponibles.
- Multilingue: no; el modelo declara unicamente turco.

## Casos de uso

- Asistente de biblioteca universitaria en turco: el modelo puede evaluar consultas de estudiantes, recomendar estrategias de busqueda y citar fuentes del catalogo, gracias a su ajuste especifico en el marco ACRL.
- Sistema RAG documental con rechazo de preguntas fuera de alcance: al estar ajustado para abstenerse, es adecuado en entornos donde responder con informacion no verificada es mas costoso que no responder.
- Verificacion de fuentes en redaccion periodica: integrado en un pipeline que pasa los articulos recuperados como contexto, el modelo puede senalar afirmaciones sin respaldo en las fuentes proporcionadas.
- Formacion en competencias digitales: generacion de ejercicios y retroalimentacion sobre evaluacion de fuentes para programas educativos en turco.
- Atencion al usuario sobre normativa interna: desplegado sobre una base documental de politicas de la organizacion, con abstención cuando la consulta no aparece en los documentos recuperados.
- Filtro de calidad en ingestion de datos: clasificar y comentar documentos recuperados antes de indexarlos, marcando aquellos con afirmaciones no sustentadas.
- Evaluacion comparativa de sistemas RAG: usar el adaptador como componente de referencia para medir la tasa de abstencion frente a modelos base sin ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la informacion proporcionada; depende del modelo base Bilge-9B y de la cuantizacion elegida.
- El adaptador en si ocupa aproximadamente 0,1 GB en disco; el requisito dominante es el del modelo base de 9B.
- GPU recomendadas: no disponibles. Con un modelo base de 9B, el ajuste cabe previsiblemente en GPU de 24 GB en cuantizacion de 8 bits o inferior, pero no hay datos confirmados.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargarlo junto al modelo base; no consta compatibilidad verificada con llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Acceso |
|---|---|---|---|---|---|
| aihan-boy-bilge-9b-v5 | Adaptador sobre base de 9B | No disponible | Turco | bilge-community-license-1.0 | Restringido (gated) |
| BILGEM-AI/Bilge-9B-base | 9B | No disponible | No disponible | No disponible | No disponible |
| Alternativas turcas de 9B | No disponible | No disponible | Turco | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y exige aceptar condiciones en Hugging Face antes de la descarga.
- Licencia bilge-community-license-1.0: las condiciones de uso comercial no estan detalladas en la informacion disponible; deben revisarse antes de cualquier despliegue en produccion.
- Dependencia del modelo base: el adaptador no es autonomo y hereda las limitaciones, sesgos y contexto de Bilge-9B-base.
- Monolingue: solo turco; no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinacion: aunque el ajuste busca la abstencion, no hay evaluaciones publicadas que cuantifiquen la tasa de rechazo ni de falsos positivos.
- Sin datos de entrenamiento publicados: se desconoce el volumen y la composicion del dataset, lo que dificulta evaluar sesgos y cobertura.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en produccion.
- No consta soporte de tool calling ni de agentes; no asumirlo en disenos que dependan de esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/ayhanbzkrt/aihan-boy-bilge-9b-v5
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: bilge-community-license-1.0 (referenciada en la model card del repositorio)
