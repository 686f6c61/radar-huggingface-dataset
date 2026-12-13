# ayaankranthi/Tleugu-gemma

## Resumen

Tleugu-gemma es una conversión al formato GGUF de un modelo de la familia Gemma 4, concretamente la variante E4B en su versión instruct (it), publicada por el usuario ayaankranthi en Hugging Face. El repositorio incluye pesos cuantizados listos para su uso con llama.cpp, además del proyector multimodal (mmproj) que habilita las capacidades de visión. El modelo base subyacente es de Google, mientras que esta publicación se limita a la conversión y empaquetado mediante la herramienta Unsloth.

El interés de esta ficha radica en que permite ejecutar un modelo multimodal de aproximadamente 7.460 millones de parámetros en hardware de consumo, gracias a las cuantizaciones Q2_K_L y Q4_K_M incluidas. La etiqueta "vision-language-model" y la presencia del fichero mmproj confirman que el modelo acepta entradas de imagen además de texto, lo que lo sitúa en la categoría de modelos conversacionales multimodales.

No obstante, la información publicada por el autor es mínima: no se declaran licencia, idiomas soportados, pipeline ni resultados de benchmarks. La model card se limita a indicar el método de conversión y los comandos de uso con llama-cli y llama-mtmd-cli. Todo dato no confirmado se marca explícitamente como "no disponible" a lo largo de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, variante E4B); detalles internos no disponibles |
| Parametros totales | 7.463.013.674 (según safetensors del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (mmproj), Q2_K_L, Q4_K_M |
| Idiomas soportados | no disponible (el nombre sugiere orientación al telugu, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 en su variante E4B, un transformer multimodal que combina un codificador de lenguaje con un proyector de visión (mmproj) para procesar imágenes junto a texto. El repositorio no documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se detalla si la variante E4B emplea mezcla de expertos o una arquitectura densa; el recuento de parámetros (7.460 millones) es coherente con un modelo denso de ese orden.

La única innovación técnica documentada es el proceso de conversión a GGUF mediante Unsloth, que genera las cuantizaciones Q2_K_L y Q4_K_M y conserva el proyector multimodal en BF16. El nombre "Tleugu" (probable variante de "Telugu") sugiere un ajuste orientado al idioma telugu, pero no se aporta evidencia en la model card sobre el proceso de fine-tuning ni sobre los datos utilizados.

## Capacidades

- Generación de texto conversacional en formato instruct, según la designación "it" del modelo base.
- Procesamiento de imágenes: la presencia del fichero mmproj y la etiqueta vision-language-model indican soporte multimodal entrada de imagen más texto.
- Ejecución local mediante llama.cpp, con soporte del flag --jinja para plantillas de chat.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que facilita su despliegue como servicio.
- Capacidades de tool calling y function calling: no disponible.
- Razonamiento multi-paso y comportamiento agéntico: no disponible.
- Soporte multilingüe: no disponible; el nombre sugiere telugu pero no está confirmado.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse con llama-cli en una estación de trabajo sin GPU dedicada de gama alta, usando la cuantización Q4_K_M para conversaciones multi-turno con plantilla Jinja.
- Descripción de imágenes en local: mediante llama-mtmd-cli y el proyector mmproj, se pueden generar descripciones de fotografías o capturas sin enviar datos a servicios en la nube, útil en entornos con requisitos de privacidad.
- Prototipado de aplicaciones multimodales: el formato GGUF y la compatibilidad con endpoints permiten integrar el modelo en un backend ligero para validar flujos de visión-lenguaje antes de migrar a infraestructura mayor.
- Procesamiento de documentos escaneados: combinando la entrada de imagen con el modo conversacional, el modelo puede extraer y resumir contenido de capturas o páginas digitalizadas en un pipeline local.
- Experimentación académica con modelos Gemma: investigadores que necesiten una variante cuantizada de Gemma 4 E4B para comparativas de eficiencia pueden usar los ficheros Q2_K_L y Q4_K_M sin convertir pesos manualmente.
- Evaluación de soporte para telugu: si el ajuste del modelo confirma su orientación a ese idioma, serviría para probar asistentes conversacionales en telugu con despliegue local; esta capacidad no está verificada en la documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la cuantización Q4_K_M de un modelo de 7.460 millones de parámetros requiere aproximadamente 4,5-5 GB de VRAM o memoria unificada; Q2_K_L reduce la huella a unos 3 GB, a costa de calidad. El proyector mmproj en BF16 añade una cantidad no especificada.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores para Q4_K_M con margen para contexto; A100 o H100 solo si se busca alto throughput con lotes grandes.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 6-8 GB o más para Q4_K_M, y en equipos con memoria unificada (Apple Silicon, iGPU) para Q2_K_L.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli), y por extensión cualquier frontend compatible con GGUF como Ollama o LM Studio; vLLM y TGI no se mencionan y su compatibilidad con este repo no está confirmada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tleugu-gemma (esta ficha) | 7.460 M | no disponible | no disponible | GGUF | Conversión comunitaria de Gemma 4 E4B con mmproj |
| Gemma 4 E4B oficial (Google) | ~7.500 M (E4B) | no disponible en esta ficha | licencia Gemma de Google (según publicación oficial) | safetensors | Modelo base original, sin cuantizar |
| Llama 3.1 8B Instruct | 8.030 M | 128.000 tokens | Llama 3.1 Community License | safetensors, GGUF | Alternativa textual sin visión |
| Qwen2.5-VL 7B | ~7.000 M | 32.768 tokens o más | Apache 2.0 (según variante) | safetensors, GGUF | Alternativa multimodal con licencia permisiva |

La comparación con el modelo base oficial es la más directa, aunque los datos de contexto y licencia de esta conversión no están declarados. Frente a alternativas multimodales como Qwen2.5-VL, la ventaja de esta publicación es la disponibilidad inmediata en GGUF con proyector incluido; la desventaja es la ausencia de documentación sobre licencia y rendimiento.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; debe verificarse la licencia del modelo Gemma base de Google antes de cualquier despliegue en producción.
- Idiomas no declarados: el nombre sugiere telugu, pero no hay confirmación oficial; el rendimiento en castellano u otros idiomas es incierto.
- Sin benchmarks: no hay evidencia publicada de calidad en MMLU, HumanEval u otras pruebas, lo que impide estimar su fiabilidad frente al modelo base.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la cuantización Q2_K_L puede degradar aún más la coherencia y la precisión.
- Cuantización agresiva: Q2_K_L sacrifica calidad de forma notable; para uso serio se recomienda Q4_K_M o superior.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, sin validación comunitaria de los pesos.
- Conversión comunitaria: al no ser una publicación oficial de Google, no hay garantía de que los pesos convertidos reproduzcan fielmente el comportamiento del modelo original.
- Fecha de creación futura (2026-12-13) en los metadatos: posible inconsistencia que conviene verificar antes de confiar en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ayaankranthi/Tleugu-gemma
- Unsloth (herramienta de conversión): https://github.com/unslothai/unsloth
- llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
- Familia Gemma de Google (referencia del modelo base): no disponible en la información proporcionada.
