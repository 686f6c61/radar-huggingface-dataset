# globalpocket/Qwen4-35B-A3B-UD-Q4_K_XL-JA-NoZhLeak-GGUF

## Resumen

Qwen4-35B-A3B-UD-Q4_K_XL-JA-NoZhLeak-GGUF es una cuantización GGUF de la familia Qwen4, concretamente del modelo Qwen4-35B-A3B en formato UD-Q4_K_XL, publicada por el usuario globalpocket. Sobre esa base se ha aplicado un parche de la comunidad (atribuido a mattyatea) cuyo objetivo es reducir las fugas de caracteres chinos simplificados, expresiones chinas concretas y hangul coreano durante la generación en japonés. El resultado es un artefacto orientado a despliegues locales con llama.cpp, no un modelo entrenado desde cero.

El modelo hereda la arquitectura Qwen4-35B-A3B, de tipo Mixture of Experts con 35 mil millones de parámetros nominales y aproximadamente 3 mil millones activos por token, según la nomenclatura del nombre. Los pesos reales del repositorio suman 56.376.690.560 parámetros totales (dato de safetensors del modelo base), lo que indica que la etiqueta "35B-A3B" no coincide con el recuento real de parámetros del checkpoint. El contexto operativo probado por el autor es de 8.192 tokens, aunque la longitud máxima nativa del modelo base no se documenta en la información disponible.

La relevancia de esta ficha es doble: por un lado documenta una técnica poco habitual de edición directa de pesos (puesta a cero de filas de la proyección de salida) sin reentrenamiento; por otro, sirve como caso práctico de los riesgos de las derivaciones comunitarias, ya que el propio autor reconoce que el parche no elimina por completo las fugas de idioma y que la evaluación realizada es de muestra muy pequeña.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), base Qwen4-35B-A3B |
| Parámetros totales | 56.376.690.560 (según safetensors del modelo base); la etiqueta comercial indica 35B |
| Parámetros activos | aproximadamente 3B por token (según nomenclatura A3B) |
| Longitud de contexto | 8.192 tokens en la configuración probada por el autor; máximo nativo no disponible |
| Tipos de cuantización | GGUF UD-Q4_K_XL (esta distribución); el modelo base ofrece otras variantes GGUF de Unsloth |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en dos shards, 36,24 GB en disco (repo de 36,2 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE), según la convención de nombres Qwen4-35B-A3B: 35B parámetros nominales con unos 3B activos por token. El checkpoint real, no obstante, contiene 56.376.690.560 parámetros totales, lo que sugiere que la nomenclatura comercial no refleja el recuento exacto del estado de pesos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovación técnica de esta distribución concreta es una edición directa de pesos sin entrenamiento adicional. El autor pone a cero 28.428 de las 248.320 filas de la matriz `output.weight` del primer shard, lo que fija a cero el logit de los tokens correspondientes. El desglose es: 21.601 filas de caracteres Han no JIS y bopomofo, 6.807 filas de hangul y 20 filas de expresiones chinas seleccionadas. Las 219.892 filas restantes coinciden con el modelo de entrada. El segundo shard conserva los bytes originales de la revisión fijada de Unsloth, verificado por SHA-256, y solo se renombra. Se añade un aviso de modificación en los metadatos GGUF (`general.description`). Cabe señalar que poner a cero un logit no garantiza probabilidad cero: el muestreo con `top_k` y `min_p` puede seguir produciendo esos tokens si el resto de la distribución lo permite.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con instrucción de idioma vía mensaje de sistema.
- Generación y explicación de código: el autor verifica coincidencia de AST en Python y predicción de salida en Rust (aunque con fallo en el caso Rust).
- Tool calling / function calling: la evaluación reporta coincidencia exacta de nombre de herramienta y argumentos en 2 de 2 casos.
- Razonamiento multi-turno y conversacional, con soporte de plantilla Jinja (`--jinja`) en llama.cpp.
- Modo de razonamiento desactivable (`--reasoning off`), lo que sugiere soporte de etiquetas think en el modelo base.
- Capacidad multimodal potencial en el modelo base (referencias a proyector de imagen y `--no-mmproj`), aunque esta distribución no incluye el proyector y se limita a texto.
- No se documentan capacidades de audio ni de visión operativas en esta distribución.

## Casos de uso

- Asistencia técnica en japonés para desarrolladores: el parche reduce la aparición de caracteres chinos no deseados en explicaciones técnicas, útil en documentación y soporte donde la pureza del japonés es un requisito de calidad.
- Despliegue local en estaciones de trabajo con llama.cpp: los dos shards de 36,24 GB permiten servir el modelo en un único equipo con suficiente memoria unificada o VRAM, sin depender de APIs externas.
- Generación de código con tool calling en pipelines internos: la coincidencia de nombre y argumentos en las pruebas sugiere viabilidad para integraciones de agentes que invocan funciones, aunque requiere validación adicional.
- Chat multi-turno con contexto de 8.192 tokens: adecuado para conversaciones de soporte de longitud media, resúmenes de incidencias y análisis de fragmentos de código.
- Traducción y redacción bilingüe japonés-inglés: el modelo responde en inglés cuando se le indica, lo que permite flujos de traducción técnica con control de idioma por mensaje de sistema.
- Evaluación de derivados comunitarios: sirve como referencia para estudiar el efecto de la puesta a cero de filas en la proyección de salida sobre la fuga de idioma, con la salvedad de la muestra reducida.
- Prototipado de agentes con razonamiento desactivable: el flag `--reasoning off` permite comparar latencia y calidad con y sin cadena de pensamiento en entornos de desarrollo.

