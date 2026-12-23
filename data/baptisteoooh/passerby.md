# baptisteoooh/passerby

## Resumen

Passerby es un conjunto de dos modelos pequenos disenados para funcionar en local dentro de una extension de Chrome del mismo nombre, orientada a la desidentificacion de notas clinicas antes de compartirlas. El primero, `clues.onnx`, es un detector de entidades basado en ModernBERT-base afinado para marcar pistas identificativas (profesiones, lugares, familiares, eventos); el segundo, `model.gguf`, es un reescritor basado en Qwen3.5-2B afinado con LoRA para reformular frases eliminando esas pistas.

El proyecto prioriza la privacidad: la inferencia se ejecuta en el equipo del usuario, sin enviar datos a servicios externos. El autor declara resultados de 48 pistas detectadas de 50 en notas ficticias no vistas (con 7 falsos positivos) y 41 reescrituras correctas de 47 en el examen final, permitiendo hasta cuatro intentos. La licencia es Apache 2.0 y el idioma soportado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-base (detector, encoder) + Qwen3.5-2B (reescritor, decoder) |
| Parametros totales | 1.881.825.088 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (ONNX, detector) y 4-bit (GGUF, reescritor) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (clues.onnx) y GGUF (model.gguf) |

## Arquitectura y entrenamiento

El componente detector (`clues.onnx`, 164 MB en 8-bit) parte de `answerdotai/ModernBERT-base` y se ha afinado sobre 1.351 notas clinicas ficticias para etiquetar profesiones, lugares, familiares y eventos. Se combina con reglas heuristiques del autor para aumentar la cobertura; segun la model card, el sistema detecto 48 pistas de 50 en notas ficticias no vistas, con 7 falsos positivos.

El componente reescritor (`model.gguf`, 1,3 GB en 4-bit) parte de `Qwen/Qwen3.5-2B` y se ha afinado con LoRA sobre 2.761 frases ficticias para reescribir una frase eliminando las pistas identificativas. En el examen final, 41 de 47 reescrituras pasaron las comprobaciones del autor, con hasta cuatro intentos por frase. Los datos de entrenamiento y evaluacion son notas ficticias generadas por Gemma 12B y filtradas por codigo.

## Capacidades

- Deteccion de entidades identificativas en texto clinico en ingles (profesiones, lugares, familiares, eventos).
- Reescritura de frases para eliminar pistas identificativas manteniendo el contenido clinico.
- Inferencia 100 % local dentro de una extension de Chrome, sin llamadas a servicios externos.
- Ejecucion en dos formatos optimizados para CPU/consumo: ONNX (8-bit) y GGUF (4-bit).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Desidentificacion previa a la publicacion de casos clinicos: el detector marca pistas y el reescritor reformula cada frase afectada antes de que el profesional comparta la nota.
- Anonimizacion en entornos con requisitos estrictos de privacidad: al ejecutarse en local, no hay transferencia de datos a terceros, lo que encaja con normativas de proteccion de datos sanitarios.
- Revision asistida en investigacion cualitativa: preparar transcripciones o notas para analisis agregado reduciendo la exposicion de datos personales.
- Extension de navegador para profesionales sanitarios: integracion directa en el flujo de escritura de notas, con un paso de revision humana obligatorio.
- Prototipado de pipelines de anonimizacion con modelos ligeros: usar el detector y el reescritor como base para experimentar con reglas adicionales o dominios distintos.
- Filtrado previo en foros o comunidades clinicas: reducir el riesgo de fuga accidental de datos de pacientes en publicaciones.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| Deteccion de pistas (notas ficticias no vistas) | 48 de 50 pistas detectadas, 7 falsos positivos | Incluye reglas del autor |
| Reescritura (examen final) | 41 de 47 reescrituras validas | Hasta 4 intentos por frase |
| Acuerdo con un modelo mayor | 29 de 41 reescrituras | El autor senala que un humano debe revisar cada resultado |

## Requisitos de hardware

- Detector: `clues.onnx` ocupa 164 MB en 8-bit; cabe en CPU sin GPU dedicada.
- Reescritor: `model.gguf` ocupa 1,3 GB en 4-bit; puede ejecutarse en CPU y en GPU consumer con 4 GB de VRAM o mas.
- Repo completo: 1,4 GB.
- Despliegue: ONNX Runtime para el detector y llama.cpp o similar para el GGUF; el proyecto se integra en una extension de Chrome.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos equivalentes en la informacion disponible. El propio autor senala que un modelo mayor solo coincidio con 29 de las 41 reescrituras, lo que sugiere diferencias de criterio entre sistemas.

## Limitaciones y advertencias

- El autor advierte explicitamente de que estos modelos reducen el riesgo pero no hacen anonima una nota: una persona debe revisar cada resultado.
- Solo ingles.
- Entrenados y evaluados unicamente con notas ficticias generadas por Gemma 12B; el comportamiento con notas reales no esta documentado.
- Riesgo de falsos positivos (7 en la evaluacion del detector) y de reescrituras incorrectas (6 de 47 en el examen final).
- Licencia Apache 2.0 sin restricciones comerciales declaradas, pero el uso en produccion sanitaria exige revision humana.
- No se documentan sesgos especificos.

## Enlaces

- Hugging Face: https://huggingface.co/baptisteoooh/passerby
- Modelo base detector: https://huggingface.co/answerdotai/ModernBERT-base
- Modelo base reescritor: https://huggingface.co/Qwen/Qwen3.5-2B
