# mradermacher/Skywork-OR1-7B-Repaired-GGUF

## Resumen

Skywork-OR1-7B-Repaired-GGUF es un repositorio de cuantizaciones estáticas en formato GGUF del modelo Skywork-OR1-7B-Repaired, publicado por el usuario mradermacher. El modelo base procede de rjellis/Skywork-OR1-7B-Repaired, una variante "reparada" del Skywork-OR1-7B de Skywork, orientada a tareas conversacionales y de razonamiento. Este repositorio no entrena ni modifica los pesos: se limita a ofrecer conversiones GGUF listas para usar con motores de inferencia local como llama.cpp, Ollama o servidores compatibles con GGUF.

El interés de la publicación radica en que facilita el despliegue en hardware de consumo de un modelo de aproximadamente 7.600 millones de parámetros mediante cuantizaciones que van desde FP16 hasta Q2_K, pasando por Q3, Q4, Q5, Q6, Q8 e IQ4_XS. Sin embargo, el repositorio tiene metadatos muy escasos: no consta licencia declarada, no se especifican idiomas soportados ni longitud de contexto, y no hay información publicada sobre arquitectura, dataset de entrenamiento o benchmarks. Cualquier evaluación rigurosa deberá remitirse al modelo base y a la model card original.

El repositorio se creó y actualizó en la misma fecha (2027-01-01) y no registra descargas ni "likes", lo que sugiere una publicación reciente y sin validación comunitaria significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Skywork-OR1-7B-Repaired; tipo transformer, no confirmado en la información) |
| Parametros totales | 7.615.616.512 (~7,6 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas) |

## Arquitectura y entrenamiento

No hay información publicada en el repositorio sobre la arquitectura interna del modelo, el número de capas, el mecanismo de atención, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de alineación como RLHF o DPO. Los metadatos de cuantización indican únicamente el proceso de conversión: `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`, lo que confirma que la conversión se hizo desde un checkpoint en formato Hugging Face mediante las herramientas habituales de llama.cpp.

El nombre "Repaired" sugiere que la variante base de rjellis corrige algún problema presente en el Skywork-OR1-7B original, pero el repositorio no documenta qué reparación se aplicó ni sobre qué parámetros o módulos. Tampoco se describe ninguna innovación técnica específica (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como `conversational` y con `endpoints_compatible`.
- Razonamiento: el modelo base Skywork-OR1 está orientado a tareas de razonamiento, aunque el repositorio no detalla el formato de prompting ni si requiere etiquetas think.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo "thinking", visión, audio): no disponibles.

## Casos de uso

- Inferencia local en estaciones de trabajo: usar las cuantizaciones Q4_K_M o Q5_K_M para ejecutar un modelo de 7,6 mil millones de parámetros en una GPU de consumo, reduciendo el requisito de VRAM frente al checkpoint original en FP16.
- Prototipado rápido con llama.cpp: emplear los archivos GGUF directamente en el binario `llama-cli` o `llama-server` para validar prompts conversacionales sin infraestructura de servidor.
- Despliegue con Ollama: importar el GGUF como Model File y exponer una API local compatible con endpoints HTTP para pruebas de integración.
- Evaluación comparativa de cuantizaciones: disponer de 12 niveles de cuantización del mismo modelo permite medir la degradación de calidad entre Q2_K y Q8_0 en tareas de razonamiento.
- Servidores de laboratorio con recursos limitados: usar Q3_K_M o IQ4_XS en máquinas con 8-12 GB de VRAM para tareas de chat o asistencia programática en entornos sin acceso a GPU profesional.
- Integración en pipelines offline: al estar en GGUF y ser compatible con endpoints, puede servir como backend local en herramientas tipo text-generation-webui, LM Studio o servidores compatibles con la API de OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K u otros, ni mediciones de latencia o throughput. El único dato numérico verificable es el tamaño de parámetros (7.615.616.512) y el tamaño total del repositorio (48,5 GB), que agrupa las 12 cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada según parámetros y cuantización):
  - FP16: ~15,2 GB de pesos, ~17-18 GB con overhead de contexto.
  - Q8_0: ~8,1 GB de pesos, ~10 GB con overhead.
  - Q6_K: ~6,2 GB de pesos, ~8 GB con overhead.
  - Q5_K_M: ~5,3 GB de pesos, ~7 GB con overhead.
  - Q4_K_M: ~4,4 GB de pesos, ~6 GB con overhead.
  - Q3_K_M: ~3,5 GB de pesos, ~5 GB con overhead.
  - Q2_K: ~2,8 GB de pesos, ~4 GB con overhead.
  - IQ4_XS: ~4,0 GB de pesos, ~5,5 GB con overhead.
