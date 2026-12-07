# 3MPER0RR/Qwen4-35B-A3B-3MPER0RR-Abliterated-BF16-GGUF

## Resumen

Qwen4-35B-A3B-3MPER0RR-Abliterated-BF16-GGUF es una conversion a formato GGUF en precision BF16 de un modelo de lenguaje de tipo mezcla de expertos (MoE) de la familia Qwen4, publicada por el usuario 3MPER0RR. El checkpoint de origen es OpenUncensored/Qwen4-35B-A3B-Uncensored, a su vez derivado del modelo original Qwen/Qwen4-35B-A3B. El autor declara que el modelo hereda la condicion de "abliterated" (eliminacion de mecanismos de rechazo) del checkpoint intermedio y que la conversion se ha realizado con llama.cpp, sin cuantizacion adicional, manteniendo los pesos en BF16.

El modelo emplea la arquitectura Qwen4 MoE (clase `Qwen4MoeForConditionalGeneration`, tipo `qwen4_moe`), con 40 capas de transformer y 256 expertos de los cuales se activan 8 por token. Los metadatos del repositorio indican una longitud de contexto de 1.048.576 tokens. El dato de parametros totales presente en safetensors es de 55.518.065.792, aunque el nombre del modelo hace referencia a 35B-A3B, lo que sugiere una discrepancia entre la nomenclatura comercial y el recuento real de parametros.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo MoE de gran contexto en llama.cpp sin necesidad de cuantizacion, con el coste de almacenamiento y memoria que ello implica (el repositorio ocupa 111,1 GB); por otro, al tratarse de una variante "abliterated" sin datos de benchmarks ni idiomas declarados, su evaluacion en produccion exige cautela. El modelo se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (`qwen4_moe`, clase `Qwen4MoeForConditionalGeneration`) |
| Parametros totales | 55.518.065.792 (segun safetensors); la nomenclatura indica 35B |
| Parametros activos | 8 expertos por token de 256 totales (parametros activos exactos no disponibles) |
| Longitud de contexto | 1.048.576 tokens (metadatos) |
| Tipos de cuantizacion | BF16 sin cuantizacion (conversion con `--outtype bf16`); no se ofrecen otros niveles en este repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (contenedor), tensores en BF16 |
| Capas de transformer | 40 |
| Expertos totales | 256 |
| Cabeza MTP | no incluida |
| Marco de inferencia | llama.cpp |
| Tamano del repositorio | 111,1 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo mezcla de expertos con 40 capas y 256 expertos, de los que se activan 8 por token. Esta configuracion reduce el coste computacional por token en comparacion con un modelo denso de parametros totales equivalentes, aunque el peso completo debe residir en memoria durante la inferencia. El modelo declara una ventana de contexto de 1.048.576 tokens en los metadatos, lo que lo situa en la gama de contexto largo. No se incluye cabeza MTP (multi-token prediction) en esta conversion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento en el modelo original Qwen/Qwen4-35B-A3B. El checkpoint intermedio OpenUncensored/Qwen4-35B-A3B-Uncensored declara la condicion de "abliterated", es decir, la eliminacion de direcciones de activacion asociadas al rechazo, pero no se detalla la metodologia concreta empleada ni el impacto sobre las capacidades del modelo. La conversion a GGUF se ha realizado invocando el conversor con `--outtype bf16`, y el autor indica que ciertos tensores, incluidos parametros de normalizacion seleccionados, pueden conservar otra precision (la model card queda truncada en ese punto).

## Capacidades

- Generacion de texto autoregresiva en el marco de llama.cpp.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4 (sin datos especificos de evaluacion en la informacion disponible).
- Procesamiento de contexto largo: los metadatos declaran 1.048.576 tokens, adecuado para documentos extensos o conversaciones multi-turno muy largas.
- Capacidad multilingue: no declarada en la model card; no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; la clase `Qwen4MoeForConditionalGeneration` es de generacion de texto.
- Comportamiento "abliterated": el modelo elimina mecanismos de rechazo, lo que amplia el rango de respuestas pero incrementa el riesgo de contenido no filtrado.

## Casos de uso

