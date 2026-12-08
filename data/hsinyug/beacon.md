# HsinyuG/BEACON

## Resumen

BEACON es un modelo de vision-lenguaje para navegacion robotica que predice affordances de navegacion condicionadas por instrucciones en lenguaje natural, con especial atencion a situaciones de oclusion. Lo desarrolla Xinyu Gao, Gang Chen y Javier Alonso-Mora (grupos de robotica, probablemente TU Delft dada la vinculacion de Alonso-Mora) y se presenta en el articulo "BEACON: Language-Conditioned Navigation Affordance Prediction under Occlusion" para IROS 2026.

El modelo parte de InternVL2-2B (OpenGVLab) como backbone vision-lenguaje y se entrena mediante XTuner con parametros congelados de InternVL2-2B y DINOv2, anadiendo modulos de prediccion de affordance en espacio 3D con representacion bird's-eye-view (BEV). El repositorio publicado contiene unicamente los checkpoints de los parametros entrenados (stage 1, stage 2 y ablaciones), no los pesos completos fusionados.

Es relevante para la comunidad de robotica porque aborda el problema de la navegacion en entornos parcialmente ocluidos, donde el robot debe inferir zonas transitables a partir de informacion parcial y de instrucciones en lenguaje natural. La licencia MIT facilita su reutilizacion en investigacion y prototipos comerciales, aunque el modelo esta pensado como componente de un pipeline de navegacion y no como un asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en InternVL2-2B (transformer) con backbone visual DINOv2 y modulo de prediccion de affordance BEV |
| Parametros totales | No disponible (el repo ocupa 29.6 GB e incluye multiples checkpoints; el backbone base es InternVL2-2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en formato .pth de XTuner) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | .pth (checkpoints de XTuner; solo parametros entrenados, las partes congeladas se cargan desde InternVL2-2B y DINOv2) |

## Arquitectura y entrenamiento

BEACON se construye sobre InternVL2-2B como modelo vision-lenguaje y anade un backbone visual DINOv2 junto con un modulo de prediccion de affordance en representacion bird's-eye-view. El entrenamiento se realiza con XTuner en dos etapas: una primera etapa (stage 1) y una segunda etapa (stage 2) denominada `catbev_PE3D_True_batch4x2_lr2e-05x5_epoch1`, que corresponde al modelo principal reportado en la Tabla I del articulo con 57.72 de GeoAcc y 42.83 en objetivos ocluidos. El nombre de la configuracion sugiere concatenacion de caracteristicas BEV y uso de codificacion posicional 3D (PE3D).

Los checkpoints publicados contienen solo los parametros entrenados; las partes congeladas (InternVL2-2B y DINOv2) deben cargarse por separado usando las configuraciones del repositorio de codigo. El repositorio tambien incluye checkpoints de ablacion correspondientes a las Tablas I-III del articulo. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Prediccion de affordance de navegacion condicionada por instrucciones en lenguaje natural.
- Razonamiento sobre escenas parcialmente ocluidas para inferir zonas transitables.
- Representacion bird's-eye-view (BEV) del entorno para planificacion de movimiento.
- Procesamiento conjunto de vision e instrucciones textuales (vision-lenguaje).
- Prediccion de affordance en 3D (PE3D) segun la configuracion del checkpoint principal.
- Uso como componente en pipelines de robotica movil (no como chatbot general).
- Soporte de tool calling: no disponible.
- Soporte de agentes multi-paso: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Navegacion de robots moviles en interiores ocluidos: el modelo predice zonas transitables a partir de la percepcion parcial y de una instruccion como "ve a la cocina", permitiendo al planificador evitar obstaculos no visibles directamente.
- Robots de reparto en almacenes: integrado en el stack de navegacion, BEACON interpreta ordenes en lenguaje natural y genera mapas de affordance BEV que el planificador usa para trazar rutas entre estanterias.
- Investigacion en affordance learning: los checkpoints de ablacion permiten reproducir las Tablas I-III del articulo y comparar variantes arquitectonicas sin reentrenar.
- Robots de asistencia en el hogar: el modelo puede recibir instrucciones verbales y estimar la transitabilidad de pasillos o habitaciones con muebles que ocluyen parte de la escena.
- Benchmarking de navegacion condicionada por lenguaje: sirve como baseline para evaluar nuevos metodos de prediccion de affordance bajo oclusion en entornos simulados o reales.
- Prototipos de robotica con licencia permisiva: al ser MIT, puede integrarse en productos comerciales o en demos de laboratorio sin restricciones de licencia.
- Docencia y experimentacion: el par de checkpoints stage1/stage2 permite estudiar el efecto del entrenamiento en dos etapas sobre la calidad de la prediccion de affordance.

## Benchmarks y rendimiento

El unico dato numerico publicado en la informacion disponible es el del checkpoint principal (stage 2), correspondiente a la Tabla I del articulo:

| Modelo / configuracion | GeoAcc | GeoAcc en objetivos ocluidos |
|---|---|---|
| BEACON (stage 2, `catbev_PE3D_True_batch4x2_lr2e-05x5_epoch1`) | 57.72 | 42.83 |

No se han publicado en la informacion disponible resultados adicionales de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), ya que no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al partir de InternVL2-2B mas DINOv2 y modulos BEV, se estima un consumo moderado, pero el dato exacto no se publica.
- GPU recomendadas: no especificadas en la informacion disponible; por el tamano del backbone (2B) cabe previsiblemente en GPUs de gama alta de consumo, aunque no se confirma.
- Cabe en GPU de consumo: probablemente si (backbone de 2B), pero sin confirmacion oficial.
- Opciones de despliegue: los checkpoints son de XTuner y requieren cargarse con las configuraciones del repositorio de codigo; no se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEACON | Backbone InternVL2-2B + DINOv2 + modulos BEV | No disponible | Navegacion condicionada por lenguaje con oclusion | MIT | Checkpoints en HF |
| InternVL2-2B | 2B | No disponible en esta ficha | Vision-lenguaje general | No disponible en esta ficha | HF |
| Modelos de affordance de navegacion comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio contiene solo parametros entrenados; es necesario cargar las partes congeladas desde InternVL2-2B y DINOv2 y usar las configuraciones del codigo, lo que anade complejidad de despliegue.
- No es un modelo de proposito general: esta especializado en prediccion de affordance de navegacion y no debe usarse como asistente conversacional.
- Riesgo de alucinacion en la interpretacion de instrucciones o en la estimacion de transitabilidad en escenas muy distintas a las del entrenamiento.
- No se documentan sesgos conocidos ni la composicion del dataset de entrenamiento en la informacion disponible.
- Idiomas soportados no especificados; no se garantiza el funcionamiento con instrucciones en castellano.
- Aunque la licencia es MIT, el uso comercial requiere verificar las licencias del backbone base (InternVL2-2B) y de DINOv2.
- El rendimiento en objetivos ocluidos (42.83 GeoAcc) es notablemente inferior al global (57.72), lo que debe tenerse en cuenta en produccion.
- No se publican datos de latencia, throughput ni requisitos exactos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/HsinyuG/BEACON
- Paper: https://arxiv.org/abs/2603.09961
- Codigo: https://github.com/HsinyuG/BEACON
- Dataset: https://huggingface.co/datasets/HsinyuG/BEACON-Data
- Project page: https://xin-yu-gao.github.io/beacon/
- Modelo base: https://huggingface.co/OpenGVLab/InternVL2-2B
