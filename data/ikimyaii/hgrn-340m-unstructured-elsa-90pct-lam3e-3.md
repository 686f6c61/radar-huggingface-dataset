# ikimyaii/HGRN-340M-unstructured-ELSA-90pct-lam3e-3

## Resumen

HGRN-340M-unstructured-ELSA-90pct-lam3e-3 es un punto de control experimental de un modelo HGRN (Hierarchical Gated Recurrent Network) de 341 millones de parametros, derivado de m-a-p/340M-20B-HGRN-pure-baseline mediante poda no estructurada al 90% de dispersidad con el codigo oficial de ELSA (paper arXiv:2510.01650). Lo publica el usuario ikimyaii como linea base para una familia de modelos EHWS de su cuenta, y su proposito es servir como referencia medible frente a variantes posteriores, no como modelo listo para produccion.

La relevancia radica en que documenta de forma transparente el coste de aplicar el metodo ELSA sin cambios en su configuracion de referencia (4096 pasos ADMM, paso z cada 32 pasos, batch 1 x 8 acumulacion, lr 2e-4, lambda 3e-3 en lugar del 0.01 del paper) sobre un modelo HGRN pequeno. El resultado es una perdida severa de calidad: la perplejidad en WikiText-2 pasa de 21,96 a 137,06, y la media de cero-shot en lm-evaluation-harness cae de 0,4400 a 0,3578. La poda afecta a todas las capas lineales internas de los bloques (168 capas), mientras que embeddings y lm_head permanecen densos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGRN (Hierarchical Gated Recurrent Network), familia de modelos recurrentes lineales del ecosistema flash-linear-attention |
| Parametros totales | 341.148.672 |
| Parametros activos | no disponible (no es mixture of experts; la dispersidad es no estructurada sobre pesos) |
| Longitud de contexto | no disponible (el entrenamiento de poda uso secuencias de 2.048 tokens sobre C4) |
| Tipos de cuantizacion | no disponible (checkpoint en bf16; no se documentan versiones GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles (entrenamiento sobre C4 en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamano del repositorio 1,4 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura HGRN del checkpoint base m-a-p/340M-20B-HGRN-pure-baseline: una red recurrente con compuertas jerarquicas y atencion lineal, compatible con la libreria flash-linear-attention (requiere instalacion y `import fla` antes de cargarlo con AutoModelForCausalLM). El paso de poda se ejecuto con el script principal de ELSA sin modificar respecto a su ejecucion de referencia HGRN-1.3B al 80%, salvo la penalizacion lambda ajustada a 3e-3.

El proceso de poda uso poda no estructurada con un unico umbral de magnitud por capa, de modo que las filas de cada matriz terminan con distinto numero de no ceros: en las 168 capas podadas, la fila mas densa tiene de media 3,81 veces los no ceros de la fila media, y en la peor capa hasta 7,07 veces. El ajuste se realizo con 4096 pasos ADMM (paso z cada 32 iteraciones), batch 1 con 8 de acumulacion, learning rate de 2e-4, bf16 y 32.768 secuencias de C4 de 2.048 tokens tokenizadas con el tokenizador del propio modelo, semilla 0. La ejecucion completa consumio 2,49 horas en una A100 de 40 GB. La dispersidad medida sobre los pesos finales es de 0,9000.

## Capacidades

- Generacion de texto autoregresiva (herencia del checkpoint base HGRN).
- Razonamiento linguistico y tareas de comprension evaluadas en lm-evaluation-harness (arc_challenge, arc_easy, boolq, hellaswag, openbookqa, rte, winogrande).
- Modelado de lenguaje en ingles sobre corpus C4 y WikiText-2.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo de pensamiento): no disponibles.
- Punto de partida para experimentos de poda y dispersion (valor principal de este checkpoint).

## Casos de uso

- Referencia reproducible para investigacion en poda no estructurada: el checkpoint permite reproducir exactamente las metricas del paper ELSA sobre HGRN-340M con lambda 3e-3 y comparar variantes propias; el coste de entrenamiento documentado (2,49 h en A100 40 GB) hace viable repetir el experimento.
- Linea base para la familia EHWS del autor: sirve como punto de partida para medir mejoras en dispersion antes de evaluar sobre datos adicionales; adecuado porque sus pesos, dispersidad medida y configuracion estan completamente documentados.
- Estudio de desequilibrio de filas en poda no estructurada: los datos de la fila mas densa (3,81x la media, 7,07x en la peor capa) permiten analizar el impacto de esta deformidad en la calidad final y calibrar umbrales por fila frente a por capa.
- Investigacion sobre fallo de escala en tareas de comprension: las caidas de arc_easy (0,6153 a 0,3308) o openbookqa (0,2380 a 0,1200) frente a la estabilidad en rte (0,5126 a 0,5271) y winogrande (0,5059 a 0,5043) sugieren un dataset valido para estudiar que tipos de tareas degrada la dispersion no estructurada.
- Docencia y divulgacion sobre compresion de modelos recurrentes: la documentacion del proceso (ADMM, umbral por capa, hiperparametros) y su coste en una unica A100 lo convierten en un ejemplo pedagogico de pipeline de poda completo.
- No es adecuado para despliegue en produccion: la perplejidad en WikiText-2 (137,06) y C4 (74,41) frente a 21,96 y 21,94 del modelo denso indica que el uso practico queda limitado a experimentacion.

## Benchmarks y rendimiento

Perplejidad bajo el protocolo de evaluacion de ELSA (conjuntos de test de WikiText-2 y C4, formula del paper, fp16), una unica ejecucion:

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Dense (base) | 21,96 | 21,94 |
| Este modelo (90% podado, ELSA) | 137,06 | 74,41 |

Precision cero-shot con lm-evaluation-harness:

| Tarea | Dense | Este modelo |
|---|---|---|
| arc_challenge | 0,2628 | 0,1706 |
| arc_easy | 0,6153 | 0,3308 |
| boolq | 0,6028 | 0,5835 |
| hellaswag | 0,3423 | 0,2684 |
| openbookqa | 0,2380 | 0,1200 |
| rte | 0,5126 | 0,5271 |
| winogrande | 0,5059 | 0,5043 |
| Media | 0,4400 | 0,3578 |

Metricas adicionales verificadas: dispersidad de las capas podadas 0,9000; fila mas densa con 3,81x los no ceros de la fila media en las 168 capas podadas (peor capa 7,07x).

## Requisitos de hardware

- VRAM estimada para inferencia: 1,4 GB en el formato bf16 del repositorio; aproximadamente 0,7 GB en fp16. No se documentan cuantizaciones.
- GPU recomendadas: el entrenamiento de poda se ejecuto en una A100 40GB (2,49 h); para inferencia no se publican mediciones.
- Capacidad en GPU de consumo: por tamano de pesos (341M parametros) cabe con holgura en cualquier GPU consumer actual, aunque no se han publicado pruebas ni latencias.
- Opciones de despliegue: requiere flash-linear-attention (`import fla`) junto a transformers con AutoModelForCausalLM.from_pretrained; compatibilidad con llama.cpp, Ollama, vLLM o TGI no disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (HGRN-340M, 90% ELSA) | 341.148.672 | no disponible (entrenado sobre 2.048) | WikiText-2 PPL 137,06; media harness 0,3578 | no disponible | Hugging Face (ikimyaii) |
| m-a-p/340M-20B-HGRN-pure-baseline (dense) | ~340M (no disponible exacto) | no disponible | WikiText-2 PPL 21,96; media harness 0,4400 | no disponible en esta ficha | Hugging Face (m-a-p) |
| HGRN-1.3B al 80% (referencia ELSA) | ~1,3B | no disponible | no disponible en la informacion suministrada | no disponible | referenciado en el paper arXiv:2510.01650 |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion severa de calidad: la perplejidad en WikiText-2 multiplica por mas de seis (21,96 a 137,06) y la media cero-shot cae mas de 8 puntos porcentuales (0,4400 a 0,3578).
- El deterioro no es uniforme: arc_easy cae de 0,6153 a 0,3308 y openbookqa de 0,2380 a 0,1200, mientras que rte y winogrande apenas varian; no conviene extrapolar su comportamiento a tareas no evaluadas.
- Poda no estructurada con umbral por capa: el desequilibrio por filas (3,81x la media, 7,07x en la peor capa) implica aceleracion practica limitada y dificulta un despliegue optimizado.
- Licencia no disponible: no es posible confirmar condiciones de uso comercial; debe consultarse el repositorio del modelo base antes de cualquier uso fuera de investigacion.
- Sesgos conocidos: no disponibles en la informacion; el modelo proviene de C4 en ingles, por lo que la cobertura multilingue no esta documentada.
- Riesgo de alucinacion y calidad de generacion: no evaluados con benchmarks de generacion abierta; el estado del checkpoint (linea base experimental con 0 descargas y 0 likes) desaconseja su uso en produccion.
- Rendimiento medido en una unica ejecucion (semilla 0): no hay intervalos de confianza ni replicaciones.
- Han de cumplirse los requisitos de carga (flash-linear-attention instalada con `import fla`) antes de usar AutoModelForCausalLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/HGRN-340M-unstructured-ELSA-90pct-lam3e-3
- Modelo base: https://huggingface.co/m-a-p/340M-20B-HGRN-pure-baseline
- Paper ELSA: https://arxiv.org/abs/2510.01650
- Codigo oficial de ELSA: no disponible en la informacion proporcionada
- Repositorio / demo adicionales: no disponibles en la informacion proporcionada
