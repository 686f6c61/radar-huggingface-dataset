# kjarni-ai/Llama-3.2-3B-Instruct

## Resumen

Llama-3.2-3B-Instruct es un modelo de lenguaje de 3.212.749.824 parámetros desarrollado originalmente por Meta y publicado en septiembre de 2024. Esta ficha corresponde al repositorio de redistribución de kjarni-ai, que aloja una copia byte a byte del checkpoint original de Meta (revisión `0cb88a4f764b7a12671c53f0838cd831a0843b95`) junto con una cuantización GGUF Q4_K_M de bartowski, con el objetivo de que el modelo pueda ejecutarse localmente a través de la librería nativa Kjarni sin necesidad de cuenta ni token de Hugging Face.

El modelo es un transformer decoder-only denso (no MoE) afinado para diálogo e instrucciones, con una ventana de contexto de 128.000 tokens y soporte oficial para ocho idiomas: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés. Su tamaño lo sitúa en la categoría de modelos pequeños que caben en GPU de consumo e incluso funcionan en CPU con cuantización de 4 bits.

La relevancia de este repositorio concreto es de distribución, no de investigación: no introduce cambios en los pesos ni en el tokenizador, y su interés práctico reside en la integración con el ecosistema Kjarni (CLI, Python, Rust, C#, C++ y Go) y en la disponibilidad de pesos safetensors y GGUF en un mismo paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | safetensors (BF16/FP16 original) y GGUF Q4_K_M (bartowski) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors y GGUF |
| Tamano del repo | 8,4 GB |
| Libreria de integracion | kjarni (0.8.3 o superior) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct de Meta: un transformer decoder-only denso con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, entrenado con un objetivo de modelado de lenguaje autorregresivo y posteriormente afinado con instrucciones y preferencias humanas (RLHF/DPO) para alinearlo con diálogo. La model card de este repositorio no aporta detalles adicionales sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación; esa información debe consultarse en la model card oficial de Meta.

La contribución técnica de este repositorio es nula en cuanto a pesos: todos los ficheros son idénticos al checkpoint original salvo el README, un fichero `NOTICE` añadido y la cuantización GGUF Q4_K_M copiada sin modificar desde `bartowski/Llama-3.2-3B-Instruct-GGUF` (revisión `5ab33fa94d1d04e903623ae72c95d1696f09f9e8`). La carpeta `original/` con el checkpoint PyTorch de Meta se omite porque los safetensors contienen el mismo modelo. La innovación relevante es de empaquetado: integración con una librería nativa multiplataforma sin runtime de Python y con selección de dispositivo (CPU o GPU) y cuantización mediante flags (`--gpu`, `--gguf`).

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones en modo chat.
- Razonamiento básico y respuesta a preguntas de conocimiento general, con calidad limitada por el tamaño de 3B parámetros.
- Generación de código y explicaciones técnicas sencillas (el ejemplo de la model card responde correctamente a la definición de tabla hash).
- Capacidades multilingües en ocho idiomas oficiales: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.
- Ejecución local sin conexión, sin cuenta de Hugging Face ni token de acceso.
- Soporte de GPU e inferencia en CPU, con cuantización de 4 bits para reducir memoria y acelerar la generación en CPU.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada (el modelo es solo texto).

## Casos de uso

- Asistente de chat local en escritorio: la integración con Kjarni permite lanzar `kjarni chat -m llama3.2-3b-instruct` y conversar sin conexión, adecuado para entornos con requisitos de privacidad o sin acceso a la nube.
- Prototipado rápido en Python, Rust, C#, C++ o Go: los bindings de Kjarni permiten incrustar un chat en aplicaciones nativas con pocas líneas de código, útil para validar ideas antes de invertir en infraestructura de servidor.
- Generación de documentación y explicaciones técnicas: con 128.000 tokens de contexto puede procesar ficheros de código o documentos largos y resumirlos o explicarlos, aunque la calidad en contextos muy extensos está limitada por el tamaño del modelo.
- Atención al cliente de bajo volumen: conversaciones multi-turno en varios idiomas (incluido español) con contexto largo, desplegable en una GPU modesta o en CPU para picos de tráfico pequeños.
- Traducción y asistencia multilingüe entre los ocho idiomas soportados, especialmente en pares con inglés como pivote.
- Educación y aprendizaje: explicación de conceptos de programación y ciencias en local, sin coste por token y sin enviar datos a terceros.
- Preprocesado y etiquetado de texto en pipelines offline: clasificación, extracción y reformateo de documentos en lote sobre CPU con la cuantización Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de este repositorio remite a la model card oficial de Meta para benchmarks, datos de entrenamiento y evaluaciones de seguridad.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6,4 GB en BF16/FP16 para los pesos safetensors; en torno a 2 GB con la cuantización GGUF Q4_K_M, más memoria para el contexto KV.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para BF16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, A100, H100). Con Q4_K_M cabe en GPU de 4 GB.
- GPU de consumo: sí, cabe en la mayoría de GPU consumer modernas; con cuantización de 4 bits incluso en equipos de gama baja.
- CPU: el modelo funciona en CPU, y la cuantización Q4_K_M acelera la generación en este dispositivo según la model card.
- Opciones de despliegue: librería Kjarni (CLI, Python, Rust, C#, C++, Go) con flags `--gpu` y `--gguf`; los pesos safetensors y GGUF también son compatibles con el ecosistema habitual de Llama (llama.cpp, Ollama, vLLM, TGI), aunque la model card solo documenta Kjarni.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct (este repo) | 3,21B | 128.000 | 8 | Llama 3.2 Community | Hugging Face, via Kjarni |
| Meta Llama-3.2-1B-Instruct | 1,24B (aprox.) | 128.000 | 8 | Llama 3.2 Community | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09B (aprox.) | 32.768 | multilingüe | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B (aprox.) | 128.000 | multilingüe | MIT | Hugging Face |

Los datos de parámetros y contexto de los modelos comparativos son orientativos y no proceden de la información proporcionada en esta ficha; verifíquelos en sus respectivas model cards. La ventaja diferencial de este repositorio frente a los anteriores es la integración nativa con Kjarni y la disponibilidad de pesos safetensors y GGUF en un único paquete; la licencia Llama 3.2 es más restrictiva que Apache 2.0 o MIT para uso comercial a gran escala.

## Limitaciones y advertencias

- Sesgos: no se documentan en la información proporcionada; deben consultarse las evaluaciones de seguridad de Meta. Al ser un modelo de 3B, es más propenso a estereotipos y errores que modelos mayores.
- Alucinación: riesgo elevado en preguntas factuales y en contextos largos, típico de modelos pequeños; conviene validar las respuestas en producción.
- Contexto: aunque soporta 128.000 tokens, la calidad de recuperación en ventanas muy extensas no está garantizada para un modelo de este tamaño.
- Idiomas: solo ocho idiomas oficiales; el rendimiento fuera de ellos es limitado y no está evaluado en esta ficha.
- Licencia: Llama 3.2 Community License con Acceptable Use Policy de Meta; incluye restricciones para uso comercial a gran escala (cláusula de 700 millones de usuarios mensuales) y obligaciones de atribución. Revisar `LICENSE.txt` y `USE_POLICY.md` antes de desplegar.
- Producción: el repositorio no aporta benchmarks ni métricas de latencia; la integración con Kjarni requiere la versión 0.8.3 o superior. Kjarni y este hosting no están afiliados ni respaldados por Meta.
- Tool calling y agentes: no confirmados en la documentación disponible; no asumir su disponibilidad sin verificación previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Llama-3.2-3B-Instruct
- Modelo base oficial de Meta: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Cuantización GGUF de bartowski: https://huggingface.co/bartowski/Llama-3.2-3B-Instruct-GGUF
- Documentación de Kjarni: https://kjarni.ai
- Ejemplos de Kjarni: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo en C#: https://github.com/kjarni-ai/kjarni-examples/tree/main/local-llm-csharp
- Paquete Go: https://github.com/kjarni-ai/kjarni-go
