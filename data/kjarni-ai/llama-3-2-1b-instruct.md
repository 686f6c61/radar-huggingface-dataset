# kjarni-ai/Llama-3.2-1B-Instruct

## Resumen

Llama-3.2-1B-Instruct es un modelo de lenguaje de 1.240 millones de parámetros desarrollado por Meta y publicado en septiembre de 2024. Esta ficha corresponde a la réplica de pesos alojada por kjarni-ai, que redistribuye el checkpoint original de Meta sin modificaciones (salvo el README, un fichero NOTICE y una cuantización GGUF Q4_K_M de bartowski) para su uso con la librería nativa Kjarni, sin necesidad de cuenta de Hugging Face ni runtime de Python.

El modelo está orientado a generación de texto conversacional, respuestas cortas y reescritura de texto, con soporte oficial para ocho idiomas (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés) y una ventana de contexto de 128.000 tokens. Su tamaño reducido permite ejecutarlo en CPU de portátil o en GPU de consumo, lo que lo convierte en una opción práctica para inferencia local y despliegues con requisitos de privacidad o latencia baja.

La relevancia de esta réplica concreta reside en la integración con Kjarni (versión 0.8.3 o superior), que ofrece bindings en Python, Rust, C#, C++ y Go, además de CLI, y descarga automática de pesos en el primer uso. La licencia aplicable es la Llama 3.2 Community License de Meta, con su política de uso aceptable asociada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parámetros totales | 1.240 millones (1,24 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantización | Pesos originales en safetensors (BF16); GGUF Q4_K_M (bartowski) incluida en el repo |
| Idiomas soportados | Inglés, alemán, francés, italiano, portugués, hindi, español, tailandés |
| Licencia | Llama 3.2 Community License (Meta Platforms) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer decoder-only de la familia Llama 3.2, con 1,24 B de parámetros y sin mezcla de expertos. La model card de esta réplica no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron fases de RLHF o DPO; toda esa información remite a la model card oficial de Meta (meta-llama/Llama-3.2-1B-Instruct). Sí se indica que el ajuste está orientado a diálogo (Instruct) y que el contexto máximo soportado es de 128.000 tokens.

La innovación técnica relevante de esta réplica no está en el modelo en sí, sino en el empaquetado: los pesos son idénticos byte a byte al checkpoint de Meta en la revisión `9213176726f574b556790deb65791e0c5aa438b6`, con la carpeta `original/` eliminada porque los safetensors contienen el mismo modelo. Se añade una cuantización Q4_K_M (bartowski, revisión `067b946cf014b7c697f3654f621d577a3e3afd1c`) para reducir memoria y acelerar la generación en CPU. La librería Kjarni permite alternar entre pesos completos y 4 bits mediante `--gguf` o `quantized=True`, y activar GPU con `--gpu` o `device="gpu"`.

## Capacidades

