# AquaLaboratoryCorp/ornith-9b-fm-cfg-agentic-64t

## Resumen

Ornith-9b-fm-cfg-agentic-64t es un repositorio experimental publicado por AquaLaboratoryCorp que contiene código para inicializar y reentrenar expertos híbridos de Rectified Flow (Flow Matching) sobre los pesos congelados de `ornith-ai/Ornith-1.5-9B`, un modelo de 9.000 millones de parámetros con arquitectura tipo Qwen3.5. El entrenamiento opera en el espacio latente de un autoencoder CALM congelado (`K=4`, `d=128`), siguiendo una interpolación lineal `x_t = (1-t)x_0 + t x_1` con `t ∈ [0.001, 0.999]`, muestreo Logit-Normal(0, 1) y un integrador ODE de Heun (RK2).

La relevancia del repositorio es principalmente metodológica: no es una ficha de modelo lista para usar, sino un banco de trabajo para adaptar un LLM de 9B a un esquema de generación basado en Flow Matching con decodificación latente, incluyendo scripts de inicialización, entrenamiento, validación, muestreo, evaluación y destilación de conocimiento opcional desde un profesor (NemoChonk). La nomenclatura del identificador (`agentic-64t`) sugiere un enfoque orientado a agentes y un contexto de 64 000 tokens, aunque esa información no está confirmada explícitamente en la model card.

El repositorio no publica pesos finales del modelo entrenado, ni ficha de evaluación, ni datos de benchmarks. Lo que sí detalla es la arquitectura base: 32 capas compuestas por 24 bloques `GatedDeltaNet` y 8 bloques `GatedAttention`, con `hidden_size=4096` e `intermediate_size=12288`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (base Qwen3.5): 32 capas, 24 × `GatedDeltaNet` + 8 × `GatedAttention`; cabeza de denoising Rectified Flow (`flow_velocity`) sobre latente CALM (`K=4`, `d=128`) |
| Parametros totales | 9B (según el sufijo `9b` del identificador y el perfil `9b` del script de entrenamiento); desglose exacto no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el identificador incluye `64t`, que sugiere 64K tokens, pero no está confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (carga con mmap desde `ornith-ai/Ornith-1.5-9B`) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de 32 capas que alterna 24 capas `GatedDeltaNet` (atención lineal recurrente con compuerta) y 8 capas `GatedAttention` (atención clásica), con `hidden_size=4096` e `intermediate_size=12288`. Sobre esa columna vertebral, el repositorio añade una cabeza de velocidad (`flow_velocity`) que modela un campo vectorial de Rectified Flow entre la distribución de ruido y los latentes del autoencoder CALM. La generación se realiza integrando la ODE con Heun (RK2) o Euler sobre `t ∈ [0.001, 0.999]` y muestreo Logit-Normal(0, 1).

El proceso de entrenamiento se describe mediante scripts concretos: `ornith_init.py` valida y carga los pesos originales con conversión de `RMSNormGated`; `train_hybrid.py` ofrece las fases `probe`, `train`, `validate`, `sample` y `evaluate` con `schema=6` y `PackedCache`; `distill.py` congela el autoencoder CALM y recoge respuestas del profesor; y `kd_teacher.py` permite destilación opcional con `--kd > 0` extrayendo estados ocultos de NemoChonk. No se especifica el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto mediante denoising en espacio latente (Rectified Flow), no mediante decodificación autorregresiva clásica.
- Capacidad heredada del modelo base Ornith-1.5-9B (razonamiento, código, matemáticas): no verificada en la información disponible.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: sugerido por el sufijo `agentic` del identificador, sin confirmación en la model card.
- Capacidades multilingües: no disponibles.
- Capacidad especial: integración de ODE con Heun/Euler y decodificación latente CALM; destilación opcional desde un modelo profesor (NemoChonk).

## Casos de uso

