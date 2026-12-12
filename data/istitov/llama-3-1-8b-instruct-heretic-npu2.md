# istitov/Llama-3.1-8B-Instruct-heretic-NPU2

## Resumen

Llama-3.1-8B-Instruct-heretic-NPU2 es una conversión comunitaria no oficial del modelo Llama-3.1-8B-Instruct de Meta, modificado previamente por p-e-w mediante la técnica Heretic (abliteration) para reducir sus rechazos, y empaquetado en formato Q4NX para su ejecución en las NPU AMD XDNA 2. El autor de esta conversión es el usuario de Hugging Face istitov, que no tiene relación con Meta, AMD ni el proyecto FastFlowLM. El modelo base subyacente es un transformer decoder-only de 8.000 millones de parámetros con una ventana de contexto nativa de 128.000 tokens en Llama 3.1, aunque en esta conversión se ha probado con 16.384 tokens.

La relevancia de este modelo es doble. Por un lado, permite ejecutar un modelo de 8B en la NPU integrada de los procesadores AMD Ryzen AI 300 (y posteriores) sin necesidad de GPU dedicada ni de servicios en la nube, usando el runtime FastFlowLM. Por otro, incorpora la modificación Heretic, que suprime parte de los rechazos del modelo original editando los pesos sin reentrenamiento, lo que lo hace útil para tareas legítimas en las que el modelo estándar declina en exceso (seguridad, medicina, derecho o ficción), a costa de eliminar también salvaguardas justificadas.

