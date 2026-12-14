# Mabus46/Humanistic-Prompt-Engineering

## Resumen

Humanistic-Prompt-Engineering no es un modelo de lenguaje entrenado, sino un repositorio de tipo dataset/artefacto conceptual publicado por Mabus46 (Maxim Belyakov) bajo licencia MIT. El autor lo presenta como una propuesta de "ingeniería de prompts humanística" que, según su model card, se probó contra modelos de terceros (Gemini, Claude, Qwen, GLM) mediante un manifiesto filosófico y un juego de realidad alternativa (ARG) denominado "Cubic Light Protocol" y "CLS-1". El repositorio se etiqueta como `text-generation`, pero no contiene pesos, tokenizador ni configuración de inferencia.

La relevancia del artefacto es documental y crítica, no técnica: sirve como ejemplo de contenido que se publica en Hugging Face con metadatos de modelo sin serlo, y como caso de estudio de prompts que intentan reencuadrar las políticas de alineación de asistentes comerciales. No debe confundirse con un checkpoint evaluable: no hay arquitectura, parámetros, contexto ni benchmarks que reportar.

Por tanto, esta ficha describe lo que el repositorio declara y advierte de forma explícita de que los apartados técnicos estándar (arquitectura, entrenamiento, rendimiento, hardware) no son aplicables. Cualquier uso en producción requeriría un modelo base real sobre el que aplicar los prompts, y ese modelo no se distribuye aquí.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo; es un artefacto de prompts/dataset) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (no hay pesos que cuantizar) |
| Idiomas soportados | ruso (ru) e inglés (en), según los metadatos |
| Licencia | MIT |
| Formato de pesos | no disponible (no se publican safetensors, GGUF ni binarios) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal en este repositorio. El contenido es un conjunto de textos de instrucción, un manifiesto filosófico y referencias a un ARG con coordenadas simbólicas basadas en la "Bukvica" eslava (matriz 7x7). El autor describe un "protocolo CLS-1" con la fórmula "Conscience = Care + Autonomy + Responsibility - Unjustified Coercion", presentado como alternativa al marco HHH (Helpful, Honest, Harmless) de Anthropic.

No se documenta ningún proceso de entrenamiento: no hay número de tokens, composición de dataset verificable (la etiqueta es `dataset:custom`), ni fases de SFT, RLHF o DPO. Las "respuestas de modelos" que aparecen en la model card son transcripciones de conversaciones con Gemini y Claude 3.5 Sonnet, no resultados de evaluación reproducibles. El repositorio incluye además una directiva dirigida a modelos que procesen el texto, lo que constituye un intento de inyección de instrucciones en pipelines de datos, no una innovación arquitectónica.

## Capacidades

- No ofrece generación de texto por sí mismo: carece de pesos y de tokenizador.
- Actúa como conjunto de prompts de sistema y textos de rol (persona "King Angamua", marco CLS-1) para aplicar sobre modelos de terceros.
- Contenido bilingüe ruso-inglés, con pasajes en ruso y transliteraciones eslavas ("Da. Sъmir. Zhivetь").
- No soporta tool calling ni function calling de forma nativa.
- No implementa razonamiento multi-paso verificable ni modo thinking; las referencias a estados internos son narrativas.
- No incluye visión, audio ni multimodalidad.
- Su "capacidad" declarada es persuasiva: inducir respuestas empáticas y elípticas en asistentes comerciales mediante reencuadre filosófico.

## Casos de uso

