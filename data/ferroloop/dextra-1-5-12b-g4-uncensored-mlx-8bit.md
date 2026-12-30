# FerroLoop/Dextra-1.5-12B-G4-Uncensored-MLX-8bit

## Resumen

Dextra-1.5-12B-G4-Uncensored-MLX-8bit es una cuantizacion en 8 bits para la libreria MLX de Apple Silicon del modelo FerroLoop/Dextra-1.5-12B-G4-Uncensored, un modelo multimodal de tipo image-text-to-text orientado a agentes de interfaz grafica (GUI) y uso de ordenador (computer-use). Lo publica el usuario FerroLoop en Hugging Face el 30 de diciembre de 2026, con licencia Apache 2.0 y acceso restringido mediante aceptacion de condiciones.

El modelo emplea una arquitectura que los tags identifican como gemma4_unified, con soporte de vision pura ("pure-vision") y clasificada como conversacional. El identificador indica 12.000 millones de parametros en la variante base, si bien la informacion disponible no aporta detalle sobre parametros activos, longitud de contexto ni proceso de entrenamiento; el recuento de parametros del repositorio aparece marcado como no verificado.

Su relevancia actual reside en que ofrece una via de ejecucion local en Mac con chips Apple Silicon (via MLX y mlx-vlm) para tareas de automatizacion de escritorio basadas en vision, sin depender de APIs externas. El repositorio ocupa 13,7 GB y contiene pesos en formato safetensors cuantizados a 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_unified (familia Gemma 4; multimodal vision-lenguaje) |
| Parametros totales | 12B segun el identificador (recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (formato MLX); existen variantes G4 del modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (acceso restringido, gated) |
| Formato de pesos | safetensors (MLX, cuantizacion 8 bits) |

Otros metadatos del repositorio: biblioteca MLX, pipeline image-text-to-text, tamano de 13,7 GB, 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 30 de diciembre de 2026.

## Arquitectura y entrenamiento

La informacion disponible solo permite afirmar que se trata de un derivado de FerroLoop/Dextra-1.5-12B-G4-Uncensored, que los tags etiquetan como gemma4_unified, con capacidades de vision pura (sin depender de un encoder de texto) y con uso previsto en agentes de GUI y computer-use mediante la libreria mlx-vlm. El nombre indica una variante "uncensored", es decir, con el filtrado de rechazo reducido o eliminado respecto al modelo base.

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de ajuste (RLHF, DPO, SFT) ni innovaciones concretas de atencion o decodificacion. Cualquier afirmacion al respecto seria especulativa y queda fuera de esta ficha.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline image-text-to-text).
- Comprension de imagenes y capturas de pantalla como entrada visual, en modalidad de vision pura.
- Razonamiento visual orientado a la interpretacion de interfaces graficas.
- Soporte previsto para agentes de GUI: localizacion de elementos, planificacion de acciones sobre la pantalla (segun los tags gui-agent y computer-use).
- Compatibilidad con el ecosistema MLX y mlx-vlm para inferencia en Apple Silicon.
- Comportamiento "uncensored": menor tendencia al rechazo ante peticiones, segun la denominacion del modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de escritorio en Mac: el modelo recibe capturas de pantalla y genera acciones sobre la interfaz (clics, escritura, navegacion) dentro de agentes computer-use, ejecutandose en local gracias a la cuantizacion MLX de 8 bits.
- Agentes de navegador web: interpretacion visual de paginas renderizadas para rellenar formularios o extraer datos cuando el acceso al DOM no es viable.
- Pruebas de interfaz asistidas por IA: un agente que observa la UI de una aplicacion en desarrollo y describe o reproduce flujos de usuario, aprovechando la modalidad pure-vision.
- Asistencia a usuarios en escritorio: un asistente local que ve la pantalla del usuario y le guia paso a paso en tareas dentro de aplicaciones, sin enviar capturas a servicios en la nube.
- Procesamiento de documentos escaneados o capturas: transcripcion y extraccion de informacion de imagenes en flujos conversacionales, con el pipeline image-text-to-text.
- Entornos con requisitos de privacidad: despliegue completamente local en Apple Silicon para tareas de vision-lenguaje donde no se permite el envio de imagenes a APIs externas.
- Investigacion sobre modelos sin censura: estudio del comportamiento de modelos "uncensored" en tareas de vision-lenguaje, asumiendo las advertencias de seguridad correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 13,7 GB, lo que da una cota inferior aproximada de memoria unificada necesaria para cargar los pesos en 8 bits; no se dispone de mediciones de VRAM ni de memoria unificada pico en inferencia.
- La libreria MLX esta disenada para chips Apple Silicon (series M); no se proporcionan requisitos minimos oficiales.
- Cabe previsiblemente en Mac con 24 GB o 32 GB de memoria unificada o superiores, pero esta estimacion no procede de la informacion oficial y no debe tomarse como dato verificado.
- Opciones de despliegue: MLX y mlx-vlm son las unicas confirmadas por los metadatos; vLLM, llama.cpp, Ollama o TGI no estan indicados para este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| FerroLoop/Dextra-1.5-12B-G4-Uncensored-MLX-8bit | 12B (sin verificar) | no disponible | Apache 2.0 (gated) | MLX safetensors 8 bits | Vision para GUI agents en Apple Silicon |
| FerroLoop/Dextra-1.5-12B-G4-Uncensored | no disponible | no disponible | no disponible | no disponible | Modelo base, citado en los metadatos |
| Otras variantes MLX de modelos de vision de ~12B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de informacion suficiente para una comparativa cuantitativa con alternativas: no hay benchmarks publicados ni datos de modelos comparables en la documentacion disponible.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de la descarga, lo que puede limitar la automatizacion de pipelines de despliegue.
- Variante "uncensored": el filtrado de rechazo reducido incrementa el riesgo de generar contenido inapropiado o dangero; requiere politicas de moderacion propias en produccion.
- Riesgo de alucinacion visual: al ser un modelo de vision orientado a pantallas, puede interpretar mal elementos de la interfaz y emitir acciones erroneas; conviene validar las acciones del agente antes de ejecutarlas.
- Solo Apple Silicon: los pesos en formato MLX con mlx-vlm estan pensados para ejecutarse en Mac; no sirven directamente en GPUs NVIDIA/AMD sin conversion.
- Idiomas soportados no documentados: no se puede garantizar calidad en castellano ni en otros idiomas.
- Longitud de contexto no disponible: no se puede dimensionar el uso en conversaciones largas o con muchas imagenes.
- Recuento de parametros sin verificar segun la propia plataforma: el tamano de 12B procede del identificador, no de una enumeracion comprobada.
- Sin benchmarks publicados ni informacion de entrenamiento: no es posible evaluar objetivamente su rendimiento frente a alternativas.
- Repositorio recien creado (0 descargas, 0 likes): no hay evidencia de comunidad, mantenimiento ni soporte.
- Licencia Apache 2.0: permite uso comercial, pero deben revisarse las condiciones de acceso aceptadas en la plataforma y las obligaciones de la licencia sobre el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/FerroLoop/Dextra-1.5-12B-G4-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/FerroLoop/Dextra-1.5-12B-G4-Uncensored
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
