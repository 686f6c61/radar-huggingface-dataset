# buddhist-nlp/mitra-sanskrit-ocr-htr

## Resumen

mitra-sanskrit-ocr-htr es un modelo de OCR y reconocimiento de texto manuscrito (HTR) especializado en manuscritos sánscritos, desarrollado por buddhist-nlp como derivado de datalab-to/surya-ocr-2. Recibe una imagen de página completa (hoja de palma, manuscrito en papel, fotograma de microfilm o página impresa) y devuelve el texto en formato HTML de Surya, en devanagari para manuscritos o tal como aparece impreso (devanagari o IAST). El modelo cubre múltiples sistemas de escritura históricos: newari y escrituras nepalesas, escrituras orientales (Pala/Proto-bengalí, bengalí, maithili), siddhamatrika/kutila, brahmi de Gilgit/Bamiyan, devanagari manuscrito, devanagari impreso e IAST, además de tibetano y CJK para citas y notas modernas.

Técnicamente es una mezcla de expertos LoRA (MoLE): un modelo base afinado sobre la arquitectura de Surya-OCR-2 (basada en Qwen3.5) más siete adaptadores LoRA de rango 16, uno por grupo de escritura, seleccionados por página mediante una compuerta MLP que observa características de imagen del modelo base. El repositorio ocupa 3,0 GB e incluye también una variante de respaldo con una cabeza de atención recurrente desactivada (capa 14, cabeza 14) que se usa cuando el modelo entra en bucles de repetición.

Su relevancia radica en que aborda un problema poco cubierto por los OCR comerciales: la digitalización de colecciones de manuscritos sánscritos en escrituras raras, con resultados medidos en CER sobre conjuntos de prueba reales (por ejemplo, 10,1 % en hojas de palma orientales o 13,5 % en líneas pracalit), y se distribuye con código de servicio compatible con OpenAI y con el pipeline de Surya.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of LoRA Experts (MoLE) sobre Surya-OCR-2 (arquitectura basada en Qwen3.5), con torre de visión y adaptadores LoRA de rango 16 |
| Parametros totales | No disponible (el repositorio ocupa 3,0 GB; no se desglosa el número de parámetros) |
| Parametros activos | No disponible (MoLE: un modelo base más siete expertos LoRA; no se indica el número de parámetros activos por página) |
| Longitud de contexto | 16.384 tokens (valor usado en el ejemplo de despliegue con `--max-model-len 16384`) |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones publicadas; los pesos se distribuyen en safetensors) |
| Idiomas soportados | Sánscrito (`sa`); cubre también tibetano y CJK para citas y notas modernas |
| Licencia | OpenRAIL (AI Pubs OpenRAIL-M modificada, con restricciones de uso del Anexo A) |
| Formato de pesos | safetensors (modelo base y adaptadores PEFT LoRA); compuerta en `gate/gate.pt` |

## Arquitectura y entrenamiento

El modelo sigue un esquema de mezcla de expertos LoRA (MoLE). El componente base es un ajuste completo de Surya-OCR-2 (una época, lr 1e-5, torre de visión 5e-6) entrenado sobre 56.526 imágenes de páginas y líneas. Sobre ese base congelado se entrenan siete adaptadores LoRA de rango 16 (aplicados a todas las proyecciones del modelo de lenguaje) y una compuerta MLP sobre características de imagen agrupadas del base, con una pérdida de enrutamiento hacia el grupo de escritura de cada fuente que decae para permitir que la compuerta enrute según lo que mejor se lea. Los expertos son: e0 (escrituras nepalesas, newari y relacionadas), e1 (escrituras orientales: Pala/Proto-bengalí, bengalí, maithili), e2 (siddhamatrika/kutila), e3 (brahmi de Gilgit/Bamiyan), e4 (devanagari manuscrito), e5 (devanagari impreso e IAST) y e6 (tibetano y CJK).

Los datos de entrenamiento del base incluyen páginas de manuscritos con transcripciones alineadas o e-texts (Abhidharmakosabhasya, Prasannapada, Madhyantavibhagatika, Lankavatara, Susruta, Abhidharmakosavyakhya, Jñanasrimitra, Vimalakirtinirdesa, Madhyantavibhagabhasya, Trimsikabhasya, manuscritos shaiva y otros), colecciones emparejadas página a página con e-texts de DharmaNexus (Universidad de Tokio, Universidad de Kioto con 14.665 páginas emparejadas y Cambridge University Library vía BDRC con 6.420 páginas de 70 manuscritos), imágenes de líneas (brahmi de Gilgit, pracalit, Skandapurana, líneas sintéticas de siddham), y datos de repetición contra el olvido (devanagari impreso, IAST, tibetano y CJK). Las etiquetas de página provienen de e-texts alineados con lecturas de OCR (se conservan solo páginas con alta coincidencia), no de transcripción manual de cada página. Los expertos y la compuerta se entrenaron en una época sobre 51.226 filas; e5 recibió además un post-entrenamiento de 1.200 pasos sobre 30.758 páginas impresas en devanagari e IAST con el resto de componentes congelados.

