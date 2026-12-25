# deshihito/Lunati-V1-30B-GGUF

## Resumen

Lunati-V1-30B-GGUF es la version cuantizada en formato GGUF de Lunati-V1-30B, un modelo multimodal de tipo image-text-to-text desarrollado por deshihito. Esta construido sobre Mugen-Muse-Glimmer1.5, del que hereda la arquitectura base, y esta orientado a tareas de agente, uso de herramientas (tool-use) y generacion de codigo. El modelo suma 27.854.794.240 parametros segun los metadatos del Hub y declara soporte para ingles y japones.

El modelo resulta relevante porque combina entrada de imagen y texto con una ventana de contexto declarada de hasta 10 millones de tokens cuando se ejecuta con el runtime Mugen del autor, o de 1.048.576 tokens en llama.cpp estandar. La publicacion en GGUF permite ejecutarlo en llama.cpp y runtimes compatibles, con variantes desde Q4_K_M (16,9 GB) hasta BF16 (55,7 GB) y proyectores multimodales separados (mmproj).

La licencia es Apache 2.0 y el modelo base es Muse Glimmer 1.5 30B, del que el autor indica que esta modificado, sin afiliacion ni aval de Meta. El repo pesa 108,2 GB e incluye pesos, proyectores de vision y ficheros divididos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Mugen-Muse-Glimmer1.5 (no se detalla el tipo concreto en la informacion disponible) |
| Parametros totales | 27.854.794.240 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 10M tokens con el runtime Mugen; 1.048.576 tokens en llama.cpp estandar |
| Tipos de cuantizacion | Q4_K_M, Q8_0, BF16 (dividido en dos ficheros); proyectores mmproj en BF16 y Q8_0 |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una adaptacion de Muse Glimmer 1.5 30B etiquetada como "Mugen-Muse-Glimmer1.5", con pipeline image-text-to-text y capacidad de procesar imagenes mediante ficheros mmproj independientes. Incluye etiquetas de model card para las capacidades de agente, tool-use y codigo, ademas de la etiqueta conversational. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

El punto tecnico destacable es la extension de contexto: el autor afirma que con el runtime Mugen se alcanzan 10 millones de tokens, frente a los 1.048.576 tokens de llama.cpp estandar. Los ficheros GGUF se generaron mediante cuantizacion post-entrenamiento estandar sin matriz de importancia, y el autor advierte que la calidad de las cuantizaciones no se ha medido. Los proyectores de vision se mantienen sin cambios respecto al modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con etiqueta conversational.
- Entrada de imagen y texto combinados (image-text-to-text) mediante mmproj.
- Soporte de tool calling y function calling (etiquetas agent y tool-use).
- Orientado a escenarios de agente y razonamiento paso a paso.
- Generacion de codigo (etiqueta code).
- Capacidad multilingue limitada a ingles y japones.
- Contexto muy largo: 1.048.576 tokens en llama.cpp estandar y 10M tokens con Mugen.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con historial extenso gracias a la ventana de 1.048.576 tokens en llama.cpp estandar, suficiente para mantener horas de interaccion sin truncar.
- Agentes con uso de herramientas: las etiquetas agent y tool-use y el soporte de function calling permiten integrarlo en orquestadores que invocan APIs externas en varios pasos.
- Generacion de codigo asistida: el modelo puede completar y revisar codigo dentro de un IDE o un pipeline de CI/CD, con la ventaja de un contexto largo para repositorios grandes.
- Analisis de capturas e imagenes tecnicas: el pipeline image-text-to-text y los proyectores mmproj permiten describir capturas de pantalla, diagramas o documentos escaneados junto a texto.
- Procesamiento de documentos extensos en japones e ingles: la ventana larga permite analizar informes o contratos completos sin troceado agresivo.
- Investigacion y experimentacion local: las cuantizaciones Q4_K_M y Q8_0 permiten probar el modelo en una GPU de 24 GB antes de escalar a despliegues mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ha medido la calidad de los ficheros cuantizados y remite a la model card del modelo base para el estado de evaluacion.

## Requisitos de hardware

- Q4_K_M: 16,9 GB, recomendado por el autor para una unica GPU de 24 GB.
- Q8_0: 29,6 GB, calidad cercana a la completa; requiere GPU de 32 GB o superior o descarga parcial en CPU.
- BF16: 55,7 GB en dos ficheros; requiere multiples GPU o configuracion con offload a CPU.
- Proyectores de vision: mmproj Q8_0 (2,1 GB) y BF16 (3,9 GB), adicionales a los pesos principales.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), runtimes compatibles con GGUF y el runtime Mugen del autor para el contexto de 10M tokens.
- Compatibilidad con GPU de consumo: Q4_K_M cabe en RTX 3090, RTX 4090 o similares de 24 GB, con margen limitado para contexto y cache KV si se abre mucho la ventana.
- Latencia y throughput: no disponible.
- Requisito de version: Muse Glimmer 1.5 necesita una build reciente de llama.cpp; la entrada de imagen de la version 1.5 puede requerir una build con el proyector de vision 1.5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Lunati-V1-30B-GGUF | 27,85 B | 1.048.576 en llama.cpp; 10M con Mugen | Apache 2.0 | Multimodal, agent, tool-use, codigo; en y ja |
| Muse Glimmer 1.5 30B | no disponible | no disponible | no disponible | Modelo base declarado; Lunati se presenta como modificacion |
| Alternativas comparables | no disponible | no disponible | no disponible | No se dispone de datos de modelos equivalentes en la informacion proporcionada |

## Limitaciones y advertencias

- El autor no ha medido la calidad de las cuantizaciones; los ficheros se generaron con cuantizacion post-entrenamiento estandar sin matriz de importancia.
- El contexto de 10M tokens solo esta disponible con el runtime Mugen (mugen_llama_cli), y el paginado Mugen no se ha verificado aun con Q8_0 y Q4_K_M.
- Idioma limitado a ingles y japones segun la model card; el rendimiento en castellano no esta garantizado ni documentado.
- No se han publicado benchmarks ni evaluaciones, por lo que el riesgo de alucinacion y los sesgos conocidos no estan cuantificados.
- Requiere builds recientes de llama.cpp; la entrada de imagen puede fallar en builds antiguas de llama-cli o llama-server.
- Licencia Apache 2.0, pero el autor aclara que no esta afiliado ni avalado por Meta; conviene revisar las condiciones del modelo base antes de uso comercial.
- Repositorio con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni de un ecosistema activo de issues.

## Enlaces

- Modelo GGUF: https://huggingface.co/deshihito/Lunati-V1-30B-GGUF
- Modelo base: https://huggingface.co/deshihito/Lunati-V1-30B
- Muse Glimmer 1.5 30B: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Runtime Mugen: https://github.com/deshihito/Mugen
- Paper: no disponible
- Blog: no disponible
