# GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX

## Resumen

Inkling-2-Mini-Uncensored-MLX es una derivacion comunitaria del modelo vision-language Inkling 2 Mini de Thinking Machines, publicada por GCSA-AiLab en formato MLX-VLM para su ejecucion en hardware Apple Silicon. El modelo original es un transformer multimodal de tipo Mixture of Experts (MoE) con 26,4B parametros totales que enruta cada token a 8 de 128 expertos por capa, activando 3,4B parametros por token (equivalentes a 5,4B al contar las pasadas repetidas de las capas intermedias). Acepta texto e imagenes como entrada y produce texto, incluyendo codigo y llamadas a herramientas.

Esta variante no censurada aplica un proceso de abliteracion (etiquetado como "abliterix") que reduce significativamente el filtrado de seguridad del modelo base. El repositorio es un archivo que agrupa tres directorios de pesos MLX-VLM independientes (4bit, 6bit y fp8-mxfp8) con un tamano total de 71,0 GB. Su relevancia radica en ofrecer una via de ejecucion local en equipos Apple Silicon de un modelo MoE multimodal de gran contexto (hasta 1.048.576 tokens en la especificacion original), aunque con las advertencias de seguridad que implica la eliminacion de filtros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-language), con 12 de 24 capas decodificadoras que se ejecutan tres veces compartiendo pesos |
| Parametros totales | 26,4B (modelo base Inkling-2-Mini) |
| Parametros activos | 3,4B por token; equivalentes a 5,4B contando las pasadas repetidas |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) segun especificacion del modelo base |
| Tipos de cuantizacion | 4bit, 6bit y fp8-mxfp8 (tres directorios MLX-VLM) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer multimodal de tipo sparse MoE con 26,4B parametros totales y 24 capas decodificadoras. Su innovacion estructural principal es que las 12 capas intermedias comparten pesos y se ejecutan tres veces por token, lo que da lugar a 48 aplicaciones de capa por token y un coste computacional equivalente a 5,4B parametros activos. Cada capa enruta cada token a 8 de 128 expertos. El modelo procesa imagenes y texto conjuntamente combinando atencion local y global, y esta disenado por Thinking Machines para chat multilingue, asistencia en programacion, respuestas basadas en recuperacion y uso de herramientas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. Esta variante concreta de GCSA-AiLab aplica abliteracion para reducir el filtrado de seguridad del modelo original; no se detallan en la model card los metodos exactos ni los datos empleados en ese proceso de derivacion.

## Capacidades

