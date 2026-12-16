# bas1212/Huihui-Qwen4-35B-A3B-abliterated

## Resumen

Huihui-Qwen4-35B-A3B-abliterated es una variante "abliterada" (sin mecanismos de rechazo) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario bas1212 en el Hub de Hugging Face. El modelo base es un Mixture-of-Experts (MoE) de Qwen con 35.000 millones de parametros nominales y 3.000 millones activos por token, segun se deduce de la nomenclatura "35B-A3B" y del tag `qwen4_moe`. El pipeline declarado es `image-text-to-text`, lo que indica que el modelo base acepta tanto texto como imagenes como entrada.

La modificacion principal respecto al modelo original es la "abliteration": una tecnica de edicion de pesos que elimina o atenua las direcciones de activacion asociadas al rechazo de peticiones, de modo que el modelo responde a solicitudes que el modelo original rechazaria. Segun la model card, esta implementacion concreta es una prueba de concepto que no emplea TransformerLens y aplica la ablacion unicamente a las capas 3 a 31 (indexadas desde 0). El repositorio incluye tambien un directorio `abliterated-patch-all` con ficheros de parche para aplicar la ablacion manualmente sobre las capas 0 a 39 del modelo base.

Es relevante ahora porque el modelo base pertenece a la generacion Qwen4, una familia reciente de modelos MoE con capacidad multimodal, y esta variante ofrece una alternativa sin filtros para casos de investigacion sobre seguridad, evaluacion de robustez o aplicaciones donde los rechazos del modelo original resultan excesivamente conservadores. La licencia Apache 2.0 heredada del modelo base permite uso comercial, aunque con las salvedades que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (tag `qwen4_moe`) |
| Parametros totales | 56.823.261.843 (metadatos del Hub; el nombre del modelo indica 35B nominales) |
| Parametros activos | 3.000 millones (segun nomenclatura A3B; no confirmado en metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la ficha; el modelo se distribuye en safetensors y existe una version Ollama (`huihui_ai/Qwen4-abliterated`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); parches safetensors en `abliterated-patch-all` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B original: un transformer Mixture-of-Experts con 35.000 millones de parametros nominales y 3.000 millones activos por token, segun la nomenclatura del identificador. El pipeline `image-text-to-text` indica soporte multimodal (entrada de imagen y texto), aunque la model card no detalla la arquitectura del componente de vision. Los metadatos del Hub reportan 56.823.261.843 parametros de pesos completos, cifra coherente con un modelo MoE de 35B mas los componentes adicionales (posiblemente el encoder de vision y embeddings).

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La unica modificacion respecto al base es la abliteracion: se identifican direcciones en el espacio de activaciones responsables del comportamiento de rechazo y se proyectan fuera de los pesos de las capas 3 a 31 (0-indexadas). La model card indica que la ablacion es "cruda" y de prueba de concepto, y que no se usa TransformerLens. El directorio `abliterated-patch-all` contiene parches para las capas 0 a 39 que permiten al usuario ajustar la intensidad de la ablacion manualmente. No se documenta el metodo exacto de calculo de las direcciones de rechazo ni el dataset de calibracion empleado.

## Capacidades

- Generacion de texto conversacional en ingles y, presumiblemente, en otros idiomas del modelo base (no confirmado en la ficha).
- Capacidad multimodal de entrada imagen-texto, heredada del pipeline `image-text-to-text` del modelo base.
- Razonamiento y generacion de codigo y matematicas, presumiblemente heredados del Qwen4 original (no documentado en la ficha).
- Soporte de tool calling y function calling: no disponible en la ficha; depende de si el modelo base lo soporta.
- Soporte de agentes y razonamiento multi-paso: no disponible en la ficha.
- Modo de razonamiento con etiquetas think: el codigo de ejemplo de la model card rastrea tokens de razonamiento y detecta el cierre de las etiquetas think, lo que sugiere que el modelo base emplea un modo de pensamiento explicito.
- Comportamiento sin rechazos: la abliteracion elimina o atenua el rechazo a peticiones que el modelo original declinaria.
- Capacidades de audio: no disponible.

## Casos de uso

- Investigacion en seguridad de LLM: evaluar como la abliteracion afecta a la tasa de rechazos, la calidad de las respuestas y la tendencia a generar contenido danino, comparando con el modelo base Qwen4-35B-A3B en condiciones controladas.
- Red teaming y evaluacion de robustez: usar la variante sin filtros como modelo adversario para probar clasificadores de contenido y sistemas de moderacion en pipelines de produccion.
- Generacion de codigo en entornos de desarrollo: el modelo puede integrarse en asistentes de programacion donde los rechazos del modelo original interrumpen tareas legitimas (por ejemplo, explicar vulnerabilidades o generar pruebas de penetracion), siempre que se añada moderacion propia.
- Analisis de contenido sensible para investigacion academica: procesar corpus con lenguaje sobrerrepresentado en datasets de estudio (discurso de odio, contenido medico explicito) sin que el modelo se niegue a analizarlos.
- Atencion al cliente en sectores regulados: gestionar conversaciones multi-turno sobre temas delicados (salud, legal, financiero) donde un exceso de rechazos degrada la experiencia, con la ventana de contexto del modelo base (longitud no disponible en la ficha).
- Generacion creativa sin restricciones: escritura de ficcion con tematicas adultas o violentas donde el modelo original aplica filtros, con la salvedad de que el contenido generado es responsabilidad del operador.
- Despliegue local via Ollama: la model card referencia `ollama run huihui_ai/Qwen4-abliterated`, lo que permite ejecutar el modelo en estaciones de trabajo con GPU consumer para prototipado rapido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 114 GB solo para pesos (56.823.261.843 parametros x 2 bytes), mas overhead de activaciones y KV cache. No cabe en una GPU consumer.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 57 GB; requiere multiples GPU o una GPU de datacenter con 80 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 28-30 GB; cabe en una RTX 4090 (24 GB) solo con cuantizacion agresiva o descarga parcial a CPU, y comodamente en una A6000 (48 GB) o A100 40 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200, o configuraciones multi-GPU (2x RTX 4090 con tensor parallelism). Para cuantizacion 4 bits, una RTX 4090 o RTX 5090 con offload parcial.
- Opciones de despliegue: transformers (con `device_map="auto"` y `trust_remote_code=True`, segun el ejemplo de la model card), Ollama (`huihui_ai/Qwen4-abliterated`), y presumiblemente vLLM y TGI si el modelo base los soporta (no confirmado en la ficha).
- Latencia y throughput estimados: no disponibles. La model card incluye codigo de medicion de latencia del primer token y tokens por segundo, pero no publica resultados.
- El repo ocupa 136,5 GB, lo que incluye pesos en multiples formatos y los parches de ablacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated | 56,8B totales / ~3B activos | no disponible | Si (image-text-to-text) | Apache 2.0 | Variante abliterada, capas 3-31 |
| Qwen/Qwen4-35B-A3B | ~35B nominales / 3B activos | no disponible | Si | Apache 2.0 | Modelo base con filtros de seguridad |
| Otras variantes abliteradas de huihui-ai (p. ej. de Qwen3) | variable | variable | variable | Apache 2.0 | Misma tecnica, generacion anterior |
| DeepSeek-V3 (MoE comparable) | 671B totales / 37B activos | 128K (segun documentacion publica) | No | MIT | Mucho mayor, no directamente comparable |

La comparativa se limita al modelo base y a variantes de la misma familia, ya que no hay datos de rendimiento publicados para esta ficha que permitan comparar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- La abliteracion es una tecnica cruda y de prueba de concepto: puede degradar la coherencia, la calidad de las respuestas y la adherencia a instrucciones respecto al modelo base.
- Riesgo elevado de generar contenido danino, ilegal o eticamente problematico: el modelo no aplica rechazos, por lo que el operador debe implementar su propia moderacion en produccion.
- La ablacion solo cubre las capas 3-31 (0-indexadas); el comportamiento en capas no ablacionadas puede seguir mostrando rechazos parciales o comportamientos inconsistentes.
- Sesgos conocidos: no disponibles en la ficha; presumiblemente hereda los sesgos del modelo base Qwen4-35B-A3B.
- Riesgo de alucinacion: no cuantificado; la abliteracion puede aumentar la propension a afirmar cosas incorrectas con confianza.
- Longitud de contexto e idiomas soportados no documentados en la ficha; hay que consultar la model card del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el operador asume la responsabilidad legal del contenido generado. El modelo base puede tener terminos adicionales de Qwen que conviene revisar.
- El autor del repo (bas1212) no es huihui-ai; la model card referencia el repositorio original de huihui-ai, por lo que conviene verificar la procedencia y reproducibilidad de los pesos.
- El directorio `abliterated-patch-all` no es cargable directamente: contiene parches que deben aplicarse sobre el modelo base.
- El codigo de ejemplo de la model card esta truncado y contiene un literal de etiqueta de cierre de razonamiento; no debe copiarse tal cual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bas1212/Huihui-Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio original de huihui-ai (referenciado en la model card): https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- README de parches safetensors: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated/blob/main/abliterated-patch-all/README-safetensors-patch.md
- Directorio de parches: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated/tree/main/abliterated-patch-all
- Herramienta de abliteracion: https://github.com/Sumandora/remove-refusals-with-transformers
- Version Ollama: https://ollama.com/huihui_ai/Qwen4-abliterated
- Repositorio Ollama: https://github.com/ollama/ollama/releases
