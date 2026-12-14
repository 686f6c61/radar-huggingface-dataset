# lzc0525/k11-people-checkpoints

## Resumen

K11 People checkpoints es una coleccion de pesos de modulos K11 entrenados sobre el experimento People (PeopleWorld v3, 96 personas, preguntas de relacion de uno y dos saltos), correspondiente a la seccion 7 de `K11.md` / `K11_EN.md` del repositorio languageWM. No es un modelo de lenguaje completo: el backbone es el Qwen3-1.7B congelado y estos ficheros contienen unicamente el modulo K11 (un `state_dict` de `languageWM.model.k11.K11`), por lo que no pueden ejecutarse de forma autonoma sin la base congelada y el codigo fuente del repositorio.

El autor es el usuario de Hugging Face lzc0525 y el repositorio ocupa 1,6 GB. El interes tecnico esta en que documenta una ablacion sistematica de un modulo de memoria o acceso a conocimiento (K11) sobre un transformer congelado, comparando inicializacion preentrenada frente a entrenamiento desde cero, distintos numeros de slots (96 frente a 512) y distintas anchuras (512 frente a 2048), con resultados de validacion en F1 y exact match. Es material de investigacion reproducible, no un modelo listo para produccion.

La relevancia es acotada: sirve a quien quiera replicar o auditar el experimento PeopleWorld, no a quien busque un modelo generativo desplegable. No hay pipeline declarado, ni licencia, ni idiomas, ni benchmarks estandar publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modulo K11 (`languageWM.model.k11.K11`) sobre backbone Qwen3-1.7B congelado; no se especifica la arquitectura interna del modulo |
| Parametros totales | no disponible (el repo pesa 1,6 GB e incluye varios checkpoints, no un unico modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `state_dict` de PyTorch (`.pt`), cargado con `torch.load` |

## Arquitectura y entrenamiento

El modulo K11 se inyecta en capas concretas del backbone congelado Qwen3-1.7B. En la configuracion por defecto se usan las capas 8, 16 y 24, con 512 slots de ancho 2048; las variantes exploran 96 slots, anchura 512 (16 cabezas de 32) y codebook y grafo propios por capa (`--own-layers 1`, que por defecto estan compartidos). La variante `initialized` parte de un Ground preentrenado de la capa 8 (`E_G`, `ground_b`, `W_q`, `W_mq`, `W_mk`; 96 slots, slot j = persona j) procedente de `run_k11_ground`, y de un Graph y primer Selector procedentes de `run_k11_graph`.

Los datos de entrenamiento son PeopleWorld v3 con `data_x3`: 68.592 filas de TRAIN y 1.608 filas de VAL sin cambios. El entrenamiento usa 4 GPU, batch 64, 64 epocas (1.072 pasos por epoca), warm-up y decaimiento constante hasta el 80% seguido de coseno. El commit de referencia es `a3648547f`, con probabilidad inicial de arista 0,004; el codigo posterior `685c7d958` introduce `--own-layers` con probabilidad inicial 0,05 y 2 GPU. La variante inicializada usa `--layers 8 --slots 0 --ground-init … --graph-init … --ground-lr 1e-6 --read-lr 5e-3` con 96 slots y nada congelado.

## Capacidades

- Responder preguntas de relacion de uno y dos saltos sobre un conjunto cerrado de 96 personas (PeopleWorld v3).
- Recuperar y combinar informacion entre slots de memoria asociados a personas.
- No es un modelo generativo autonomo: requiere el backbone Qwen3-1.7B congelado y el arbol de codigo languageWM para cargar y ejecutar.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso fuera del esquema de saltos del experimento.
- Capacidades multilingues: no disponibles.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Replicacion del experimento PeopleWorld: cargar `final.pt` de cada carpeta con los argumentos registrados en la fila `start` de `log.jsonl` para reproducir las cifras de validacion publicadas.
- Ablacion de inicializacion: comparar `initialized_trained/` (98,3 F1 / 83,9 EM) con `scratch_96x2048/` (59,3 / 33,1) para medir el efecto del preentrenamiento del Ground y del Graph.
- Estudio de escalado de slots: contrastar `scratch_512/` (58,7 / 32,1) con `scratch_96x2048/` (59,3 / 33,1) y `scratch_96x512/` (57,2 / 31,4) para evaluar el compromiso entre numero de slots y anchura.
- Analisis de comparticion de parametros: usar `own_layers_512/` (60,1 / 32,6) frente a `scratch_512/` para estudiar el efecto de dotar a cada capa de inyeccion de su propio codebook y Graph.
- Investigacion sobre memoria externa en transformers congelados: integrar el modulo K11 en pipelines propios de languageWM para probar variantes de inyeccion sin reentrenar el backbone.
- Docencia y auditoria de reproducibilidad: los ficheros `predictions_016/032/064.json` permiten inspeccionar la evolucion de las respuestas de validacion en las epocas 16, 32 y 64.

## Benchmarks y rendimiento

Resultados de validacion (F1 / EM en la epoca 64) reportados en la model card:

| Carpeta | Configuracion | VAL F1 | VAL EM |
|---|---|---|---|
| `initialized_trained/` | capa 8, 96 slots, inicializada, nada congelado | 98,3 | 83,9 |
| `scratch_512/` | desde cero, 512 slots, ancho 2048 | 58,7 | 32,1 |
| `scratch_96x2048/` | desde cero, 96 slots, ancho 2048 | 59,3 | 33,1 |
| `scratch_96x512/` | desde cero, 96 slots, ancho 512 | 57,2 | 31,4 |
| `own_layers_512/` | desde cero, 512 slots, codebook y Graph por capa | 60,1 | 32,6 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del backbone Qwen3-1.7B congelado, no incluido en el repositorio.
- GPU recomendadas: el entrenamiento documentado uso 4 GPU (variantes principales) y 2 GPU (variante `own_layers_512`); no se especifica el modelo de GPU.
- Ajuste en GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `torch.load` y el arbol de codigo languageWM; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (modulos de memoria o conocimiento sobre backbone congelado con evaluacion en PeopleWorld).

## Limitaciones y advertencias

- No es un modelo autonomo: sin el backbone Qwen3-1.7B congelado y el codigo languageWM los ficheros no son utilizables.
- El alcance es un dominio cerrado de 96 personas y preguntas de uno y dos saltos; no hay evidencia de generalizacion fuera de ese conjunto.
- La licencia no esta declarada, por lo que el uso comercial queda sin autorizacion explicita.
- No se documentan sesgos, tasas de alucinacion ni comportamiento multilingue.
- Las cifras de validacion corresponden a un unico conjunto de 1.608 filas; no hay evaluacion en test independiente reportada.
- La variante `initialized_trained` depende de pesos preentrenados (`ground.pt`, `graph.pt`) que deben cargarse con los argumentos exactos del `log.jsonl`; una configuracion incorrecta invalida la reproducibilidad.
- El repositorio mezcla varios checkpoints en un unico espacio de 1,6 GB; conviene verificar el `state_dict` antes de cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/lzc0525/k11-people-checkpoints
- Repositorio languageWM y documentos `K11.md` / `K11_EN.md`: no disponible como enlace directo en la informacion proporcionada
- Commits de referencia citados: `a3648547f` y `685c7d958` (sin URL en la informacion disponible)
- Paper, blog o demo: no disponibles
