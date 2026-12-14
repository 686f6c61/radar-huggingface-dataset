# ash01825/nemotron-3.5-lightning-auditor-sft

## Resumen

Nemotron 3.5 Lightning auditor (SFT only) es un ajuste fino supervisado del modelo NVIDIA Nemotron 3.5 Lightning 30B-A3B, desarrollado por el usuario ash01825 con la herramienta Halo 1.3.1 en el marco de la competición White Circle Halo (pista `ft-nemotron`). Su tarea es auditar cifras en informes SEC y en artículos de ensayos clínicos: antes de responder, el modelo escribe un pequeño script de Python con la herramienta `run_python`, lee la salida y devuelve un veredicto en JSON (`CLEAN` o `ERROR_FOUND` con el valor reportado, el valor calculado y el tipo de error).

El modelo parte de una arquitectura híbrida Nemotron H (atención y capas Mamba/SSM) con 31.577.940.288 parámetros totales en los pesos, en la variante 30B-A3B de tipo MoE, y se distribuye en safetensors con un tamaño de repositorio de 63,2 GB. El ajuste se hizo con LoRA de rango 32 sobre atención, proyecciones de entrada y salida de Mamba y los MLP de expertos, durante 1 época sobre 2.133 filas del dataset `halo-audit-sft`, entrenado en 4×B200 en Modal.

