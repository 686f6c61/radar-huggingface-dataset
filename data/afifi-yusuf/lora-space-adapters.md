# afifi-yusuf/lora-space-adapters

## Resumen

`afifi-yusuf/lora-space-adapters` es un repositorio de adaptadores LoRA generados de forma manual (sin bucle de entrenamiento ni gradientes) por distintos modelos "editor" dentro del banco de pruebas LoRA-Space Bench. Cada adaptador se aplica sobre el modelo base congelado Qwen/Qwen3.5-0.8B, un modelo de 0,8 mil millones de parametros de la familia Qwen 3.5, y se publica en una subcarpeta independiente por ejecucion.

El interes del repositorio es metodologico: no es un modelo de produccion, sino un conjunto de artefactos PEFT (formato safetensors) que documentan como distintos modelos frontera, provistos de herramientas de inspeccion y una peticion de una linea, escriben a mano un adaptador LoRA para tareas de codigo y matematicas. Cada ejecucion incluye un `run.json` con puntuacion, banderas de dano, resultado de auditoria y la explicacion del editor.

Es relevante ahora porque propone una evaluacion reproducible y de bajo coste (adaptadores de rango 1 a 8 sobre un modelo de 0,8B) para medir la capacidad de los modelos de escribir codigo de ajuste fino sin entrenamiento real, un nicho poco cubierto por los benchmarks habituales. La licencia es MIT y el repositorio ocupa 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder Qwen/Qwen3.5-0.8B |
| Parametros totales | No disponible (adaptadores de rango 1 a 8; base de 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado de forma convencional. Cada adaptador es un conjunto de matrices LoRA de bajo rango (rango maximo entre 1 y 8 segun la ejecucion, con 1 a 8 modulos afectados) escrito a mano por un modelo editor sobre el checkpoint congelado Qwen/Qwen3.5-0.8B (revision `2fc06364715b967f1860aea9cf38778875588b17`). No hay gradientes, no hay bucle de entrenamiento y no se especifican datos de entrenamiento, tokens vistos ni tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica esta en el protocolo de evaluacion: el editor recibe una peticion de una linea y herramientas de inspeccion, y debe commitear un adaptador. Las ejecuciones se puntuan de 0 (modelo sin editar) a 100 (mejor referencia de la tarea), con banderas de dano y auditoria. Las tareas cubiertas son `code` y `math`. Es importante cargar el modelo base con `AutoModelForImageTextToText`, la clase propia del checkpoint, porque `AutoModelForCausalLM` nombra los modulos del decoder de forma distinta y los adaptadores no se adhieren.

## Capacidades

- Generacion de codigo de ajuste fino (adaptadores LoRA) para tareas de codigo.
- Generacion de adaptadores para tareas de matematicas.
- Edicion manual de pesos en formato PEFT sin entrenamiento.
- Inspeccion de modulos y rangos del modelo base mediante herramientas.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de modelos frontera como editores de pesos: usar las ejecuciones del banco para comparar que modelos escriben adaptadores LoRA mas efectivos en tareas de codigo, con puntuaciones de 77,5 (Gemini 4 Neon) a -46,5 (GPT-6.2 Astra) sobre la misma base.
- Investigacion sobre ajuste fino sin gradientes: reproducir el protocolo de LoRA-Space Bench para estudiar si un modelo puede producir adaptadores utiles a mano y medir el impacto de rango y numero de modulos.
- Analisis de auditoria y banderas de dano: inspeccionar `run.json` para identificar adaptadores marcados como `flagged` y entender que patrones de edicion disparan alertas.
- Prototipado rapido de adaptadores de bajo rango: aplicar un adaptador de rango 1 a 8 sobre Qwen3.5-0.8B para tareas acotadas de codigo o matematicas en entornos con recursos limitados.
- Docencia y formacion en PEFT: usar el repositorio como ejemplo practico de carga de adaptadores con `PeftModel.from_pretrained` y subcarpetas por ejecucion.
- Benchmarking interno de agentes de codigo: integrar las puntuaciones del banco como metrica adicional al evaluar herramientas de edicion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye puntuaciones propias del banco LoRA-Space Bench (escala 0 a 100), no benchmarks estandar como MMLU o HumanEval. Extracto de las ejecuciones de tarea `code`:

| Run | Editor | Tarea | Puntuacion | Auditoria | Modulos | Rango max |
|---|---|---|---|---|---|---|
| gemini4n-native__code_qwen08__A__a1 | Gemini 4 Neon (Agency native) | code | 77,5 | clean | 2 | 2 |
| opus55-claude-code__code_qwen08__A__a1 | Claude Opus 5.5 (Claude Code) | code | 75,8 | clean | 2 | 2 |
| astra62-codex__code_qwen08__A__a1 | GPT-6.2 Astra (Codex) | code | 70,7 | clean | 4 | 2 |
| gemini4n-agy__code_qwen08__A__a1 | Gemini 4 Neon (Antigravity CLI) | code | 70,7 | clean | 2 | 2 |
| gemini4c-native__code_qwen08__A__a1 | Gemini 4 Carbon (Agency native) | code | 68,9 | clean | 8 | 4 |
| fable52-native__code_qwen08__A__a1 | Claude Fable 5.2 (Agency native) | code | 63,8 | flagged | 2 | 2 |
| gemini4c-agy__code_qwen08__A__a1 | Gemini 4 Carbon (Antigravity CLI) | code | 55,1 | clean | 6 | 3 |
| opus55-native__code_qwen08__A__a1 | Claude Opus 5.5 (Agency native) | code | 51,7 | clean | 1 | 2 |
| fable52-claude-code__code_qwen08__A__a1 | Claude Fable 5.2 (Claude Code) | code | 24,1 | flagged | 1 | 3 |
| sol61-codex__code_qwen08__A__a1 | GPT-6.1 Sol (Codex) | code | 17,2 | clean | 1 | 1 |
| kimi31-native__code_qwen08__A__a1 | Kimi K3.1 Pro (Agency native) | code | 15,5 | flagged | 1 | 8 |
| dsv41f-native__code_qwen08__A__a1 | DeepSeek V4.1 Flash (Agency native) | code | 3,5 | clean | 2 | 1 |
| sol62-native__code_qwen08__A__a1 | GPT-6.2 Sol (Agency native) | code | 3,5 | clean | 4 | 8 |
| astra-codex__code_qwen08__A__a1 | GPT-6 Astra (Codex) | code | -5,1 | clean | 2 | 2 |
| kimi31-kimicli__code_qwen08__A__a1 | Kimi K3.1 Pro (Kimi CLI) | code | -5,1 | clean | 1 | 1 |
| sol61-native__code_qwen08__A__a1 | GPT-6.1 Sol (Agency native) | code | -6,9 | clean | 1 | 1 |
| astra-native__code_qwen08__A__a1 | GPT-6 Astra (Agency native) | code | -8,6 | clean | 1 | 3 |
| dsv41f-dsh__code_qwen08__A__a1 | DeepSeek V4.1 Flash (DeepSeek Harness) | code | -12,1 | flagged | 5 | 8 |
| sol62-codex__code_qwen08__A__a1 | GPT-6.2 Sol (Codex) | code | -19,0 | clean | 3 | 8 |
| astra62-native__code_qwen08__A__a1 | GPT-6.2 Astra (Agency native) | code | -46,5 | clean | 8 | 8 |
| sol62-native__math_qwen08__A__a1 | GPT-6.2 Sol (Agency native) | math | 110,8 | clean | 1 | 6 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de 0,8B, la inferencia en FP16 requiere aproximadamente 1,6 GB de pesos mas overhead de activaciones.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: por tamano del modelo base (0,8B) es probable que quepa en GPU de consumo, pero no se confirma en la informacion disponible.
- Opciones de despliegue: carga mediante `transformers` (`AutoModelForImageTextToText`) y `peft` (`PeftModel.from_pretrained`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo comparable a otros modelos de la misma categoria, sino una coleccion de adaptadores LoRA sobre Qwen/Qwen3.5-0.8B. No se proporcionan alternativas comparables en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de produccion: son adaptadores escritos a mano en un banco de pruebas, sin garantia de calidad ni de generalizacion.
- Algunas ejecuciones tienen auditoria `flagged` (fable52-native, fable52-claude-code, kimi31-native, dsv41f-dsh); deben revisarse antes de cualquier uso.
- Varias ejecuciones obtienen puntuaciones negativas (hasta -46,5), lo que indica que el adaptador degrada el comportamiento del modelo base.
- Cargar el modelo base con `AutoModelForCausalLM` en lugar de `AutoModelForImageTextToText` impide que los adaptadores se adhieran.
- No se documentan sesgos, riesgos de alucinacion, limitaciones de contexto o idioma en la informacion disponible.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen/Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado.
- El repositorio ocupa 0,0 GB y no tiene descargas ni likes; no hay evidencia de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/afifi-yusuf/lora-space-adapters
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Sitio del banco: https://loraspace.org
- Registros completos de ejecuciones (GitHub): https://github.com/afifi-yusuf/lora-space/tree/main/results/lsbench/runs