El repositorio ocupa 5,7 GB y se distribuye bajo licencia Llama 3.1. No es un GGUF y no carga en Transformers, llama.cpp ni Ollama: solo funciona a través de FastFlowLM en NPUs XDNA 2. En la información disponible no se especifican los idiomas soportados ni se conservan cifras de benchmarks o de tasa de rechazos del build original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos modificados con abliteration (Heretic) y cuantizados a Q4NX |
| Parametros totales | 8.000 millones (aproximado, segun Llama 3.1 8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens probados (valor por defecto del registro de FastFlowLM); contexto nativo de Llama 3.1: 128.000 tokens |
| Tipos de cuantizacion | Q4NX (formato propietario de FastFlowLM para NPU); origen: GGUF BF16 de bartowski |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.1 (Llama 3.1 Community License) |
| Formato de pesos | Q4NX (no compatible con safetensors, GGUF ni otros formatos estandar) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct: un transformer decoder-only denso con atención por grupos (GQA), activación SwiGLU y normalización RMSNorm, entrenado originalmente por Meta sobre aproximadamente 15 billones de tokens y alineado con RLHF y DPO. Sobre esos pesos, p-e-w aplicó la técnica Heretic, que edita directamente los pesos para suprimir la dirección de rechazo sin reentrenamiento; esta conversión no entrena nada, solo cuantiza y reempaqueta el GGUF BF16 de bartowski en formato Q4NX.

La innovación técnica de este repositorio no está en el modelo sino en el despliegue: el formato Q4NX y el runtime FastFlowLM permiten ejecutar el modelo en la NPU AMD XDNA 2 con kernels OpenFlowLM abiertos, algo que ningún otro runtime soporta para estos pesos. La conversión declara como base meta-llama/Llama-3.1-8B-Instruct con relación "finetune" porque el repositorio original de p-e-w ya no es público y el GGUF de bartowski no declara base propia; los pesos son un Llama 3.1 modificado, no una cuantización simple del modelo de Meta.

## Capacidades

- Generación de texto conversacional en formato Instruct, con la plantilla y el tokenizador estándar de Llama 3.1 copiados sin cambios.
- Razonamiento general y respuesta a instrucciones, heredados del modelo base de Meta.
- Generación de código y matemáticas a nivel de un modelo de 8B, según las capacidades del Llama 3.1 original.
- Reducción de rechazos: el modelo declina con menos frecuencia que el Instruct estándar, incluido en peticiones legítimas que el original confunde con dañinas.
- Capacidades multilingües: no disponibles en la información proporcionada (el modelo base soporta varios idiomas, pero esta conversión no documenta ninguno).
- Soporte de tool calling y function calling: no documentado en esta conversión; debe consultarse la model card de Meta para el modelo base.
- Modo thinking, visión o audio: no disponibles.
- Ejecución local en NPU AMD XDNA 2 mediante FastFlowLM, con controles de runtime propios.

## Casos de uso

- Asistencia en ciberseguridad: análisis de vulnerabilidades, redacción de pruebas de penetración y explicación de exploits en entornos autorizados, donde el modelo estándar suele rechazar peticiones legítimas por su parecido con contenido dañino.
- Documentación médica y legal: resumen de historiales, borradores de informes y consultas técnicas en dominios regulados en los que el Instruct original tiende a ser excesivamente cauteloso.
- Escritura de ficción: narrativa con violencia, temas oscuros o diálogos crudos que otros modelos declinan escribir, gracias a la supresión de rechazos.
- Asistente local en portátiles Ryzen AI: inferencia en la NPU sin GPU dedicada ni nube, adecuado para entornos con requisitos de privacidad o sin conectividad.
- Prototipado de aplicaciones de chat en NPU: uso de `flm serve` para exponer el modelo como servicio compatible con clientes OpenAI y validar flujos conversacionales antes de pasar a producción.
- Investigación sobre alineación y seguridad: estudio empírico de cómo la abliteration afecta al comportamiento de rechazo y a la calidad de las respuestas en un modelo de 8B.
- Generación de contenido para pruebas de moderación: creación de material que alimente clasificadores de toxicidad y sistemas de filtrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las cifras de rechazos del build original no se conservan porque el repositorio de p-e-w ya no es público, y que la cuantización puede alterarlas en cualquier dirección. Los únicos datos de rendimiento documentados son de inferencia:

| Metrica | Valor |
|---|---|
| Velocidad de decodificacion | ~11,3 tokens/s (modelo original en el mismo runtime: 12,0 tokens/s) |
| Hardware de prueba | Ryzen AI 9 HX 370 |
| Contexto probado | 16.384 tokens |
| Runtime | FastFlowLM 1.0.12 (probado); 1.0.15 o superior recomendado |

## Requisitos de hardware

- NPU AMD XDNA 2 obligatoria: procesadores Ryzen AI 300 series y posteriores. No funciona en GPU, CPU ni NPU de otras marcas.
- VRAM: no aplica; el modelo se ejecuta en la NPU. El repositorio ocupa 5,7 GB en disco y el runtime reserva memoria del sistema para el modelo y el contexto.
- GPU: no se usa ninguna; no hay soporte para A100, H100 ni RTX 4090.
- Consumer: sí, en portátiles y equipos de sobremesa con Ryzen AI 300 o superior.
- Despliegue: exclusivamente FastFlowLM 1.0.15 o superior (o versiones anteriores con la herramienta flm-add), en Linux; Windows no fue probado. No carga en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 11,3 tokens/s de decodificación en un Ryzen AI 9 HX 370, un 6 % por debajo del modelo original en el mismo runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-heretic-NPU2 (este) | 8B | 16.384 probados | Q4NX / FastFlowLM en NPU XDNA 2 | Llama 3.1 | Sin rechazos parciales; solo NPU AMD |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128.000 | safetensors, GGUF / Transformers, vLLM, llama.cpp | Llama 3.1 | Modelo de referencia, con rechazos estándar |
| p-e-w/Llama-3.1-8B-Instruct-heretic | 8B | 128.000 | safetensors, GGUF | Llama 3.1 | Fuente de la modificación; repositorio ya no público |
| bartowski/Llama-3.1-8B-Instruct-heretic-GGUF | 8B | 128.000 | GGUF / llama.cpp, Ollama | Llama 3.1 | Conversión GGUF del mismo modelo Heretic, para CPU y GPU |

## Limitaciones y advertencias

- El modelo puede producir contenido dañino, ofensivo o falso que otros modelos declinan generar; el despliegue necesita su propia capa de seguridad y moderación.
- Los rechazos están reducidos, no eliminados, y la abliteration no distingue un rechazo innecesario de uno justificado.
- El efecto de la modificación sobre la calidad general y las capacidades del modelo es desconocido; no hay cifras publicadas.
- La cuantización Q4NX puede alterar la tasa de rechazos respecto al build original, en cualquier dirección.
- Solo funciona en NPU AMD XDNA 2 con FastFlowLM en Linux; no es portable a otros runtimes ni a Windows (no probado).
- El contexto probado es de 16.384 tokens, muy por debajo del contexto nativo de 128.000 de Llama 3.1.
- La licencia Llama 3.1 impone restricciones de uso comercial y la Acceptable Use Policy de Meta sigue aplicándose pese a la modificación de los pesos.
- Es una conversión comunitaria no oficial, sin aval de Meta, AMD ni FastFlowLM, y sin garantías de mantenimiento.
- No se documentan idiomas soportados ni sesgos específicos de esta conversión; deben asumirse los del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/istitov/Llama-3.1-8B-Instruct-heretic-NPU2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- FastFlowLM (runtime): https://github.com/ROCm/FastFlowLM
- Herramienta flm-add: https://pypi.org/project/flm-add/
- Colección de conversiones Heretic para NPU2: https://huggingface.co/collections/istitov/fastflowlm-npu2-heretic-conversions-6af22b7bf264c137a0b92875
- Licencia Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/blob/main/LICENSE
