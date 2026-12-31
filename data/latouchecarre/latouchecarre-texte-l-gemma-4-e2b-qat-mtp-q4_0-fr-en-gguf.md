# LaToucheCarre/LaToucheCarre-Texte-L-Gemma-4-E2B-QAT-MTP-Q4_0-FR-EN-GGUF

## Resumen

LaToucheCarre-Texte-L-Gemma-4-E2B-QAT-MTP-Q4_0-FR-EN-GGUF es una cabeza de predicción MTP (multi-token prediction) extraída del modelo Gemma 4 E2B QAT de Google DeepMind y adaptada por el autor LaToucheCarre para decodificación especulativa en llama.cpp. No es un modelo autónomo: propone al modelo principal los siguientes tokens para que este los confirme, acelerando la generación de texto sin cambiar el modelo base.

El archivo es una obra derivada del `mtp-gemma-4-E2B-it.gguf` publicado por Unsloth, en el que se ha reducido el vocabulario de 262.144 a 158.833 tokens eliminando 103.311 tokens cuyo script no es latino o no es compatible con francés o inglés. Ni los pesos conservados ni la cuantización han sido modificados. El único cambio es la tabla de tokens.

Es relevante porque demuestra una técnica práctica de poda de vocabulario sobre modelos multilingües para reducir el tamaño de la tabla de embeddings y acelerar la inferencia en un perfil de usuario concreto (francés e inglés), empaquetada como GGUF Q4_0 consumible directamente por llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cabeza MTP (multi-token prediction) sobre Gemma 4 E2B, formato GGUF |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 4 E2B) |
| Tipos de cuantización | Q4_0 |
| Idiomas soportados | fr, en (vocabulario reducido a estos dos idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (38.833.184 bytes, SHA-256 `5d755585a00b15d1aa146e9f85889ea59e3d4082ee2d8448cabc58ae4e817419`) |

## Arquitectura y entrenamiento

La cabeza MTP es un módulo auxiliar de decodificación especulativa: propone tokens candidatos que el modelo principal valida, acelerando la generación sin alterar el modelo base. El fichero se deriva del `mtp-gemma-4-E2B-it.gguf` de `unsloth/gemma-4-E2B-it-qat-GGUF`, que a su vez proviene de la versión QAT de `google/gemma-4-E2B-it` de Google DeepMind. No hay reentrenamiento ni re-cuantización: el ajuste se limita a eliminar las filas de la tabla de tokens correspondientes a los 103.311 tokens retirados, manteniendo el orden y el tamaño de vocabulario del modelo principal recortado al que acompaña.

Es imprescindible emparejarlo con `latouchecarre-gemma-4-E2B-it-qat-UD-Q4_K_XL-fr-en.gguf` del repositorio del mismo autor: comparte exactamente los 158.833 tokens en el mismo orden. Con cualquier otro GGUF de Gemma, llama.cpp detiene la ejecución por incompatibilidad de vocabulario.

## Capacidades

- Decodificación especulativa mediante cabeza MTP integrada en llama.cpp (`--spec-type draft-mtp -md ...`).
- Aceleración de la generación de texto en francés e inglés mediante propuesta de tokens candidatos.
- Compatibilidad con el endpoint de llama.cpp (`llama-server`) en modo conversacional.
- No funciona de forma autónoma: requiere el modelo principal emparejado.
- No soporta tool calling, visión, audio ni razonamiento multi-paso por sí misma: esas capacidades residen en el modelo base Gemma 4 E2B, no en esta cabeza auxiliar.

## Casos de uso

- Asistente de escritura local (La Touche Carré): la cabeza MTP permite dictado y corrección en máquina cliente sin salida de texto, con menor latencia por token al validar propuestas del borrador especulativo.
- Aceleración de chatbot conversacional en francés e inglés sobre llama.cpp: reduce el coste por token generado en despliegues on-premise con GPU consumer al aprovechar decodificación especulativa.
- Generación de texto en tiempo real para interfaces interactivas: la propuesta de tokens ayuda a mantener velocidad percibida en aplicaciones de escritura asistida o autocompletado.
- Evaluación de pipelines de decodificación especulativa: útil como banco de pruebas para medir la ganancia de `--spec-type draft-mtp` en llama.cpp frente a decodificación estándar.
- Reducción de huella de vocabulario en despliegues acotados a fr/en: al recortar 103.311 tokens, la tabla de embeddings y la salida softmax son más pequeñas, lo que baja requisitos de memoria en el modelo principal emparejado.
- Prototipado de modelos derivados con poda de vocabulario: sirve como referencia reproducible de una obra derivada de bajo impacto (solo cambio de tabla de tokens) con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del fichero MTP: 38.833.184 bytes (aproximadamente 37 MiB), muy reducido frente al modelo principal.
- VRAM adicional para esta cabeza en inferencia: del orden de decenas de MB según el contexto activo; no se han publicado mediciones oficiales.
- VRAM total: la determina el modelo principal `latouchecarre-gemma-4-E2B-it-qat-UD-Q4_K_XL-fr-en.gguf` y el contexto configurado; no disponible en la información proporcionada.
- GPU recomendadas: no disponible para esta cabeza; depende del modelo base y del backend de llama.cpp.
- Despliegue: llama.cpp / llama-server con la pareja de ficheros emparejados. No es compatible con otros GGUF de Gemma.
- Latencia y throughput: no disponibles; la ganancia depende de la tasa de aceptación de la decodificación especulativa en el modelo principal emparejado.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño fichero | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LaToucheCarre-Texte-L-Gemma-4-E2B-QAT-MTP-Q4_0-FR-EN-GGUF | Cabeza MTP Q4_0 recortada (fr/en) | ~38,8 MB | no disponible | Apache 2.0 | Hugging Face (LaToucheCarre) |
| unsloth/gemma-4-E2B-it-qat-GGUF (`mtp-gemma-4-E2B-it.gguf`) | Cabeza MTP QAT completa | no disponible | no disponible | Apache 2.0 | Hugging Face (Unsloth) |
| Modelo principal emparejado `latouchecarre-gemma-4-E2B-it-qat-UD-Q4_K_XL-fr-en.gguf` | Modelo generativo E2B QAT Q4_K_XL (fr/en) | no disponible | no disponible | Apache 2.0 | Hugging Face (LaToucheCarre) |

## Limitaciones y advertencias

- No funciona de forma independiente: es una cabeza auxiliar de decodificación especulativa.
- Incompatible con cualquier otro GGUF de Gemma: llama.cpp se detiene por desajuste de vocabulario.
- Solo soporta fr/en por construcción: los 103.311 tokens retirados no están disponibles y el modelo no puede representar correctamente scripts no latinos.
- No constan sesgos evaluados ni mediciones de alucinación específicas de este fichero; los riesgos del modelo base Gemma 4 E2B siguen aplicando.
- Licencia Apache 2.0 con enlace adicional a los términos de Gemma 4 (`https://ai.google.dev/gemma/docs/gemma_4_license`): conviene revisar las condiciones de uso de marca Gemma en producción.
- El repositorio registra 0 descargas y 0 likes; no hay validación comunitaria del fichero.
- El tamaño del repositorio figura como 0,0 GB en metadatos, pero el fichero publicado pesa 38.833.184 bytes; verificar el SHA-256 antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LaToucheCarre/LaToucheCarre-Texte-L-Gemma-4-E2B-QAT-MTP-Q4_0-FR-EN-GGUF
- Modelo principal emparejado: https://huggingface.co/LaToucheCarre/LaToucheCarre-Texte-L-Gemma-4-E2B-QAT-UD-Q4_K_XL-FR-EN-GGUF
- Modelo base QAT (Unsloth): https://huggingface.co/unsloth/gemma-4-E2B-it-qat-GGUF
- Modelo base original (Google DeepMind): https://huggingface.co/google/gemma-4-E2B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Sitio del autor: https://latouchecarre.fr
