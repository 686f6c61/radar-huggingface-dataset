# Micrinf/Qwen4-35B-A3B-Trellis-1.9bit-Mac

## Resumen

Qwen4-35B-A3B-Trellis-1.9bit-Mac es una cuantización extrema de 1,9 bits del modelo MoE Qwen4-35B-A3B de Qwen, publicada por Micrinf para su ejecución local en Mac con Apple Silicon mediante su runtime Micrinf y su motor Metal. Es la variante más pequeña de la serie Trellis de Micrinf: ocupa 23,7 GB en disco y requiere aproximadamente 13 GB de memoria con una ventana de contexto de 64K, lo que la sitúa en el rango de equipos Apple M5 con memoria unificada moderada.

El modelo está pensado para inferencia de texto exclusivamente en local, con decodificación especulativa mediante árboles de borrador DFlash 2 verificados por el motor, y ofrece dos cabezas de salida: `korean` (coreano, inglés y código) y `global` (vocabulario completo). Su relevancia radica en que demuestra que un MoE de 35B parámetros totales puede ejecutarse en un Mac con un presupuesto de memoria muy ajustado, a costa de una pérdida de calidad medible frente a cuantizaciones de 2,5 bits o superiores.

La ficha se basa únicamente en la información de la model card y los metadatos de Hugging Face; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), modelo base Qwen4-35B-A3B; cuantización Trellis de 1,9 bits |
| Parametros totales | 35B (según el nombre del modelo base) |
| Parametros activos | 3B (según el sufijo A3B del modelo base) |
| Longitud de contexto | 64K (mencionada en la model card para el cálculo de memoria) |
| Tipos de cuantizacion | Trellis 1,9 bits (pesos por niveles); la serie incluye 2,5, 3,8 y 5,2 bits |
| Idiomas soportados | Coreano (ko) e inglés (en); otros idiomas requieren el modo `global` |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `trellis`) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen4-35B-A3B, un transformer con mezcla de expertos de 35B parámetros totales y 3B activos por token. Micrinf aplica una cuantización Trellis de 1,9 bits con pesos organizados por niveles, que el motor Metal del runtime Micrinf consume directamente. El paquete incluye además un modelo borrador DFlash 2 de Inco AI, distribuido sin modificar, para decodificación especulativa con verificación en árbol, técnica basada en los trabajos publicados de SpecInfer, EAGLE-2 y DDTree. La model card menciona también una tabla de n-gramas y MTP (multi-token prediction) excluidos de los tamaños reportados de los pesos base.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La cuantización se evaluó con la métrica propia KLD-11 sobre 382 documentos de 11 dominios y vocabulario completo, comparando la distribución del siguiente token frente a una referencia BF16 ejecutada en vLLM con los 63 tokens más probables y un bucket para el resto de la probabilidad.

## Capacidades

- Generación de texto en coreano e inglés, con soporte de código en la cabeza `korean`.
- Modo `global` para vocabulario completo, necesario para japonés, chino y otros alfabetos.
- Decodificación especulativa con árboles de borrador DFlash 2 verificados por el motor Metal de Micrinf.
- Ejecución local en Apple Silicon (M5) mediante el runtime Micrinf, con API local compatible con OpenAI y Anthropic.
- Integración con herramientas de programación a través de la API local.
- Modelo solo de texto: no hay capacidades de visión, audio ni multimodalidad.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Asistente de conversación local en Mac: el modelo puede mantener conversaciones multi-turno en coreano o inglés aprovechando la ventana de 64K y un consumo de memoria de unos 13 GB, adecuado para equipos M5 con memoria unificada de 16-24 GB.
- Autocompletado y generación de código en el editor: la cabeza `korean` cubre código y la API local compatible con OpenAI permite conectar herramientas de programación sin salir del equipo.
- Traducción y redacción en coreano-inglés: el par de idiomas nativo del modelo lo hace útil para documentación técnica y correos en esos idiomas, siempre que se acepte la pérdida de calidad de la cuantización de 1,9 bits.
- Procesamiento de documentos largos en local: con 64K de contexto se pueden resumir o extraer información de informes extensos sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Prototipado de aplicaciones con API local: al exponer endpoints compatibles con OpenAI y Anthropic, sirve para probar pipelines de agentes o asistentes antes de migrar a un modelo mayor o a un servidor.
- Evaluación comparativa de cuantizaciones: los datos KLD-11 publicados permiten usar esta variante como referencia de baja huella de memoria frente a las versiones de 2,5 y 3,8 bits en pruebas de calidad-per-tamaño.
- Uso en entornos sin GPU dedicada: al ejecutarse en Metal sobre Apple Silicon, cubre escenarios de desarrollo en portátiles donde no hay acceso a GPUs NVIDIA.

## Benchmarks y rendimiento

La model card publica resultados de cuantización con la métrica KLD-11 (menor es mejor) y la tasa de coincidencia top-1 frente a BF16 (mayor es mejor), comparando con cuantizaciones GGUF de Unsloth e ISTA-DASLab:

