# LaToucheCarre/LaToucheCarre-Texte-XL-Gemma-4-E4B-QAT-MTP-Q4_0-FR-EN-GGUF

## Resumen

LaToucheCarre-Texte-XL-Gemma-4-E4B-QAT-MTP-Q4_0-FR-EN-GGUF es una cabeza MTP (Multi-Token Prediction) para decodificación especulativa, derivada de la cabeza MTP publicada por Unsloth para Gemma 4 E4B en su variante QAT (Quantization-Aware Training). La desarrolla el proyecto LaToucheCarre, un asistente de escritura local, y se distribuye como un archivo GGUF de 39 275 552 bytes (39,27 MB) cuantizado en Q4_0.

El modelo no funciona de forma autónoma: propone tokens candidatos a la cabeza principal para que esta los verifique, acelerando la generación de texto con llama.cpp mediante el modo `--spec-type draft-mtp`. Está optimizado exclusivamente para los tokens del vocabulario reducido a 158 833 entradas que comparte con el modelo principal `latouchecarre-gemma-4-E4B-it-qat-UD-Q4_K_XL-fr-en.gguf`.

La relevancia de este artefacto radica en que ejemplifica una técnica práctica de reducción de vocabulario para modelos multilingües: se eliminan los 103 311 tokens no latinos ni compatibles con francés e inglés del vocabulario original de 262 144 entradas de Gemma, conservando el orden de los restantes. Con esta poda, la cabeza MTP ocupa apenas 39 MB y acelera la inferencia local sin reentrenamiento ni recuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza MTP (Multi-Token Prediction) para decodificacion especulativa sobre Gemma 4 E4B |
| Parametros totales | no disponible (el recuento de parametros no esta verificado y no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 |
| Idiomas soportados | fr, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), 39 275 552 bytes |

## Arquitectura y entrenamiento

La cabeza MTP es un módulo auxiliar que predice varios tokens futuros a la vez, permitiendo que el modelo principal verifique esas propuestas en paralelo. En llama.cpp se invoca con `--spec-type draft-mtp` y el parámetro `-md` apuntando a este archivo; el modelo principal (Gemma 4 E4B QAT en Q4_K_XL) confirma o descarta las propuestas. Esta técnica reduce el número de pasos de decodificación y acelera la generación de texto.

El archivo deriva de la cabeza MTP `mtp-gemma-4-E4B-it.gguf` publicada por Unsloth en `unsloth/gemma-4-E4B-it-qat-GGUF` (Apache 2.0). La única modificación es la poda del vocabulario: de los 262 144 tokens originales de Gemma se han eliminado 103 311 (aquellos cuya escritura no es latina ni compatible con francés o inglés), dejando 158 833 tokens. Según la model card, no hubo reentrenamiento ni recuantización: solo se eliminan las filas correspondientes de la tabla de tokens. El SHA-256 del archivo original se verificó antes de la modificación; el archivo derivado tiene SHA-256 `72f5d3c1d052b1e2c7c5c8d10be49933b9e6efba4312859ba6496ae18c5c6c3c`.

## Capacidades

- Propuesta de tokens candidatos para decodificación especulativa sobre el modelo principal Gemma 4 E4B QAT.
- Aceleración de la generación de texto cuando se combina con `latouchecarre-gemma-4-E4B-it-qat-UD-Q4_K_XL-fr-en.gguf`.
- Compatible con el runtime llama.cpp (`llama-server`).
- Vocabulario reducido a 158 833 tokens compartidos con el modelo principal, orientado a francés e inglés.
- No funciona de forma autónoma: requiere el modelo principal emparejado.
- No soporta tool calling, agentes ni razonamiento multi-paso por sí mismo (esa capacidad reside en el modelo principal).

## Casos de uso

