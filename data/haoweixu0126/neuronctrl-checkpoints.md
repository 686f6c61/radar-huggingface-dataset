# HaoweiXu0126/NeuronCtrl-Checkpoints

## Resumen
NeuronCtrl-Checkpoints es una coleccion de pesos PyTorch curados que acompanan al articulo ICML 2026 titulado "NeuronCtrl: Geometry-Aware Safe Closed-Loop Generative Control for Neuronal Microenvironment Dynamics". No es un modelo de lenguaje ni un modelo generativo de uso general: es un conjunto de operadores neuronales entrenados para simular y controlar de forma generativa la dinamica del microentorno neuronal en entornos biofisicos 3D. Lo publica el usuario HaoweiXu0126 y se distribuye con licencia CC-BY-4.0.

El repositorio agrupa 193 archivos de checkpoint (8,799 GB declarados en la model card; el repo de Hugging Face muestra 2,7 GB) organizados por benchmark: DBS3D (34), ECS3D (112), KDyn3D (46) y Shared/Reflow (1). Incluye pesos de evaluacion independientes en `curated_evaluation/` y ejecuciones multilla con semillas 41, 42 y 43 en `multiseed_runs/`, junto con un manifiesto `checkpoints_manifest.tsv` que registra SHA-256, rutas originales, semilla, benchmark y estado de entrenamiento.

Su relevancia es acotada pero tecnica: proporciona pesos reproducibles para un metodo de control generativo seguro y consciente de la geometria en simulacion neuronal, con trazabilidad completa de artefactos y un dataset companero. No hay informacion sobre arquitectura concreta, numero de parametros ni capacidad de inferencia en texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Operador neuronal con flow matching y control generativo seguro (no se detalla la topologia interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica / no disponible |
| Tipos de cuantizacion | no disponible (pesos PyTorch en punto flotante sin cuantizar segun lo descrito) |
| Idiomas soportados | no aplica (modelo de simulacion biofisica, no de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch `.pt` (state dict dentro de payloads diccionario) |

## Arquitectura y entrenamiento
La model card identifica el metodo como NeuronCtrl, un esquema de control generativo cerrado, seguro y consciente de la geometria para la dinamica del microentorno neuronal, con etiquetas que mencionan neural-operator, flow-matching, safe-control, biophysical-simulation y neuroscience. No se proporcionan detalles sobre el numero de capas, dimensiones ocultas, funcion de perdida, ni sobre el volumen o composicion del dataset de entrenamiento mas alla de la existencia de un repositorio de datos companero.

El proceso de curado documenta que se excluyeron artefactos de prueba, minimos y diagnostico. En `multiseed_runs/` se conservan pesos de las semillas 41, 42 y 43; cuando solo existia `training_state.pt`, se eliminaron los tensores de `optimizer_state_dict` manteniendo `best_state_dict` o `model_state_dict`, junto con metadatos de `training_status`, `epoch` y `best_val_loss`. No se menciona RLHF, DPO ni tecnicas de alineacion.

## Capacidades
- Simulacion y generacion de dinamicas del microentorno neuronal en dominios 3D etiquetados como DBS3D, ECS3D y KDyn3D.
- Control generativo cerrado con restricciones de seguridad (safe-control) y consciente de la geometria.
- Modelado mediante flow matching como mecanismo generativo.
- Evaluacion reproducible con pesos independientes y ejecuciones multilla.
- Carga directa como state dict de PyTorch (`payload["state_dict"]` o el propio diccionario).
- Trazabilidad mediante manifiesto con SHA-256, semilla, benchmark y estado de entrenamiento.
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling, agentes ni multilingue.

## Casos de uso
- Reproduccion de resultados del articulo ICML 2026: cargar los checkpoints de `curated_evaluation/` para replicar las cifras publicadas en cada benchmark (DBS3D, ECS3D, KDyn3D).
- Analisis de robustez entre semillas: comparar los pesos de las semillas 41, 42 y 43 en `multiseed_runs/` para estudiar varianza de entrenamiento y estabilidad del control.
- Simulacion biofisica de microentornos neuronales: emplear los operadores entrenados para generar trayectorias de dinamica neuronal en lugar de resolver el simulador completo en cada paso.
- Diseno de politicas de estimulacion seguras: usar el componente de safe-control para evaluar restricciones de seguridad en escenarios de estimulacion cerebral profunda (DBS3D).
- Investigacion en operadores neuronales y flow matching: reutilizar los checkpoints como linea base para comparar variantes de arquitectura o de funcion de perdida.
- Auditoria y replicabilidad: verificar integridad de artefactos mediante `checkpoints_manifest.tsv` y los checksums SHA-256 antes de integrarlos en pipelines de evaluacion.
- Acoplamiento con el dataset companero: entrenar o ajustar variantes usando `HaoweiXu0126/NeuronCtrl-Datasets` y comparar contra los pesos aqui publicados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo enumera la organizacion de checkpoints por benchmark (DBS3D: 34, ECS3D: 112, KDyn3D: 46, Shared/Reflow: 1) y menciona la existencia de `best_val_loss` por ejecucion, sin cifras concretas.

## Requisitos de hardware
- VRAM estimada: no disponible; el repositorio completo ocupa 2,7 GB segun Hugging Face y 8,799 GB segun la model card, por lo que un checkpoint individual deberia ser manejable en GPU de consumo, pero no se confirma el tamano por archivo.
- GPU recomendadas: no disponible; al ser pesos PyTorch de simulacion cientifica, cualquier GPU con soporte CUDA puede cargarlos, pero no hay datos de rendimiento.
- Compatibilidad con GPU de consumo: probable por el tamano agregado, sin datos confirmados.
- Opciones de despliegue: carga directa con `torch.load` y `huggingface_hub.hf_hub_download`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye otros operadores neuronales o modelos de control generativo comparables con datos de parametros, contexto o rendimiento.

## Limitaciones y advertencias
- No es un modelo de lenguaje: no admite prompts de texto ni tareas generativas generales.
- La model card no detalla arquitectura, numero de parametros ni datos de entrenamiento, lo que limita la evaluacion independiente.
- Los pesos estan pensados para investigacion academica abierta; la licencia CC-BY-4.0 exige atribucion al articulo ICML 2026 y a los autores de los simuladores biofisicos upstream (ModelDB 262046, 123623, 267018, 2019791; NeuroMorpho.Org).
- El repositorio incluye ejecuciones con `training_status` distinto de `completed`; deben filtrarse antes de usar en produccion o comparativas.
- Las diferencias entre el tamano declarado en la model card (8,799 GB) y el reportado por Hugging Face (2,7 GB) sugieren posible curacion posterior o discrepancia de metadatos; conviene verificar con el manifiesto.
- No hay informacion sobre sesgos, riesgos de alucinacion en el sentido habitual (no aplica) ni sobre dominios fuera de los benchmarks declarados.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/HaoweiXu0126/NeuronCtrl-Checkpoints
- Dataset companero: https://huggingface.co/datasets/HaoweiXu0126/NeuronCtrl-Datasets
- Codigo fuente: https://github.com/HowieHsu0126/NeuronControl
- Articulo de referencia: ICML 2026, "NeuronCtrl: Geometry-Aware Safe Closed-Loop Generative Control for Neuronal Microenvironment Dynamics" (enlace no disponible)
