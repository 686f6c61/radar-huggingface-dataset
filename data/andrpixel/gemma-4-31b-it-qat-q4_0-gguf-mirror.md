# AndrPixel/gemma-4-31B-it-qat-q4_0-GGUF-mirror

## Resumen

Este repositorio no es un modelo original, sino un espejo (mirror) no oficial del fichero `gemma-4-31B_q4_0-it.gguf` publicado por Google en el repositorio `google/gemma-4-31B-it-qat-q4_0-gguf`, en la revisión `59dde24573e7e61570dba08b18a2e1fe246955ed`. El autor del espejo, AndrPixel, declara que la copia es byte a byte idéntica al original y verifica la integridad mediante el hash SHA-256 `179cfb99212709597eae5929112cfca677e1bbf566178b479ae1da0c4772874b`. No se ha modificado ni recuantizado el fichero.

El modelo subyacente es Gemma 4 en su variante de 31B parámetros, ajustada para instrucciones (it) y cuantizada con QAT (quantization-aware training) a Q4_0 en formato GGUF. La relevancia de este repositorio es logística: facilita la descarga del fichero desde una ubicación alternativa para pruebas de la aplicación «Мой сервер с ИИ», sin aportar ninguna innovación técnica propia.

Dado que el repositorio es un espejo, toda la información técnica sustantiva (arquitectura, entrenamiento, benchmarks) corresponde al modelo original de Google, y este espejo no la documenta. Los datos que figuran a continuación proceden exclusivamente de los metadatos y la model card del espejo; lo que no aparece ahí se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (corresponde al modelo original de Google) |
| Parametros totales | 31B (según el nombre del repositorio) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (GGUF, generada mediante QAT) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (fichero `LICENSE` del original en esa revisión) |
| Formato de pesos | GGUF (fichero `gemma-4-31B_q4_0-it.gguf`) |

## Arquitectura y entrenamiento

No disponible. La model card del espejo no describe la arquitectura del transformer, la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO. El único dato técnico verificable es que el fichero es una cuantización Q4_0 en formato GGUF producida mediante quantization-aware training por el equipo de Google, y que este repositorio reproduce ese fichero sin alteraciones (mismo SHA-256).

Tampoco se documenta en este repositorio ninguna innovación técnica adicional (decodificación especulativa, atención lineal, mezcla de expertos u otras). Cualquier detalle de este tipo debe consultarse en la publicación oficial de Google, no en este espejo.

## Capacidades

- El repositorio no documenta capacidades funcionales; al ser una copia byte a byte del original, las capacidades son las del modelo `google/gemma-4-31B-it-qat-q4_0-gguf`.
- Generación de texto e instrucciones: el sufijo `it` del nombre indica una variante ajustada para seguir instrucciones, aunque el espejo no detalla el alcance.
- Razonamiento, código, matemáticas, visión, tool calling, agentes o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no figuran en los metadatos.

## Casos de uso

- Pruebas de despliegue local con llama.cpp: al ser un GGUF Q4_0 de 31B, puede cargarse en entornos de inferencia compatibles con GGUF para validar pipelines de cuantización y latencia antes de adoptar el original.
- Verificación de integridad de descargas: el SHA-256 publicado permite comprobar que una copia local coincide con la revisión oficial, útil en pipelines de CI que validen artefactos de modelos.
- Evaluación de la aplicación «Мой сервер с ИИ»: la model card indica explícitamente que el espejo sirve para probar esa aplicación, por lo que su uso previsto es el test de integración de ese servidor de IA.
- Espejo de respaldo ante indisponibilidad del repositorio oficial: permite disponer de una copia idéntica si el original no es accesible desde una región o red concreta.
- Reproducibilidad de experimentos: al fijar la revisión `59dde24573e7e61570dba08b18a2e1fe246955ed` y el hash, se puede anclar un artefacto inmutable en un experimento de evaluación.
- Distribución interna en entornos con espejos propios: organizaciones que replican artefactos en almacenamiento interno pueden usar este repositorio como fuente verificable del fichero GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; un GGUF Q4_0 de 31B parámetros ocupa del orden de 17-19 GB en disco y requiere VRAM equivalente más overhead de contexto, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible en la información del repositorio.
- ¿Cabe en GPU de consumo? No confirmado; por tamaño de cuantización sería ajustado en GPUs de 24 GB, pero no hay dato oficial en esta ficha.
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF (Ollama, LM Studio, entre otros); vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del modelo original que permitan una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es una publicación oficial: el autor del repositorio no es Google ni el desarrollador del modelo; la autoría y los derechos corresponden al original.
- Trazabilidad limitada: solo se garantiza la identidad byte a byte con la revisión indicada; cualquier cambio en el repositorio oficial posterior a esa revisión no se refleja aquí.
- Ausencia de documentación técnica: la model card no describe arquitectura, contexto, idiomas ni benchmarks, lo que impide evaluar el modelo solo con este repositorio.
- Riesgo de alucinación y sesgos: no documentados en esta información; deben consultarse en la ficha oficial del modelo.
- Licencia: se declara apache-2.0 según el fichero del original en esa revisión; conviene verificar los términos vigentes en el repositorio de Google antes de un uso comercial.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación independiente del espejo.
- Fecha de creación futura (2026-12-12) en los metadatos: posible inconsistencia que conviene contrastar antes de confiar en el repositorio.

## Enlaces

- Repositorio espejo: https://huggingface.co/AndrPixel/gemma-4-31B-it-qat-q4_0-GGUF-mirror
- Repositorio original: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-gguf
- Revisión fijada: `59dde24573e7e61570dba08b18a2e1fe246955ed`
- Hash SHA-256 del fichero: `179cfb99212709597eae5929112cfca677e1bbf566178b479ae1da0c4772874b`
- Fichero de procedencia citado en la model card: `provenance.json` (en el propio repositorio)
- Papers, blogs, repos y demos adicionales: no disponibles en la información proporcionada.
