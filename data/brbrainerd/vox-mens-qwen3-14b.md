# brbrainerd/vox-mens-qwen3-14b

## Resumen

vox-mens-qwen3-14b es un adaptador QLoRA publicado por el usuario brbrainerd (asociado al ecosistema Vox) que se monta sobre el modelo base Qwen/Qwen3-14B. Su propósito es especializar al modelo en la generación de código en Vox, un lenguaje de programación propio del proyecto Vox Lang, para el que el Qwen3-14B original produce código que no compila o tiene errores de tipos. El adaptador corrige patrones sintácticos concretos del lenguaje y se distribuye con licencia Apache 2.0.

El modelo forma parte de la línea "Vox MENS" (hub-and-spoke), en la que distintos tamanos de modelo comparten un mismo "spoke" o especialidad (vox-lang) y se marcan con un estado de validación ("gate"). En este caso el gate figura como "passed", aunque la propia model card lo etiqueta como "superseded": ha sido reemplazado por la generación posterior Vox Mens Qwen3.5 / Qwen3.8 (de 0,8B a 27B) y se conserva solo por compatibilidad hacia atrás.

Se trata de un adaptador, no de un modelo completo: el repositorio ocupa 0,5 GB y requiere descargar el Qwen3-14B base para funcionar. Su relevancia es acotada y muy específica: sirve como referencia de cómo un ajuste fino ligero (QLoRA sobre 14B) puede mejorar la tasa de acierto en un lenguaje de dominio muy concreto sin reentrenar el modelo desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador QLoRA sobre transformer Qwen3-14B (modelo base denso) |
| Parametros totales | 14B en el modelo base; el adaptador no declara su numero de parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del Qwen3-14B base; no declarada en la ficha) |
| Tipos de cuantizacion | QLoRA implica cuantizacion del base durante el entrenamiento; no se detallan formatos de inferencia |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | adaptador PEFT/QLoRA (libreria "vox"; el repo pesa 0,5 GB); no se declara safetensors ni GGUF |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA sobre el checkpoint Qwen3-14B (revision 40c069824f4251a91eefaf281ebe4c544efd3e18). Qwen3-14B es un transformer denso de 14.000 millones de parametros con modos de razonamiento ("thinking" y "non-thinking"); el adaptador preserva ambos modos, ya que los benchmarks separan la evaluacion de generacion de codigo (non-thinking) de las comprobaciones de razonamiento (thinking). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La innovacion tecnica principal no esta en la arquitectura sino en el dominio: el adaptador se especializa en vox-lang, un lenguaje con sintaxis propia (funciones `fn ... to tipo`, `let mut`, `List[int]`, `len(xs)`). El entrenamiento usa el corpus "vox-mens-data-vox-lang" y se evalua contra el banco "vox-mens-heldout-bench". El pico de memoria medido durante el entrenamiento del 14B fue de 54.020 MiB (unos 52,7 GB), lo que indica que requiere una GPU de gran capacidad (A100/H100 de 80 GB o similar) para reproducir el ajuste.

## Capacidades

- Generacion de codigo en Vox (vox-lang): funciones, estructuras de control, listas, busqueda binaria, validacion de triangulos y definicion de acciones.
- Correccion de errores sintacticos y de tipos que el Qwen3-14B base comete en Vox (por ejemplo, uso incorrecto de `Vec[int]` frente a `List[int]`, o `xs.len()` frente a `len(xs)`).
- Razonamiento en modo thinking: mantiene capacidades aritmeticas y de razonamiento del base (evaluadas en gsm8k_think, math500_think y vox_think).
- Generacion de texto general heredada del Qwen3-14B base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (se heredaria del base, pero no se declara).
- Capacidades de agente y razonamiento multi-paso: no declaradas especificamente para el adaptador.
- Capacidades multilingues: limitadas a ingles segun la model card.
- Capacidad especial: modo thinking y non-thinking heredados de Qwen3.

## Casos de uso

- Generacion de codigo Vox para el ecosistema Vox Lang: el adaptador produce funciones que compilan en vox-lang, algo que el Qwen3-14B base no consigue de forma fiable; util para autores de programas Vox que quieran asistencia de codigo.
- Migracion de ejemplos y tests: dado un enunciado en lenguaje natural, generar la implementacion Vox correspondiente (como los ejemplos de triangulo valido y busqueda binaria de la model card).
- Evaluacion comparativa de adaptadores: sirve como referencia para medir cuanto mejora un QLoRA sobre 14B en un lenguaje de dominio frente al base, con el banco held-out de 52 items.
- Reproduccion de pipelines de ajuste fino: el dato de pico de memoria (54.020 MiB) y el esquema QLoRA permiten reproducir el entrenamiento en infraestructura de una sola maquina grande.
- Fallback de compatibilidad: al estar marcado como "superseded", se usa para mantener compatibilidad con despliegues antiguos que aun apuntan a este adaptador antes de migrar a la linea Qwen3.5/3.8.
- Investigacion sobre lenguajes de programacion de nicho: estudiar como un modelo generalista se adapta a una sintaxis propia con poco volumen de datos y medir la tasa de acierto pass@1.