| Modelo | Pesos base | KLD-11 `global` | Top-1 agreement |
|---|---:|---:|---:|
| Unsloth UD-IQ1_S | 9,8 GB | 0,4079 | 77,8% |
| Micrinf 1.9bit-Mac | 9,8 GB | 0,3421 | 79,8% |
| Unsloth UD-IQ1_M | 10,8 GB | 0,3543 | 79,8% |
| Unsloth UD-IQ2_XXS | 11,9 GB | 0,2834 | 81,8% |
| Micrinf 2.5bit-Mac | 12,6 GB | 0,1991 | 85,1% |
| ISTA GSQ-RCO IQ2_S | 12,90 GB | 0,2837 | 81,5% |
| Unsloth UD-IQ2_XS | 13,0 GB | 0,2410 | 83,4% |
| ISTA GSQ-RCO IQ3_XXS | 15,05 GB | 0,1883 | 85,6% |
| Unsloth UD-Q2_K_XL | 16,2 GB | 0,1474 | 87,0% |
| Micrinf 3.8bit-Mac | 20,2 GB | 0,0915 | 90,8% |
| Unsloth UD-IQ4_XS | 20,5 GB | 0,0978 | 89,9% |
| Micrinf 5.2bit-Mac | 25,8 GB | 0,0653 | 92,5% |
| Unsloth UD-Q5_K_S | 25,9 GB | 0,0742 | 91,6% |
| Micrinf all-INT8 experts (referencia) | 36,4 GB | 0,0587 | 92,7% |

Los tamaños de Micrinf excluyen la tabla de n-gramas y MTP; los de ISTA-DASLab suman pesos GPU y embeddings. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: aproximadamente 13 GB con contexto de 64K, según la model card; 23,7 GB en disco.
- GPU: Apple M5 con Apple Silicon y Metal; la model card indica que se ejecuta en Micrinf sobre Macs M5.
- GPU de consumo: no hay soporte documentado para GPUs NVIDIA ni para llama.cpp, Ollama, vLLM o TGI; el formato Trellis requiere el runtime Micrinf.
- Despliegue: runtime Micrinf (versión posterior a v0.3.2, que no puede abrir esta edición), con app de chat para Mac y API local compatible con OpenAI y Anthropic.
- Latencia y throughput: no disponibles; la decodificación especulativa con DFlash 2 se menciona como mecanismo de aceleración, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Pesos base | KLD-11 | Top-1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Micrinf 1.9bit-Mac | 9,8 GB | 0,3421 | 79,8% | Apache-2.0 | HF, runtime Micrinf |
| Unsloth UD-IQ1_S | 9,8 GB | 0,4079 | 77,8% | Apache-2.0 (base) | HF, GGUF |
| Unsloth UD-IQ1_M | 10,8 GB | 0,3543 | 79,8% | Apache-2.0 (base) | HF, GGUF |
| Micrinf 2.5bit-Mac | 12,6 GB | 0,1991 | 85,1% | Apache-2.0 | HF, runtime Micrinf |
| Unsloth UD-IQ2_XXS | 11,9 GB | 0,2834 | 81,8% | Apache-2.0 (base) | HF, GGUF |

Frente a las cuantizaciones GGUF de 1 bit de Unsloth, la variante 1.9bit-Mac obtiene mejor KLD (0,3421 frente a 0,4079) con el mismo tamaño de 9,8 GB. Sin embargo, queda por detrás de UD-IQ2_XXS (11,9 GB, KLD 0,2834) y muy lejos de la propia Micrinf 2.5bit-Mac (12,6 GB, KLD 0,1991), que supone solo 2,8 GB más de pesos. La comparativa de parámetros, contexto y rendimiento en tareas estándar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad notable: la model card advierte de que las respuestas en coreano pueden contener errores factuales y palabras incorrectas con más frecuencia que en las ediciones mayores; recomienda 2,5bit o 3,8bit cuando la calidad prime.
- Requiere Micrinf posterior a v0.3.2; las versiones hasta v0.3.2 no pueden abrir esta edición.
- Solo texto: no hay visión, audio ni otras modalidades.
- Idiomas: cobertura nativa de coreano e inglés; para japonés, chino y otros alfabetos hay que usar el modo `global`, y no se garantiza calidad.
- Plataforma: solo Apple Silicon (M5) con Metal; no hay soporte documentado en GPUs NVIDIA ni en runtimes GGUF estándar.
- Licencia Apache-2.0, sin restricciones documentadas para uso comercial; el modelo borrador DFlash 2 se distribuye sin modificar bajo la misma licencia.
- Riesgo de alucinación: no se publican evaluaciones de veracidad ni de seguridad; la cuantización agresiva puede amplificar errores en tareas factuales.
- Sin datos de benchmarks estándar ni de latencia, lo que dificulta estimar el rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-1.9bit-Mac
- Repositorio de Micrinf: https://github.com/Micrinf/micrinf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Micrinf 2.5bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Mac
- Micrinf 3.8bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Mac
- Micrinf 5.2bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Mac
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF#available-files
- Modelo borrador DFlash 2 de Inco AI: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
