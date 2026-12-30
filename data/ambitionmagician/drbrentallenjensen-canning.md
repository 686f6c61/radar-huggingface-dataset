# ambitionmagician/drbrentallenjensen-canning

## Resumen

drbrentallenjensen-canning es un ajuste fino (LoRA) de Qwen3-1.7B especializado en el conocimiento historico de la conservacion de alimentos de la era de la Primera Guerra Mundial. Lo desarrolla el investigador Dr. Brent Allen Jensen dentro de su linea «Deep Archives», dedicada a convertir literatura de dominio publico en modelos especialistas. El modelo responde preguntas sobre terminologia, tecnicas y practicas de envasado, deshidratacion, salmueras y encurtidos tal y como las describian los manuales de 1917-1918, sin pretender ofrecer consejo alimentario actual.

El corpus de entrenamiento son cuatro textos de dominio publico (181.356 palabras) de Ola Powell, Mary L. Hughes, el USDA y Chapman. Se sometio el corpus a un cribado de riesgo con una taxonomia de 17 codigos basada en estandares modernos del USDA/NCHFP, y los fragmentos peligrosos se excluyeron del entrenamiento. El resultado es un modelo de 1.720.574.976 parametros, con licencia Apache-2.0, publicado en formato GGUF (Q4_K_M) para su uso inmediato con Ollama.

Su relevancia reside en el metodo mas que en la escala: es un ejemplo de ajuste fino de bajo coste (300 pasos de optimizacion sobre una mini-PC con CPU) que publica un examen sellado de 50 preguntas con evaluacion comparativa frente a la base, algo poco habitual en modelos derivados de dominio de publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), ajuste fino LoRA sobre Qwen/Qwen3-1.7B (proyecciones q/v, r=8, alpha=16) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenado con longitud de secuencia 1024 con packing) |
| Tipos de cuantizacion | GGUF Q4_K_M (canning-Q4_K_M.gguf, 1.107.408.576 bytes) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF; adaptador LoRA entrenado sobre la base (inferencia de evaluacion en precision completa sobre CPU) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso, y aplica un ajuste fino con LoRA (rango 8, alpha 16) sobre las proyecciones q y v. El entrenamiento consta de 300 pasos de optimizacion con tasa de aprendizaje 1.5e-4 y longitud de secuencia de 1024 con packing, sobre 1.536 ejemplos generados a partir de 950 pares pregunta-respuesta extraidos de los cuatro libros ya cribados. Todo el entrenamiento se ejecuto en una mini-PC de escritorio KAMRUI AMR5 con procesador Ryzen, sin GPU de centro de datos, en diciembre de 2026.

La innovacion del proyecto no esta en la arquitectura sino en el procedimiento. Antes de construir los datos, el corpus se cribo pasaje por pasaje contra una taxonomia de 17 codigos de peligro derivada de los estandares actuales del USDA y del NCHFP (procesado en bano maria de alimentos de baja acidez, sellado solo con parafina, conservantes quimicos como acido borico, salicilico o formol, esterilizacion fraccionada, tiempos de procesado por debajo del minimo, cata de tarros sospechosos, etc.), con revision de un modelo independiente. Los pasajes marcados se conservaron en el archivo pero se excluyeron del entrenamiento. El formato de entrenamiento es de completado plano: la pregunta seguida de la etiqueta `Solution:`; no es un formato de chat.

## Capacidades

- Generacion de texto en ingles sobre practicas historicas de conservacion de alimentos (1917-1918).
- Conocimiento de terminologia de la epoca: significado historico de «blanch», salmueras «ropy», preparacion de tarros y espacio de cabeza segun los manuales del periodo.
- Descripcion de recetas y procedimientos de siropes, salmueras, deshidratacion y encurtidos tal y como aparecen en las cuatro fuentes.
- Estilo de completado autoral: reproduce la voz y el registro de los libros de Powell, Hughes, el USDA y Chapman.
- Formato de prompt especifico: pregunta seguida de la etiqueta `Solution:` (completado, no chat).
- Sin soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento.
- Multilingue: solo ingles; no hay datos de rendimiento en otros idiomas.
- Sin capacidades de codigo, matematicas ni razonamiento general mas alla de lo heredado de la base, que no se evaluo en este ajuste.

## Casos de uso

- Investigacion historica sobre alimentacion: consultar como se describia el procesado de conservas en manuales de 1917-1918 y contrastar terminologia del periodo con fuentes primarias, aprovechando que el modelo reproduce el vocabulario de las cuatro obras.
- Documentacion y ensayos: un historiador o escritor puede generar borradores de dialogo o descripcion tecnica ambientados en la epoca para comprobar fidelidad de registro antes de redactar.
- Curaduria de archivos digitales: usar el modelo para normalizar preguntas frecuentes sobre los textos, generar metadatos tematicos o glosarios de terminos antiguos a partir de pares pregunta-respuesta.
- Docencia universitaria en historia de la tecnologia alimentaria: ilustrar como las recomendaciones de conservacion han cambiado con la ciencia de la seguridad alimentaria, usando las respuestas como material de contraste guiado.
- Museos y exposiciones sobre la Primera Guerra Mundial: generar fichas explicativas sobre la conservacion domestica en el frente interno, con la advertencia explicita de que se trata de registro historico.
- Auditoria de procedimientos de cribado: el propio proyecto sirve como caso de estudio reproducible para disenar filtros de seguridad en corpus historicos y evaluar su efecto en el rendimiento del ajuste.
- Evaluacion metodologica de ajustes LoRA de bajo coste: comparar curvas de F1 en puntos de control (paso 200 frente a 250 y 300) y reproducir el examen sellado como referencia de un fine-tune realizado en CPU.

## Benchmarks y rendimiento

