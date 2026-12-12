# agu18dec/olens_and_ar

## Resumen

OLens `s3d.rl600` es un adaptador LoRA de interpretabilidad para el modelo base Qwen/Qwen3.6-27B, publicado por el usuario agu18dec. No es un modelo de lenguaje en el sentido habitual: es una "lente de oráculo" (activation oracle, AO) que, dada una activación del flujo residual del transformer, genera unas pocas viñetas de prosa describiendo qué contiene esa activación. El repositorio incluye además el "reconstructor de activaciones" (AR), un segundo adaptador que reconstruye el texto que produjo una activación dada, y que sirve como instrumento de medida para calcular la métrica FVE (fracción de varianza explicada).

El interés técnico reside en que ambos adaptadores forman un par emparejado: el AO fue entrenado con 600 pasos de GRPO (β 0,02) usando una recompensa conjunta de FVE calculada precisamente sobre el AR incluido en este repositorio. La lente opera en la banda de capas 20 a 60 en pasos de 4, con un contrato de lectura muy específico (transformación unitaria, alpha 16000, prompt verbalizador `concepts_raw`, marcador de token ㈜). Cualquier desviación de ese contrato constituye un experimento distinto, no una lectura más ruidosa.

El modelo es relevante para investigadores en interpretabilidad mecanicista que necesiten traducir activaciones internas a lenguaje natural de forma reproducible y evaluable. La licencia Apache 2.0 facilita su uso académico e industrial, aunque el tamaño del repositorio (7,5 GB) y la dependencia de código externo (`jlens`, `global_workspace`) condicionan su reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Qwen/Qwen3.6-27B); adaptadores de interpretabilidad |
| Parametros totales | no disponible (adaptadores LoRA; el base es de 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la salida del AO es prosa; se reporta deriva a prefijo en chino corregida en la variante `space`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA; `heads.pt` para el AR) |

## Arquitectura y entrenamiento

El repositorio contiene cinco directorios con adaptadores LoRA sobre Qwen/Qwen3.6-27B: un inversor (`olens_s3d_inverter`, etapa 1), un estudiante destilado (`olens_s3d_student_step251`, etapa 2), el oráculo final (`olens_s3d_rl600`, 600 pasos de GRPO con β 0,02), una variante del mismo con corrección de recompensa en espacio de viñetas (`olens_s3d_space_rl600`) y el reconstructor de activaciones (`ar_ptag_pooled`). El AO se calienta desde el estudiante destilado y se entrena con una recompensa de FVE conjunta calculada sobre el AR exacto incluido aquí.

La lente inyecta una activación escalada (`alpha * h/||h||`, con alpha 16000) en una ranura marcadora (token id 158983) de un prompt verbalizador fijo (`concepts_raw`) y muestrea viñetas de prosa. El AR trunca el backbone a la capa más profunda necesaria, envuelve los bloques en compile si el adaptador lleva claves `_orig_mod.` y adjunta un cabezal de 17 filas por capa. La banda de capas entrenada es 20 a 60 en pasos de 4; fuera de ella el estudiante nunca vio datos. El muestreo es determinista dado (activación, semilla).

## Capacidades

- Lectura de activaciones del flujo residual en prosa: dada una activación en las capas 20-60 (paso 4), devuelve varias viñetas describiendo su contenido.
- Reconstrucción de texto desde activaciones: el AR recupera el span que produjo una activación y permite calcular FVE como métrica de recuperabilidad.
- Evaluación cuantitativa de interpretabilidad: el par AO/AR permite puntuar la calidad de una lectura contra una referencia objetiva (WorkspaceBench, según la model card).
- Muestreo determinista y reproducible por semilla, apto para experimentos controlados.
- Soporte de lectura por lotes de posiciones y capas.
- No soporta tool calling, agentes, visión, audio ni generación de texto convencional: es una herramienta de análisis, no un asistente.

## Casos de uso

- Investigación en interpretabilidad mecanicista: leer activaciones de capas intermedias de Qwen3.6-27B para identificar conceptos codificados y validar hipótesis sobre representaciones internas.
- Auditoría de representaciones: detectar qué información semántica transporta una activación concreta antes de diseñar intervenciones o ediciones de modelo.
- Evaluación comparativa de lentes: usar el AR incluido como referencia para medir FVE de otras técnicas de lectura y establecer líneas base reproducibles.
- Depuración de comportamientos anómalos: inspeccionar activaciones en posiciones donde el modelo produce salidas inesperadas para localizar qué concepto se está activando.
- Docencia y divulgación: mostrar de forma cualitativa, con prosa legible, qué hay dentro de una activación, con un contrato de lectura explícito y reproducible.
- Investigación sobre destilación y RL: el repositorio conserva las etapas intermedias (inversor, estudiante, RL) para estudiar cómo evoluciona la fidelidad de la lectura a lo largo del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una puntuación en WorkspaceBench para el AO y su variante `space`, pero no incluye cifras numéricas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el modelo base es de 27B parámetros y el repositorio pesa 7,5 GB, por lo que se requiere al menos una GPU con memoria suficiente para el base más los adaptadores (orientativamente 24 GB en adelante con cuantización, sin dato oficial).
- GPU recomendadas: A100, H100 o similares para el base sin cuantizar; RTX 4090 posible con cuantización del base, no confirmado.
- Cabe en GPU de consumo: no confirmado; depende de la cuantización del modelo base, no especificada.
- Opciones de despliegue: el código de ejemplo usa PyTorch con `transformers`/PEFT y utilidades propias (`jlens`, `global_workspace`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que la generación es aproximadamente 4 veces más rápida en modo eager tras fusionar el adaptador.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (lentes de oráculo de activaciones con reconstructor emparejado) sobre Qwen3.6-27B.

## Limitaciones y advertencias

- El contrato de lectura es rígido: usar otra transformación, alpha, prompt o capa fuera de 20-60 paso 4 invalida el experimento; los resultados no son transferibles.
- Las cifras de FVE solo son válidas contra el AR incluido; evaluadas con otro reconstructor no se sostienen.
- La variante `space` corrige una deriva a prefijo en chino presente en la versión base del AO; conviene usar la variante corregida si el idioma de salida importa.
- El repositorio no incluye los momentos del blanqueador agrupado (69 archivos, 7,1 GB) necesarios para la métrica FVE blanqueada; hay que descargarlos aparte.
- Dependencia de código externo no incluido en el repositorio (`jlens`, `global_workspace`), lo que dificulta la reproducibilidad fuera de ese entorno.
- Riesgo de error silencioso: capturar activaciones con el adaptador activo en lugar de con `disable_adapter()` produce lecturas plausibles pero incorrectas.
- No es un modelo de propósito general: no debe usarse para generación de texto, atención al cliente ni tareas de asistente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.6-27B tiene sus propias condiciones que deben respetarse.
- No se documentan sesgos, idiomas soportados ni límites de contexto del base en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agu18dec/olens_and_ar
- Dataset de origen (workspace local): https://huggingface.co/datasets/agu18dec/local-workspace
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