Es relevante como ejemplo de post-entrenamiento orientado a una tarea de verificación numérica con tool calling y salida estructurada, y porque publica una evaluación honesta en la que el modelo mejora mucho la detección de errores frente a la base (F1 de errores 0,535 frente a 0,189) a costa de degradar GSM8K e IFEval. Este checkpoint es solo SFT; el modelo final con GRPO offline se publica por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (híbrida: atención + Mamba/SSM, MoE) |
| Parametros totales | 31.577.940.288 (según metadatos del Hub) |
| Parametros activos | 30B-A3B (denominación del modelo base; no se detalla el reparto exacto de expertos) |
| Longitud de contexto | 65.536 tokens en el ejemplo de servicio (`--max-model-len 65536`) |
| Tipos de cuantizacion | no disponible (el repo se distribuye en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | en |
| Licencia | nvidia-open-model-license (etiquetada como `license: other` en la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron 3.5 Lightning 30B-A3B en BF16, una arquitectura Nemotron H que combina capas de atención con capas de estado (Mamba/SSM); el ejemplo de servicio de vLLM exige `--mamba-ssm-cache-dtype float32`, lo que confirma la presencia de caché de estado SSM. Sobre esa base se aplicó un LoRA de rango 32 en las capas de atención, en las proyecciones de entrada y salida de Mamba y en los MLP de expertos, durante 1 época sobre 2.133 filas del dataset `ash01825/halo-audit-sft`, con 4×B200 en Modal.

Los datos de entrenamiento son auditorías generadas por un profesor (Qwen3.8-27B servido en Nebius Token Factory) y conservadas solo cuando resultaban verificadas. El checkpoint aquí descrito no incluye la fase de GRPO: el modelo final aplica un GRPO offline con un LoRA nuevo de rango 32 sobre el modelo SFT fusionado, KL 0,04, tasa de aprendizaje 1e-5, 163 pasos sobre 1.300 grupos, con una recompensa determinista más 0,15 × una puntuación de White Circle sobre la explicación. La innovación principal no es arquitectónica sino de flujo: el modelo intercala una llamada a herramienta (`run_python`) antes de emitir el veredicto JSON, con parser de tool calling `qwen3_coder` y parser de razonamiento `nemotron_v3`.

## Capacidades

- Generación de texto conversacional en inglés con salida estructurada en JSON (`CLEAN` o `ERROR_FOUND` con valores reportados, calculados y tipo de error).
- Tool calling / function calling: invoca la herramienta `run_python` para calcular y comprobar cifras antes de responder.
- Razonamiento multi-paso dentro de una auditoría: extracción de cifras, escritura de script, lectura de salida y veredicto.
- Auditoría numérica de informes SEC y de artículos de ensayos clínicos.
- Detección de errores de redondeo (rounding traps) en los documentos auditados.
- Razonamiento matemático básico (GSM8K 85,5% en la evaluación publicada).
- Seguimiento de instrucciones de formato (IFEval prompt-strict 60,2%).
- No se documentan capacidades de visión, audio ni modo thinking explícito; la evaluación se realizó con thinking desactivado.

## Casos de uso

- Revisión de informes financieros: el modelo recibe un extracto de un filing SEC y comprueba que los totales, márgenes y variaciones cuadran con las partidas citadas, devolviendo las discrepancias en JSON para que un analista las revise.
- Control de calidad de ensayos clínicos: audita tablas de resultados y cifras de eficacia o eventos adversos en artículos, señalando valores que no se corresponden con los cálculos; útil como primera pasada antes de la revisión humana.
- Pre-publicación de documentos regulados: se integra en un pipeline que marca cifras sospechosas antes de enviar un informe a revisión, reduciendo el trabajo manual de comprobación aritmética.
- Extracción verificada de datos: al obligar al modelo a calcular con Python y devolver el valor reportado frente al calculado, sirve para construir datasets de auditoría con trazabilidad del error.
- Evaluación de proveedores de datos financieros: permite contrastar de forma automatizada cifras reportadas por distintas fuentes y clasificar las discrepancias por tipo de error.
- Asistente interno para equipos de compliance: responde con un veredicto estructurado y una explicación breve, adecuado para flujos donde la decisión final la toma una persona.
- Investigación sobre post-entrenamiento: como checkpoint SFT publicado con su dataset y scripts de evaluación, sirve de referencia para reproducir experimentos de SFT + GRPO con verificación determinista.

## Benchmarks y rendimiento

Evaluación en el conjunto de test reservado `ash01825/halo-audit-eval` (408 documentos), 3 semillas, thinking desactivado, media ± desviación típica:

| Metrica | Base | Este modelo (SFT) | SFT + GRPO |
|---|---:|---:|---:|
| Error F1 | 0,189 ± 0,036 | 0,535 ± 0,015 | 0,499 ± 0,018 |
| Respuestas utilizables | 46,8% | 89,4% | 94,3% |
| Falsas alarmas en documentos limpios respondidos | 33,6% | 47,4% | 27,9% |
| Tramos de redondeo clasificados como CLEAN (de 27 ejecuciones) | 6 | 18 | 23 |
| GSM8K (200) | 91,7% | 85,5% | 88,2% |
| IFEval prompt-strict (200) | 73,3% | 57,2% | 60,2% |

En los 8 errores reales publicados del conjunto de test, este modelo encuentra un error correcto en 1 de cada 3 casos, según la semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica servir el modelo en una única GPU de 80 GB (H200 o B200) con vLLM; no se documentan cuantizaciones que reduzcan el requisito.
- GPU recomendadas: H200 o B200 de 80 GB; el entrenamiento se realizó en 4×B200.
- Cabe en GPU de consumo: no disponible; con 31.577.940.288 parámetros en BF16 no es viable en GPUs de consumo sin cuantización, y no se publican versiones GGUF.
- Opciones de despliegue: vLLM con la imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.1`, con `--tensor-parallel-size 1`, `--mamba-ssm-cache-dtype float32`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder`, `--reasoning-parser nemotron_v3` y `--max-model-len 65536`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Error F1 (test) | Respuestas utilizables | Licencia |
|---|---|---:|---:|---:|---|
| Este modelo (SFT) | 31.577.940.288 | 65.536 | 0,535 ± 0,015 | 89,4% | nvidia-open-model-license |
| Nemotron 3.5 Lightning auditor (SFT + GRPO) | mismos pesos base | 65.536 | 0,499 ± 0,018 | 94,3% | nvidia-open-model-license |
| NVIDIA Nemotron 3.5 Lightning 30B-A3B (base) | 30B-A3B | no disponible | 0,189 ± 0,036 | 46,8% | nvidia-open-model-license |

La comparación con modelos de la misma categoría fuera de esta familia (por ejemplo, auditores numéricos de otros autores) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Uso previsto como señalizador para revisión humana, no como decisor: la propia model card indica "use it to flag numbers for a person to check, not to decide".
- Elevada tasa de falsas alarmas: 47,4% en documentos limpios que respondió, con especial incidencia en artículos clínicos (51% de los limpios) frente a filings (14%).
- Marca diferencias cuya explicación está en una nota al pie fuera del extracto pegado, lo que genera falsos positivos evitables.
- Degradación frente a la base en capacidades generales: GSM8K baja de 91,7% a 85,5% e IFEval prompt-strict de 73,3% a 60,2%.
- Baja cobertura de errores reales: en los 8 errores publicados del test encuentra un error correcto en 1 de cada 3 casos según la semilla.
- Solo inglés; no se documenta soporte multilingüe.
- Licencia `nvidia-open-model-license`: es necesario revisar sus términos antes de cualquier uso comercial, y la model card la califica explícitamente como de uso en investigación.
- Riesgo de alucinación en la explicación del error: aunque el veredicto se apoya en la salida de Python, el texto explicativo puede contener afirmaciones no verificadas.
- Requiere el protocolo de sistema, el esquema de la herramienta `run_python` y el sandbox de Python del repositorio del autor; sin ese entorno el comportamiento esperado no está garantizado.
- Es un checkpoint intermedio (época 1 de SFT); el autor recomienda el modelo con GRPO para producción por su menor tasa de falsas alarmas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ash01825/nemotron-3.5-lightning-auditor-sft
- Modelo final con GRPO: https://huggingface.co/ash01825/nemotron-3.5-lightning-auditor-grpo
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de SFT: https://huggingface.co/datasets/ash01825/halo-audit-sft
- Dataset de evaluación: https://huggingface.co/datasets/ash01825/halo-audit-eval
- Dataset de GRPO: https://huggingface.co/datasets/ash01825/halo-audit-grpo
- Writeup: https://huggingface.co/spaces/ash01825/nemotron-auditor-writeup
- Repositorio Halo (herramienta de post-entrenamiento): https://github.com/whitecircle/halo
- Repositorio del autor con protocolo y sandbox: https://github.com/ash01825/halo (rama `work`)
- Imagen de vLLM para servir el modelo: `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.1`
