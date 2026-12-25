# ConjunctionCreature/pplx-decider-flash-v1.3-GGUF

## Resumen

pplx-decider-flash-v1.3-GGUF es una conversión no oficial a formato GGUF del modelo `perplexity-ai/pplx-decider-flash-v1.3`, un modelo de decisión de Perplexity AI destilado del modelo de 27B de la misma familia. No es un generador de texto al uso: responde preguntas de tipo decisión (`noul`, `choice`, `score` y `locate`) sobre un texto, con o sin imágenes, mediante una cabeza de decisión en lugar de emitir tokens de texto libre. El modelo base tiene aproximadamente 3.622 millones de parámetros (3,6B) y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que el formato GGUF no es ejecutable con llama.cpp estándar: requiere el motor `gufo` y su extensión específica `pplx-decider-gufo-extension`, porque el modelo lee el texto en ambas direcciones y responde a través de una cabeza de decisión. El repositorio incluye dos cuantizaciones (Q8_0 con salida en BF16 e int4), un fichero de proyección multimodal BF16 para imágenes y depende de la carpeta `locate-span` del repositorio original de Perplexity para las preguntas de tipo `locate`.

El interés práctico está en su uso como clasificador y decisor ligero (3,6B) con capacidad multimodal y de localización de fragmentos, pensado para integrarse en pipelines de decisión automatizada donde no se necesita generación de texto sino una respuesta estructurada y verificable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de decisión con cabeza de decisión; lectura bidireccional del texto; no es un generador de texto estándar) |
| Parámetros totales | 3.622.035.456 (3,6B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 (capas en 8 bits, salida en BF16) e int4 (ffn_gate y ffn_down en 4 bits en capas 1-30 de 0-31) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería gguf; requiere motor gufo, no llama.cpp estándar) |

## Arquitectura y entrenamiento

El modelo base `pplx-decider-flash-v1.3` es el miembro pequeño de la familia de decisores de Perplexity, destilado del modelo de 27B (`perplexity-ai/pplx-decider-v1.3`). La model card describe un modelo que "lee su texto en ambas direcciones y responde a través de una cabeza de decisión, no escribiendo texto", lo que implica una arquitectura bidireccional (tipo encoder) con una cabeza de clasificación/decisión en lugar de un decoder autorregresivo. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La conversión a GGUF fue realizada por ConjunctionCreature con ayuda de agentes de IA, a partir de la revisión `3df8d577c17facbdc995536bfb65785f1582a1e6` del repositorio original. En el fichero Q8_0 los pesos están en 8 bits y la capa de salida en 16 bits (BF16); en el fichero int4, las capas 1 a 30 (de 0 a 31) tienen `ffn_gate` y `ffn_down` en 4 bits, y la extensión redondea también su entrada a 4 bits. El resto de pesos es idéntico al Q8_0. Se incluye un fichero de proyección multimodal `mmproj-pplx-decider-flash-v1.3-BF16.gguf` (0,68 GB) para preguntas con imágenes.

## Capacidades

- Responde cuatro tipos de preguntas sobre un texto: `noul` (sí/no), `choice` (elección entre opciones), `score` (puntuación) y `locate` (localización de fragmentos).
- Soporte multimodal: puede responder preguntas con o sin imágenes mediante el fichero `mmproj` BF16.
- Lectura bidireccional del texto, lo que permite atender al contexto completo de la consulta.
- Salida estructurada a través de una cabeza de decisión (no genera texto libre).
- Capacidad de rechazo (refusals) verificada frente al código original de Perplexity.
- Localización de spans (`locate`) mediante la carpeta `locate-span` del repositorio original.
- No dispone de tool calling, ni de modo de razonamiento multi-paso, ni de generación de código o texto, al no ser un modelo generativo.

## Casos de uso

- Clasificación binaria automatizada: usar las preguntas `noul` para decidir si un documento cumple una condición (por ejemplo, si un ticket debe escalarse), aprovechando la cabeza de decisión para obtener una respuesta sí/no consistente.
- Enrutamiento de solicitudes entre opciones: con preguntas `choice`, seleccionar la categoría o el departamento adecuado de una lista cerrada en un sistema de triaje.
- Puntuación de relevancia: emplear `score` para asignar una puntuación a fragmentos de texto y ordenar resultados en un pipeline de búsqueda o filtrado.
- Extracción de fragmentos relevantes: usar `locate` para señalar el span exacto que responde a una consulta dentro de un documento largo, útil en tareas de resaltado o extracción de evidencias.
- Decisión multimodal: con el fichero `mmproj`, responder preguntas de decisión sobre imágenes (por ejemplo, verificar si una captura contiene un elemento concreto) en un flujo de moderación o control de calidad.
- Verificación en pipelines de CI/CD: integrar el modelo como decisor determinista que valide condiciones sobre artefactos textuales o capturas, comparando su salida con el modelo original de Perplexity para detectar desviaciones.
- Moderación de contenido: combinar preguntas `noul` y `score` para filtrar textos o imágenes según umbrales configurables, aprovechando el bajo coste de un modelo de 3,6B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí aporta datos de fidelidad y rendimiento relativos a la conversión:

- Fidelidad: las respuestas se comparan con el código original de Perplexity; los rechazos coinciden y las respuestas también, salvo algunos casos cerca de un borde de decisión (empate entre opciones o span con puntuación cercana al corte de 0,5), donde los números difieren en unas centésimas.
- Rendimiento del fichero int4 frente al Q8_0: entre 1,05 y 1,13 veces más rápido en un AMD Strix Halo, con 0,5 a 1,7 GB menos de memoria GPU (4,3-10,2 GB en uso frente a 6,0-10,7 GB). A cambio, tres comprobaciones de los tests de la extensión fallan: una pregunta `choice` elige una respuesta distinta, algunos spans `locate` desaparecen o aparecen, y los números sí/no en peticiones largas divididas varían hasta 0,10.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,0 a 10,7 GB con el fichero Q8_0; 4,3 a 10,2 GB con el fichero int4 (datos medidos en un AMD Strix Halo).
- GPU recomendadas: no se especifican modelos concretos en la información disponible; los datos de memoria indican que cabe en GPUs de gama media con al menos 10-11 GB de VRAM para el Q8_0.
- Cabe en GPU de consumo: sí, según los rangos de memoria indicados (4,3-10,7 GB), aunque no se detallan modelos concretos.
- Opciones de despliegue: exclusivamente el motor `gufo` con la extensión `pplx-decider-gufo-extension`; llama.cpp estándar no ejecuta estos ficheros. El arranque se realiza con `gufo serve decision --model pplx-decider-flash-v1.3 --decider-mode isolated --mmproj ... --decider-locate ...`.
- Latencia y throughput: no disponibles de forma absoluta; solo se conoce la mejora relativa del int4 (1,05-1,13x frente al Q8_0 en AMD Strix Halo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pplx-decider-flash-v1.3-GGUF (este) | 3,6B | No disponible | Decisión/clasificación multimodal | Apache 2.0 | GGUF vía gufo (conversión no oficial) |
| perplexity-ai/pplx-decider-flash-v1.3 | 3,6B | No disponible | Decisión/clasificación multimodal | Apache 2.0 | Pesos originales en Hugging Face |
| ConjunctionCreature/pplx-decider-v1.3-GGUF | 27B (modelo del que se destila) | No disponible | Decisión/clasificación multimodal | Apache 2.0 | GGUF vía gufo |

No se dispone de datos de benchmarks para comparar el rendimiento numérico frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo respuestas de decisión; no sirve para generación, chat ni código.
- Requiere el motor `gufo` y la extensión `pplx-decider-gufo-extension`; llama.cpp estándar no puede ejecutar estos ficheros.
- Las preguntas `locate` dependen de la carpeta `locate-span` del repositorio original de Perplexity, que no se copia en este repositorio y se descarga durante la instalación.
- Es una conversión no oficial, no realizada ni avalada por Perplexity; los cambios respecto al original se documentan en el fichero `NOTICE`.
- El fichero int4 introduce desviaciones frente al código original: una respuesta `choice` distinta, spans `locate` ausentes o añadidos y variaciones de hasta 0,10 en números sí/no en peticiones largas divididas; el Q8_0 es el fichero por defecto.
- Las respuestas cercanas a un borde de decisión (empates o puntuaciones próximas al corte de 0,5) pueden diferir en centésimas respecto al original.
- Idioma soportado: solo inglés.
- No se dispone de información sobre sesgos, riesgo de alucinación ni longitud de contexto; aplican las limitaciones de la model card original de Perplexity.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el `NOTICE` con el aviso de Perplexity y la descripción de cambios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ConjunctionCreature/pplx-decider-flash-v1.3-GGUF
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Motor gufo: https://github.com/gufo-org/gufo
- Extensión pplx-decider para gufo: https://github.com/ConjunctionCreature/pplx-decider-gufo-extension
- Conversión del modelo de 27B: https://huggingface.co/ConjunctionCreature/pplx-decider-v1.3-GGUF
- Carpeta locate-span (repositorio original): https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3/tree/3df8d577c17facbdc995536bfb65785f1582a1e6/locate-span
- Benchmarks de la extensión: https://github.com/ConjunctionCreature/pplx-decider-gufo-extension/blob/main/docs/BENCHMARKS.md
- Resultados de tests: https://github.com/ConjunctionCreature/pplx-decider-gufo-extension/blob/main/tests/README.md
- Notas de fidelidad: https://github.com/ConjunctionCreature/pplx-decider-gufo-extension/blob/main/docs/fidelity.md
- Licencia original: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3/blob/3df8d577c17facbdc995536bfb65785f1582a1e6/LICENSE