- Generacion de texto a partir de entradas de texto e imagen (pipeline image-text-to-text).
- Procesamiento multimodal: acepta imagenes y texto de forma conjunta mediante atencion local y global.
- Generacion de codigo y asistencia en programacion.
- Soporte de tool calling y function calling (el modelo base puede emitir llamadas a herramientas en la salida).
- Respuestas basadas en recuperacion (retrieval-based answers).
- Chat multilingue segun la descripcion del modelo base.
- Contexto largo de hasta 1M tokens en la especificacion original, util para documentos extensos o conversaciones largas.
- Comportamiento "uncensored": el filtrado de seguridad se ha reducido de forma significativa respecto al modelo original.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar contratos, informes o articulos acompanados de figuras y tablas gracias a su ventana de contexto de hasta 1M tokens en la especificacion original, aunque el contexto utilizable dependera de la cuantizacion y la memoria disponible.
- Asistente de programacion local en Mac: integrado en flujos de desarrollo sobre Apple Silicon via MLX-VLM, puede generar y explicar codigo y emitir llamadas a herramientas sin enviar datos a la nube.
- Experimentacion en investigacion sobre seguridad y alineacion: al ser una version abliterada, resulta util para estudiar el comportamiento de modelos sin filtrado y comparar con el modelo base en entornos controlados.
- Procesamiento de imagenes y texto en pipelines de automatizacion: extraccion de informacion de capturas de pantalla o documentos escaneados combinada con generacion de respuestas en texto.
- Chat multilingue de proposito general en entorno local: el modelo base esta orientado a conversacion multilingue, aunque los idiomas concretos soportados no estan documentados en esta ficha.
- Evaluacion comparativa de cuantizaciones: los tres formatos (4bit, 6bit, fp8-mxfp8) permiten medir el compromiso entre memoria, velocidad y calidad en hardware Apple.
- Prototipado de agentes con tool calling: el soporte de llamadas a herramientas permite construir flujos multi-paso en entornos de prueba, siempre con supervision humana por la ausencia de filtros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory: el repositorio completo ocupa 71,0 GB, pero cada variante debe descargarse por separado. Con cuantizacion 4bit, un modelo MoE de 26,4B parametros totales requiere aproximadamente 14-16 GB de memoria para los pesos, mas overhead de contexto y vision; 6bit ronda los 20-22 GB; fp8-mxfp8 se aproxima a 28-30 GB. Estas cifras son estimaciones basadas en el tamano del modelo y no estan confirmadas en la model card.
- GPU recomendadas: al estar en formato MLX-VLM, esta pensado para Apple Silicon (series M1/M2/M3/M4 con memoria unificada). No se indica compatibilidad con GPU NVIDIA en la informacion disponible.
- Cabe en consumer hardware: si, en equipos Apple Silicon con memoria unificada suficiente (la variante 4bit es la mas viable en configuraciones de 16-24 GB; 6bit y fp8 requieren configuraciones mayores).
- Opciones de despliegue: MLX-VLM (libreria indicada en la model card, libreria "mlx"). Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/plataforma | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-MLX (este) | 26,4B totales / 3,4B activos (5,4B equivalentes) | Hasta 1M (base) | Apache-2.0 | MLX, safetensors | Derivado abliterado, solo Apple Silicon |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B totales / 3,4B activos | Hasta 1M | no disponible | Safetensors | Modelo original con filtrado de seguridad |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | No se proporcionan alternativas en la informacion disponible |

## Limitaciones y advertencias

- Filtrado de seguridad reducido: la abliteracion elimina o debilita los mecanismos de rechazo del modelo base, por lo que puede generar contenido sensible, controvertido o inapropiado. La propia model card lo advierte y recomienda revision manual de las salidas.
- No apto para todos los publicos: los resultados pueden no ser adecuados para entornos publicos, menores de edad o aplicaciones con requisitos altos de seguridad.
- Sin garantias de seguridad por defecto: el modelo no ha pasado optimizacion de seguridad rigurosa; GCSA-AiLab declina responsabilidad por las consecuencias de su uso.
- Uso recomendado en investigacion y entornos controlados: la model card desaconseja su despliegue directo en produccion o aplicaciones comerciales de cara al publico.
- Responsabilidad legal y etica del usuario: el contenido generado puede conllevar riesgos legales o eticos que recaen sobre quien lo utiliza.
- Riesgo de alucinacion: como todo modelo generativo, puede producir informacion incorrecta; no se proporcionan cifras de evaluacion al respecto.
- Restricciones de plataforma: el formato MLX limita su ejecucion a hardware Apple Silicon; no hay soporte documentado para GPU NVIDIA u otras plataformas.
- Contexto efectivo incierto: aunque el modelo base declara hasta 1M tokens, la model card de esta variante advierte de que el contexto utilizable depende de los archivos elegidos, el runtime y la memoria disponible.
- Idiomas soportados no documentados en esta ficha: aunque el modelo base se describe como multilingue, no se detalla la lista de idiomas.
- Politica de uso aceptable: el modelo base remite a la Acceptable Use Policy de Thinking Machines, que conviene revisar antes de cualquier uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Configuracion del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/config.json
- Variante 4bit: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-4bit
- Variante 6bit: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-6bit
- Variante fp8-mxfp8: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-fp8-mxfp8
- Archivos del repositorio: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-Archive/tree/main
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
