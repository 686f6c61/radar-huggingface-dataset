# dimpablo/dimpablo

## Resumen

`dimpablo/dimpablo` es un repositorio de Hugging Face publicado por el usuario `dimpablo` (Dmitry Pavlov, matemático y novicio en el Monasterio de las Cuevas de Pskov, Rusia) el 27 de diciembre de 2026. El repositorio no contiene una model card técnica con descripción de arquitectura, entrenamiento o pesos; lo que aparece en el README es la biografía del autor y un índice de sus cuentas oficiales y repositorios destacados.

Por los metadatos disponibles (0 descargas, 0 likes, sin pipeline declarado, sin licencia, sin idiomas, etiqueta únicamente `region:us`), no es posible identificar parámetros, contexto, formato de pesos ni capacidades de inferencia. El autor centra su actividad en verificación formal de clásicos de la medicina tradicional china en Lean 4, arquitecturas neuro-simbólicas no transformer con "0 GPU" (proof-carrying) y química computacional.

El único proyecto técnico mencionado explícitamente es `THHF-PHC-v1 (qibo)`, descrito como un motor de acupuntura 3D con pruebas formales integradas (proof-carrying) y motor de medicina tradicional china formal, distribuido en GitHub (`pigeondoves/thhf-phc-v1`), Gitee (`dimpablo/thhf-phc-v1`) y Hugging Face (`dimpablo/thhf-phc-v1`). El repositorio `dimpablo/dimpablo` parece actuar como contenedor o espejo de ese ecosistema, pero la información pública no lo confirma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor menciona arquitecturas neuro-simbólicas no transformer "proof-carrying" en su perfil, sin especificar si aplican a este repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en la model card disponible. El README del repositorio `dimpablo/dimpablo` contiene exclusivamente una presentación biográfica del autor y un listado de sus cuentas y repositorios en GitHub, Gitee y Hugging Face.

Como contexto del ecosistema del autor (no necesariamente del modelo), la model card menciona dos líneas de investigación: la verificación formal de clásicos de la medicina tradicional china en Lean 4 y las arquitecturas neuro-simbólicas no transformer con propagación de pruebas (proof-carrying) y "0 GPU". No se indica número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otro tipo de ajuste.

## Capacidades

No se ha publicado información sobre las capacidades del modelo en la documentación disponible. Las únicas capacidades mencionadas en la model card corresponden a los proyectos del autor y no al repositorio `dimpablo/dimpablo`:

- Verificación formal de clásicos de medicina tradicional china en Lean 4 (proyecto `thhf-phc-v1`).
- Arquitecturas neuro-simbólicas proof-carrying sin GPU (línea de investigación declarada).
- Química computacional (área declarada en el perfil).
- Simuladores 3D y pruebas formales (mencionados junto al repositorio `thhf-phc-v1`).

No consta soporte de tool calling, agentes, visión, audio, modo de razonamiento con etiquetas think ni capacidades multilingües verificadas.

## Casos de uso

No se pueden enumerar casos de uso concretos del modelo por falta de información técnica. Los escenarios potenciales del ecosistema del autor, indicados en la model card, serían:

- Verificación formal en Lean 4 de textos clásicos de medicina tradicional china, integrándose en un flujo de demostración asistida por ordenador.
- Investigación en arquitecturas neuro-simbólicas proof-carrying que evitan uso de GPU para despliegue.
- Simulación 3D de acupuntura (proyecto `thhf-phc-v1`), si el repositorio contiene dichos artefactos.
- Replicación de los experimentos del autor en entornos sin GPU (ordenador personal o CI de CPU).
- Comparación metodológica entre verificación formal y modelos de lenguaje sobre dominios médicos tradicionales.
- Estudios de química computacional si se accede a otros repositorios del mismo autor.

Todos estos casos son especulativos a partir del perfil y no están respaldados por documentación del modelo en cuestión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible.
- GPU recomendadas: no disponible (el autor indica un enfoque de "0 GPU" para sus arquitecturas, sin especificar el modelo actual).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables a partir de la información proporcionada, y las características del repositorio (arquitectura, tamaño, licencia, disponibilidad de pesos) no están publicadas.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes; no hay evidencia pública de uso ni de validación independiente.
- Ausencia de licencia: no se permite ningún uso comercial sin autorización explícita del autor.
- Ausencia de model card técnica: no consta pipeline, idiomas, formato de pesos ni instrucciones de inferencia.
- Riesgo elevado de alucinación en cualquier aplicación generativa si el modelo llegara a usarse, por falta de benchmarks y validación.
- Dominio muy específico (Lean 4, medicina tradicional china, química computacional): las afirmaciones del autor no están respaldadas por métricas publicadas en el repositorio.
- Idiomas: no disponibles; el README combina inglés, ruso y chino, lo que no implica capacidades multilingües en un modelo inexistente o documentado.
- Cualquier despliegue en producción requiere antes localizar los pesos, la licencia y la arquitectura en el repositorio hermano `dimpablo/thhf-phc-v1` o en GitHub/Gitee.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dimpablo/dimpablo
- Perfil en Hugging Face: https://huggingface.co/dimpablo
- Repositorio relacionado en Hugging Face: https://huggingface.co/dimpablo/thhf-phc-v1
- Repositorio en GitHub: https://github.com/pigeondoves/thhf-phc-v1
- Perfil en GitHub: https://github.com/pigeondoves
- Repositorio en Gitee: https://gitee.com/dimpablo/thhf-phc-v1
- Perfil en Gitee: https://gitee.com/dimpablo
