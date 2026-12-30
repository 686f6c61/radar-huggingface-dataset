# FerroLoop/Dextra-1.5-26B-A4B-G4-Uncensored-MLX-8bit

## Resumen
Dextra-1.5-26B-A4B-G4-Uncensored-MLX-8bit es una cuantizacion en 8 bits del modelo multimodal Dextra-1.5-26B-A4B-G4-Uncensored, publicada por FerroLoop en formato MLX para Apple Silicon. El modelo trabaja en la modalidad image-text-to-text (vision pura, segun las etiquetas de la model card) y esta orientado a agentes GUI/computer-use, es decir, modelos capaces de interpretar capturas de pantalla e interactuar con interfaces. Por su denominacion "26B-A4B" sugiere una arquitectura de mezcla de expertos con unos 26.000 millones de parametros totales y unos 4.000 millones activos, aunque este dato no esta verificado en la informacion disponible.

La relevancia actual radica en que permite ejecutar localmente en hardware Apple un modelo de vision y agente de gran tamano que originalmente no cabe en memoria del sistema, gracias a la cuantizacion de 8 bits y al soporte nativo de MLX. El modelo tiene acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo. La licencia declarada es Apache 2.0, y el repositorio ocupa 28,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (tags: gemma4, mlx-vlm; la denominacion sugiere familia Gemma 4 con MoE) |
| Parametros totales | No disponible verificado; la nomenclatura indica 26B (sin verificar) |
| Parametros activos | No disponible verificado; la nomenclatura indica 4B activos (sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (cuantizacion MLX 8 bits) |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento. Los tags de la model card indican que el modelo se basa en la familia gemma4 y en la libreria mlx-vlm para inferencia multimodal en Apple Silicon. La nomenclatura "26B-A4B" apunta a una arquitectura de mezcla de expertos (MoE) con aproximadamente 26.000 millones de parametros totales y 4.000 millones activos por token, pero este dato no ha sido verificado en la informacion proporcionada.

No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF o DPO, ni sobre innovaciones tecnicas especificas. El sufijo "Uncensored" indica que el modelo base ha sido sometido a un proceso de eliminacion o relajacion de los filtros de seguridad habituales, aunque no se describe la metodologia. El modelo base declarado es FerroLoop/Dextra-1.5-26B-A4B-G4-Uncensored, del que esta version MLX-8bit es una cuantizacion.

## Capacidades
- Generacion de texto conversacional (etiqueta conversational).
- Comprension de imagen e interaccion image-text-to-text: procesa imagenes y genera texto en respuesta.
- Vision pura aplicada a interfaces: el modelo esta etiquetado como gui-agent y computer-use, lo que indica capacitacion o ajuste para interpretar capturas de pantalla y tareas de control de ordenador.
- Capacidades de agente GUI: junto con la etiqueta gui-agent, se asume soporte para tareas multi-paso en entornos graficos, aunque no hay documentacion detallada en la informacion proporcionada.
- Compatibilidad con Apple Silicon mediante MLX y mlx-vlm.
- Modelo "uncensored": las restricciones de seguridad habituales estan reducidas o eliminadas, lo que amplia el rango de respuestas generables a costa de mayor riesgo de contenido inapropiado.
- No se dispone de datos sobre capacidades de tool calling, function calling, razonamiento multi-paso, soporte multilingue, modo thinking, audio u otras habilidades especiales.

## Casos de uso
- Automatizacion de escritorio en Mac: el modelo puede recibir capturas de pantalla del escritorio y generar instrucciones o acciones para controlar aplicaciones, aprovechando su etiqueta computer-use y su ejecucion local en Apple Silicon con MLX.
- Agentes GUI para tareas repetitivas: interpretacion de ventanas y formularios para asistir en rellenado de datos o navegacion automatizada, con inferencia privada en el equipo del usuario.
- Analisis de capturas de pantalla e imagenes en local: extraccion de texto, descripcion de interfaces o informes a partir de imagenes sin enviar datos a la nube, relevante por privacidad.
- Prototipado de agentes de vision en investigacion: entorno controlado con MLX para estudiar comportamiento de modelos MoE de gran tamano cuantizados a 8 bits en hardware de consumo.
- Generacion de contenido sin filtros: por la naturaleza "uncensored" del modelo base, util en entornos de investigacion donde se necesita evaluar respuestas sin las restricciones habituales (con las cautelas legales y eticas correspondientes).
- Evaluacion de cuantizacion: comparar el rendimiento de la version 8-bit MLX frente al modelo base en flujos de vision conversacional para decidir el nivel de cuantizacion optimo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El repositorio ocupa 28,7 GB en formato safetensors 8-bit; se recomienda al menos 32 GB de memoria unificada en Apple Silicon para cargar los pesos y disponer de margen para el contexto y la inferencia.
- Equipos Apple Silicon compatibles: Mac con chip M1/M2/M3/M4 y 32 GB o mas de memoria unificada; 64 GB recomendable para contextos largos o uso concurrente.
- No es ejecutable en GPU NVIDIA convencionales mediante MLX, ya que MLX esta orientado a Apple Silicon; para CUDA seria necesario buscar una version alternativa del modelo base.
- Opciones de despliegue: MLX y mlx-vlm (libreria declarada). No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no identifica modelos comparables de la misma categoria o tamano.

## Limitaciones y advertencias
- Acceso restringido (gated): la descarga requiere aceptar condiciones en Hugging Face y estar autenticado.
- Al ser un modelo "uncensored", existe alto riesgo de generar contenido inapropiado, ofensivo o potencialmente ilegal; es responsabilidad del usuario aplicar filtros y controles adecuados en produccion.
- Riesgo de alucinacion: al igual que otros modelos generativos, no hay datos sobre calibracion o tasas de error; en tareas de vision y agentes GUI los errores de interpretacion pueden traducirse en acciones incorrectas.
- No hay informacion sobre idiomas soportados, longitud de contexto ni ventanas maximas, por lo que no se puede garantizar buen rendimiento multilingue o con contextos largos.
- Al ser una cuantizacion 8-bit, es esperable cierta perdida de precision frente al modelo en precision original, aunque no se cuantifica en la informacion disponible.
- No hay datos sobre sesgos conocidos ni evaluaciones de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero el caracter "uncensored" puede implicar responsabilidades adicionales segun la legislacion aplicable en el contexto de uso.

## Enlaces
- Hugging Face: https://huggingface.co/FerroLoop/Dextra-1.5-26B-A4B-G4-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/FerroLoop/Dextra-1.5-26B-A4B-G4-Uncensored
