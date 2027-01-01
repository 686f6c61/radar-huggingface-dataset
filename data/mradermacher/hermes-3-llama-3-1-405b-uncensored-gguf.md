# mradermacher/Hermes-3-Llama-3.1-405B-Uncensored-GGUF

## Resumen

Hermes-3-Llama-3.1-405B-Uncensored-GGUF es la colección de cuantizaciones GGUF estáticas publicadas por el usuario mradermacher sobre el modelo nicoboss/Hermes-3-Llama-3.1-405B-Uncensored, un ajuste fino del modelo base Llama-3.1-405B de Meta en su variante Hermes-3 y sometido a un proceso de "descensura" utilizando el dataset Guilherme34/uncensor. El modelo original resuelve el problema de disponer de un LLM de 405.000 millones de parámetros con menor rechazo en consultas legítimas que los sistemas alineados por defecto, orientado a investigación y desarrolladores que necesitan evaluar el comportamiento de modelos sin capas de rechazo agresivas.

Esta versión en concreto no introduce nuevos pesos: empaqueta los pesos del modelo base en formato GGUF con cuantizaciones de 2 a 4 bits (y superiores en la variante i1) para permitir su ejecución con llama.cpp y herramientas compatibles, algo imposible de otra forma dado el tamaño del modelo original. Es relevante porque reduce el requisito de memoria de aproximadamente 810 GB en bf16 a rangos de 149-231 GB según la cuantización, acercando un modelo de 405B a infraestructuras de servidor razonables, aunque sigue estando muy lejos de GPU de consumo.

La ficha se centra en la variante GGUF publicada, cuyo repositorio ocupa 2.755,1 GB por incluir todas las cuantizaciones. La arquitectura subyacente es un transformer denso de 405.000 millones de parámetros, con licencia llama3.1 y soporte únicamente de inglés según la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1 405B ajustado) |
| Parámetros totales | 405.000 millones (modelo base Llama-3.1-405B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Llama-3.1 soporta 128.000 tokens; no confirmado en la model card) |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M (y versiones i1 en repositorio separado) |
| Idiomas soportados | Inglés (en) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (archivos multiparte .partNofM) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 405.000 millones de parámetros basado en Llama-3.1-405B de Meta, ajustado posteriormente por nicoboss como variante "Uncensored" sobre el ecosistema Hermes-3. El ajuste se realizó con el dataset Guilherme34/uncensor, según los metadatos de la model card. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO adicionales.

Esta ficha describe la cuantización GGUF estática realizada por mradermacher, que convierte los pesos en formato Hugging Face (safetensors) a GGUF mediante herramientas de llama.cpp con `output_tensor_quantised: 1` y `quantize_version: 2`, sin modificar los pesos más allá de la cuantización. Existe además una variante con cuantizaciones ponderadas/imatrix (i1) en un repositorio separado. No se detallan innovaciones técnicas adicionales en la información proporcionada.

## Capacidades

