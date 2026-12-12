# mradermacher/Armstral-3B-GGUF

## Resumen

Armstral-3B es un modelo de lenguaje conversacional de aproximadamente 3.429 millones de parametros (3,4B), publicado originalmente por el usuario `styal` en Hugging Face y distribuido en formato GGUF por `mradermacher` bajo el identificador `mradermacher/Armstral-3B-GGUF`. El repositorio que se documenta aqui no contiene los pesos originales, sino una coleccion de cuantizaciones estaticas generadas a partir del modelo base, lo que permite su ejecucion en hardware de consumo mediante llama.cpp y herramientas compatibles.

La relevancia de esta ficha es fundamentalmente practica: se trata de un artefacto de cuantizacion orientado a despliegue local. El modelo base del que deriva no cuenta con model card detallada en la informacion disponible, por lo que aspectos como la composicion del dataset de entrenamiento, el regimen de alineacion o los idiomas soportados no pueden confirmarse. Se sabe, por los metadatos del repositorio, que el modelo tiene 3.429.006.336 parametros reales en safetensors y que el pipeline declarado es conversacional.

El repositorio ocupa 32,5 GB e incluye un conjunto amplio de cuantizaciones que van desde Q2_K hasta Q8_0, ademas de F16 e IQ4_XS. El nombre "Armstral" sugiere una posible relacion con la familia Mistral/Ministral, pero esta vinculacion no esta confirmada en la informacion proporcionada. No se dispone de datos sobre licencia, idiomas ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer decoder-only, no confirmado) |
| Parametros totales | 3.429.006.336 (3,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repositorio de cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base `styal/Armstral-3B`. Por el tamano (3,4B parametros) y el nombre, podria tratarse de un transformer decoder-only de la familia Mistral o de un fine-tune derivado, pero no hay confirmacion en la informacion proporcionada. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares.

Lo unico verificable es el proceso de cuantizacion: el repositorio de `mradermacher` contiene cuantizaciones estaticas generadas con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que indica una conversion desde pesos Hugging Face a GGUF mediante la herramienta de cuantizacion de llama.cpp. La ausencia de `vocab_type` y de `skip_mmproj` sugiere que no se ha modificado el vocabulario ni se ha omitido un proyector multimodal, aunque no se puede confirmar que el modelo base no sea multimodal.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es `conversational`, lo que indica un modelo ajustado para dialogos multi-turno.
- Razonamiento y generacion de texto general: capacidades esperables en un modelo de 3,4B, sin datos especificos publicados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse a traves de infraestructura compatible con la API de Hugging Face.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse con llama.cpp u Ollama en un equipo de sobremesa para mantener conversaciones multi-turno sin conexion, gracias a sus cuantizaciones Q4_K_M y Q5_K_M que reducen el peso a un rango manejable en GPU de consumo.
- Prototipado rapido de chatbots: al ser un modelo de 3,4B con cuantizaciones ligeras (Q2_K, Q3_K_S), permite iterar sobre prompts y flujos conversacionales en portatiles sin GPU dedicada, antes de migrar a un modelo mayor.
- Pruebas de integracion en pipelines de inferencia: el tag `endpoints_compatible` facilita conectar el modelo a servidores compatibles con la API de Hugging Face para validar integraciones de backend.
- Educacion e investigacion: un modelo pequeno y cuantizado es adecuado para estudiar el comportamiento de modelos conversacionales, medir latencia y consumo de memoria, o comparar el efecto de distintas cuantizaciones sobre la calidad de las respuestas.
- Generacion de texto en entornos con recursos limitados: en dispositivos con poca VRAM o incluso en CPU, las cuantizaciones Q3 y Q4 permiten ejecutar el modelo con throughput aceptable para tareas de generacion no interactiva.
- Base para fine-tuning o experimentacion: al disponer de pesos en safetensors en el modelo original, puede servir como punto de partida para ajustes especificos, aunque la falta de licencia clara obliga a verificar los terminos antes de usarlo comercialmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB para Q2_K, 2,5 GB para Q3_K_M, 3 GB para Q4_K_M, 3,5 GB para Q5_K_M, 4 GB para Q6_K y 4,5 GB para Q8_0 (estimaciones basadas en 3,4B parametros; no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor velocidad; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6 GB o mas para cuantizaciones Q4_K_M y superiores; las cuantizaciones Q2/Q3 pueden ejecutarse en GPU de 4 GB o en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de Hugging Face (`endpoints_compatible`), y potencialmente vLLM o TGI si se convierten los pesos, aunque no se documenta soporte explicito.
- Latencia y throughput estimados: no disponibles; dependeran del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparacion rigurosa con alternativas de la misma categoria (por ejemplo, otros modelos conversacionales de 3-4B). Se recomienda consultar la model card original de `styal/Armstral-3B` para obtener datos comparativos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al no documentarse el dataset de entrenamiento, no se pueden evaluar sesgos especificos.
- Riesgo de alucinacion: inherente a los modelos de 3,4B; la falta de benchmarks impide cuantificarlo.
- Limitaciones de contexto o idioma: se desconoce la longitud de contexto y los idiomas soportados; no se debe asumir soporte multilingue sin verificar.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada; es imprescindible consultar el repositorio original antes de cualquier uso comercial.
- Caveat de produccion: este repositorio contiene solo cuantizaciones GGUF generadas por un tercero; para uso en produccion conviene validar la calidad frente al modelo base en safetensors y verificar la procedencia y los terminos del modelo original.
- Fecha de creacion: el repositorio figura creado en 2026-12-12, lo que puede indicar una fecha futura o un error de metadatos; conviene contrastarlo con la fuente original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Armstral-3B-GGUF
- Modelo base: https://huggingface.co/styal/Armstral-3B
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
- Repositorio de peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- GitHub del autor: https://github.com/mradermacher
