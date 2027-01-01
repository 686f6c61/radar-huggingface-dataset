# hudanoor-app/tajweed-v2

## Resumen

Tajweed v2 es un modelo en formato ONNX cuantizado a int8, publicado como espejo por el usuario `hudanoor-app`. No es un modelo original: se trata de una copia sin modificar de `onnx/model-int8.onnx` del modelo HisnLabs Tajweed v2 (desarrollado por HisnLabs), redistribuida bajo licencia Apache 2.0 para que la aplicación Huda & Noor (هدى ونور) pueda cargarlo desde una ubicación estable. El nombre «Tajweed» remite a las reglas de recitación del Corán, por lo que el propósito previsible del modelo es el análisis o la corrección de recitación conforme a esas reglas.

El repositorio no aporta información sobre arquitectura, número de parámetros, contexto, idiomas ni capacidades: la model card es únicamente una nota de espejo con la licencia y el hash SHA-256 del fichero (`79cca1a2fc7ef81e325a3071a5f26cfec69203ef2c63177549065cdc1022c373`). El tamaño del repositorio figura como 0.0 GB, lo que sugiere que los pesos no están realmente alojados o que la metadata no se ha actualizado.

Su relevancia es limitada fuera del ecosistema de la aplicación que lo consume: al ser un espejo de un artefacto de terceros, cualquier evaluación técnica debe hacerse sobre el repositorio original de HisnLabs, no sobre este.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (formato ONNX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model-int8.onnx`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en la documentación disponible. La model card se limita a indicar que el fichero es una copia sin modificar de `onnx/model-int8.onnx` de HisnLabs Tajweed v2 y que se distribuye bajo Apache 2.0.

Tampoco hay datos sobre el conjunto de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. La única información técnica concreta es la cuantización a int8 del artefacto ONNX y el hash SHA-256 para verificación de integridad.

## Capacidades

- No se documentan capacidades explícitas en la información disponible.
- El nombre del modelo («Tajweed») sugiere una función relacionada con las reglas de recitación coránica, pero no se especifica si realiza clasificación, detección de errores, transcripción o generación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Verificación de integridad del artefacto: el hash SHA-256 publicado permite comprobar que el fichero descargado coincide con el original de HisnLabs antes de desplegarlo en producción.
- Distribución estable para aplicaciones móviles: la aplicación Huda & Noor puede apuntar a una única URL de descarga, evitando dependencias de cambios en el repositorio original.
- Inferencia en dispositivo con ONNX Runtime: al estar en formato ONNX int8, el modelo es apto para ejecutarse en entornos con recursos limitados mediante ONNX Runtime (móvil, web o edge), siempre que se conozcan las entradas y salidas esperadas del grafo.
- Pipeline de preprocesado o postprocesado de audio de recitación: si el modelo opera sobre audio, podría integrarse en una cadena que capture audio del usuario, lo normalice y lo pase al modelo para obtener una salida de análisis; no obstante, la interfaz del modelo no está documentada.
- Evaluación comparativa de cuantización: el fichero int8 permite medir la degradación de precisión frente a la versión original en float, si se dispone de un conjunto de validación.
- Reproductibilidad de despliegues: al fijar una versión concreta con hash, equipos de MLOps pueden garantizar que las builds de la aplicación usan siempre el mismo artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del tamaño real del grafo ONNX, que no se indica (el repositorio figura con 0.0 GB).
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no se puede determinar sin conocer el tamaño del modelo; al ser int8 y ONNX, es plausible que quepa en GPU de consumo, pero no hay datos para confirmarlo.
- Opciones de despliegue: ONNX Runtime (CPU, GPU, móvil y web). No hay indicios de soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hudanoor-app/tajweed-v2 (espejo) | no disponible | no disponible | ONNX int8 | Apache 2.0 | Hugging Face |
| HisnLabs/tajweed-v2 (original) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para identificar modelos comparables en la misma tarea (análisis de tajweed) ni para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El repositorio es un espejo, no el origen del modelo; la documentación técnica y el soporte corresponden a HisnLabs.
- La model card no documenta entradas, salidas, tokenizador ni formato de datos esperado, lo que dificulta su integración sin consultar el repositorio original.
- El tamaño del repositorio aparece como 0.0 GB, por lo que conviene verificar que los pesos están efectivamente disponibles antes de depender de esta URL.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas.
- La licencia Apache 2.0 permite uso comercial y modificación, pero exige conservar los avisos de copyright y la atribución a HisnLabs.
- Al ser un modelo cuantizado a int8, es esperable una pérdida de precisión frente a la versión en coma flotante; no se han publicado métricas que cuantifiquen esa degradación.
- No se especifica si el modelo ha sido evaluado en producción; el número de descargas y likes es cero en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hudanoor-app/tajweed-v2
- Repositorio original (HisnLabs): https://huggingface.co/Hisnlabs/tajweed-v2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
