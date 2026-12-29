# Jpluethe/Loyal-Puli-1.5-30B-Snapdragon-X2-GGUF

## Resumen

Loyal-Puli-1.5-30B-Snapdragon-X2-GGUF es un repositorio comunitario de Jpluethe que actúa como runtime y compañero de benchmarks para el modelo Loyal Puli 1.5 30B en un ASUS Zenbook A16 con Snapdragon X2 Elite y Linux ARM64. No contiene pesos propios: aloja documentación e ilustraciones, y su lanzador descarga el GGUF TQ1_G original de 7,60 GB publicado por LoyalAI en el repositorio Loyal-Puli-1.5-30B-GGUF.

El interés es eminentemente práctico para desarrolladores que quieran ejecutar modelos de 30B en portátiles ARM64 con cuantización ternaria (TQ1_G). El formato requiere un runtime parcheado compatible con la cuantización ternaria de llama.cpp, no una instalación estándar. El proyecto se declara independiente y no está afiliado a Qualcomm, Meta ni Loyal.

La información disponible en esta ficha procede de la model card y del repositorio base. La model card no detalla arquitectura, parámetros activos, contexto, idiomas ni benchmarks, y la ficha indica explícitamente "no disponible" en esos campos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre indica modelo base de 30B; familia/estructura no detallada) |
| Parametros totales | 30B (segun nombre del modelo; dato no confirmado en card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TQ1_G (ternaria, formato GGUF); fichero de referencia de 7,60 GB |
| Idiomas soportados | no disponible |
| Licencia | No disponible en esta ficha. La card remite a LICENSE-NAL.txt y USAGE_POLICY.md del modelo base; el código del runtime es MIT, los pesos no |
| Formato de pesos | GGUF (ponerlo el repositorio no aloja pesos; descarga desde LoyalAI) |

## Arquitectura y entrenamiento

No disponible en la información proporcionada. La model card no describe la arquitectura del modelo (transformer, MoE, híbrida, etc.), los datos de entrenamiento, el proceso de alineación (RLHF/DPO) ni innovaciones técnicas. Se sabe únicamente que el modelo base se distribuye en formato GGUF con cuantización ternaria TQ1_G de 7,60 GB y que requiere un runtime parcheado de llama.cpp.

El componente técnicamente relevante de este repositorio es el runtime para ARM64/Snapdragon X2, que incluye parches para soportar la cuantización ternaria y scripts de construcción y reproducción de experimentos en GitHub. No hay documentación sobre el entrenamiento del modelo base en la card.

## Capacidades

- Generación de texto: capacidad esperada de un modelo de lenguaje de 30B, no verificada en la información disponible.
- Razonamiento, código y matemáticas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingüismo: no disponible; no se listan idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución en ARM64 con cuantización ternaria TQ1_G mediante runtime llama.cpp parcheado (única capacidad específica documentada).

## Casos de uso

- Ejecución local de un modelo de 30B en portátiles con Snapdragon X2 Elite: el repositorio proporciona lanzador y runtime parcheado para Linux ARM64, de modo que un equipo con NPU/SoC Qualcomm puede correr inferencia con el GGUF TQ1_G de 7,60 GB sin GPU dedicada.
- Reproducción de benchmarks en hardware ARM64: el proyecto incluye scripts en GitHub para construir el runtime y reproducir los experimentos del autor, útil para equipos que quieran validar rendimiento en Snapdragon X2.
- Experimentación con cuantizaciones ternarias: sirve como caso de estudio para medir calidad y velocidad de TQ1_G frente a cuantizaciones GGUF convencionales en arquitectura ARM.
- Desarrollo y pruebas de runtimes llama.cpp parcheados: el repositorio documenta los cambios necesarios para soportar el formato ternario, útil para integradores que necesiten reproducir el parche.
- Distribución ligera de modelos grandes: al no alojar pesos y descargar solo el GGUF de 7,60 GB desde LoyalAI, simplifica la puesta en marcha en entornos comunitarios.
- Evaluación previa a despliegue en edge computing: permite medir latencia y consumo en un portátil ARM64 antes de decidir un despliegue productivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona "benchmarks" y "experimentos" reproducibles en el repositorio de GitHub (https://github.com/JLuethe/snapdragon-x2-loyal-puli-1.5), pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM/RAM estimada: el GGUF TQ1_G pesa 7,60 GB; se requiere memoria suficiente para el fichero más el contexto activo. No se detalla la cifra de memoria del runtime.
- GPU recomendadas: no disponible; el enfoque del repositorio es ejecución en ARM64 con Snapdragon X2 Elite (ASUS Zenbook A16).
- ¿Cabe en GPU consumer? No disponible para GPU; en el portátil ARM64 objetivo sí es el caso de uso previsto.
- Opciones de despliegue: llama.cpp con runtime parcheado para cuantización ternaria; el repositorio de GitHub incluye instrucciones de build. vLLM, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles; la card anuncia benchmarks reproducibles pero no aporta cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento para establecer una comparativa fiable. Como referencia estructural, el único modelo relacionado es el base LoyalAI/Loyal-Puli-1.5-30B-GGUF, del que este repositorio toma los pesos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jpluethe/Loyal-Puli-1.5-30B-Snapdragon-X2-GGUF | 30B (segun nombre) | no disponible | no disponible (remite a NAL) | Hugging Face, repo de documentación sin pesos |
| LoyalAI/Loyal-Puli-1.5-30B-GGUF | 30B (segun nombre) | no disponible | NAL / USAGE_POLICY | Hugging Face, GGUF TQ1_G de 7,60 GB |
| Alternativas de 30B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos: el lanzador descarga el GGUF de 7,60 GB desde LoyalAI. Sin conexión o si el repositorio base cambia, no hay modelo.
- El formato TQ1_G es ternario y requiere un runtime llama.cpp parcheado; una instalación estándar de llama.cpp, Ollama o vLLM puede no cargarlo.
- Licencia de los pesos: la card remite a LICENSE-NAL.txt y USAGE_POLICY.md del modelo base. La licencia MIT del runtime no cubre los pesos; es imprescindible revisar ambos documentos antes de uso comercial.
- No hay información sobre sesgos, alucinación, idiomas ni límites de contexto del modelo.
- Proyecto comunitario e independiente, no afiliado a Qualcomm, Meta ni Loyal; no hay garantía de mantenimiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte limitados.
- No se han publicado cifras de benchmarks ni de rendimiento en la información disponible.
- El nombre indica "30B", pero no se confirma en la card el número exacto de parámetros ni si es un modelo denso o MoE.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Jpluethe/Loyal-Puli-1.5-30B-Snapdragon-X2-GGUF
- Modelo base en Hugging Face: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B-GGUF
- Fichero GGUF TQ1_G de referencia: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B-GGUF/tree/1942c4667ec1ac4ba2c64513739f3b99390ab983
- Licencia NAL: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B-GGUF/blob/main/LICENSE-NAL.txt
- Política de uso del modelo base: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B-GGUF/blob/main/USAGE_POLICY.md
- Repositorio GitHub con build y benchmarks: https://github.com/JLuethe/snapdragon-x2-loyal-puli-1.5
- Sitio del autor del modelo: https://loyal.ai