- GPU recomendadas: H100 o A100 40/80 GB para FP16 con contextos largos; RTX 4090 (24 GB) para FP16 con contexto moderado o cualquier cuantización con holgura; RTX 4080/4070 Ti (16 GB) para Q6_K y Q8_0; RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones desde Q3_K_M en adelante en GPUs de 8-12 GB; Q4_K_M (≈4,4 GB de pesos) es la opción más equilibrada para una RTX 3060 12 GB o similar. En GPUs de 6-8 GB, IQ4_XS o Q3_K_M permiten cargar el modelo con contexto reducido.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, text-generation-webui y cualquier servidor compatible con GGUF; el repositorio está etiquetado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Aspecto | Skywork-OR1-7B-Repaired GGUF (mradermacher) | Skywork-OR1-7B (base) | rjellis/Skywork-OR1-7B-Repaired (HF) |
|---|---|---|---|
| Parámetros | 7.615.616.512 | no disponible en la info | no disponible en la info |
| Contexto | no disponible | no disponible | no disponible |
| Formato | GGUF (12 cuantizaciones) | no disponible | checkpoint HF |
| Licencia | no disponible | no disponible | no disponible |
| Rendimiento | no disponible | no disponible | no disponible |
| Disponibilidad | README de la HF | no validado | README de la HF |

No hay datos de benchmarks ni especificaciones del modelo base en la información proporcionada para realizar una comparación cuantitativa fiable. Otras alternativas de tamaño similar (7B) cuantizadas en GGUF podrían ser Qwen2.5-7B-Instruct, Mistral-7B-Instruct o Llama-3.1-8B, pero no se dispone de datos de este modelo para comparar objetivamente.

## Limitaciones y advertencias

- Sin licencia declarada: el repositorio no especifica licencia, por lo que el uso comercial no está autorizado explícitamente hasta que se consulte la licencia del modelo base Skywork-OR1 y del modelo reparado en rjellis/Skywork-OR1-7B-Repaired.
- Metadatos incompletos: el repositorio no indica idiomas soportados, longitud de contexto ni pipeline (`pipeline: no disponible`); puede haber comportamiento inesperado con idiomas distintos del inglés o con contextos largos.
- Sin benchmarks ni validación comunitaria: 0 descargas y 0 likes; no hay evidencia pública de calidad ni de la eficacia de la "reparación".
- Riesgo de alucinación: al no haber evaluación publicada del modelo reparado, el riesgo de alucinación no está cuantificado.
- La etiqueta "Repaired" no viene acompañada de documentación: no se detalla qué problema se corrigió ni cómo.
- Cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar significativamente el razonamiento; para tareas sensibles se recomienda Q4_K_M o superior.
- El repositorio ocupa 48,5 GB porque incluye todas las cuantizaciones; si solo se necesita una, conviene descargar únicamente el archivo correspondiente.
- Fecha de creación muy reciente: el contenido puede cambiar sin aviso y no hay historial de versiones validado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Skywork-OR1-7B-Repaired-GGUF
- Modelo base en HF (referenciado en el README): https://huggingface.co/rjellis/Skywork-OR1-7B-Repaired
- Skywork-OR1-7B (modelo original de Skywork, no citado en la información pero relevante): https://huggingface.co/Skywork/Skywork-OR1-7B
