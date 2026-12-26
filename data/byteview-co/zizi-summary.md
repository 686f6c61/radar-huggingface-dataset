# byteview-co/zizi-summary

## Resumen

Zizi summary files es un repositorio de distribución de pesos cuantizados en formato GGUF para la aplicación Zizi, un grabador y transcriptor de voz que se ejecuta en el propio dispositivo Android e iOS. No se trata de un modelo entrenado por el autor: contiene una copia sin cambios de `gemma-4-E2B-it-qat-q4_0-gguf` de Google, en cuantización de 4 bits, junto con un fichero de configuración JSON que activa o desactiva partes de la funcionalidad de resumen.

El objetivo operativo es servir como endpoint estático desde el que la aplicación descarga los ficheros; el procesamiento del texto ocurre en el teléfono y no se envía contenido a servidores externos. El repositorio añade un `config/summary.json` y los pesos en cuantización Q4_0, lo que reduce el peso a unos 3,35 GB y lo hace viable en dispositivos móviles.

Su relevancia actual es limitada para la comunidad general: se publicó el 26 de diciembre de 2026 con 0 descargas y 0 likes, y su única función es distribuir artefactos a un cliente concreto. Para evaluar el modelo subyacente conviene consultar directamente la ficha original de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E2B, arquitectura no detallada en la información disponible) |
| Parametros totales | 4.628.569.635 (pesos completos según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (4 bits), según el nombre del fichero y del modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no documenta detalles propios de arquitectura ni de entrenamiento: se limita a declarar que el fichero `gemma-4-E2B_q4_0-it.gguf` (3.349.516.256 bytes, SHA-256 `fa401b55b07ee70a54c6dae3903c783a6e65064312529ea57175cb5f8dec6634`) es una copia sin cambios de `google/gemma-4-E2B-it-qat-q4_0-gguf`, revisión `675cff42a74c774d6cb76f76d8eacb49b48c9b93`.

Por la nomenclatura del modelo base se deduce que los pesos son Gemma 4, variante E2B, con ajuste por instrucciones (instruction tuned) y cuantización consciente del entrenamiento (QAT) a 4 bits. Toda información adicional sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) o innovaciones arquitectónicas no está disponible en el material consultado y debe verificarse en la ficha de Google.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repositorio.
- Resumen de texto: el fichero `config/summary.json` actúa como conmutador de partes de la funcionalidad de resumen en la aplicación Zizi.
- Ejecución local en dispositivo: los pesos se descargan al teléfono y el texto se procesa sin salida a red por parte de la aplicación.
- Integración en endpoints compatibles: el repositorio incluye la etiqueta `endpoints_compatible`.
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio o modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Resumen de transcripciones en dispositivos móviles: la aplicación descarga el GGUF y un JSON de configuración; el modelo condensa el texto transcrito localmente sin enviar audio ni transcripción a servidores. Es adecuado porque el peso de 3,35 GB y la cuantización Q4_0 encajan en el almacenamiento y la memoria de un teléfono moderno.
- Grabación y transcripción con procesamiento en el dispositivo: Zizi usa el modelo como pieza del pipeline local de un grabador para Android e iOS, lo que permite operar en escenarios sin conectividad o con requisitos de privacidad estrictos.
- Distribución de artefactos de modelo: el repositorio funciona como endpoint HTTP estático del que la app descarga los ficheros; útil para equipos que necesitan servir pesos cuantizados con hash verificable (SHA-256 publicado en la ficha).
- Despliegue propio en un endpoint compatible: gracias a la etiqueta `endpoints_compatible` y al formato GGUF, el fichero puede servirse desde un backend GGUF propio en lugar de descargarse al dispositivo.
- Pruebas de resumen de textos de dominio específico: el `config/summary.json` permite activar o desactivar secciones del flujo de resumen, lo que facilita iterar sobre variantes del comportamiento exportado.
- Referencia para cuantización QAT en producción móvil: equipos que diseñen sus propias aplicaciones pueden tomar el ejemplo de un artefacto Q4_0 con licencia Apache 2.0 y hash verificado como plantilla de empaquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 3.349.516.256 bytes (unos 3,35 GB), por lo que la inferencia en 4 bits necesita del orden de 4 GB de memoria disponible como mínimo, más margen para el contexto.
- GPU recomendadas: no disponible para esta ficha; el caso de uso principal es móvil, no servidor.
- Cabe en GPU de consumo: con unos 3,35 GB de pesos en Q4_0, el modelo entra en GPUs de consumo de 8 GB o más (por ejemplo, tarjetas de gama media reciente de NVIDIA o AMD con 8 GB), aunque no se han verificado rendimientos concretos en ninguna de ellas.
- Opciones de despliegue: llama.cpp y motores basados en GGUF (incluido Ollama, que consume GGUF), además de endpoints compatibles con la etiqueta declarada por el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| byteview-co/zizi-summary (Gemma 4 E2B Q4_0) | 4.628.569.635 (pesos completos) | no disponible | GGUF | Apache 2.0 | Repositorio de distribución de la app Zizi; 0 descargas |
| google/gemma-4-E2B-it-qat-q4_0-gguf | no disponible en la información | no disponible | GGUF | Apache 2.0 | Modelo base original de Google, revisión `675cff42a74c774d6cb76f76d8eacb49b48c9b93` |
| Alternativas de otro proveedor | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación significativa es entre este repositorio y su modelo base: son idénticos en pesos, salvo por la adición del fichero `config/summary.json` de configuración de la aplicación.

## Limitaciones y advertencias

- No es un modelo original: es una copia exacta del GGUF de Google; el autor no es Google y el repositorio no está respaldado por Google.
- La licencia declarada es Apache 2.0, con `license_link` apuntando a la documentación de licencia de Gemma 4 de Google. Conviene revisar esa documentación antes de un uso comercial, porque puede contener términos adicionales a la licencia Apache 2.0 del fichero.
- No hay información pública de idiomas soportados, contexto, parámetros activos ni benchmarks en esta ficha; cualquier uso de producción debe verificarse contra la ficha de Google.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; en un caso de uso de resumen de transcripciones, conviene añadir revisión humana o umbrales de confianza.
- El repositorio tiene 0 descargas y 0 likes y se actualizó un minuto después de su creación, señal de un artefacto recién publicado sin historial de uso.
- El fichero `config/summary.json` no documenta su esquema; cambios en él pueden alterar el comportamiento de la app sin quedar versionados de forma explícita.
- No dispone de pipeline declarado en el Hub (`pipeline: no disponible`), lo que limita la integración automática con herramientas que lo consultan.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/byteview-co/zizi-summary
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf
- Revisión del modelo base: `675cff42a74c774d6cb76f76d8eacb49b48c9b93`
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Model card y ficheros adicionales (paper, blog, demo, repositorio de la app Zizi): no disponibles en la información consultada.