## Benchmarks y rendimiento

El autor publica una evaluación pareada de 9 casos sintéticos con 2 semillas por modelo, ejecutada el 2026-12-11 en un AMD Ryzen AI Max+ 395 con Radeon 8060S, llama.cpp build HIP `db7654f`, contexto 8.192, KV Q8_0, flash attention activado y decodificación especulativa desactivada.

| Medida | Unsloth UD-Q4_K_XL | JA-NoZhLeak |
|---|---:|---:|
| Respuestas con Han no JIS detectado | 1/12 | 0/12 |
| Respuestas con hangul detectado | 0/12 | 0/12 |
| Preámbulo chino por inspección visual | 1/12 | 1/12 |
| Respuestas con kana presente | 10/12 | 10/12 |
| Coincidencia de AST en Python | 2/2 | 2/2 |
| Predicción correcta de salida en Rust | 0/2 | 0/2 |
| Nombre y argumentos de herramienta exactos | 2/2 | 2/2 |
| Tokens de prompt por segundo | 815,14 | 809,42 |
| Tokens generados por segundo | 44,09 | 44,07 |

Advertencias del propio autor: las filas de idioma cubren 6 casos por 2 semillas; en Rust ambos modelos devolvieron `2` cuando la salida esperada era `6`; dos respuestas por modelo alcanzaron el límite de 192 tokens; el detector de caracteres no JIS no detectó un preámbulo chino real en `switch_from_zh` con semilla 43 en la versión parcheada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 36,24 GB en disco en Q4_K_XL; con KV cache Q8_0 y contexto 8.192 se requiere margen adicional, por lo que se recomienda al menos 40-48 GB de memoria total (VRAM o memoria unificada).
- GPU recomendadas: A100 80 GB, H100, o GPUs con 48 GB o más; en el caso probado, AMD Ryzen AI Max+ 395 con Radeon 8060S (memoria unificada) funcionó con `--n-gpu-layers auto` y `--load-mode mmap`.
- GPU de consumo: una RTX 4090 de 24 GB no puede alojar los 36,24 GB de pesos completos en VRAM; requeriría offload parcial a RAM del sistema con `mmap`, con la consiguiente penalización de latencia. No se documenta un caso de éxito en 24 GB.
- Opciones de despliegue: llama.cpp con soporte Qwen4 (build HIP `db7654f` en la prueba), `llama-server` con API compatible con OpenAI; no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput medidos: 809-815 tokens de prompt por segundo y 44 tokens generados por segundo en el hardware indicado, con 18 peticiones y sin contar la carga del modelo. El tiempo hasta estar listo fue de unos 59 segundos en la prueba pareada y de 249 segundos en una prueba separada, con otra instancia de inferencia residente y advertencias del driver de memoria de AMD.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-Q4_K_XL (Unsloth, base) | 56,4B reales / ~3B activos | 8.192 en prueba | Apache 2.0 | GGUF | Referencia sin parche; 1/12 Han no JIS y 1/12 preámbulo chino en la evaluación pareada |
| Qwen4-35B-A3B-UD-Q4_K_XL-JA-NoZhLeak (este) | 56,4B reales / ~3B activos | 8.192 en prueba | Apache 2.0 | GGUF | Parche de puesta a cero de 28.428 filas; 0/12 Han no JIS detectado, pero 1/12 preámbulo chino por inspección |
| Otras variantes GGUF de Qwen4-35B-A3B | no disponible | no disponible | Apache 2.0 | GGUF | No se dispone de datos comparativos en la información proporcionada |

No se dispone de comparación con modelos de otros fabricantes de la misma categoría (MoE de ~3B activos) en la información disponible.

## Limitaciones y advertencias

- El parche no elimina por completo las fugas de idioma: el propio autor documenta un preámbulo chino en `switch_from_zh` con semilla 43 en la versión parcheada, no detectado por el detector de caracteres no JIS.
- La puesta a cero de filas de la proyección de salida afecta a la generación de texto en chino y coreano, a citas literales y a nombres propios con kanji poco frecuentes; no es adecuado para esos usos.
- La evaluación se basa en 9 casos sintéticos y 2 semillas, con respuestas truncadas a 192 tokens en algunos casos; no permite concluir mejoras generales en japonés ni en programación.
- El fallo en la predicción de salida Rust (ambos modelos devolvieron `2` en lugar de `6`) indica que la capacidad de razonamiento sobre código no está garantizada en esta cuantización.
- Licencia Apache 2.0 permite uso comercial, pero al ser una derivación comunitaria conviene verificar la procedencia y las condiciones del modelo base y del parche aplicado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto sin validación comunitaria amplia.
- La combinación de shards de esta distribución con archivos de otras revisiones del modelo base no está verificada por el autor.
- El modelo base puede incluir capacidades multimodales no operativas en esta distribución, que excluye el proyector de imagen.
- Riesgo de alucinación y sesgos: no documentados específicamente en la información disponible; aplican los riesgos generales de los modelos de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/globalpocket/Qwen4-35B-A3B-UD-Q4_K_XL-JA-NoZhLeak-GGUF
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Datos de evaluación del autor: https://huggingface.co/globalpocket/Qwen4-35B-A3B-UD-Q4_K_XL-JA-NoZhLeak-GGUF/blob/main/evaluation.json
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