- Generación de texto conversacional en modo chat, con respuestas cortas y reescritura de texto.
- Razonamiento básico y respuesta a preguntas de conocimiento general, limitado por el tamaño de 1,24 B.
- Capacidades multilingües oficiales en ocho idiomas: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.
- Soporte de contexto largo de hasta 128.000 tokens, útil para resumir o consultar documentos extensos.
- Ejecución local sin Python, servidor ni servicio en la nube mediante la librería nativa Kjarni.
- Bindings oficiales en Python, Rust, C#, C++ (C++23) y Go, además de interfaz de línea de comandos.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Chat local en portátil: el modelo se ejecuta en CPU con los pesos Q4_K_M (unos 2,5 GB), lo que permite tener un asistente conversacional sin conexión y sin cuenta en Hugging Face, útil en entornos con requisitos de privacidad.
- Respuestas cortas y resumen de textos: con 128.000 tokens de contexto, puede resumir artículos, correos o documentación técnica directamente en local, sin enviar datos a un servicio externo.
- Reescritura y corrección de texto: tareas de parafraseo, ajuste de tono o corrección gramatical en los ocho idiomas soportados, integradas en editores o pipelines de publicación.
- Atención al cliente de bajo coste: conversaciones multi-turno con contexto largo para consultas frecuentes, desplegado en el propio servidor mediante los bindings de Kjarni (Rust, Go o C#) sin dependencia de Python.
- Generación de texto en aplicaciones de escritorio: el ejemplo oficial `qt-local-llm-chat` demuestra una app de chat en Qt Quick con C++ que embebe el modelo, adecuada para productos de escritorio con inferencia local.
- Prototipado e investigación: como modelo base pequeño para experimentos de prompting, evaluación de cuantizaciones o comparación de latencia en CPU frente a GPU, con la ventaja de que los pesos son idénticos a los de Meta.
- Filtrado y clasificación de texto en pipelines: generación de etiquetas, respuestas breves o extracción simple en procesos por lotes donde el coste por token importa más que la precisión máxima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta réplica remite explícitamente a la model card oficial de Meta para datos de entrenamiento, benchmarks y evaluaciones de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,5 GB con pesos en BF16 (1,24 B de parámetros); aproximadamente 0,8-1 GB con la cuantización GGUF Q4_K_M incluida en el repositorio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16 (por ejemplo, RTX 3050, RTX 4060) o 2 GB para Q4_K_M; en entornos de servidor, A100 o H100 son sobredimensionadas para este modelo y no aportan ventaja significativa.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna; también funciona en CPU de portátil, que es el escenario que la model card destaca.
- Opciones de despliegue: librería nativa Kjarni (CLI y bindings en Python, Rust, C#, C++ y Go) con soporte de GPU mediante `--gpu` o `device="gpu"`; los ficheros safetensors y GGUF son compatibles con el ecosistema habitual (llama.cpp, Ollama, vLLM, TGI) aunque la model card solo documenta Kjarni.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card solo indica que la cuantización de 4 bits genera más rápido en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kjarni-ai/Llama-3.2-1B-Instruct (esta réplica) | 1,24 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face + Kjarni | Pesos idénticos a Meta; añade GGUF Q4_K_M y bindings nativos |
| meta-llama/Llama-3.2-1B-Instruct | 1,24 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face (requiere aceptar licencia) | Checkpoint original de Meta, con su model card y benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Misma familia, mayor calidad a cambio de más memoria y cómputo |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva y contexto menor |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo de 1,24 B entrenado por Meta, hereda los sesgos del checkpoint original, que deben consultarse en la model card oficial.
- Riesgo de alucinación: elevado en relación con modelos de mayor tamaño; no es adecuado para tareas que exijan precisión factual alta sin verificación posterior.
- Limitaciones de contexto e idioma: aunque soporta 128.000 tokens, la calidad en contextos muy largos con un modelo de 1,24 B puede degradarse; el multilingüismo oficial se limita a los ocho idiomas listados.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones para uso comercial (incluido el umbral de usuarios mensuales de 700 millones y la obligación de mostrar "Built with Llama"), además de la política de uso aceptable de Meta en `USE_POLICY.md`. Cualquier descarga, vía Kjarni o directa, queda sujeta a la misma licencia.
- Caveats para producción: la réplica no está afiliada ni respaldada por Meta; la cuantización Q4_K_M introduce pérdida de precisión frente a BF16; no se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en integraciones que lo requieran.
- El recuento de parámetros del repositorio no está verificado por el autor de la ficha; las estimaciones de VRAM se basan en el tamaño declarado de 1,24 B y en el tamaño del repositorio (3,3 GB).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Llama-3.2-1B-Instruct
- Modelo base original: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Cuantización GGUF de bartowski: https://huggingface.co/bartowski/Llama-3.2-1B-Instruct-GGUF
- Guía de Kjarni: https://kjarni.ai/blog/local-llm-python-without-ollama/
- Documentación de Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Ejemplos de Kjarni: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo de chat en Qt Quick: https://github.com/kjarni-ai/kjarni-examples/tree/main/qt-local-llm-chat
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
