# JoelPrince26/tetrascribe-qwen3.5-4b

## Resumen

TetraScribe (qwen3.5-4b) es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por JoelPrince26, que convierte una intención de seguridad expresada en lenguaje natural (o un log JSON de eventos de runtime) en una política `TracingPolicy` de Tetragon para seguridad de runtime en Kubernetes basada en eBPF. El modelo está diseñado con un enfoque "audit-first": por defecto genera políticas de auditoría y rechaza peticiones peligrosas, ambiguas o no soportadas mediante la línea `# CANNOT_GENERATE: <reason>`.

La relevancia de este modelo radica en su especialización vertical: en lugar de ser un asistente generalista, está entrenado específicamente para generar YAML de políticas Tetragon válidas según el esquema CRD, con una convención de verbos clara (auditoría por defecto, `Sigkill` para kill/terminate, `Override` con `argError: -1` para block/deny/prevent) y un conjunto cerrado de hooks soportados (siete hooks de Tetragon v1.8.0). Incluye además un verificador externo (`tetrascribe`) que valida sintaxis, esquema CRD, catálogo de hooks, lint, read-back y replay antes de aplicar la política.

El adaptador se distribuye en formato PEFT (safetensors) y como adaptador GGUF para llama.cpp, lo que permite ejecutarlo en CPU de portátil. El repositorio ocupa 4,0 GB y acumula 1017 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B) con adaptador LoRA; layout `Qwen3_5ForConditionalGeneration` (`model.language_model.layers`) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors (PEFT) y GGUF f16 (`gguf/tetrascribe-lora-f16.gguf`); el modelo base puede cuantizarse (el ejemplo de la model card usa Q4_0 de bartowski) |
| Idiomas soportados | Inglés, hindi, tamil, bengalí, español, telugu, marathi, kannada, malayo, guyaratí, francés, alemán y portugués (la model card lista 13 idiomas; los tags de Hugging Face listan 5: en, hi, ta, bn, es) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA) y GGUF (adaptador LoRA f16) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64, con dropout 0,05, aplicado sobre las proyecciones `down_proj`, `gate_proj`, `k_proj`, `o_proj`, `q_proj`, `up_proj` y `v_proj` del modelo base Qwen/Qwen3.5-4B. El entrenamiento se realizó con Adaption AutoScientist (run `3b008ef6-25cf-4fcf-91cb-3c9d5d0ee9fe`) durante 5 épocas y 340 pasos de optimizador, con una pérdida de entrenamiento que descendió de 1,17 a 0,29 y una pérdida de evaluación final de 0,49 (según `trainer_state.json` incluido en el repositorio).

Esta es la iteración 3 del adaptador, entrenada sobre 16.204 filas del dataset `JoelPrince26/tetrascribe-data`: filas de la iteración 2 más filas de traducción de Adaption en ocho idiomas adicionales, reescrituras "messy Adapt", rechazos "Invent" y filas de reparación. La iteración 3 sustituyó a la iteración 2 (run `ba00cafe-1db9-4050-b1cf-d7cc5a8fcda6`) únicamente porque cumplió las cuatro condiciones pre-registradas en `release/v3_preregistration.md` (diferencia en la métrica principal de +0,6 puntos y T8 de 61 frente a 55 sobre 100). Las iteraciones 1 y 2 permanecen disponibles en las etiquetas `v1` y `v2` del repositorio.

Un detalle técnico importante: el adaptador se entrenó sobre el layout `Qwen3_5ForConditionalGeneration`, por lo que el modelo base debe cargarse con `AutoModelForImageTextToText`; si se carga con `AutoModelForCausalLM`, se construye el layout solo de texto y el adaptador no se acopla.

## Capacidades