- Investigación en modelos generativos latentes: el repositorio permite reproducir y extender el esquema de Rectified Flow sobre un backbone de 9B, útil para laboratorios que estudian alternativas a la decodificación autorregresiva.
- Experimentos de destilación de conocimiento: con `--kd > 0` y `kd_teacher.py`, se pueden recoger estados ocultos de NemoChonk para entrenar al modelo estudiante con alineamiento de representaciones.
- Comparativas de integradores ODE: `train_hybrid.py evaluate` soporta `heun` y `euler`, lo que permite medir calidad frente a coste computacional en muestreo.
- Prototipado de agentes: el identificador apunta a un uso agéntico y a 64K de contexto; si se confirma, encajaría en tareas multi-paso con memoria extensa.
- Validación de la arquitectura híbrida `GatedDeltaNet` + `GatedAttention`: `test_hybrid.py` comprueba equivalencia numérica con `Qwen3_5`, lo que sirve como banco de pruebas para estudiar el comportamiento de la atención lineal en modelos de 9B.
- Formación y docencia: `hybrid_notebook.py` proporciona un cuaderno autónomo para ejecutar el pipeline completo en Molab, adecuado para talleres de flow matching.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un script de evaluación (`train_hybrid.py evaluate`), pero la model card no reporta cifras de MMLU, HumanEval, GSM8K ni de ninguna otra métrica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; para un backbone de 9B en precisión de 16 bits se situaría alrededor de 18-20 GB, pero no está confirmado por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio no menciona vLLM, llama.cpp, Ollama ni TGI. Solo se documenta la ejecución mediante scripts propios (`train_hybrid.py`, `hybrid_notebook.py`) en Molab.
- Latencia y throughput: no disponibles.
- Requisito técnico específico: el bootstrap se lanza con el flag `--fla`, y el kernel de atención se selecciona con `--kernel fla`, lo que indica dependencia de Flash Linear Attention para las capas `GatedDeltaNet`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AquaLaboratoryCorp/ornith-9b-fm-cfg-agentic-64t | 9B (perfil `9b`) | no disponible (posible 64K por el identificador) | no disponible | Repositorio de código en Hugging Face, sin pesos finales publicados |
| ornith-ai/Ornith-1.5-9B | 9B | no disponible | no disponible | Pesos base en Hugging Face |
| Qwen3.5 (arquitectura de referencia) | no disponible | no disponible | no disponible | Referenciada como arquitectura base |

## Limitaciones y advertencias

- No se publican pesos entrenados ni resultados de evaluación: el repositorio es un conjunto de scripts, no un modelo listo para producción.
- Riesgo de alucinación inherente a cualquier LLM de 9B: no hay documentación específica sobre mitigaciones.
- Licencia no disponible: no puede asumirse uso comercial sin consultar con el autor y revisar la licencia del modelo base `ornith-ai/Ornith-1.5-9B`.
- La ventana de contexto no está documentada; el sufijo `64t` del identificador es indicativo y no debe asumirse como dato técnico verificado.
- Idiomas soportados no disponibles; la model card está en ruso, por lo que el ecosistema de documentación es limitado.
- Dependencia de componentes externos: el autoencoder CALM (`cccczshao/CALM-Autoencoder`), el profesor NemoChonk (para destilación) y el kernel FLA; la disponibilidad y licencia de estos condiciona la reproducibilidad.
- El proceso de muestreo requiere integración ODE (Heun/Euler), lo que implica un coste computacional mayor que la decodificación autorregresiva y no hay datos de latencia publicados.
- La conversión de `RMSNormGated` en `ornith_init.py` es una manipulación específica de pesos: cualquier cambio de versión del modelo base podría romper la compatibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AquaLaboratoryCorp/ornith-9b-fm-cfg-agentic-64t
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Autoencoder CALM: https://huggingface.co/cccczshao/CALM-Autoencoder
- Archivos referenciados en la model card (ubicados en el propio repositorio): `hybrid.py`, `ornith_init.py`, `train_hybrid.py`, `distill.py`, `kd_teacher.py`, `test_hybrid.py`, `make_hybrid_notebook.py`, `hybrid_notebook.py`, `bootstrap_hybrid.py` y `HYBRID.md`.
