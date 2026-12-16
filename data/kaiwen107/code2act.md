# Kaiwen107/Code2Act

## Resumen

Code2Act es un conjunto de controladores preentrenados para ejecutar un vocabulario conductual discreto definido externamente sobre una rata biomecanica simulada en MuJoCo. Lo desarrolla Kaiwen107 (con codigo en el repositorio talmolab/code2act) y se presenta en el taller NEmo (Neuro-Symbolic Embodied Intelligence) de NeurIPS 2026 como ponencia oral. El objetivo es resolver un problema concreto de control motor: convertir secuencias de codigos discretos (simbolos conductuales) en torques articulares realistas, manteniendo coherencia biomecanica en un modelo animal.

El pipeline tiene tres etapas: un VAE de imitacion MIMIC-MJX que codifica el movimiento en una intencion de 16 dimensiones y decodifica torques; un vocabulario discreto congelado con un codigo por fotograma; y un controlador GRU entrenado con PPO mas una KL de destilacion hacia el codificador congelado de la etapa 1. El repositorio incluye controladores para tres vocabularios (Keypoint-MoSeq K=100, KVAE K=25 y etiquetado manual K=9), checkpoints de la etapa 1, vocabularios y priors autorregresivos sobre secuencias de codigos (GPT-2, Mamba, S5 y HMM).

Es relevante porque separa la representacion simbolica del control continuo: permite que un modelo de lenguaje o un prior autoregresivo genere secuencias de codigos interpretables y que un controlador de bajo nivel las traduzca en movimiento fisicamente plausible. El repositorio ocupa 1,2 GB y se distribuye bajo licencia BSD-3-Clause.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Controlador GRU con PPO (etapa 3); VAE de imitacion MIMIC-MJX (etapa 1); priors GPT-2, Mamba, S5 y HMM sobre codigos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (secuencias de codigos por fotograma; no se especifica ventana) |
| Tipos de cuantizacion | no disponible (checkpoints Orbax en precision de entrenamiento) |
| Idiomas soportados | no disponible (modelo de control motor, sin capacidades linguisticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | Orbax (checkpoints JAX); `params.msgpack` y `meta.json` en los priors |

## Arquitectura y entrenamiento

La etapa 1 es un VAE de imitacion MIMIC-MJX: un codificador que proyecta el estado del cuerpo en una intencion de 16 dimensiones y un decodificador que produce torques articulares. La etapa 2 fija un vocabulario discreto con un codigo por fotograma (`best_codes.npz`), generado por tokenizadores como AR-HMM (Keypoint-MoSeq), VAE mas K-means (KVAE) o un segmentador manual (MLB). La etapa 3 entrena un controlador GRU con PPO y una KL de destilacion hacia el codificador congelado de la etapa 1, de modo que la politica aprende a ejecutar el vocabulario sin perder la estructura latente del movimiento.

El repositorio incluye tres controladores principales: `kpms_k100` (vocabulario Keypoint-MoSeq de 100 codigos, paso 249), `kvae_k25` (KVAE con 25 codigos, paso 249) y `mlb_k9` (etiquetado manual con 9 codigos, paso 208, el usado en el paper), ademas de una variante `mlb_k9_end_of_training` en el paso 499. Los checkpoints de la etapa 1 son `distillation_target` (paso 99, objetivo de destilacion e inicializacion del decodificador) y `expert_reference` (paso 47, referencia "Expert MIMIC-MJX" en las comparaciones de KID y marcha). Los priors autorregresivos cubren GPT-2 y Mamba para los tres vocabularios, con runs adicionales de S5 y HMM en `code_priors/other/`.

## Capacidades

- Ejecucion de vocabularios conductuales discretos sobre una rata biomecanica en MuJoCo: cada codigo se traduce en torques articulares plausibles.
- Control motor continuo con un GRU entrenado por PPO y regularizado por destilacion KL hacia un VAE de imitacion.
- Generacion de secuencias de codigos mediante priors autorregresivos (GPT-2, Mamba, S5, HMM) sobre el vocabulario congelado.
- Tokenizacion de movimiento en codigos discretos con tres esquemas: AR-HMM (Keypoint-MoSeq), VAE mas K-means y segmentador manual.
- Evaluacion de la fidelidad biomecanica frente a una referencia experta (comparaciones de KID y marcha).
- No dispone de capacidades de generacion de texto, vision, audio, tool calling ni agentes; es un modelo de control motor.

## Casos de uso

- Investigacion en neurociencia del comportamiento: usar los codigos de Keypoint-MoSeq (K=100) para segmentar y reproducir secuencias conductuales de una rata simulada, comparando la ejecucion del controlador con la referencia experta en KID y marcha.
- Generacion de comportamiento naturalista: muestrear secuencias de codigos con el prior GPT-2 o Mamba y ejecutarlas con el controlador GRU para producir trayectorias conductuales sinteticas y fisicamente plausibles.
- Aprendizaje por refuerzo con acciones discretas: emplear el vocabulario congelado como espacio de acciones de bajo nivel sobre el que entrenar politicas de alto nivel, reduciendo la dimensionalidad del control continuo.
- Benchmarking de tokenizadores de movimiento: comparar AR-HMM, VAE mas K-means y etiquetado manual sobre el mismo cuerpo biomecanico usando los controladores `kpms_k100`, `kvae_k25` y `mlb_k9`.
- Simulacion biomecanica y validacion de modelos musculoesqueleticos: ejecutar el controlador `mlb_k9` (paso 208) para reproducir conductas etiquetadas y validar la coherencia de torques y articulaciones en MuJoCo.
- Investigacion neuro-simbolica: conectar un prior simbolico (secuencias de codigos) con un controlador continuo para estudiar la interfaz entre representacion discreta y control motor, en linea con el enfoque del taller NEmo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona comparaciones con la referencia "Expert MIMIC-MJX" en KID y marcha, pero no incluye cifras.

## Requisitos de hardware

- Restaurar los checkpoints Orbax requiere GPU (indicado explicitamente en la model card).
- VRAM estimada para inferencia: no disponible; el repositorio pesa 1,2 GB en total, pero no se desglosa el tamano por checkpoint.
- GPU recomendadas: no disponible; al tratarse de JAX/MuJoCo, se espera compatibilidad con GPUs NVIDIA con soporte CUDA, pero no se especifican modelos concretos.
- Si cabe en GPU consumer: no disponible.
- Opciones de despliegue: carga mediante `huggingface_hub.snapshot_download` y `load_moseq_checkpoint` del paquete `c2a`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un controlador de RL).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de control motor con vocabularios discretos sobre cuerpos biomecanicos.

