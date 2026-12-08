# mradermacher/SatellaCortex-35B-A3B-v0.1-i1-GGUF

## Resumen

SatellaCortex-35B-A3B-v0.1-i1-GGUF es la versión cuantizada en formato GGUF del modelo EphAsad/SatellaCortex-35B-A3B-v0.1, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por EphAsad y etiquetado internamente como qwen4, lo que sugiere una base derivada de la familia Qwen. El autor de esta conversión es mradermacher, especialista en publicar cuantizaciones GGUF de modelos open source. El modelo está orientado a razonamiento, uso agéntico, tool calling, autoverificación y grounding, y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha reside en que permite ejecutar un modelo MoE de gran tamaño en hardware de consumo mediante cuantizaciones que van desde 20,8 GB (IQ1_S) hasta 52,0 GB (Q6_K), empleando cuantización con imatrix para preservar calidad en tasas de bits bajas. El repositorio incluye además un aviso de que el modelo base es multimodal (visión), con archivos mmproj alojados en el repositorio estático.

Los parámetros totales declarados en safetensors ascienden a 56.376.690.560 (unos 56,4 mil millones), aunque el nombre del modelo indica 35B-A3B, lo que apunta a una discrepancia entre el nombre comercial y el recuento real del checkpoint, probablemente por incluir capas adicionales o el adaptador LoRA fusionado. La información disponible sobre contexto, idiomas y benchmarks es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), etiquetada como qwen4 |
| Parametros totales | 56.376.690.560 (según safetensors); el nombre indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_S, i1-IQ3_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (con imatrix) |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en bf16/safetensors |

## Arquitectura y entrenamiento

El modelo base es una arquitectura Mixture-of-Experts con etiqueta qwen4, lo que indica una base derivada de la familia Qwen. El nombre 35B-A3B sugiere aproximadamente 35 mil millones de parámetros totales con unos 3 mil millones activos por token, aunque el recuento real en safetensors es de 56,4 mil millones, posiblemente por la fusión de un adaptador LoRA sobre el modelo base. La model card menciona explícitamente el uso de LoRA y bf16 en el proceso de construcción.

Los datasets de entrenamiento declarados incluyen argilla/apigen-function-calling (tool calling), HuggingFaceH4/ultrachat_200k (conversación), nvidia/OpenMathReasoning y nvidia/OpenMathInstruct-2 (razonamiento matemático). Las etiquetas indican capacidades de razonamiento, autoverificación y grounding, aunque no se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. Esta versión concreta es una cuantización GGUF con imatrix realizada por mradermacher, no un reentrenamiento.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y resolución de problemas matemáticos, respaldado por los datasets OpenMathReasoning y OpenMathInstruct-2.
- Tool calling y function calling, con dataset específico argilla/apigen-function-calling.
- Uso agéntico y razonamiento multi-paso (etiqueta agentic).
- Autoverificación de respuestas (self-verification).
- Grounding, es decir, anclaje de respuestas a fuentes o contexto.
- Capacidad multimodal de visión según el aviso de la model card (archivos mmproj en el repositorio estático).
- Soporte de etiquetas think para modo de razonamiento (según etiquetas del modelo).
- Idioma principal: inglés.

## Casos de uso

- Automatización de tool calling en pipelines: el modelo puede invocar funciones externas y APIs gracias a su entrenamiento con argilla/apigen-function-calling, integrándose en flujos de CI/CD o backends de agentes.
- Asistentes de razonamiento matemático: útil para resolver problemas paso a paso en entornos educativos o de análisis, apoyado en los datasets OpenMath.
- Agentes autónomos multi-paso: su etiqueta agentic y su capacidad de autoverificación permiten construir agentes que planifican, ejecutan y revisan tareas.
- Verificación de respuestas en producción: la capacidad de self-verification y grounding ayuda a reducir alucinaciones en sistemas de preguntas y respuestas sobre documentación.
- Despliegue local en hardware de consumo: las cuantizaciones i1-Q4_K_M (37 GB) o i1-IQ4_XS (32 GB) permiten ejecutar el modelo en estaciones de trabajo con GPU de 24-48 GB o en configuraciones con RAM del sistema.
- Prototipado rápido con llama.cpp u Ollama: el formato GGUF y la disponibilidad de múltiples cuantizaciones facilitan pruebas en portátiles y equipos sin GPU dedicada de gran capacidad.
- Análisis de documentos con visión: si se descargan los archivos mmproj, el modelo puede procesar imágenes junto con texto para tareas de extracción o descripción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 21 GB (i1-IQ1_M) y 52 GB (i1-Q6_K), según la cuantización elegida.
- Cuantizaciones recomendadas: i1-Q4_K_M (37 GB) por equilibrio velocidad/calidad; i1-Q4_K_S (35,3 GB) como alternativa óptima en tamaño.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 4090 24 GB para cuantizaciones bajas (IQ2/IQ3) con offloading parcial.
- En GPU de consumo: las cuantizaciones IQ2 (22-25 GB) e IQ3 (27-32 GB) pueden caber en RTX 4090 24 GB solo con offloading a RAM; las Q4 en adelante requieren 32-48 GB de VRAM o CPU+RAM.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base usa transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SatellaCortex-35B-A3B-v0.1-i1-GGUF | 56,4B (MoE, ~3B activos) | no disponible | apache-2.0 | GGUF | Orientado a razonamiento, tool calling y agentes |
| Modelo base EphAsad/SatellaCortex-35B-A3B-v0.1 | 56,4B (MoE) | no disponible | apache-2.0 | safetensors/bf16 | Requiere más VRAM, sin cuantizar |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El modelo solo declara inglés como idioma; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente a modelos de lenguaje, mitigado parcialmente por self-verification y grounding, pero no eliminado.
- La longitud de contexto no está documentada, lo que impide planificar cargas de contexto largo.
- Discrepancia entre el nombre (35B) y los parámetros reales (56,4B), lo que puede afectar a estimaciones de VRAM y rendimiento.
- Las cuantizaciones IQ1 e IQ2 degradan la calidad de forma notable; la propia model card advierte "for the desperate" en IQ1_S.
- El aviso de modelo de visión requiere descargar archivos mmproj del repositorio estático, que no están incluidos en este repositorio.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de los datasets empleados.
- El repositorio ocupa 697,8 GB, por lo que conviene descargar solo la cuantización necesaria.
- No hay benchmarks publicados que permitan validar el rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/SatellaCortex-35B-A3B-v0.1-i1-GGUF
- Modelo base: https://huggingface.co/EphAsad/SatellaCortex-35B-A3B-v0.1
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/SatellaCortex-35B-A3B-v0.1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#SatellaCortex-35B-A3B-v0.1-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Dataset argilla/apigen-function-calling: https://huggingface.co/datasets/argilla/apigen-function-calling
- Dataset HuggingFaceH4/ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset nvidia/OpenMathReasoning: https://huggingface.co/datasets/nvidia/OpenMathReasoning
- Dataset nvidia/OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