## Capacidades

- OCR de página completa y HTR (reconocimiento de texto manuscrito) sobre hojas de palma, manuscritos en papel, fotogramas de microfilm y páginas impresas.
- Salida en formato HTML de Surya: bloques `div` con `data-label` y `data-bbox` (coordenadas normalizadas 0-1000).
- Reconocimiento de múltiples sistemas de escritura históricos mediante enrutamiento automático por página: newari, escrituras nepalesas, Pala/Proto-bengalí, bengalí, maithili, siddhamatrika/kutila, brahmi de Gilgit/Bamiyan, devanagari manuscrito e impreso, IAST.
- Lectura de tibetano y CJK para citas y notas modernas presentes en las páginas.
- Detección de bucles de repetición y relectura automática con el modelo de respaldo (`base_edit/`, `adapters_edit/`) en el servidor de servicio.
- Compatibilidad con el cliente de Surya: la API expone `/v1/chat/completions` con el nombre de modelo `datalab-to/surya-ocr-2`, de modo que el pipeline de layout y OCR de Surya puede usarlo directamente.
- Despliegue con vLLM mediante `--lora-modules` para cargar los expertos como adaptadores LoRA.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión general fuera del OCR/HTR.

## Casos de uso

- Digitalización de colecciones de manuscritos en hoja de palma: el modelo lee páginas completas y devuelve HTML con bloques y cajas delimitadoras, lo que permite reconstruir la estructura de la página y alimentar catálogos digitales; su entrenamiento específico en escrituras orientales y nepalesas reduce el CER a 10,1 % en hojas de palma orientales y 17,0 % en hojas nepalesas de Susruta.
- Procesamiento de microfilm y colecciones institucionales: con el servidor Docker que enruta cada página a su experto y detecta bucles de repetición, se pueden procesar lotes grandes de fotogramas de microfilm (por ejemplo, las 6.420 páginas de Cambridge vía BDRC) sin intervención manual por página.
- Transcripción de manuscritos en brahmi de Gilgit/Bamiyan: el experto e3 y las líneas de entrenamiento específicas permiten transcribir líneas de estas escrituras con un CER de 18,5 % en el conjunto de prueba de 121 líneas.
- OCR de sánscrito impreso en devanagari e IAST: el experto e5, post-entrenado sobre 30.758 páginas impresas, alcanza un CER de 1,40 % y un WER de 7,47 % en 10 subidas reales de usuarios, adecuado para digitalizar ediciones impresas y textos académicos.
- Integración en pipelines existentes de Surya: al exponer la misma API y el mismo formato HTML que Surya, el modelo se puede sustituir directamente en flujos de layout + OCR sin reescribir el cliente.
- Investigación filológica y edición crítica: la salida HTML con etiquetas de bloque y cajas permite alinear lecturas con e-texts (como los de DharmaNexus) y revisar discrepancias entre transcripciones.
- Lectura de páginas mixtas con citas tibetanas o CJK: el experto e6 mantiene la legibilidad de citas y notas modernas que aparecen en manuscritos y ediciones sánscritas.

## Benchmarks y rendimiento

Tasa de error de carácter (CER, %, solo letras, menor es mejor) en conjuntos de prueba reservados, frente a la ronda de publicación anterior (r11), con las mismas páginas para ambos:

| Conjunto de prueba | Páginas | Ronda anterior | Este modelo |
|---|---|---|---|
| AKBh, hoja de palma oriental | 10 | 11,9 | 10,1 |
| MAVṬ, 6 páginas de tesis | 6 | 34,2 | 13,3 |
| Jñānaśrīmitra | 12 | 27,1 | 21,7 |
| Tokio 333 (Siddhamātṛkā) | 28 | 19,3 | 16,5 |
| AKVy (Tokio 008) | 61 | 14,8 | 14,9 |
| AKVy, imágenes pobres | 36 | 42,7 | 44,1 |
| Prasannapadā H | 132 | 14,1 | 13,6 |
| Suśruta H (nepalés) | 193 | 18,9 | 17,0 |
| Líneas pracalit y otras | 738 | 14,8 | 13,5 |
| Colección de Tokio | 1253 | 16,5 | 15,8 |
| Kioto, páginas reservadas | 150 | 18,2 | 19,5 |
| Líneas de brahmi de Gilgit | 121 | 19,9 | 18,5 |
| Cambridge, páginas reservadas (nuevo) | 150 | 48,7 | 34,7 |

