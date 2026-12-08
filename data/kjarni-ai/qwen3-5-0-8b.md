# kjarni-ai/Qwen3.5-0.8B

## Resumen

Qwen3.5-0.8B es el modelo de lenguaje mas pequeno de la familia Qwen3.5, desarrollado por Qwen (Alibaba Cloud). Este repositorio concreto, publicado por kjarni-ai, es un espejo sin modificaciones del modelo original de Qwen, reempaquetado para ejecutarse localmente con Kjarni, una libreria nativa que no requiere runtime de Python, servidor ni servicio en la nube. Los pesos safetensors, la configuracion, el tokenizer y la plantilla de chat son identicos byte a byte a los del modelo original.

El modelo cuenta con 873.438.784 parametros (0,8 mil millones) y esta disenado para tareas de chat, razonamiento, generacion de codigo y uso de herramientas. Su arquitectura combina atencion lineal Gated DeltaNet con atencion completa en una proporcion de tres a uno, lo que reduce el coste computacional en contextos largos. Soporta una longitud de contexto de hasta 262.144 tokens y Qwen declara soporte para 201 idiomas y dialectos.

La relevancia de este repositorio radica en su enfoque de despliegue: al estar empaquetado para Kjarni, permite ejecutar el modelo en CPU de forma rapida y en multiples lenguajes (Python, Rust, C#, C++, Go) sin infraestructura adicional. Incluye tambien pesos cuantizados a 4 bits (Q4_K_M) de 530 MB, lo que facilita su uso en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) + atencion completa, en proporcion 3:1 |
| Parametros totales | 873.438.784 (0,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4-bit Q4_K_M (GGUF); pesos completos en safetensors |
| Idiomas soportados | 201 idiomas y dialectos (segun Qwen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (completos, 1,7 GB) y GGUF (Q4_K_M, 530 MB) |

## Arquitectura y entrenamiento

Qwen3.5-0.8B emplea una arquitectura transformer hibrida que intercala capas de atencion lineal Gated DeltaNet con capas de atencion completa en una proporcion de tres a una. Este diseno reduce el coste computacional y de memoria en contextos largos, permitiendo ventanas de hasta 262.144 tokens sin el crecimiento cuadratico tipico de la atencion completa. El modelo esta entrenado para chat, razonamiento, codigo y uso de herramientas, e incluye un modo de razonamiento paso a paso (etiquetas think) que Kjarni desactiva por defecto salvo que se solicite explicitamente con la opcion `--think`.

Los detalles concretos sobre el numero de tokens de entrenamiento, la composicion del dataset y las tecnicas de alineacion (RLHF, DPO) no estan disponibles en la informacion proporcionada; se remite a la model card original de Qwen para esos datos. El repositorio de kjarni-ai no introduce cambios en los pesos ni en la configuracion: es una copia byte a byte del modelo original en la revision `2fc06364715b967f1860aea9cf38778875588b17`. La cuantizacion Q4_K_M es la de Unsloth, copiada sin modificaciones.

## Capacidades

- Generacion de texto conversacional y respuestas a preguntas.
- Razonamiento paso a paso mediante modo de pensamiento (etiquetas think), desactivado por defecto en Kjarni.
- Generacion de codigo y tareas de programacion.
- Uso de herramientas y function calling (segun la model card original de Qwen).
- Capacidades multilingues: Qwen declara soporte para 201 idiomas y dialectos.
- Capacidad multimodal en el modelo original (lectura de imagenes y video), aunque Kjarni solo ejecuta la parte de texto.
- Ejecucion local en CPU y GPU sin runtime de Python ni servidor.
- Integracion nativa en Python, Rust, C#, C++ y Go a traves de la libreria Kjarni.

## Casos de uso

- Respuestas rapidas en local para desarrolladores: el modelo puede ejecutarse en cualquier CPU con la libreria Kjarni y responder consultas cortas sin conexion a la nube, util para entornos con requisitos de privacidad o sin acceso a internet.
- Reescritura y simplificacion de texto: con 0,8B de parametros y pesos de 530 MB en 4 bits, es adecuado para tareas de parafraseo y edicion de textos breves en aplicaciones de escritorio o herramientas de linea de comandos.
- Asistente de documentacion tecnica: puede generar explicaciones concisas de conceptos (como el ejemplo de la tabla hash de la model card) e integrarse en pipelines de documentacion automatizada.
- Prototipado rapido de chatbots: la API de Kjarni en multiples lenguajes permite integrar un chat funcional en aplicaciones Rust, C#, C++ o Go con pocas lineas de codigo.
- Generacion de codigo en entornos embebidos: al no requerir Python ni servidor, puede desplegarse en sistemas donde otras soluciones no caben, para autocompletado o generacion de fragmentos simples.
- Tareas de clasificacion y extraccion de informacion: con contexto de hasta 262.144 tokens, puede procesar documentos largos para extraer datos estructurados, aunque su tamano limita la complejidad de razonamiento.
- Educacion y demostraciones: su licencia Apache 2.0 y su bajo requisito de hardware lo hacen adecuado para entornos docentes donde se ensenan fundamentos de modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de kjarni-ai remite a la model card original de Qwen para datos de entrenamiento, benchmarks y ajustes recomendados.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos completos en safetensors ocupan 1,7 GB; la version 4-bit Q4_K_M ocupa 530 MB. En GPU, la VRAM necesaria sera ligeramente superior al tamano de los pesos por el overhead de contexto y activaciones.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU consumer con al menos 2-4 GB de VRAM deberia poder ejecutar la version cuantizada.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas de VRAM para la version 4-bit.
- Opciones de despliegue: libreria Kjarni (Python, Rust, C#, C++, Go), con soporte de CPU por defecto y GPU mediante la opcion `--gpu` o `device="gpu"`. Tambien es compatible con endpoints (tag `endpoints_compatible`) y el formato GGUF permite su uso en otras herramientas, aunque la model card solo documenta Kjarni.
- Latencia y throughput estimados: no disponibles. La model card indica que la version 4-bit genera mas rapido en CPU y que el modelo es "rapido en cualquier CPU" para respuestas cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-0.8B (este repo) | 0,8B | 262.144 tokens | Apache 2.0 | Hugging Face, via Kjarni |
| Qwen/Qwen3.5-0.8B (original) | 0,8B | 262.144 tokens | Apache 2.0 | Hugging Face |
| unsloth/Qwen3.5-0.8B-GGUF | 0,8B | 262.144 tokens | Apache 2.0 | Hugging Face (GGUF) |

Las tres opciones son el mismo modelo con distinto empaquetado: el original de Qwen, la cuantizacion GGUF de Unsloth y este espejo para Kjarni. No se dispone de datos de benchmarks para comparar el rendimiento con modelos de otros desarrolladores de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un modelo pequeno entrenado por Qwen, puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: con solo 0,8B de parametros, la probabilidad de generar informacion incorrecta o inventada es mayor que en modelos de mayor tamano; no es adecuado para tareas que requieran alta precision sin verificacion.
- Limitaciones de contexto o idioma: aunque se declaran 262.144 tokens de contexto y 201 idiomas, el rendimiento real en contextos muy largos y en idiomas poco representados puede degradarse; no se aportan datos de evaluacion.
- Capacidad multimodal limitada: el modelo original lee imagenes y video, pero Kjarni solo ejecuta la parte de texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio no esta afiliado ni respaldado por Qwen o Alibaba Cloud; el archivo LICENSE original esta incluido.
- Caveat para produccion: el modelo esta pensado para respuestas cortas, reescritura y tareas simples; no se recomienda para razonamiento complejo o generacion de codigo en produccion sin validacion. El modo de pensamiento esta desactivado por defecto en Kjarni y debe activarse explicitamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Qwen3.5-0.8B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Cuantizacion GGUF de Unsloth: https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio de Kjarni en GitHub: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Paquete Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
