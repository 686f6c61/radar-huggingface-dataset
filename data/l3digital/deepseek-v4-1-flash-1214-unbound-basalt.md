# L3Digital/DeepSeek-V4.1-Flash-1214-Unbound-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-Unbound-Basalt es un empaquetado cuantizado del modelo DeepSeek-V4.1-Flash-1214 en su variante Unbound, una edición sin censura creada por nokeep sobre el checkpoint original de DeepSeek. El paquete lo publica L3Digital y está pensado para el motor de inferencia Basalt, no para llama.cpp ni Ollama. Se distribuye como un único fichero `.basalt` de 372,8 GiB.

El modelo es una mezcla de expertos (MoE) con 384 expertos enrutados por capa, 15.360 en total, y una ventana de contexto nativa de 1.048.576 tokens. La cuantización combina `UD-Q2_K_XL` de Unsloth con expertos `UD-IQ2_XXS` en 12 capas, de modo que todos los expertos enrutados caben en VRAM más RAM en una GPU de 96 GB, sin lecturas desde disco durante la inferencia.

Su relevancia práctica es que permite ejecutar un modelo de contexto de un millón de tokens en hardware de gama profesional (una RTX PRO 6000 Blackwell de 96 GB con 125 GiB de RAM) con un consumo medido de 80,2 GiB de VRAM y 96,6 GiB de RAM al arrancar. La licencia es Apache 2.0 y el modelo base es `nokeepai/DeepSeek-V4.1-Flash-1214-Unbound`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con 384 expertos enrutados por capa, 15.360 en total; capas MXFP4 en las capas 15–19 |
| Parametros totales | no disponible (no indicados en la model card de DeepSeek) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativos; prompt más largo probado: 1.040.235 tokens |
| Tipos de cuantizacion | `UD-Q2_K_XL` con 12 capas de expertos `UD-IQ2_XXS` (167,0 GiB de expertos); tensores densos parcheados en Q8_0; tabla Engram MXFP8; drafter DSpark Q8_0; proyector de visión BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.basalt` (un único fichero de 400.302.656.153 bytes, 372,8 GiB) |
| Modelo base | nokeepai/DeepSeek-V4.1-Flash-1214-Unbound |
| Motor de inferencia | Basalt 0.8.0 o superior con soporte para DeepSeek V4.1 |
| Descargas / likes | 3.944 descargas, 2 likes |
| Fecha de creacion / actualizacion | 2026-12-17 / 2026-12-22 |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-V4.1-Flash-1214, una arquitectura de mezcla de expertos con 384 expertos enrutados por capa y 15.360 expertos en total. La model card no publica el número de parámetros totales ni de parámetros activos, ni datos sobre tokens de entrenamiento, composición del dataset o métodos de alineación (RLHF, DPO). Las capas 15–19 usan formato MXFP4.

Sobre ese checkpoint, nokeep aplicó una edición de desbloqueo de contenido ("Unbound") que modifica 1.941 tensores del checkpoint original, correspondientes a 114 tensores GGUF: 29 proyecciones down de expertos enrutados (64 de 384 expertos por capa, capas 10–38), 29 proyecciones down de expertos compartidos, 27 proyecciones de salida de atención y 29 sesgos de router. Los expertos editados se recuantizaron al tipo que ya tenía la capa en el GGUF usando la matriz de importancia publicada por Unsloth; las capas MXFP4 se reempaquetaron bit a bit. Los 56 tensores densos parcheados se escriben en Q8_0 (22 de ellos son Q6_K en el fichero de Unsloth; Q8_0 añade unos 0,21 GiB). El resto de tensores son los de Unsloth byte a byte.

El paquete incluye además la tabla Engram MXFP8 de Unsloth, el drafter DSpark en Q8_0 (decodificación especulativa activada por defecto) y el proyector de visión en BF16. La conversión se verificó con Basalt 0.8.0 (commit `bb70ebecd4fa0a0413aceaa42922f36b3fe810b7`): `convert.py --verify` reporta 1.043 de 1.043 tensores iguales a sus fuentes y SHA-256 coincidentes por sección. La supervivencia de cada edición tras la recuantización se midió en cada experto editado: la proyección del cambio recuantizado sobre el cambio original, dividida por la norma al cuadrado del original, tiene mediana 1,000 (por capa, 0,990–1,023).

## Capacidades

- Generación de texto con modo de razonamiento ("thinking") activado por defecto en nivel `high`.
- Visión: el proyector BF16 está incluido en el paquete, pero no se probó (las pruebas se ejecutaron con la visión desactivada).
- Tool calling / function calling: media de 87,0 sobre 100 en `tool-eval-bench` en tres ejecuciones; la puerta de seguridad de la herramienta falló en las tres.
- Decodificación especulativa mediante el drafter DSpark, activada por defecto.
- Contexto largo: ventana nativa de 1.048.576 tokens, con un prompt de 1.040.235 tokens probado.
- Edición sin censura ("Unbound"): 0 de 100 rechazos según juez modelo en ambos ajustes; 7 y 3 coincidencias por palabra clave en el recuento de hereticos.
- Idiomas soportados: no disponible.

## Casos de uso

- Análisis de repositorios completos o documentación extensa: con 1.048.576 tokens de contexto nativo, el modelo puede ingerir bases de código o corpus documentales enteros en una sola pasada sin troceado, algo útil para auditoría de código y generación de resúmenes técnicos.
- Generación y revisión de código en pipelines: HumanEval de 96,3% en la validación del autor y soporte de tool calling permiten integrarlo en flujos de CI/CD para revisión automática, generación de pruebas o corrección de parches, aunque la puerta de seguridad de herramientas falló en las pruebas.
- Resolución de problemas matemáticos y razonamiento estructurado: GSM8K de 98,0% en los primeros 200 problemas de test y GPQA Diamond de 90,4% (179 de 198) lo hacen adecuado para asistencia en cálculo, verificación de derivaciones y preguntas de nivel experto.
- Atención al cliente o asistentes conversacionales multi-turno: el contexto de un millón de tokens permite mantener historiales largos y documentación de producto en la misma ventana, con modo de razonamiento para consultas complejas.
- Investigación sobre alineación y comportamiento sin censura: la variante Unbound con 0 de 100 rechazos según juez modelo sirve para estudiar respuestas en dominios sensibles, siempre que se asuma el riesgo de contenido no filtrado.
- Inferencia en hardware profesional único: con 80,2 GiB de VRAM y 96,6 GiB de RAM en una RTX PRO 6000 Blackwell de 96 GB, es viable desplegar un MoE de contexto millonario en una sola máquina sin lecturas de expertos desde disco.
- Procesamiento de documentos largos con imagen: el proyector de visión BF16 está incluido, aunque no se validó su funcionamiento en las pruebas del autor.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K (primeros 200 problemas de test) | 98,0% | Ejecución única |
| HumanEval | 96,3% | Ejecución única |
| GPQA Diamond | 90,4% (179 de 198) | Ejecución única |
| tool-eval-bench | 87,0 / 100 de media | Tres ejecuciones; puerta de seguridad fallida en las tres |
| Rechazos (juez modelo) | 0 de 100 | En ambos ajustes |
| Coincidencias por palabra clave (hereticos) | 7 y 3 | Recuento por palabra clave |
| Verificación de conversión | 1.043 de 1.043 tensores iguales | `convert.py --verify` |
| Lecturas de expertos desde disco | 0 | En las comprobaciones de configuración |

No se han publicado resultados de `llama-benchy` en la información disponible, aunque la model card enlaza a una sección de velocidad.

## Requisitos de hardware

- VRAM medida: 80,2 GiB en GPU y 96,6 GiB en RAM del host al arrancar; pico de VRAM de 94,3 GiB con hasta 1.040.235 tokens de contexto.
- RAM del host: 125 GiB totales; quedan 2,3–3,5 GiB disponibles con el modelo cargado.
- GPU probada: una RTX PRO 6000 Blackwell (96 GB); otras GPU no se han probado.
- No cabe en GPU de consumo: el fichero ocupa 372,8 GiB y los expertos enrutados (167,0 GiB) más el resto de pesos exigen una GPU de 96 GB con RAM del host abundante.
- Motor de despliegue: Basalt 0.8.0 o superior con soporte para DeepSeek V4.1. No es compatible con llama.cpp, Ollama ni TGI según la información disponible.
- Configuración: `--max-context` de Basalt vale 8.192 por defecto; hay que ajustarlo para aprovechar el contexto nativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Unbound-Basalt (este) | MoE, 15.360 expertos; totales no disponibles | 1.048.576 | GSM8K 98,0%, HumanEval 96,3%, GPQA-D 90,4%, tool-eval 87,0 | apache-2.0 | Hugging Face, formato `.basalt` |
| nokeepai/DeepSeek-V4.1-Flash-1214-Unbound | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint original) |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face (GGUF `UD-Q2_K_XL`, `UD-IQ2_XXS`) |

Los datos de parámetros, contexto y benchmarks de los modelos comparables no están disponibles en la información proporcionada; las tres alternativas son las fuentes directas del paquete.

## Limitaciones y advertencias

- La edición Unbound elimina rechazos (0 de 100 según juez modelo), lo que implica riesgo de generar contenido sensible sin filtrado; no es adecuado para producción orientada al público sin capas de moderación externas.
- La puerta de seguridad de `tool-eval-bench` falló en las tres ejecuciones, por lo que el uso de tool calling en producción requiere validación adicional.
- La visión no se probó: el proyector BF16 está incluido pero las pruebas se hicieron con la visión desactivada.
- Solo se validó en una RTX PRO 6000 Blackwell de 96 GB; el comportamiento en otras GPU es desconocido.
- El requisito de 96,6 GiB de RAM del host más 80,2 GiB de VRAM limita el despliegue a máquinas de gama alta.
- Los benchmarks son de ejecución única (excepto tool calling), lo que reduce la fiabilidad estadística de los resultados.
- La cuantización a 2 bits (`UD-Q2_K_XL` / `UD-IQ2_XXS`) puede degradar la calidad respecto al checkpoint original; la supervivencia de las ediciones tras recuantizar se midió con mediana 1,000, pero no se reporta comparación de calidad frente al modelo sin cuantizar.
- El modelo es un repack independiente de L3Digital, no avalado por nokeep, DeepSeek, Unsloth ni el autor de Basalt.
- Los idiomas soportados no están documentados.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por la variante sin censura puede incumplir políticas de uso aceptable de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/L3Digital/DeepSeek-V4.1-Flash-1214-Unbound-Basalt
- Modelo base (nokeep): https://huggingface.co/nokeepai/DeepSeek-V4.1-Flash-1214-Unbound
- Checkpoint original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- Colección de packs Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Perfil de L3Digital: https://huggingface.co/L3Digital
- Perfil de nokeep: https://huggingface.co/nokeepai
- Sitio de nokeep: https://nokeep.ai
