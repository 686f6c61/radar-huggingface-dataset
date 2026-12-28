# kylelovesllms/heads-behind-headedness-exp8-4l4h-plus20-dropout0.1

## Resumen
`heads-behind-headedness-exp8-4l4h-plus20-dropout0.1` es un modelo GPT-2 pequeno (4 capas, 4 cabezas de atencion, dimension de modelo 256) entrenado desde cero por el usuario kylelovesllms como parte del experimento 8 del repositorio `heads-behind-headedness`. El objetivo es estudioso: analizar la interpretabilidad de los mecanismos de atencion en una tarea de traduccion sintetica entre un idioma artificial "head-initial" y otro "head-final" con vocabularios disjuntos, identificados mediante los sufijos de token `_en` y `_zp`.

El repositorio contiene 15 semillas de entrenamiento (`gpt2-4l4h256d-s42` a `gpt2-4l4h256d-s56`), cada una en una carpeta independiente, con checkpoints intermedios y metricas de precision exacta y exactitud de token por paso de evaluacion. El entrenamiento se realizo durante 75 000 pasos con tasa de aprendizaje maxima de 0.001 y dropout de 0.1, sobre un conjunto de construcciones `[(0, 0), (0, 2), (1, 2), (2, 0), (2, 1), (2, 2)]`.

Es relevante para investigadores en interpretabilidad que necesiten un banco de pruebas controlado y reproducible (15 semillas, checkpoints cada varios pasos, metricas por frame) para estudiar como las cabezas de atencion aprenden alineamientos sintacticos en tareas de traduccion con estructura artificial. No es un modelo de proposito general ni esta pensado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parametros totales | no disponible (4 capas, 4 cabezas, d_model=256; tamano del repo 7.8 GB incluyendo 15 semillas y checkpoints) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponibles (vocabularios sinteticos `_en` y `_zp`) |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con `transformers`) |

## Arquitectura y entrenamiento
El modelo es un GPT-2 decoder-only de 4 capas, 4 cabezas de atencion y dimension de modelo 256, entrenado desde cero. La tarea es traduccion sintetica entre un idioma artificial head-initial y otro head-final con vocabularios disjuntos, lo que permite aislar fenomenos de alineacion sintactica y estudiar el comportamiento de las cabezas de atencion sin contaminacion por conocimiento previo del lenguaje natural.

El entrenamiento se realizo durante 75 000 pasos con learning rate maximo de 0.001 y dropout de 0.1, sobre el conjunto de construcciones `[(0, 0), (0, 2), (1, 2), (2, 0), (2, 1), (2, 2)]`. Se liberan 15 semillas independientes (`s42` a `s56`) con 38 checkpoints por semilla en `checkpoints/step<NNNNNN>/`, cargables con `GPT2LMHeadModel.from_pretrained(repo, subfolder=...)`. Cada semilla incluye `metrics.csv` con precisión exacta y exactitud de token por conjunto de evaluacion y por frame en cada paso de checkpoint. El codigo de entrenamiento esta en `experiments/exp8` del repositorio `heads-behind-headedness`.

## Capacidades
- Traduccion sintetica de un idioma artificial head-initial a uno head-final con vocabularios disjuntos (`_en` / `_zp`).
- Generacion de texto autoregresiva en el dominio de la tarea (GPT-2 decoder-only).
- Compatible con la libreria `transformers` y con endpoints compatibles (tag `endpoints_compatible`).
- Reproducibilidad experimental via 15 semillas y 38 checkpoints por semilla.
- Evaluacion cuantitativa por frame mediante `metrics.csv` (precision exacta y exactitud de token).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.
- Multilingue: no disponible; el modelo opera sobre vocabularios sinteticos, no sobre idiomas naturales.

## Casos de uso
- Estudio de interpretabilidad de cabezas de atencion: analizar mediante `GPT2LMHeadModel.from_pretrained(repo, subfolder=...)` que cabezas se especializan en alinear constituyentes entre idiomas head-initial y head-final, usando los checkpoints intermedios para trazar la formacion de circuitos.
- Investigacion de robustez con multiples semillas: las 15 semillas permiten medir la varianza entre inicializaciones de fenomenos de aprendizaje y descartar artefactos idiosincrasicos de una sola semilla.
- Analisis de curvas de aprendizaje por frame: `metrics.csv` permite estudiar como evoluciona la precision exacta y la exactitud de token por construccion sintactica a lo largo de 75 000 pasos.
- Banco de pruebas para tecnicas de probing o ablacion: el modelo es suficientemente pequeno (d_model=256, 4 capas) para ejecutar ablaciones de cabezas muy rapido y de forma exhaustiva.
- Validacion de metodos de decodificacion o intervencion en activaciones: el dominio sintetico acotado facilita comparar tecnicas de edicion de representaciones sin el ruido de tareas abiertas.
- Docencia y formacion en mecanismos de atencion: ejemplo controlado, reproducible y con licencia MIT para ilustrar conceptos de alineacion y circuitos en transformers.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card indica que `metrics.csv` contiene precision exacta y exactitud de token por conjunto de evaluacion y por frame en cada paso de checkpoint, pero no se proporcionan cifras concretas en la informacion suministrada.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; con 4 capas, 4 cabezas y d_model=256 el modelo individual es muy pequeno, pero el repositorio ocupa 7.8 GB por acumular 15 semillas y 38 checkpoints por semilla. Cargar una unica semilla o un unico checkpoint deberia requerir muy poca VRAM.
- GPU recomendadas: no disponibles en la informacion; por tamano de modelo cabe en practicamente cualquier GPU con mas de 1 GB de VRAM, pero el valor exacto no se especifica.
- Cabe en GPU de consumo: si, por la arquitectura declarada (GPT-2 de 4 capas, d_model=256); modelos concretos no disponibles.
- Opciones de despliegue: libreria `transformers` (`GPT2LMHeadModel.from_pretrained` con `subfolder`), tag `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (GPT-2 sinteticos para interpretabilidad) con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias
- Modelo de investigacion sobre tareas sinteticas: no es un modelo de uso general y no deberia desplegarse en escenarios de produccion de lenguaje natural.
- Vocabularios artificiales (`_en` / `_zp`): no soporta idiomas naturales y su comportamiento fuera del dominio de traduccion sintetica es impredecible.
- Longitud de contexto no especificada: no hay garantia de comportamiento correcto mas alla de la longitud vista durante el entrenamiento.
- Riesgo de alucinacion en el sentido de que la salida esta limitada a la distribucion sintetica aprendida; fuera de la tarea el modelo generara texto incoherente.
- Sesgos: no disponibles; al entrenarse sobre datos sinteticos, los sesgos conocidos dependen del generador de datos, que no se documenta en la informacion suministrada.
- Licencia MIT: permite uso comercial sin restricciones, pero la ausencia de un pipeline y de idiomas declarados evita expectativas de uso fuera de investigacion.
- Tamano del repositorio (7.8 GB) considerable para un conjunto de modelos pequenos: conviene descargar solo la subcarpeta de la semilla deseada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kylelovesllms/heads-behind-headedness-exp8-4l4h-plus20-dropout0.1
- Repositorio de codigo `heads-behind-headedness` (directorio `experiments/exp8`): mencionado en la model card pero sin URL en la informacion proporcionada; no disponible.
- No se han proporcionado otros enlaces (papers, blogs, demos) en la informacion disponible.
