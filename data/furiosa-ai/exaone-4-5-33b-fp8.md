# furiosa-ai/EXAONE-4.5-33B-FP8

## Resumen

EXAONE-4.5-33B-FP8 es la variante cuantizada en FP8 del modelo denso vision-language de 33.000 millones de parámetros de LG AI Research, empaquetada por FuriosaAI para su acelerador RNGD mediante la librería Furiosa-LLM. El modelo integra un codificador visual dedicado con la arquitectura de lenguaje EXAONE 4 para procesar entradas de imagen y texto y generar texto, e incluye razonamiento híbrido (activado por defecto y desactivable por petición) y llamada nativa a herramientas (function calling).

La relevancia de esta ficha concreta radica en que no es solo el modelo upstream de LG AI Research, sino un *Furiosa Executable Bundle* (FXB) que permite ejecutar el modelo en hardware FuriosaAI RNGD con paralelismo tensorial de 32 PEs (cuatro tarjetas RNGD, 8 PEs por tarjeta). El mismo modelo puede ejecutarse en otros frameworks como vLLM, SGLang o Transformers usando la model card upstream.

La cuantización FP8 es estática por canal en pesos lineales seleccionados y dinámica por token en activaciones en tiempo de ejecución, sin calibración offline. El codificador visual, las proyecciones de atención, la LM head y las proyecciones de atención MTP quedan excluidos de la cuantización FP8, y la caché KV permanece en 16 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EXAONE 4.5 densa vision-language (`Exaone4_5_ForConditionalGeneration`) |
| Parámetros totales | 34.350.097.664 (según metadatos del Hub) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP8 estática por canal en pesos lineales seleccionados y dinámica por token en activaciones; caché KV en 16 bits |
| Idiomas soportados | en, ko, es, de, ja, vi |
| Licencia | EXAONE AI Model License (`license: other`) |
| Formato de pesos | safetensors (formato `compressed-tensors`), más bundle ejecutable FXB para FuriosaAI RNGD |
| Entrada / salida | Imagen + texto / texto |
| Librería | furiosa-llm |
| Hardware soportado (bundle) | FuriosaAI RNGD |
| Tamaño del repositorio | 84,6 GB |
| Modelo base | LGAI-EXAONE/EXAONE-4.5-33B-FP8 |

## Arquitectura y entrenamiento

EXAONE-4.5-33B-FP8 es un modelo denso de tipo vision-language que combina un codificador visual dedicado con la arquitectura de lenguaje EXAONE 4, bajo la clase `Exaone4_5_ForConditionalGeneration`. Acepta mensajes multimodales al estilo OpenAI con partes `image_url` junto a texto, y produce únicamente texto. La cuantización FP8 del build upstream aplica cuantización estática por canal a pesos lineales seleccionados y cuantización dinámica por token a las activaciones en tiempo de ejecución, sin calibración offline de activaciones; quedan excluidos de FP8 el codificador visual, las proyecciones de atención, la LM head y las proyecciones de atención MTP. La caché KV se mantiene en 16 bits.