Examen sellado del autor: 50 preguntas reservadas antes de construir los datos de entrenamiento, sin fuga verificada, decodificacion greedy, precision completa en CPU (base + adaptador) y formato de entrenamiento. El umbral de aprobado se fijo a priori en base + 0.05.

| Modelo / punto de control | F1 en examen |
|---|---|
| Qwen3-1.7B (base) | 0.170 |
| drbrentallenjensen-canning (paso 200, publicado) | 0.334 |
| drbrentallenjensen-canning (paso 250) | 0.331 |
| drbrentallenjensen-canning (paso 300) | 0.331 |

| Fuente | F1 base | F1 ajustado |
|---|---|---|
| Chapman, The Preservation of Food (1917) | 0.194 | 0.418 |
| USDA, Home Canning and Drying (1918) | 0.161 | 0.413 |
| Powell, Successful Canning and Preserving (1917) | 0.182 | 0.315 |
| Hughes, Everywoman's Canning Book (1918) | 0.130 | 0.282 |

Comparacion cara a cara en las 50 preguntas: 42 victorias del modelo ajustado, 4 de la base y 4 empates. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Inferencia con el GGUF Q4_K_M de 1.107.408.576 bytes: alrededor de 1,1 GB de memoria para los pesos, mas la cache KV correspondiente al contexto que se use; cabe holgadamente en una GPU de consumo de 4 GB o menos.
- GPU recomendadas: cualquier GPU de consumo reciente con 4 GB o mas de VRAM; no requiere A100 ni H100. Tambien opera en CPU, dado que el entrenamiento y la evaluacion del autor se hicieron integramente en CPU.
- Despliegue: Ollama (comando publicado en la model card), llama.cpp y cualquier runtime compatible con GGUF; el tag endpoints_compatible del Hub indica compatibilidad con endpoints de inferencia. No hay datos publicados sobre vLLM o TGI para esta variante.
- Latencia y throughput: no disponibles. El autor solo documenta que la evaluacion se ejecuto en CPU a precision completa con decodificacion greedy, sin cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-canning | 1.720.574.976 | no disponible | Apache-2.0 | Conservacion historica 1917-1918 | GGUF en Hub y Ollama |
| Qwen/Qwen3-1.7B (base) | 1.720.574.976 | no disponible en la informacion | Apache-2.0 | Proposito general, multilingue | Pesos completos en Hub |
| drbrentallenjensen-smollm2-homesteading (misma linea) | no disponible | no disponible | no disponible | Homesteading | Hub y Ollama |
| drbrentallenjensen-old-recipes (misma linea) | no disponible | no disponible | no disponible | Recetas antiguas | Hub y Ollama |

Frente a la base, el ajuste mejora el F1 de 0.170 a 0.334 en el dominio y gana 42 de 50 preguntas, pero pierde las capacidades generales de un modelo multilingue de proposito general. Frente a otros modelos de la linea Deep Archives, las especificaciones de esos modelos no estan disponibles en la informacion proporcionada, por lo que no se puede establecer una comparacion numerica.

## Limitaciones y advertencias

- **Riesgo para la salud**: la propia model card advierte de que el contenido es un registro historico y nunca consejo actual. Los metodos de la epoca (envasado en olla abierta, bano maria para alimentos de baja acidez, sellado con parafina) pueden causar botulismo. No debe usarse el modelo para conservar alimentos; la referencia vigente es el USDA o el National Center for Home Food Preservation.
- Sesgos conocidos: el corpus refleja el punto de vista doméstico estadounidense de 1917-1918 y su lenguaje y encuadre de genero; los pasajes con mayor peligro se excluyeron, de modo que el modelo no reproduce fielmente todo el contenido de los libros originales.
- Alucinacion: es un ajuste LoRA sobre un modelo de 1,7B entrenado con 950 pares de preguntas; el F1 en el examen sellado (0.334) indica respuestas parciales o incorrectas en aproximadamente dos tercios de la evaluacion estandarizada.
- Idioma: solo ingles y solo vocabulario del periodo; no hay evaluacion fuera de las cuatro fuentes.
- Formato de prompt: esta entrenado como completado con la etiqueta «Solution:»; usarlo en un formato de chat generico degrada la calidad esperada.
- Longitud de contexto: la secuencia de entrenamiento es 1024 con packing y no se ha publicado la longitud de contexto efectiva del GGUF; conviene no asumir ventanas largas.
- Licencia: Apache-2.0, compatible con uso comercial, pero la advertencia de seguridad del autor no es una restriccion legal y el contenido sigue siendo potencialmente peligroso si se toma como instrutivo.
- Caveat de produccion: el cribado de 17 codigos reduce el riesgo pero no lo elimina; el autor lo declara explicitamente. Cualquier despliegue deberia incluir un aviso visible al usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-canning
- Ejecucion con Ollama: `ollama run ambitionmagician/drbrentallenjensen-canning`
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelos relacionados de la misma linea: drbrentallenjensen-homesteading, drbrentallenjensen-smollm2-homesteading, drbrentallenjensen-bright-boy, drbrentallenjensen-perfumery, drbrentallenjensen-chocolate, drbrentallenjensen-candy, drbrentallenjensen-old-recipes, drbrentallenjensen-woodwork, drbrentallenjensen-metalwork, drbrentallenjensen-sewing (disponibles en el mismo perfil de Hugging Face y en Ollama)
- Fuentes del corpus: Powell, Successful Canning and Preserving (1917); Hughes, Everywoman's Canning Book (1918); USDA, Home Canning and Drying of Vegetables and Fruits (1918); Chapman, The Preservation of Food: Home Canning (1917), todas de dominio publico
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada
- SHA256 del GGUF: abdf9a7fda360bb73d74678c5d03f5b82672af32bf9f4e61da881352735f9949