- Escritura y corrección local en francés e inglés: el módulo acelera la generación de la cabeza principal de LaToucheCarre, un asistente de escritura que dicta y corrige sin enviar texto fuera de la máquina.
- Despliegue en hardware con presupuesto reducido: al ser un archivo de 39 MB, la decodificación especulativa añade poca huella de memoria sobre el modelo principal y puede habilitarse en máquinas donde no caben cabezas de borrador más grandes.
- Inferencia en llama.cpp con vocabulario acotado: sirve para pipelines que ya emplean el modelo principal con vocabulario podado FR+EN y buscan reducir la latencia de cada token generado.
- Aplicaciones de dictado con requisitos de tiempo real: la propuesta anticipada de tokens ayuda a mantener una tasa de generación estable en portátiles con GPU de gama consumer.
- Experiencias de privacidad estricta: al ejecutarse completamente en local a través de llama.cpp, el flujo de generación no requiere servicios en la nube.
- Evaluación técnica de decodificación especulativa: sirve como ejemplo reproducible de combinar QAT, poda de vocabulario y MTP en un entorno GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para la cabeza MTP: 39,27 MB en disco (archivo Q4_0); la VRAM real depende del runtime y del modelo principal, que domina la huella.
- GPU recomendadas: no disponible; el requisito real lo marca el modelo principal Gemma 4 E4B QAT en Q4_K_XL, no esta cabeza.
- Cabe en GPU consumer: sí, el archivo es de 39 MB; la viabilidad completa depende del modelo principal emparejado.
- Opciones de despliegue: llama.cpp (`llama-server -m <principal.gguf> --spec-type draft-mtp -md <mtp.gguf>`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Descripcion | Licencia | Contexto | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| LaToucheCarre-Texte-XL-Gemma-4-E4B-QAT-MTP-Q4_0-FR-EN-GGUF | Cabeza MTP FR+EN de 39,27 MB, Q4_0 | Apache 2.0 | no disponible | no disponible | Hugging Face (repositorio del autor) |
| `mtp-gemma-4-E4B-it.gguf` (Unsloth) | Cabeza MTP original para Gemma 4 E4B QAT, vocabulario completo de 262 144 tokens | Apache 2.0 | no disponible | no disponible | Hugging Face (unsloth/gemma-4-E4B-it-qat-GGUF) |
| `latouchecarre-gemma-4-E4B-it-qat-UD-Q4_K_XL-fr-en.gguf` | Modelo principal emparejado con el mismo vocabulario podado de 158 833 tokens | Apache 2.0 | no disponible | no disponible | Hugging Face (LaToucheCarre/LaToucheCarre-Texte-XL-Gemma-4-E4B-QAT-UD-Q4_K_XL-FR-EN-GGUF) |

## Limitaciones y advertencias

- No funciona de forma autónoma: solo es válido junto a `latouchecarre-gemma-4-E4B-it-qat-UD-Q4_K_XL-fr-en.gguf`. Con cualquier otro archivo Gemma, llama.cpp detiene la ejecución por la incompatibilidad del vocabulario.
- Vocabulario restringido: se eliminaron 103 311 tokens no latinos ni compatibles con francés o inglés; no es adecuado para generación en otros idiomas o alfabetos.
- Sin reentrenamiento ni recuantización: los pesos originales no se han modificado más allá de la poda de la tabla de tokens, por lo que las capacidades son las de la cabeza MTP de Unsloth para Gemma 4 E4B QAT.
- Riesgo de alucinación: no disponible específicamente para esta cabeza; el modelo principal Gemma 4 E4B conserva los riesgos propios de un modelo lingüístico de ese tamaño.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; no hay validación externa del rendimiento de la poda en el espacio público.
- Uso comercial: permitido bajo Apache 2.0, con la marca Gemma como propiedad de Google.
- Sesgos y limitaciones de contexto: no disponibles en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LaToucheCarre/LaToucheCarre-Texte-XL-Gemma-4-E4B-QAT-MTP-Q4_0-FR-EN-GGUF
- Modelo principal emparejado: https://huggingface.co/LaToucheCarre/LaToucheCarre-Texte-XL-Gemma-4-E4B-QAT-UD-Q4_K_XL-FR-EN-GGUF
- Modelo base QAT de Unsloth (origen de la cabeza MTP): https://huggingface.co/unsloth/gemma-4-E4B-it-qat-GGUF
- Modelo original de Google: https://huggingface.co/google/gemma-4-E4B-it
- Licencia de Gemma: https://ai.google.dev/gemma/docs/gemma_4_license
- Sitio del autor: https://latouchecarre.fr