## Benchmarks y rendimiento

Datos declarados por el autor en la model-index (no verificados de forma independiente, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Generacion de codigo Vox | Vox held-out bench (52 items) | pass@1 (qwen3_non_thinking_codegen_v1) | 0,2692 |
| Razonamiento (thinking) | gsm8k_think (128 items) | accuracy | 0,9062 |
| Razonamiento (thinking) | math500_think (128 items) | accuracy | 0,5078 |
| Razonamiento (thinking) | vox_think (128 items) | accuracy | 0,9688 |

Segun la model card, de los 52 items del banco, el adaptador corrige 9 y rompe 1 respecto al base. El pass@1 de 0,2692 es bajo en terminos absolutos, aunque debe interpretarse como mejora relativa sobre el Qwen3-14B base, que fallaba en varios de esos items.

## Requisitos de hardware

- VRAM de inferencia: no medida ni declarada ("no serving memory figure has been measured"). Al ser un adaptador sobre Qwen3-14B, la inferencia requiere cargar el base de 14B mas el adaptador; en FP16 el base ronda los 28 GB, y en cuantizacion de 4 bits unos 8-9 GB (estimacion orientativa, no dato del autor).
- Entrenamiento: pico medido de 54.020 MiB (unos 52,7 GB), lo que exige GPU de 80 GB (A100/H100) o configuraciones multi-GPU.
- GPU recomendadas para servir: A100/H100 de 80 GB para FP16; RTX 4090 (24 GB) o A6000 solo con cuantizacion agresiva.
- Cabe en GPU de consumo: probablemente si, con cuantizacion de 4 bits en GPUs de 16-24 GB, aunque no hay cifra oficial.
- Opciones de despliegue: la libreria declarada es "vox" (propia del proyecto); no se confirman vLLM, llama.cpp, Ollama ni TGI para este adaptador concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| vox-mens-qwen3-14b | 14B (adaptador) | no disponible | Codigo Vox (vox-lang) | apache-2.0 | Superseded |
| Qwen/Qwen3-14B (base) | 14B | no disponible en esta ficha | Generalista, thinking/non-thinking | apache-2.0 | Activo |
| Vox Mens Qwen3.5 / Qwen3.8 (0,8B-27B) | 0,8B a 27B | no disponible | Codigo Vox, linea sucesora | no disponible | Activo |

El adaptador solo tiene sentido frente a su propio base (mejora en Vox, peor o igual en el resto) y frente a la linea sucesora que lo reemplaza. No se dispone de datos de benchmarks de los modelos sucesores en la informacion proporcionada para comparar rendimiento.

## Limitaciones y advertencias

- Modelo marcado como "superseded": el autor recomienda migrar a la linea Vox Mens Qwen3.5/Qwen3.8; este adaptador se conserva solo por compatibilidad.
- pass@1 de 0,2692 en el banco de 52 items: la tasa de acierto en generacion de codigo Vox es baja en terminos absolutos, y el banco es pequeno, por lo que la metrica tiene alta varianza.
- Resultados no verificados (`verified: false`): los benchmarks son declarados por el autor y no han sido replicados de forma independiente.
- Solo ingles: la model card declara unicamente el idioma "en".
- Es un adaptador, no un modelo autonomo: requiere el Qwen3-14B base y la libreria "vox" para cargarse; no es directamente compatible con stacks estandar sin conversion.
- Riesgo de alucinacion y sesgos: heredados del Qwen3-14B base; no se documentan mitigaciones especificas.
- Contexto no documentado: no se declara la longitud de contexto efectiva del adaptador, lo que dificulta planificar su uso en tareas de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen3-14B y del corpus de entrenamiento antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brbrainerd/vox-mens-qwen3-14b
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Indice Vox Mens: https://huggingface.co/vox-foundation/vox-mens-index
- Playground: https://huggingface.co/spaces/vox-foundation/vox-mens-playground
- Suite de evaluacion: https://huggingface.co/datasets/vox-foundation/vox-mens-eval-vox-lang-bench
- Corpus de entrenamiento: https://huggingface.co/datasets/vox-foundation/vox-mens-data-vox-lang
- Referencia de modelos MENS: https://voxlang.org/reference/mens-models/
