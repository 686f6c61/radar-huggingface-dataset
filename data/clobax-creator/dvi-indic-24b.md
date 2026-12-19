# Clobax-Creator/Dvi-Indic-24B

## Resumen

Dvi-Indic-24B es un modelo de lenguaje de 24.000 millones de parametros (23.572.403.200 segun los metadatos del Hub) desarrollado por Clobax-Creator y construido como un ajuste fino de `sarvamai/sarvam-m`, un modelo base de la familia Mistral. Esta orientado a generacion de texto multilingue con enfasis en lenguas indicas (hindi, bengali, tamil, telugu, marathi, gujarati, kannada, malayalam, punyabi y odia) ademas de ingles, e incorpora razonamiento hibrido mediante una plantilla de chat que alterna entre modo de razonamiento paso a paso y modo de respuesta directa.

El modelo se distribuye en formato Safetensors en BF16, con un tamano de repositorio de 47,2 GB, y se publica bajo licencia Apache 2.0. Su relevancia radica en cubrir el hueco de modelos abiertos de escala media-alta con cobertura real de scripts indicos nativos y texto romanizado, un nicho donde la oferta de pesos abiertos con licencia permisiva es limitada.

No obstante, conviene senalar que se trata de un modelo con cero descargas y cero likes en el momento de la consulta, sin resultados de benchmarks publicados en la informacion disponible, y cuya model card indica que el desarrollador tiene 11 anos y la cuenta esta supervisada por su madre, lo que introduce un caveat relevante sobre el nivel de validacion y soporte del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral (transformer decoder-only) |
| Parametros totales | 23.572.403.200 (~24B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; 4-bit y 8-bit via bitsandbytes, vLLM o conversiones GGUF (segun la model card) |
| Idiomas soportados | en, hi, bn, ta, te, mr, gu, kn, ml, pa, or (scripts nativos y texto romanizado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura declarada es Mistral, es decir, un transformer decoder-only con atencion causal y mecanismos de atencion con ventana deslizante propios de la familia (el detalle exacto de configuracion, como numero de capas, dimensiones ocultas o cabezas de atencion, no se detalla en la informacion disponible). El modelo es un ajuste fino de `sarvamai/sarvam-m`, por lo que hereda la arquitectura y el preentrenamiento del modelo base; el proceso de ajuste especifico (volumen de tokens, composicion del dataset, uso de RLHF o DPO) no esta documentado en la model card proporcionada.

La innovacion tecnica destacable es el soporte de razonamiento hibrido mediante la plantilla de chat: el modelo puede operar en modo de razonamiento (etiquetas think, con temperatura recomendada de 0,5) o en modo de respuesta directa (temperatura recomendada de 0,2). No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal o arquitecturas hibridas SSM.

## Capacidades

- Generacion de texto multilingue en ingles y diez lenguas indicas, incluyendo scripts nativos y texto romanizado.
- Razonamiento hibrido: modo de razonamiento paso a paso (etiquetas think) y modo de respuesta directa, seleccionables via plantilla de chat.
- Generacion de codigo y resolucion de problemas matematicos, segun declara la model card.
- Seguimiento de instrucciones y generacion conversacional.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Atencion al cliente en lenguas indicas: el modelo puede mantener conversaciones multi-turno en hindi, bengali, tamil o telugu con scripts nativos, lo que permite desplegar asistentes regionales sin depender de traduccion intermedia al ingles.
- Procesamiento de documentos administrativos en la India: resumen y extraccion de informacion de formularios y comunicaciones oficiales en odia, punyabi o malayalam, aprovechando la cobertura de diez idiomas bajo una unica licencia Apache 2.0.
- Generacion de codigo asistida en entornos de desarrollo: con el modo de respuesta directa (temperatura 0,2) el modelo puede integrarse en asistentes de autocompletado o revision de codigo, aunque la ausencia de benchmarks publicados obliga a validarlo internamente antes de usarlo en produccion.
- Tutoria educativa en matematicas: el modo de razonamiento paso a paso permite explicar la resolucion de problemas a estudiantes, mostrando el desarrollo antes de la respuesta final.
- Traduccion y localizacion entre ingles y lenguas indicas: generacion de contenido de marketing o documentacion tecnica adaptada a cada script, con la ventaja de que el modelo maneja tanto el script nativo como la transliteracion romanizada.
- Investigacion en PLN multilingue: el modelo sirve como punto de partida para experimentos de ajuste fino en lenguas de bajos recursos, al estar disponible en BF16 y con licencia permisiva.
- Moderacion y clasificacion de contenido en foros regionales: analisis de texto en hindi o bengali para detectar contenido inapropiado, siempre que se valide el comportamiento del modelo en el dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 48 GB o mas, segun la propia model card.
- VRAM con cuantizacion 4-bit u 8-bit: entre 16 GB y 28 GB, usando bitsandbytes, vLLM o conversiones GGUF.
- GPU recomendadas en precision completa: NVIDIA A6000, A100 80GB o configuraciones multi-GPU.
- GPU de consumo: no cabe en BF16 en tarjetas de 24 GB; con cuantizacion 4-bit podria ejecutarse en una RTX 4090 (24 GB) o similar, aunque no hay datos de rendimiento confirmados.
- Opciones de despliegue: transformers, text-generation-inference, vLLM, conversiones GGUF (la model card menciona GGUF como via de cuantizacion, pero no se confirma la disponibilidad de pesos GGUF publicados).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Dvi-Indic-24B | ~24B | no disponible | Apache 2.0 | Hub de HF, 0 descargas | Ajuste fino de sarvam-m, 11 idiomas |
| sarvamai/sarvam-m | no disponible | no disponible | no disponible en la informacion | Modelo base en HF | Base directa de Dvi-Indic-24B |
| Mistral 7B Instruct | ~7B | 32K (segun documentacion publica de Mistral) | Apache 2.0 | Ampliamente disponible | Menor tamano, sin enfoque indico |
| Gemma 2 27B | ~27B | 8K (segun documentacion publica de Google) | Gemma License | Ampliamente disponible | Tamano comparable, cobertura indicia parcial |

La comparativa con alternativas concretas es limitada porque la informacion proporcionada no incluye datos de rendimiento de Dvi-Indic-24B ni de los modelos citados; las filas de Mistral 7B y Gemma 2 27B se incluyen solo como referencia de categoria y sus datos de contexto y licencia provienen de documentacion publica general, no de la busqueda realizada.

## Limitaciones y advertencias

- Riesgo de alucinacion: la propia model card advierte de que el modelo puede generar informacion inexacta; los resultados deben verificarse en usos legales, medicos o financieros.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Longitud de contexto: no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Ausencia de benchmarks: no hay resultados publicados que permitan validar las capacidades declaradas de codigo, matematicas y razonamiento.
- Madurez del proyecto: el modelo tiene cero descargas y cero likes, y la model card indica que el desarrollador tiene 11 anos con cuenta supervisada por su madre; esto implica un riesgo elevado de falta de mantenimiento, soporte y validacion independiente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `sarvamai/sarvam-m`, cuya licencia no se detalla en la informacion proporcionada.
- Caveat de produccion: al ser un ajuste fino sin evaluacion publica, se recomienda realizar una evaluacion propia exhaustiva antes de desplegarlo en cualquier flujo productivo.

## Enlaces

- Hugging Face: https://huggingface.co/Clobax-Creator/Dvi-Indic-24B
- Modelo base: https://huggingface.co/sarvamai/sarvam-m
- Perfil del autor: https://huggingface.co/Clobax-Creator
