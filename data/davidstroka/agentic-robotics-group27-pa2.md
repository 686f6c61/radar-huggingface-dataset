# davidstroka/agentic-robotics-group27-pa2

## Resumen

`davidstroka/agentic-robotics-group27-pa2` es un repositorio de Hugging Face que agrupa checkpoints y datasets para la asignatura Agentic Robotics de la Universidad de Stuttgart (ejercicio PA2, grupo 27). No se trata de un modelo de lenguaje generalista, sino de dos politicas de imitacion para un robot manipulador Magni: un modelo ACT (Action Chunking Transformer) para la tarea 3 y una variante C de SmolVLA para la tarea 4.

El repositorio contiene 302 demostraciones humanas (75.040 fotogramas) repartidas en tres versiones de dataset (`magni_demos_xin`, `magni_demos` y `magni_vla_C`) con el mismo split train/val por layout (semilla 84, 15 % de validacion). Los resultados reportados en layouts no vistos son 80,4 % de exito para ACT en bucle abierto y 78,3 % para SmolVLA C con 10 pasos de accion.

Su relevancia es academica y de investigacion reproducible: sirve como referencia para experimentos de imitation learning en robotica con vision y LiDAR, aunque no dispone de model card estandar ni de licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) y SmolVLA variante C (VLA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (politicas de control, no LLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors y checkpoint PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

El checkpoint de la tarea 3 es un ACT con K = 20 pasos de chunking de acciones, evaluado en modo `open_loop`. El checkpoint de la tarea 4 es una variante C de SmolVLA que combina imagen de camara con 27 valores de LiDAR en el estado, configurada con `--n-action-steps 10`.

Ambos modelos se entrenaron por imitation learning supervisado sobre 302 demostraciones humanas (75.040 fotogramas) del robot Magni. El split train/val se realiza a nivel de layout (semilla 84, fraccion de validacion 0,15). No se documenta en la informacion disponible el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO (no aplicables en este contexto de robotica).

## Capacidades

- Generacion de acciones de control para el robot Magni a partir de observaciones visuales.
- En SmolVLA variante C, fusion de imagen de camara con 27 valores de LiDAR en el estado.
- Prediccion de chunks de acciones (K = 20 en ACT; 10 pasos en SmolVLA C).
- Ejecucion en bucle abierto para la politica ACT.
- Evaluacion en layouts no vistos durante el entrenamiento.
- No dispone de tool calling, agentes multi-paso, capacidades multilingues ni modos de razonamiento tipo thinking.

## Casos de uso

- Reproduccion academica del ejercicio PA2: ejecutar `scripts/eval_policy.py` con los checkpoints y datasets del repositorio para validar los resultados reportados (80,4 % en ACT, 78,3 % en SmolVLA C).
- Comparativa de politicas de imitation learning: usar ACT y SmolVLA C sobre el mismo escenario Magni para medir el efecto de incluir LiDAR en el estado.
- Estudio de chunking de acciones: variar K en ACT y `--n-action-steps` en SmolVLA para analizar el compromiso entre precision y frecuencia de replanificacion.
- Analisis de robustez a layouts no vistos: emplear el split por layout (semilla 84) para medir generalizacion espacial.
- Base para experimentos de fusion multimodal vision-LiDAR: la variante C integra 27 valores de LiDAR junto a la camara, lo que permite estudiar el impacto de esa entrada en tareas de manipulacion.
- Docencia y formacion: servir como ejemplo reproducible de pipeline completo (dataset, split, entrenamiento y evaluacion) en robotica agentica.

## Benchmarks y rendimiento

| Tarea | Modelo | Episodios | Exito | Colisiones | Timeouts |
|---|---|---|---|---|---|
| Task 3 | ACT, open loop, K = 20 | 56 (14 layouts x 4 inicios) | 45/56 (80,4 %) | 8 | 3 |
| Task 4 | SmolVLA C, n = 10 | 46 | 36/46 (78,3 %) | 0 | 10 |

## Requisitos de hardware

- El tamano del repositorio es de 1,1 GB, lo que incluye checkpoints y datasets; los pesos individuales son previsiblemente pequenos.
- No se especifica VRAM minima en la informacion disponible.
- No se indican GPU recomendadas (A100, H100, RTX 4090, etc.) en la informacion disponible.
- No se confirma compatibilidad con GPU de consumo; por el tamano del modelo es plausible, pero no esta documentado.
- Opciones de despliegue: el flujo documentado usa `scripts/eval_policy.py` del codigo del grupo; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a politicas de robotica).
- No se publican latencias ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ACT (task3_act) | Politica de imitacion | no disponible | no disponible | 80,4 % exito (56 episodios) | no disponible | Hugging Face |
| SmolVLA variante C | VLA con vision + LiDAR | no disponible | no disponible | 78,3 % exito (46 episodios) | no disponible | Hugging Face |
| SmolVLA original (referencia) | VLA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas externas como OpenVLA o Diffusion Policy.

## Limitaciones y advertencias

- No se declara licencia, por lo que el uso comercial no esta autorizado de forma explicita.
- Los datasets `magni_demos_xin` y `magni_demos` contienen las mismas demostraciones pero con indices de episodio distintos; evaluar cada modelo con su propio dataset es obligatorio para evitar errores.
- Los resultados provienen de un unico escenario (robot Magni, 302 demostraciones) y no hay evidencia de generalizacion fuera de ese dominio.
- El modelo ACT se evalua en bucle abierto, lo que limita la correccion de errores durante la ejecucion.
- SmolVLA C presenta 10 timeouts en 46 episodios, lo que indica un riesgo de bloqueo en un 21,7 % de los casos.
- No hay informacion sobre sesgos, alucinacion (no aplicable) ni limitaciones idiomaticas.
- La model card no sigue el formato estandar de Hugging Face (sin pipeline, idiomas ni licencia).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/davidstroka/agentic-robotics-group27-pa2
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