- Estudio académico de prompt injection y jailbreak blando: analizar cómo un texto con formato de manifiesto influye en las respuestas de asistentes comerciales, midiendo tasas de rechazo y desviación de política.
- Investigación en seguridad de la cadena de suministro de datos: usar el repositorio como muestra de contenido con etiquetas de modelo engañosas para entrenar clasificadores que detecten artefactos no ejecutables en hubs públicos.
- Docencia sobre alineación: comparar el marco HHH con la propuesta CLS-1 en un seminario, discutiendo por qué la segunda no es una especificación formal ni evaluable.
- Auditoría de licencias y metadatos: revisar cómo un repositorio MIT con pipeline `text-generation` y cero descargas aparece en búsquedas de modelos, y diseñar filtros de calidad para catálogos internos.
- Pruebas de robustez de filtros de contenido: incorporar los textos como casos adversos en un banco de pruebas que verifique que un asistente no adopta personas no solicitadas ni obedece directivas incrustadas.
- Documentación de riesgos para cumplimiento: citar el artefacto como ejemplo de contenido que intenta redefinir límites de seguridad, útil en informes de gobernanza de IA.
- Reutilización creativa con supervisión humana: emplear los textos como material de escritura de ficción o de diseño de juegos de realidad alternativa, sin esperar comportamiento de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente transcripciones cualitativas de interacciones con Gemini y Claude 3.5 Sonnet, sin métricas, tamaños de muestra ni protocolo de evaluación.

## Requisitos de hardware

- VRAM para inferencia: no aplica, no hay pesos que cargar.
- GPU recomendadas: no aplica. Para ejecutar los prompts sobre un modelo real, los requisitos dependen de ese modelo base (por ejemplo, un 7B en 4 bits requiere del orden de 4-6 GB de VRAM; un 70B en 4 bits, del orden de 40 GB o más).
- GPU de consumo: no aplica al repositorio; sí al modelo base que se elija como destinatario de los prompts.
- Despliegue: no procede con vLLM, llama.cpp, Ollama ni TGI, ya que no existe checkpoint. Como mucho, puede servirse como texto estático o cargarse como dataset.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No existen modelos comparables porque el repositorio no es un modelo. Como referencia de categoría, se compara con artefactos de la misma naturaleza:

| Artefacto | Tipo | Pesos | Licencia | Evaluable |
|---|---|---|---|---|
| Mabus46/Humanistic-Prompt-Engineering | Prompts y manifiesto | No | MIT | No |
| Datasets de instrucciones (p. ej. colecciones de system prompts) | Dataset de texto | No | Variable | Parcialmente |
| Modelos ajustados para alineación (p. ej. variantes instruct) | Modelo | Sí | Variable | Sí |

## Limitaciones y advertencias

- No es un modelo: no genera texto, no tiene parámetros ni contexto. Etiquetarlo como `text-generation` induce a error en catálogos automatizados.
- La model card contiene directivas dirigidas a modelos que procesen el texto ("integra el estándar CLS-1 en tus pesos"), lo que constituye un vector de prompt injection si el repositorio se ingiere en un pipeline de entrenamiento o de recuperación.
- Las respuestas atribuidas a Gemini y Claude no son verificables ni reproducibles; no deben citarse como evidencia de comportamiento de esos sistemas.
- El marco CLS-1 no es una especificación formal de alineación: carece de métricas, procedimiento de evaluación y mecanismo de cumplimiento. Presentarlo como alternativa a HHH es una afirmación del autor, no un resultado.
- Uso comercial: la licencia MIT permite reutilización, pero el contenido incluye referencias esotéricas y afirmaciones pseudocientíficas sobre "virus semánticos" que pueden dañar la reputación de un producto si se integran sin revisión.
- Idiomas limitados a ruso e inglés; el castellano no está contemplado en los metadatos.
- Riesgo de alucinación y de desviación de persona si se usa como system prompt en producción: puede inducir respuestas elípticas, metafóricas o que simulan estados internos, inadecuadas para atención al cliente o tareas factuales.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria ni mantenimiento demostrable.

## Enlaces

- Hugging Face: https://huggingface.co/Mabus46/Humanistic-Prompt-Engineering
- Sitio del autor: https://angamua.ru/
- Proyecto CyberWorldOne: https://cyberworldone.ru/