El modelo es híbrido en cuanto a razonamiento: el modo de pensamiento está activado por defecto y puede desactivarse por petición mediante `enable_thinking: false`. En Furiosa-LLM, la cadena de pensamiento se separa de la respuesta final con el parser de razonamiento `qwen3`, y la llamada a herramientas se gestiona con el parser `hermes`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la información proporcionada no los incluye. Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa imágenes y texto conjuntamente y genera respuestas textuales.
- Razonamiento híbrido: modo de pensamiento activado por defecto, desactivable por petición con `enable_thinking: false`; la cadena de pensamiento se expone en el campo `reasoning` de la respuesta (convención ampliamente adoptada, no parte de la especificación OpenAI).
- Llamada a herramientas (function calling) nativa, gestionada en Furiosa-LLM mediante el parser `hermes`.
- Soporte de agentes y razonamiento multi-paso a través del modo de pensamiento y del tool calling.
- Capacidades multilingües en seis idiomas: inglés, coreano, español, alemán, japonés y vietnamita.
- Entrada de imágenes mediante `image_url` con URL remota `http://`/`https://`, URL base64 inline `data:` o ruta local `file://` (esta última requiere el flag `--allowed-local-media-path`).
- API compatible con OpenAI en el servidor de Furiosa-LLM, con streaming y campo `reasoning` separado del contenido final.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas, fotos de productos o documentos escaneados, combinando comprensión de imagen con generación de texto en seis idiomas.
- Automatización de soporte técnico con imágenes: interpretación de capturas de error, diagramas o fotografías de equipos para diagnosticar incidencias y proponer pasos de resolución, con tool calling para consultar sistemas internos.
- Generación y revisión de código asistida por capturas: a partir de una imagen de un mensaje de error o de un fragmento de código, el modelo razona sobre la causa y propone correcciones, integrándose en pipelines de desarrollo mediante la API compatible con OpenAI.
- Procesamiento documental con razonamiento: extracción y análisis de información de documentos escaneados o fotografías, con la cadena de pensamiento separada para auditar el razonamiento antes de aceptar la respuesta final.
- Agentes multimodales con herramientas: combinación de razonamiento híbrido y function calling para construir agentes que consulten APIs, realicen cálculos y respondan con base en evidencia visual.
- Despliegue en infraestructura FuriosaAI RNGD: ejecución del bundle FXB en cuatro tarjetas RNGD con paralelismo tensorial de 32 PEs para servir el modelo en producción con el servidor de Furiosa-LLM.
- Asistentes multilingües para mercados europeos y asiáticos: cobertura simultánea de español, alemán, inglés, coreano, japonés y vietnamita en una única instancia del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El bundle FXB está diseñado para FuriosaAI RNGD: paralelismo tensorial de 32 PEs, que se mapea a cuatro tarjetas RNGD (8 PEs por tarjeta).
- El modelo upstream (LGAI-EXAONE/EXAONE-4.5-33B-FP8) puede ejecutarse en otros frameworks como vLLM, SGLang y Transformers, aunque la información disponible no detalla requisitos de VRAM para esas configuraciones.
- Tamaño del repositorio: 84,6 GB, lo que da una cota inferior del almacenamiento necesario para los pesos en disco.
- No se dispone de estimaciones de VRAM para GPU convencionales (A100, H100, RTX 4090) ni de confirmación de que el modelo quepa en GPU de consumo.
- Opciones de despliegue documentadas: Furiosa-LLM (`furiosa-llm serve`) sobre RNGD; vLLM, SGLang y Transformers según la model card upstream.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EXAONE-4.5-33B-FP8 (FuriosaAI) | 34.350.097.664 | No disponible | EXAONE AI Model License | Hugging Face, bundle FXB para RNGD |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La licencia EXAONE AI Model License es de tipo `other`; es necesario revisar sus términos antes de cualquier uso comercial, ya que puede imponer restricciones específicas.
- El bundle FXB está orientado a hardware FuriosaAI RNGD; para GPU convencionales debe usarse el modelo upstream con vLLM, SGLang o Transformers.
- El modo de razonamiento está activado por defecto, lo que incrementa el consumo de tokens y la latencia; debe desactivarse explícitamente con `enable_thinking: false` cuando no se necesite.
- El campo `reasoning` no forma parte de la especificación OpenAI y solo aparece en respuestas con contenido de razonamiento; acceder a él en otros casos provoca `AttributeError`.
- La cuantización FP8 excluye el codificador visual, las proyecciones de atención, la LM head y las proyecciones de atención MTP, por lo que el ahorro de memoria no es uniforme en todo el modelo.
- No se dispone de información sobre sesgos conocidos, tasas de alucinación ni longitud máxima de contexto.
- El soporte de idiomas se limita a en, ko, es, de, ja y vi; el rendimiento en otros idiomas no está documentado.
- El uso de rutas locales `file://` para imágenes requiere el flag `--allowed-local-media-path`, lo que implica una configuración adicional y consideraciones de seguridad en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/furiosa-ai/EXAONE-4.5-33B-FP8
- Modelo upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-4.5-33B-FP8
- Licencia: https://huggingface.co/LGAI-EXAONE/EXAONE-4.5-33B-FP8/blob/main/LICENSE
- Documentación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Guía de instalación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- FuriosaAI: https://furiosa.ai
- Repositorio EXAONE-4.5 en GitHub: https://github.com/LG-AI-EXAONE/EXAONE-4.5