Devanagari impreso (10 subidas reales de usuarios): CER 1,40, WER 7,47 (ronda anterior 1,54 / 7,82; el modelo solo para impreso buddhist-nlp/mitra-sanskrit-ocr obtiene 1,37 / 6,91). Antes del post-entrenamiento de e5, el CER impreso era 1,75 y el WER 10,49.

Notas del autor: el conjunto Madhyāntavibhāgaṭīkā tiene 6 páginas; las páginas de prueba de Cambridge se leyeron a 2.000 px de ancho, lo que explica sus tasas de error altas; los manuscritos en escrituras más raras o en microfilm de mala calidad leen mucho peor que las cifras anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 3,0 GB y el ejemplo de servicio usa vLLM con `--max-model-len 16384`, lo que implica al menos una GPU con memoria suficiente para el base más los adaptadores LoRA cargados.
- GPU recomendadas: no se especifican modelos concretos; el despliegue documentado es con vLLM, lo que en la práctica apunta a GPUs de datacenter (A100, H100) o GPUs de consumo con VRAM suficiente, aunque no se confirma.
- Cabe en GPU de consumo: no disponible (no se documenta).
- Opciones de despliegue: vLLM (`vllm serve` con `--trust-remote-code`, `--enable-lora`, `--max-lora-rank 16` y `--lora-modules` para cargar e0..e6); imagen Docker del repositorio de GitHub con servidor compatible con OpenAI, compuerta, expertos y bucle de respaldo; el pipeline de Surya puede consumirlo directamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (CER impreso) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mitra-sanskrit-ocr-htr | No disponible (repo 3,0 GB) | 16.384 tokens | 1,40 / WER 7,47 (10 subidas reales) | OpenRAIL modificada | Hugging Face + Docker en GitHub |
| buddhist-nlp/mitra-sanskrit-ocr | No disponible | No disponible | 1,37 / WER 6,91 (solo impreso) | No disponible | Hugging Face |
| datalab-to/surya-ocr-2 (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Ronda anterior (r11) del mismo modelo | No disponible | No disponible | 1,54 / WER 7,82 | No disponible | No disponible |

La comparativa se limita a los modelos mencionados en la información disponible; no se han publicado datos de benchmarks de alternativas externas en la documentación proporcionada.

## Limitaciones y advertencias

- Los manuscritos en escrituras más raras o en microfilm de mala calidad tienen tasas de error mucho peores que las cifras de la tabla (por ejemplo, 44,1 % de CER en imágenes pobres de AKVy y 34,7 % en Cambridge a 2.000 px de ancho).
- Riesgo de bucles de repetición: el modelo puede empezar a repetirse; por eso se incluye una variante de respaldo con una cabeza de atención recurrente desactivada (capa 14, cabeza 14) que el servidor usa para releer páginas afectadas.
- Las etiquetas de entrenamiento provienen de e-texts alineados con lecturas de OCR, no de transcripción manual página a página, lo que puede introducir sesgos en la supervisión.
- La licencia es una AI Pubs OpenRAIL-M modificada con restricciones de uso del Anexo A; es necesario revisar `LICENSE` antes de cualquier uso comercial o de redistribución.
- El modelo está orientado exclusivamente a OCR/HTR de sánscrito y escrituras relacionadas; no se documentan capacidades generales de razonamiento, tool calling ni agentes.
- El conjunto de prueba de Madhyāntavibhāgaṭīkā tiene solo 6 páginas, por lo que su mejora (34,2 a 13,3) tiene poca significación estadística.
- Las cifras de manuscritos son anteriores al post-entrenamiento de e5 y pueden variar solo en páginas que la compuerta enrute a e5.
- No se documentan sesgos específicos ni limitaciones de idioma más allá de la cobertura de escrituras indicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/buddhist-nlp/mitra-sanskrit-ocr-htr
- Modelo base: https://huggingface.co/datalab-to/surya-ocr-2
- Modelo solo para impreso: https://huggingface.co/buddhist-nlp/mitra-sanskrit-ocr
- Código de servicio (servidor compatible con OpenAI, Docker): https://github.com/dharmamitra/mitra-sanskrit-ocr-htr