- Generación de texto en inglés orientada a instrucciones y conversación.
- Razonamiento general y matemáticas heredados del ajuste Hermes-3 sobre Llama-3.1-405B.
- Generación de código (capacidad esperable del modelo base; no confirmada explícitamente en la model card).
- Ajuste con menor rechazo a peticiones legítimas que sistemas alineados por defecto, fruto del dataset uncensor.
- Soporte de cuantización GGUF para ejecución local con llama.cpp y servidores compatibles (endpoints_compatible según tags).
- Capacidades de tool calling y agentes: no disponibles explícitamente en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles en la información proporcionada.
- Modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y comportamiento de modelos: el ajuste uncensor permite estudiar cómo evoluciona la tasa de rechazo frente a Llama-3.1 base, usando cuantizaciones Q4_K_M en una o varias GPUs de servidor para comparar respuestas.
- Evaluación de seguridad y red-teaming interno: el modelo sirve como sujeto de pruebas para validar clasificadores y políticas internas antes de desplegar sistemas en producción, al generar respuestas que un modelo alineado bloquearía.
- Despliegue en clústeres de servidores con llama.cpp: los archivos Q2_K (149,4 GB) o Q3_K_S (175,3 GB) permiten ejecutar el modelo en nodos con decenas de GB de VRAM o en configuraciones CPU+GPU mixtas, útil en laboratorios con presupuesto limitado.
- Generación de código en pipelines internos: con cuantización Q4_K_S (230,6 GB) y servidores compatibles con API OpenAI, puede integrarse en herramientas de autocompletado o revisión de código en inglés, sempre que la licencia llama3.1 lo permita.
- Procesamiento por lotes offline de texto extenso: el modelo de 405B con 128.000 tokens de contexto del base (no confirmado en la card) permite resumir o extraer información de documentos largos en inglés, ejecutando el trabajo en servidores con GPUs de datacenter.
- Desarrollo de prototipos de asistentes conversacionales: útil para probar prompt engineering y flujos multi-turno eliminando la interferencia de filtros de rechazo, y luego trasladar los prompts a modelos más pequeños ya alineados.
- Investigación educativa sobre cuantización: el repositorio incluye múltiples niveles (Q2_K a Q4_K_M) permitiendo comparar degradación de calidad frente a tamaño de archivo en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: Q2_K ~149,4 GB; Q3_K_S ~175,3 GB; Q3_K_M ~195,5 GB; Q3_K_L ~212,9 GB; IQ4_XS ~218,7 GB; Q4_K_S ~230,6 GB; Q4_K_M de tamaño no detallado en la información proporcionada (entre Q4_K_S y Q5). La cuantización no reduce el tamaño en bytes de la KV cache, que depende del contexto y requiere VRAM adicional.
- GPUs recomendadas: clústeres de GPUs de datacenter tipo A100 80GB (mínimo 2 para Q2_K, 3-4 para Q4_K_S), H100 80GB (2-3 GPUs según cuantización). No es viable con RTX 4090 individual (24 GB).
- GPU de consumo: no cabe en ninguna GPU de consumo actual (24 GB o menos); solo sería posible con descarga a memoria de sistema extremadamente lenta, no recomendado.
- Opciones de despliegue: llama.cpp con soporte de archivos multiparte (concatenar los part1ofN...partNofN), servidores compatibles con la API OpenAI etiquetados como endpoints_compatible, herramientas derivadas de llama.cpp (llama-server). vLLM, Ollama y TGI no están listados en la información proporcionada para esta cuantización GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerá del número de GPUs, la cuantización elegida y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantizaciones | Licencia | Formato |
|---|---|---|---|---|---|
| mradermacher/Hermes-3-Llama-3.1-405B-Uncensored-GGUF | 405B | no disponible (base 128K) | Q2_K a Q4_K_M | llama3.1 | GGUF |
| nicoboss/Hermes-3-Llama-3.1-405B-Uncensored | 405B | no disponible (base 128K) | pesos originales | llama3.1 | safetensors (modelo base en HF) |
| mradermacher/Hermes-3-Llama-3.1-405B-Uncensored-i1-GGUF | 405B | no disponible (base 128K) | cuantizaciones imatrix/ponderadas | llama3.1 | GGUF |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El ajuste "Uncensored" reduce rechazos, lo que aumenta el riesgo de generar contenido sensible; no debe desplegarse en aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni benchmarks; se asume el comportamiento típico de un modelo de 405B, con posibles errores en datos poco frecuentes y en inglés técnico.
- Solo inglés según la model card: el rendimiento en castellano no está validado y será inferior.
- La cuantización Q2_K y Q3_K_M (marcada como "lower quality") degradan sustancialmente la calidad; para aplicaciones serias se recomienda Q4_K_S o la variante i1.
- Licencia llama3.1: incluye la licencia comunitaria de Llama 3.1 de Meta, con restricciones de uso comercial (umbral de 700 millones de usuarios mensuales, atribución y aviso de licencia); es imprescindible revisar los términos antes de uso comercial.
- Los archivos son multiparte (hasta 5 partes según cuantización), lo que exige concatenarlos correctamente antes de usar con llama.cpp.
- Repositorio de 2.755,1 GB: el almacenamiento y el ancho de banda de descarga son una barrera importante.
- Contexto máximo, tool calling y capacidades de agentes no confirmados en la información disponible para esta versión cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/Hermes-3-Llama-3.1-405B-Uncensored-GGUF
- Página de resumen y descargas (vía hf.tst.eu): https://hf.tst.eu/model#Hermes-3-Llama-3.1-405B-Uncensored-GGUF
- Versión i1 (imatrix/ponderadas): https://huggingface.co/mradermacher/Hermes-3-Llama-3.1-405B-Uncensored-i1-GGUF
- Modelo base finetuneado: https://huggingface.co/nicoboss/Hermes-3-Llama-3.1-405B-Uncensored
- Dataset de uncensoring: https://huggingface.co/datasets/Guilherme34/uncensor
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
