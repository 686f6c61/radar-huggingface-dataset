# kjarni-ai/Llama-3.2-1B-Instruct

## Resumen

Llama-3.2-1B-Instruct (repositorio `kjarni-ai/Llama-3.2-1B-Instruct`) es un reempaquetado sin modificaciones del modelo `meta-llama/Llama-3.2-1B-Instruct` de Meta, publicado por el proyecto Kjarni para facilitar su uso local sin cuenta ni token de Hugging Face. No se trata de un fine-tune ni de una variante entrenada por terceros: los pesos safetensors son idénticos byte a byte a los del checkpoint original de Meta (revisión `9213176726f574b556790deb65791e0c5aa438b6`), salvo el README, un fichero NOTICE y una copia del GGUF Q4_K_M de bartowski.

El modelo es un transformer decoder-only denso de 1.235.814.400 parámetros, ajustado para diálogo (instruct) y publicado por Meta en septiembre de 2024. Su ventana de contexto es de 128.000 tokens y cubre ocho idiomas oficialmente: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés. Es relevante ahora porque el ecosistema Kjarni lo distribuye como biblioteca nativa (Rust con bindings para Python, C#, C++, Go) sin runtime de Python ni servidor, lo que permite ejecutarlo en CPU de portátil con una huella de unos 2,5 GB.

La ficha describe por tanto las capacidades del modelo base de Meta tal como se distribuyen en este repositorio, más los detalles propios del empaquetado Kjarni (formatos, cuantización incluida y vías de despliegue).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | safetensors en precisión original (BF16 según checkpoint de Meta) y GGUF Q4_K_M (bartowski, revisión `067b946cf014b7c697f3654f621d577a3e3afd1c`) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.2 Community License (Copyright © Meta Platforms, Inc.) |
| Formato de pesos | safetensors y GGUF |
| Tamano del repo | 3,3 GB |
| Libreria / runtime | kjarni (biblioteca nativa; bindings Python, Rust, C#, C++, Go) |
| Modelo base | meta-llama/Llama-3.2-1B-Instruct |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama 3.2 en su variante pequeña: un transformer decoder-only denso con normalización RMSNorm, activación SwiGLU, atención con RoPE y tokenizador BPE compartido con el resto de la familia Llama 3. Con 1,24 mil millones de parámetros y 128.000 tokens de contexto, está pensado para tareas de chat, respuestas cortas y reescritura de texto, no para razonamiento profundo ni generación de código extensa.

Los detalles de entrenamiento (número de tokens, composición del dataset, fases de RLHF/DPO y evaluaciones de seguridad) no se reproducen en este repositorio: la model card remite explícitamente a la model card de Meta para esa información. El autor del reempaquetado no aporta datos adicionales ni indica ningún cambio en los pesos, de modo que el comportamiento es el del checkpoint original de Meta. La innovación de este repositorio es de empaquetado, no de modelado: distribución sin autenticación, inclusión del GGUF Q4_K_M y soporte de una biblioteca nativa con decodificación en CPU o GPU mediante un flag (`--gpu` / `device="gpu"`).

## Capacidades

- Generación de texto conversacional multi-turno en ocho idiomas (en, de, fr, it, pt, hi, es, th).
- Respuestas cortas y concisas: definiciones, resúmenes de una frase, reescritura y paráfrasis.
- Razonamiento básico y respuesta a preguntas de conocimiento general dentro de los límites de un modelo de 1B.
- Seguimiento de instrucciones en formato chat (instruct tuning de Meta).
- Capacidad multilingüe oficial en los ocho idiomas listados; el rendimiento es notablemente inferior al de modelos mayores de la misma familia.
- No se documenta en este repositorio soporte de tool calling, function calling, agentes, modo thinking, visión ni audio; corresponden a variantes mayores de Llama 3.2 (11B visión) o a modelos posteriores.
- Ejecución local sin Python ni servidor mediante la biblioteca Kjarni, con API en Python, Rust, C#, C++ y Go.

## Casos de uso

- Asistente de chat local en escritorio: integrado vía Kjarni en una aplicación Qt Quick (el repositorio de ejemplos incluye `qt-local-llm-chat` en C++), el modelo responde consultas cortas sin conexión ni cuenta de Hugging Face, con una huella de 2,5 GB.
- Respuestas de una frase y definiciones técnicas: útil para autocompletar explicaciones breves ("¿qué es una tabla hash?") en herramientas de documentación o soporte interno, donde la latencia en CPU es aceptable.
- Reescritura y corrección de texto: parafrasear correos, notas o fragmentos en cualquiera de los ocho idiomas soportados, con revisión humana dado el tamaño reducido del modelo.
- Prototipado rápido de pipelines de IA generativa: sirve como modelo de referencia para validar integraciones (Python, Rust, C#, C++, Go) antes de migrar a modelos mayores, gracias a la API uniforme de Kjarni.
- Clasificación y etiquetado ligero de texto: generar etiquetas o categorías a partir de descripciones breves en entornos con recursos limitados (portátil, contenedor pequeño, edge).
- Traducción asistida entre los idiomas oficiales: borradores de traducción de frases cortas (en↔es, en↔de, etc.) que luego se revisan, aprovechando el multilingüismo declarado por Meta.
- Educación y demos offline: entornos sin acceso a la nube (aulas, ferias, máquinas aisladas) donde se necesita un chatbot funcional sin dependencias externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio remite a la de Meta para las evaluaciones del modelo base; no se incluyen tablas propias ni mediciones de latencia o throughput en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en BF16 con los pesos safetensors; en torno a 0,8–1 GB con el GGUF Q4_K_M incluido (estimación a partir del tamaño del repo y de la cuantización Q4_K_M, no medida en el material proporcionado).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16 (RTX 3050/4060 y superiores, A100, H100); con Q4_K_M cabe en GPUs de 2 GB o menos.
- Cabe en CPU de portátil: la model card indica que es "quick even on a laptop CPU" y que el modo 4-bit genera más rápido en CPU.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 4060, RTX 3060 y modelos inferiores con VRAM suficiente.
- Opciones de despliegue: biblioteca Kjarni (CLI `kjarni chat`, bindings Python/Rust/C#/C++/Go), con soporte de GPU (`--gpu`) y cuantización 4-bit (`--gguf` o `quantized=True`). El GGUF Q4_K_M también puede usarse con runtimes GGUF compatibles (llama.cpp, Ollama), aunque no se documenta explícitamente en este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/Llama-3.2-1B-Instruct (este) | 1,24 B | 128.000 | 8 (en, de, fr, it, pt, hi, es, th) | Llama 3.2 Community License | Hugging Face sin token; runtime Kjarni nativo; GGUF incluido |
| meta-llama/Llama-3.2-1B-Instruct | 1,24 B | 128.000 | 8 | Llama 3.2 Community License | Hugging Face con cuenta/token; ecosistema transformers, vLLM, llama.cpp |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B (aprox.) | 128.000 | 8 | Llama 3.2 Community License | Hugging Face con cuenta/token |
| Qwen2.5-1.5B-Instruct | 1,5 B (aprox.) | 32.768 | multilingüe amplio | Apache 2.0 | Hugging Face, amplio soporte de runtimes |

La comparación con Qwen2.5-1.5B-Instruct se ofrece como referencia de categoría (modelo denso de ~1–2 B orientado a chat); los datos de parámetros y contexto de los modelos alternativos no provienen del material proporcionado y deben verificarse en sus respectivas model cards. No se dispone de comparaciones de rendimiento medidas para este repositorio.

## Limitaciones y advertencias

- Es un modelo de 1B parámetros: propenso a errores factuales y alucinaciones, especialmente en preguntas de conocimiento especializado o con contexto largo.
- Ventana de 128.000 tokens nominal, pero la calidad de recuperación en contextos muy largos decae notablemente en modelos de este tamaño.
- Multilingüismo oficial limitado a ocho idiomas; el rendimiento en hindi y tailandés es inferior al de inglés.
- Sin soporte documentado de tool calling, agentes, visión ni audio; no debe asumirse en producción.
- Licencia Llama 3.2 Community License: uso comercial permitido con condiciones (atribución "Built with Llama", cumplimiento de la Acceptable Use Policy, umbral de 700 millones de usuarios activos mensuales para licencia adicional). Revisar `LICENSE.txt` y `USE_POLICY.md` antes de desplegar.
- El repositorio no está afiliado ni respaldado por Meta; la responsabilidad del cumplimiento de la licencia recae en quien descarga y usa el modelo.
- Los pesos son idénticos al checkpoint de Meta: cualquier limitación o sesgo conocido del modelo original aplica sin cambios.
- El GGUF Q4_K_M procede de bartowski y se copia sin modificar; la cuantización introduce pérdida adicional de calidad frente a BF16.
- No se han publicado evaluaciones de seguridad ni benchmarks propios en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Llama-3.2-1B-Instruct
- Modelo base de Meta: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Cuantización GGUF de bartowski: https://huggingface.co/bartowski/Llama-3.2-1B-Instruct-GGUF
- Sitio de Kjarni: https://kjarni.ai
- Script de instalación: https://kjarni.ai/install.sh
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Ejemplos de Kjarni: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo Qt Quick: https://github.com/kjarni-ai/kjarni-examples/tree/main/qt-local-llm-chat
- Binding Go: https://github.com/kjarni-ai/kjarni-go
