# fjotur/Qwen3.8-27B-integer

## Resumen

Qwen3.8-27B-integer es una conversión entera del modelo Qwen3.8-27B publicada por el usuario fjotur. No es un modelo entrenado desde cero, sino una cuantización en aritmética de enteros pensada para el motor de inferencia distribuido Fjotur, que agrupa varias máquinas para ejecutar un único modelo y produce resultados deterministas entre dispositivos. El archivo principal es un único `.npz` de NumPy de 19,1 GiB (20.562.064.350 bytes) con los pesos en enteros, derivado de la cuantización Q4_K_M publicada por ggml-org.

La relevancia de esta ficha es acotada: el modelo base Qwen3.8-27B pertenece a la familia Qwen3 de Alibaba, pero esta variante concreta es un artefacto de despliegue específico para Fjotur, no un modelo de propósito general listo para usar con vLLM, llama.cpp u Ollama. La model card no documenta arquitectura, contexto, idiomas ni parámetros del modelo base; toda la información técnica disponible se refiere al proceso de conversión y a la fidelidad de la cuantización respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.8-27B; la model card no detalla la arquitectura) |
| Parametros totales | no disponible (el nombre del modelo base indica 27B, sin confirmación en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Enteros de 8 bits escalados por bloques de 32 columnas (`values.run`); los bloques del GGUF Q4_K_M se conservan tal cual, los valores en coma flotante se convierten a enteros |
| Idiomas soportados | no disponible (la model card menciona fragmentos de vocabulario de varios idiomas sin especificar cuáles) |
| Licencia | Apache 2.0 (licencia del modelo original, copiada sin cambios) |
| Formato de pesos | NumPy `.npz` (archivo `Qwen--Qwen3.8-27B.npz`, 19,1 GiB, sha256 `aaec000dfd23977bdb9f1766a3fb63bf612a0d19b1d05c780bc0ae6dde3eade1`) |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura del modelo base en la documentación proporcionada. La model card de esta variante describe únicamente el proceso de conversión: los pesos se tomaron de `Qwen3.8-27B-Q4_K_M.gguf` de ggml-org (commit `04022f64f79d`, sha256 `53c76c79094c8f908c185c12a7b341454be014f18bf43f140c4589890657c8cb`), no de los safetensors originales. Los bloques que el GGUF mantiene cuantizados se trasladan bloque a bloque, conservando los números pequeños y sus escalas como enteros, sin recuantizar. El resto, incluidos los valores en coma flotante, se convierte a enteros mediante la conversión de referencia de Fjotur (`reference/` en el repositorio).

Los valores que entran en las sumas grandes del modelo son de 8 bits, escalados por cada tramo de 32 columnas, y el ajuste queda registrado en el propio archivo. El resultado es un archivo NumPy sin contenido ejecutable. La model card no documenta datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO, porque esta variante no entrena: solo transforma pesos existentes.

## Capacidades

- Generación de texto con la misma interfaz de chat que el modelo base Qwen3.8-27B, en su formato de conversación nativo.
- Inferencia determinista entre dispositivos: según la model card, los motores de Fjotur calculan el modelo solo con números enteros, de modo que para una misma petición producen el mismo texto en todos los tipos de dispositivo medidos hasta la fecha.
- Fidelidad medida frente al original: sobre 8 conversaciones leídas (no generadas por el modelo), coincidencia del token más probable en 1.887 de 2.050 posiciones (92,0%) y en 1.274 de 1.332 posiciones de la última respuesta (95,6%); divergencia media de las distribuciones de 0,0490 nats.
- Descarga gestionada por Fjotur: el motor obtiene el archivo automáticamente, fijado a un commit del repositorio y verificado con el sha256 indicado.
- Capacidades adicionales del modelo base (razonamiento, código, matemáticas, tool calling, agentes, visión, modo de pensamiento): no disponibles en la información proporcionada.

## Casos de uso

- Inferencia distribuida con Fjotur: el escenario principal para el que se publica este archivo. Fjotur agrupa máquinas propias para ejecutar un único modelo repartido entre ellas; este `.npz` es el formato que consumen sus motores y no requiere descarga manual, ya que el motor lo obtiene y lo verifica por sha256.
- Despliegue con reproducibilidad entre dispositivos: en entornos donde el mismo prompt debe producir exactamente el mismo texto en hardware heterogéneo, la aritmética entera del motor Fjotur elimina las diferencias de coma flotante entre dispositivos, según las mediciones del proyecto.
- Evaluación de fidelidad de cuantizaciones: el par de métricas publicado (92,0% de coincidencia en el token más probable y 0,0490 nats de divergencia media) sirve como referencia para comparar otras conversiones enteras del mismo modelo base frente al original.
- Investigación sobre cuantización entera: el archivo y la conversión de referencia del repositorio de Fjotur permiten estudiar el efecto de conservar bloques Q4_K_M sin recuantizar y de escalar los valores de 8 bits por tramos de 32 columnas.
- Integración en pipelines de verificación de artefactos: el tamaño exacto y el sha256 documentados permiten comprobar la integridad del archivo en procesos de aprovisionamiento automatizado.
- Ejecución local en máquinas propias agrupadas: el modelo ocupa 19,1 GiB en disco, de modo que puede repartirse entre equipos domésticos o de laboratorio coordinados por Fjotur, sin depender de un único servidor con GPU de gran memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de fidelidad frente al modelo original:

| Metrica | Valor |
|---|---|
| Posiciones con el mismo token más probable | 1.887 de 2.050 (92,0%) |
| Posiciones de la última respuesta con el mismo token más probable | 1.274 de 1.332 (95,6%) |
| Divergencia media de distribuciones (nats) | 0,0490 |
| Conversaciones evaluadas | 8 (leídas, no generadas por el modelo) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El archivo pesa 19,1 GiB en disco; no se documenta el consumo de memoria en ejecución ni el reparto entre máquinas.
- GPU recomendadas: no disponible. La model card no especifica hardware; solo indica que los motores de Fjotur producen el mismo texto en todos los tipos de dispositivo medidos, sin enumerarlos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente el motor de Fjotur, que consume el formato `.npz` y descarga el archivo automáticamente. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato NumPy no es estándar en esas herramientas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| fjotur/Qwen3.8-27B-integer | no disponible (27B por nombre) | no disponible | `.npz` entero | Apache 2.0 | Conversión para el motor Fjotur; 92,0% de coincidencia con el original |
| Qwen/Qwen3.8-27B | no disponible | no disponible | safetensors (18 archivos) | Apache 2.0 | Modelo base en coma flotante; referencia de fidelidad |
| ggml-org/Qwen3.8-27B-GGUF (Q4_K_M) | no disponible | no disponible | GGUF | Apache 2.0 | Origen de los pesos cuantizados; ejecutable con llama.cpp y derivados |

## Limitaciones y advertencias

- Divergencia respecto al original: no es el modelo en coma flotante; para el mismo prompt no siempre elige los mismos tokens (92,0% de coincidencia en el token más probable sobre el conjunto evaluado, que son conversaciones leídas, no respuestas generadas).
- Limitación conocida de la normalización inicial: el original acorta sus vectores de token más pequeños en la primera normalización y este archivo no lo hace; afecta sobre todo a 54 de los 248.320 tokens del vocabulario y ligeramente a unos 900 más, fragmentos de plantillas de páginas web o palabras raras en varios idiomas. Un texto que contenga uno de ellos puede recibir una respuesta distinta a la del original.
- Dependencia de Fjotur: el formato `.npz` y los ajustes de cuantización están definidos por el repositorio de Fjotur; fuera de ese motor no hay una vía de ejecución documentada.
- Ausencia de documentación del modelo base: la model card no detalla contexto, idiomas, sesgos, riesgos de alucinación ni capacidades; deben consultarse en la documentación de Qwen/Qwen3.8-27B.
- Licencia: Apache 2.0 permite uso comercial, pero el archivo `LICENSE` es el de Qwen, copiado sin cambios, y el único cambio realizado es la conversión descrita.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fjotur/Qwen3.8-27B-integer
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B (commit `37561816e66b5b9153b1b64c10968c18c1e6f4a0`)
- GGUF de origen: https://huggingface.co/ggml-org/Qwen3.8-27B-GGUF (commit `04022f64f79dd60cc01a1916a0021683f6bf5a06`)
- Repositorio de Fjotur: https://github.com/fjotur/fjotur
