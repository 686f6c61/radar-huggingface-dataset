# IVD-AntibodyLab/abranklift

## Resumen

AbRankLift es el componente de proposicion de mutaciones legales del flujo AbGROLoop, desarrollado por IVD-AntibodyLab. Se distribuye como una unica red politica de solo inferencia (`AbGROLoop_AbRankLift_policy.pt`) junto con su configuracion de red congelada y su politica de mutacion. No es un modelo de proposito general: su tarea es proponer sustituciones de aminoacidos en regiones determinadas de anticuerpos bajo guardas de CDR y bioquimicas bloqueadas.

La propuesta solo se conserva si la comparacion mediante ACRRank del flujo completo la acepta, de modo que las puntuaciones de la politica son senales sustitutas (surrogate) y no una medida de afinidad, desarrollabilidad, seguridad, eficacia ni evidencia clinica. El repositorio no incluye ejemplos de entrenamiento, estado de optimizador, rutas locales ni pesos base de terceros; el runtime publico utiliza la numeracion ANARCII/AbNumber directamente y no aplica parches especificos de maquina.

Es relevante ahora por su fecha de publicacion muy reciente (22 de diciembre de 2026, actualizado el 28 de diciembre de 2026) y por su modelo de licencia restrictivo orientado a uso no modificado dentro del flujo AbGROLoop. El tamano del repositorio es de 0.0 GB segun Hugging Face, por lo que los pesos no estan disponibles en el repositorio de forma publica o su peso es despreciable en relacion a la cuota informada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red politica de inferencia para propuesta de mutaciones (no se detalla el tipo de red; no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AbGROLoop Use-Only License 1.0 (uso no modificado permitido; modificacion y redistribucion no) |
| Formato de pesos | Checkpoint `.pt` (`AbGROLoop_AbRankLift_policy.pt`) |

## Arquitectura y entrenamiento

La model card describe AbRankLift como la parte de propuesta de mutaciones legales del flujo AbGROLoop. La red liberada es una politica de solo inferencia con configuracion de red congelada y politica de mutacion congelada. Las propuestas se generan bajo guardas bloqueadas de regiones CDR y de criterios bioquimicos; una propuesta solo se retiene si la comparacion ACRRank del flujo completo la acepta. El runtime publico emplea numeracion ANARCII/AbNumber directamente.

No se proporciona informacion sobre el numero de parametros, la arquitectura concreta (transformer, red de grafos, etc.), el volumen o composicion de los datos de entrenamiento, ni si se aplico RLHF, DPO o algun otro procedimiento de alineamiento. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o mecanismos de atencion, porque la informacion disponible no los menciona. No hay informacion de entrenamiento adicional en el material suministrado.

## Capacidades

- Propuesta de sustituciones de aminoacidos en anticuerpos bajo guardas de CDR y bioquimicas.
- Generacion de mutaciones "legales" (es decir, restringidas por guardas) para optimizacion de anticuerpos.
- Integracion dentro del flujo AbGROLoop para filtrado mediante ACRRank.
- Ranking de proteinas (tag `protein-ranking` indicado en el repositorio).
- Diseno y optimizacion de anticuerpos (tags `antibody-design`, `antibody-optimization`).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni agentes conversacionales.

## Casos de uso

- Optimizacion de regiones CDR de anticuerpos candidatos: AbRankLift propone sustituciones bajo guardas bioquimicas y de CDR, y el flujo ACRRank filtra las propuestas aceptadas, lo que permite iterar sobre candidatos de anticuerpo sin salir del espacio de mutaciones legales.
- Cribado de mutantes in silico en pipelines de discovery: el modelo genera propuestas de mutacion restringidas que se pueden incorporar a flujos de evaluacion computacional previa a la sintesis experimental.
- Reranking de candidatos tras una ronda de diseno: al operar con numeracion ANARCII/AbNumber, las propuestas pueden mapearse de forma reproducible sobre regiones conocidas de anticuerpos para seleccionar variantes a priorizar.
- Flujos reproducibles de investigacion con bloqueo de revision: el requerimiento de mantener la revision del modelo-lock junto a los resultados permite auditar resultados experimentales en entornos de laboratorio.
- Integracion en una etapa de propuesta dentro de un proceso AbGROLoop completo: el modelo actua como generador de mutaciones y el filtro ACRRank decide que propuestas se conservan, evitando confiar en las puntuaciones de la politica como medida de calidad.
- Evaluacion comparativa de mutaciones en entornos academicos: con licencia de uso solo no modificado, puede emplearse para reproducir experimentos publicados siempre que no se modifique ni redistribuya el archivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio se reporta como 0.0 GB y no se especifican parametros ni precision, por lo que no puede estimarse con rigor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: no se documentan; la model card indica que el runtime publico usa numeracion ANARCII/AbNumber y el formato es un checkpoint `.pt`, por lo que el despliegue depende del flujo AbGROLoop. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no identifica modelos comparables en la misma categoria (propuesta de mutaciones en anticuerpos dentro de un flujo de optimizacion) ni ofrece datos para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Las puntuaciones de la politica son senales sustitutas: no miden afinidad, desarrollabilidad, seguridad, eficacia ni evidencia clinica.
- La propuesta de mutaciones debe ser validada por el flujo completo (filtro ACRRank); usar el modelo aislado no garantiza que una mutacion sea aceptada.
- Licencia AbGROLoop Use-Only License 1.0: se permite el uso no modificado; la modificacion y la redistribucion no estan permitidas.
- Se requiere usar el flujo AbGROLoop completo y conservar la revision del model-lock junto a los resultados reportados.
- El runtime publico no aplica parches especificos de maquina, por lo que las ejecuciones deben usar numeracion ANARCII/AbNumber directamente.
- No hay informacion sobre sesgos, idiomas, contexto ni datos de entrenamiento, lo que impide evaluar riesgos de generalizacion.
- El repositorio no incluye ejemplos de entrenamiento, estado de optimizador, rutas locales ni pesos base de terceros.
- No se han publicado resultados de benchmarks; no hay evidencia cuantitativa de rendimiento en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/IVD-AntibodyLab/abranklift
- Licencia (AbGROLoop Use-Only License 1.0): https://github.com/IVD-AntibodyLab/AbGROLoop/blob/main/LICENSE
