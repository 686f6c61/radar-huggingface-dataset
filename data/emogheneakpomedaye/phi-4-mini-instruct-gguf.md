# EmogheneAkpomedaye/Phi-4-mini-instruct-GGUF

## Resumen

Phi-4-mini-instruct-GGUF es una conversión a formato GGUF del modelo Phi-4-mini-instruct de Microsoft, publicada por el usuario EmogheneAkpomedaye. El modelo base pertenece a la familia Phi-4 de Microsoft y está diseñado como un modelo ligero de instrucciones con foco en datos sintéticos y contenido web filtrado de alta calidad, orientado a tareas de razonamiento denso. La model card indica que el modelo soporta una longitud de contexto de 128K tokens y que fue sometido a un proceso de ajuste supervisado (SFT) y optimización de preferencias directa (DPO) para mejorar la adherencia a instrucciones y la seguridad.

La versión publicada en este repositorio es una cuantización GGUF generada con las correcciones de errores de Unsloth (gestión de tokens EOS, plantilla de chat y token de padding), lo que la hace directamente utilizable en motores de inferencia como llama.cpp u Ollama. El repositorio tiene un tamaño de 24,1 GB, coherente con un empaquetado que incluye múltiples niveles de cuantización.

Es relevante ahora porque permite ejecutar un modelo de la familia Phi-4 en hardware de consumo mediante cuantización GGUF, sin necesidad de GPU de gama alta, manteniendo las capacidades de razonamiento, código y matemáticas del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Phi-4, tag `phi3` en transformers) |
| Parámetros totales | no disponible (el recuento de parámetros no está verificado) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 128K tokens (según la model card del modelo base) |
| Tipos de cuantización | GGUF (múltiples niveles; el repo ocupa 24,1 GB, lo que sugiere varias cuantizaciones empaquetadas) |
| Idiomas soportados | Multilingüe (etiqueta `multilingual`; no se detallan idiomas concretos) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo base, Phi-4-mini-instruct, es un transformer de la familia Phi-4 de Microsoft. Según la model card, fue construido sobre datos sintéticos y sitios web públicos filtrados, con énfasis en datos de alta calidad y razonamiento denso. El entrenamiento incluyó ajuste supervisado (SFT) y optimización de preferencias directa (DPO) para mejorar la adherencia a instrucciones y las medidas de seguridad. No se proporcionan en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset.

La versión GGUF de este repositorio incorpora las correcciones de Unsloth: unificación de tokens de padding y EOS, eliminación de un token EOS extra en la plantilla de chat, corrección del token EOS a `<|end|>` en lugar de `<|endoftext|>`, y cambio del token `unk_token` a `` en lugar de EOS. Estas correcciones evitan terminaciones prematuras durante la inferencia. La model card también menciona cuantizaciones dinámicas de Unsloth (Dynamic Quants) que mejoran la precisión frente a cuantizaciones de 4 bits estándar.

## Capacidades

- Generación de texto conversacional y de instrucciones.
- Razonamiento y matemáticas (etiquetas `math` y `reasoning dense data` en la model card).
- Generación de código (etiqueta `code`).
- Soporte multilingüe (etiqueta `multilingual`).
- Conversación multi-turno con contexto de hasta 128K tokens.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- No se menciona soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistente conversacional en local: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 128K tokens, ejecutándose en hardware de consumo mediante GGUF y llama.cpp u Ollama.
- Generación de código en entornos sin GPU dedicada: al soportar la etiqueta `code` y estar cuantizado en GGUF, puede integrarse en editores o pipelines locales para autocompletado y explicación de código.
- Resolución de problemas matemáticos y razonamiento paso a paso: el modelo base está entrenado con datos de razonamiento denso, lo que lo hace adecuado para tutoría o verificación de cálculos.
- Prototipado rápido de aplicaciones de chat: al ser compatible con endpoints y con la librería transformers, permite desplegar un servidor de inferencia ligero para pruebas.
- Procesamiento de documentos largos: la ventana de 128K tokens permite resumir o extraer información de documentos extensos sin truncar.
- Ajuste fino posterior (fine-tuning): la model card de Unsloth incluye notebooks para fine-tuning y exportación a GGUF o vLLM, lo que facilita adaptar el modelo a dominios específicos.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente con licencia MIT, es apto para escenarios donde los datos no pueden salir de la infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el tamaño del repo (24,1 GB) sugiere múltiples cuantizaciones empaquetadas, pero no se detalla el tamaño de cada fichero.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el formato GGUF está diseñado para permitir inferencia en CPU y GPU de consumo, pero no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; la model card menciona exportación a vLLM y uso con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-GGUF (este repo) | no disponible | 128K | MIT | GGUF | Hugging Face |
| microsoft/Phi-4-mini-instruct | no disponible | 128K | MIT | safetensors | Hugging Face |
| Phi-4 (14B) | 14B (según notebooks de Unsloth) | no disponible | MIT | safetensors / GGUF | Hugging Face |

No se dispone de datos de benchmarks ni de parámetros verificados para establecer una comparativa de rendimiento con alternativas como Llama-3.2 o Qwen2.5.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; no se debe inferir el tamaño del modelo a partir de él.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas en la información disponible.
- La model card no detalla los idiomas concretos soportados dentro de la etiqueta `multilingual`.
- Aunque la licencia es MIT, el uso comercial debe verificarse contra la licencia del modelo base (enlace a LICENSE en la model card).
- El repositorio tiene 0 descargas y 0 likes, lo que indica que es una publicación reciente sin validación comunitaria.
- Las correcciones de Unsloth modifican tokens especiales (EOS, padding, unk); es importante respetar la plantilla de chat corregida para evitar terminaciones prematuras.
- No se menciona soporte de tool calling ni de agentes, por lo que no debe asumirse en producción sin verificación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EmogheneAkpomedaye/Phi-4-mini-instruct-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Licencia del modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct/resolve/main/LICENSE
- Blog de Phi-4-mini: https://aka.ms/phi4-feb2025
- Informe técnico de Phi-4: https://aka.ms/phi-4-multimodal/techreport
- Phi Cookbook: https://github.com/microsoft/PhiCookBook
- Phi Portal: https://azure.microsoft.com/en-us/products/phi
- Demo en Azure: https://aka.ms/phi-4-mini/azure
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/microsoft/phi-4-mini
- Colección de Unsloth para Phi-4: https://huggingface.co/collections/unsloth/phi-4-all-versions-677eecf93784e61afe762afa
- Blog de cuantizaciones dinámicas de Unsloth: https://unsloth.ai/blog/dynamic-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Documentación de Unsloth: https://docs.unsloth.ai/
- Notebook GRPO con Phi-4: https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Phi_4_(14B)-GRPO.ipynb