- Generación de políticas `TracingPolicy` de Tetragon en YAML a partir de una intención de seguridad en lenguaje natural o de un log JSON de eventos de runtime sospechosos.
- Contrato de salida estricto: exactamente un documento YAML de `TracingPolicy` (o `TracingPolicyNamespaced` con `metadata.namespace` cuando se nombra un namespace), sin bloque de código ni prosa; o bien una línea `# CANNOT_GENERATE: <reason>` para peticiones peligrosas, ambiguas o no soportadas.
- Convención de verbos: ausencia de verbo de enforcement implica auditoría (eventos publicados, sin `matchActions`); kill o terminate implican `Sigkill`; block, deny o prevent implican `Override` con `argError: -1`. `tcp_connect` no se puede sobrescribir, por lo que cualquier enforcement ahí es `Sigkill`. Un nombre de binario desnudo se resuelve a su ruta habitual (`curl` es `/usr/bin/curl`).
- Hooks soportados (copiados de los ejemplos de Tetragon v1.8.0): `security_file_permission`, `security_bprm_check`, `tcp_connect`, `sys_mount`, `sys_ptrace`, `sys_setuid`, `sys_pivot_root`. Cualquier otro hook se rechaza.
- Capacidad multilingüe: la model card declara 13 idiomas (en, hi, ta, bn, es, te, mr, kn, ml, gu, fr, de, pt), aunque los tags de Hugging Face solo listan cinco.
- Modo de razonamiento desactivable: los ejemplos usan `enable_thinking=False` en `apply_chat_template` y `--reasoning off` en llama-server.
- No se mencionan capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Generación asistida de políticas de auditoría en Kubernetes: un analista de seguridad describe en lenguaje natural una intención (por ejemplo, "alertar sobre lecturas de /etc/shadow en pods con la etiqueta app=web") y el modelo produce el YAML de `TracingPolicy` correspondiente con el hook `security_file_permission`, listo para revisión humana antes de aplicarse.
- Conversión de logs JSON de runtime en políticas: a partir de un log corto de eventos sospechosos, el modelo propone una política que capture ese patrón de eventos, útil para equipos que quieren pasar de detección reactiva a monitorización proactiva.
- Revisión y validación de políticas existentes: combinado con el verificador `tetrascribe --file policy.yaml`, que comprueba sintaxis, esquema CRD, catálogo de hooks, lint, read-back y replay, el modelo sirve como primer paso de un flujo "proponer, verificar, aplicar".
- Formación y concienciación en seguridad: al aceptar peticiones en 13 idiomas y rechazar peticiones peligrosas o ambiguas con un motivo explícito, el modelo puede usarse en entornos de formación para que los analistas practiquen la redacción de intenciones de seguridad y vean cómo se traducen a políticas.
- Integración en pipelines de CI/CD de seguridad: el adaptador GGUF permite ejecutar el modelo en CPU de portátil o en runners sin GPU, de modo que un pipeline puede generar y verificar políticas en cada cambio de configuración de seguridad.
- Prototipado de reglas de enforcement controlado: para casos donde se requiere `Sigkill` o `Override`, el modelo aplica la convención de verbos y marca explícitamente las restricciones (por ejemplo, `tcp_connect` solo admite `Sigkill`), lo que ayuda a evitar configuraciones inválidas antes de llegar al clúster.
- Despliegue en entornos con requisitos de soberanía de datos: al ser un adaptador Apache-2.0 ejecutable en local con llama.cpp y el modelo base Qwen3.5-4B, puede desplegarse sin depender de APIs externas.

## Benchmarks y rendimiento