## Limitaciones y advertencias

- Los checkpoints Orbax solo se pueden restaurar con GPU; no hay ruta de carga en CPU documentada.
- Las configuraciones del repositorio de codigo referencian checkpoints por rutas de run de entrenamiento (`model_checkpoints/<run>`, `trained_mimic_ckpts/<run>`, etc.) que hay que reasignar manualmente a las carpetas del repositorio usando las columnas "Training run".
- Los metadatos de config almacenados en cada checkpoint contienen rutas absolutas de la maquina de entrenamiento; es necesario sobrescribirlas con `checkpoint.codes_path_override` al evaluar en otro entorno.
- Los clips de referencia y las particiones de train/test no forman parte del repositorio, lo que impide reproducir las evaluaciones completas sin esos datos.
- Dependencias de version de codigo concretas: `code2act` en `e985c36`, rama `track-mjx` `kevin/kpms-decoder` en `4d4331f` y `vnl-playground` v0.0.13.
- El modelo esta restringido a un unico cuerpo biomecanico (rata en MuJoCo) y a los vocabularios incluidos; no generaliza a otros dominios ni tareas linguisticas.
- No se documentan sesgos, tasas de alucinacion ni cobertura multilingue porque el modelo no genera texto.
- La licencia BSD-3-Clause permite uso comercial con atribucion y sin endoso, pero conviene revisar las dependencias (MuJoCo, JAX) por si imponen condiciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Kaiwen107/Code2Act
- Paper (OpenReview): https://openreview.net/forum?id=FBEAYXac4j
- Pagina del proyecto: https://kbian.org/Code2Act-website/
- Codigo: https://github.com/talmolab/code2act