- Procesamiento de documentos largos: con una ventana declarada de 1.048.576 tokens, el modelo puede ingerir contratos, expedientes o bases de conocimiento completas en una sola pasada y responder preguntas sobre ellos, siempre que la memoria disponible permita cargar los pesos BF16.
- Analisis de codigo en repositorios extensos: la longitud de contexto permite incluir varios ficheros y el historial de cambios en el prompt para tareas de revision o explicacion, aunque no se ha verificado su rendimiento en benchmarks de codigo.
- Investigacion sobre alineamiento y seguridad: al ser una variante abliterated, sirve para estudiar como la eliminacion de direcciones de rechazo afecta a la distribucion de respuestas, comparandola con el modelo original Qwen4.
- Generacion de texto creativo sin restricciones tematicas: el caracter abliterated resulta util en entornos controlados de escritura de ficcion o guiones donde los filtros estandar interfieren, con la advertencia de revisar el contenido generado.
- Despliegue local con llama.cpp: al estar en formato GGUF, puede ejecutarse en estaciones de trabajo con suficiente memoria mediante llama.cpp, sin depender de servicios en la nube, lo que facilita pruebas de concepto y entornos con requisitos de privacidad.
- Evaluacion comparativa de conversiones GGUF: el repositorio permite medir el impacto de la conversion BF16 frente al checkpoint original en tareas de generacion, util para equipos que preparan sus propias cuantizaciones.
- Experimentacion con mezcla de expertos a gran escala: investigadores pueden analizar el enrutamiento de los 8 expertos activos por token en las 40 capas sobre corpus controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al mantener los pesos en BF16 y contar con 55.518.065.792 parametros, se necesitan aproximadamente 111 GB solo para los pesos, mas memoria para el contexto KV. Con contexto muy largo (hasta 1.048.576 tokens) el consumo de KV puede crecer de forma significativa.
- GPU recomendadas: no cabe en GPUs de consumo. Se requiere un conjunto multi-GPU de clase profesional, por ejemplo varias A100 80 GB, H100 80 GB o H200, o bien ejecucion en CPU con suficiente RAM.
- GPU de consumo: no es viable en RTX 4090 (24 GB), RTX 3090 (24 GB) ni en configuraciones SLI de consumo; el modelo excede ampliamente su memoria.
- Opciones de despliegue: llama.cpp es el marco declarado; tambien podria evaluarse con otros runners compatibles con GGUF, aunque no se confirma soporte en la informacion disponible.
- Latencia y throughput: no disponibles. La activacion de 8 expertos por token reduce el coste por token frente a un denso de 55B, pero el cuello de botella principal sera el ancho de banda de memoria al cargar los pesos BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| 3MPER0RR/Qwen4-35B-A3B-3MPER0RR-Abliterated-BF16-GGUF | 55.518.065.792 totales, 8/256 expertos activos | 1.048.576 tokens | GGUF BF16 | Apache 2.0 | Variante abliterated, sin benchmarks publicados |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | no disponible | Checkpoint de origen, tambien abliterated |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | Modelo original de Qwen; referencia de capacidades y alineamiento |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay resultados de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, por lo que no puede verificarse la calidad del modelo ni el impacto de la ablacion sobre sus capacidades.
- Riesgo de alucinacion: sin datos de evaluacion no puede acotarse; en modelos abliterated la eliminacion de direcciones de rechazo puede afectar tambien a la calibracion de respuestas.
- Contenido sin filtros: la condicion abliterated implica que el modelo puede generar contenido sensible, ofensivo o inseguro; no es adecuado para aplicaciones orientadas al publico sin una capa de moderacion externa.
- Idiomas no declarados: no se especifica que lenguas soporta ni su calidad en castellano.
- Discrepancia de parametros: el nombre indica 35B-A3B pero safetensors registra 55.518.065.792 parametros; conviene verificar el recuento real antes de dimensionar infraestructura.
- Coste de despliegue elevado: 111,1 GB en BF16 sin cuantizacion lo excluye de GPUs de consumo y encarece el alojamiento.
- Contexto declarado no verificado: los 1.048.576 tokens son metadatos; no se confirma que la calidad se mantenga en toda la ventana ni que llama.cpp lo soporte sin ajustes.
- Model card truncada: la seccion de precision queda incompleta, por lo que no se detalla que tensores conservan otra precision.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre la legalidad del contenido generado en jurisdicciones concretas.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/3MPER0RR/Qwen4-35B-A3B-3MPER0RR-Abliterated-BF16-GGUF
- Checkpoint de origen: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (marco de inferencia declarado): https://github.com/ggerganov/llama.cpp