La model card describe un protocolo de evaluación con ítems de test congelados, decodificación greedy, razonamiento desactivado y `max_new_tokens` 700, comparando cinco brazos: `base_zero` (modelo base solo con la petición), `base_fewshot` (modelo base con contrato de salida, catálogo de hooks y cuatro ejemplos), `tuned` (TetraScribe solo con la petición), `frontier_zero` y `frontier_fewshot` (qwen3.5-397b, unas 100 veces más grande, misma familia). Sin embargo, en la información proporcionada no se incluyen los valores numéricos de esos brazos, salvo la referencia a T8 de 61 frente a 55 sobre 100 en la comparación entre iteraciones 2 y 3.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el recuento de parámetros del repo no está verificado y no se debe inferir tamaño de pesos ni VRAM a partir de él).
- GPU recomendadas: no disponible en la información proporcionada.
- Ejecución en consumer GPU: no disponible. La model card documenta explícitamente la ejecución en CPU de portátil con llama.cpp usando el adaptador GGUF f16 y un GGUF Q4_0 del modelo base.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora gguf/tetrascribe-lora-f16.gguf --reasoning off --temp 0 --top-k 1`), transformers + PEFT (cargando el base con `AutoModelForImageTextToText`), y el verificador `tetrascribe` instalable desde `git+https://github.com/joelprince2601/tetrascribe`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TetraScribe (qwen3.5-4b) | No disponible (adaptador LoRA sobre Qwen3.5-4B) | No disponible | Generación de políticas Tetragon/eBPF | Apache-2.0 | Hugging Face, GGUF, Colab, Space |
| Qwen/Qwen3.5-4B (base) | No disponible | No disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| qwen3.5-397b | No disponible | No disponible | Modelo generalista de frontera, ~100 veces mayor | No disponible | Usado como brazo de comparación en la evaluación |

La model card no ofrece una comparativa con modelos especializados en generación de políticas de seguridad; la única comparación documentada es frente al modelo base y frente a qwen3.5-397b en el protocolo de evaluación descrito.

## Limitaciones y advertencias

- Uso previsto restringido: "proponer, verificar, aplicar". Un humano debe revisar el YAML y el informe del verificador antes de que nada llegue al clúster; no está pensado para enforcement desatendido en producción.
- Riesgo de alucinación: aunque el contrato de salida y el verificador mitigan el problema, el modelo puede generar políticas sintácticamente válidas pero semánticamente incorrectas; por eso se exige la verificación con `tetrascribe`.
- Cobertura de hooks limitada: solo se soportan siete hooks de Tetragon v1.8.0; cualquier otro se rechaza con `# CANNOT_GENERATE`.
- Restricción de `tcp_connect`: no se puede sobrescribir, por lo que cualquier enforcement en ese hook se traduce en `Sigkill`, lo que puede ser demasiado agresivo en algunos entornos.
- Discrepancia en idiomas: la model card declara 13 idiomas, pero los tags de Hugging Face solo listan cinco (en, hi, ta, bn, es); conviene validar el comportamiento en los idiomas no listados en los tags.
- Dependencia del layout del modelo base: cargar el base con `AutoModelForCausalLM` en lugar de `AutoModelForImageTextToText` impide que el adaptador se acople.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia Apache-2.0 según la model card; conviene verificar los términos del modelo base antes de un despliegue comercial.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Limitaciones de contexto: la longitud de contexto no está disponible, lo que impide evaluar el comportamiento con logs JSON extensos.

## Enlaces

- Hugging Face: https://huggingface.co/JoelPrince26/tetrascribe-qwen3.5-4b
- Repositorio GitHub: https://github.com/joelprince2601/tetrascribe
- Pre-registro de la release v3: https://github.com/joelprince2601/tetrascribe/blob/main/release/v3_preregistration.md
- Notebook de Colab: https://colab.research.google.com/github/joelprince2601/tetrascribe/blob/main/notebooks/tetrascribe_colab.ipynb
- Space verificador: https://huggingface.co/spaces/JoelPrince26/tetrascribe
- Salidas de evaluación: https://joelprince2601.github.io/tetrascribe/
- Workflow de CI del snippet: https://github.com/joelprince2601/tetrascribe/blob/main/.github/workflows/snippet.yml
- Dataset: https://huggingface.co/datasets/JoelPrince26/tetrascribe-data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- GGUF del base (bartowski): https://huggingface.co/bartowski/Qwen_Qwen3.5-4B-GGUF
