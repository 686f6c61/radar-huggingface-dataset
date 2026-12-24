# MetOffice/FastNet-2

## Resumen
FastNet 2.0 (checkpoint `FastNet-2.0-det-global`) es un modelo de predicción numérica del tiempo (NWP) basado en aprendizaje profundo para rango medio, desarrollado conjuntamente por la Oficina Meteorológica del Reino Unido (Met Office) y el Alan Turing Institute. Emplea una arquitectura de grafos encoder-processor-decoder sobre una malla icosaédrica refinada seis veces, con un processor que avanza el estado latente en incrementos de seis horas mediante rollout autorregresivo. El modelo se ha entrenado exclusivamente con datos de reanálisis ERA5 del período 1980-2022.

La versión global determinista publicada incorpora varias mejoras frente a FastNet 1.1: menores errores RMSE, más variables de salida y una función de pérdida definida en espacio wavelet que penaliza separadamente los errores a distintas escalas espaciales, lo que mejora la fidelidad espectral y la representación de características de pequeña escala frente a otros modelos deterministas. Se distribuye bajoOpen Government Licence v3.0 (OGL) y está orientado a investigación e inferencia exploratoria, no a operaciones de predicción reales.

Es relevante porque demuestra cómo modelos de grafos pueden igualar o aproximar a otros modelos de NWP por IA manteniendo un coste de inferencia reducido y una licencia abierta institucional, en un contexto donde el modelado meteorológico con IA está pasando rápidamente a la esfera pública y académica.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | GNN encoder-processor-decoder con graph transformer y malla icosaédrica refinada (6 subdivisiones) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no MoE) |
| Longitud de contexto | no disponible (rollout autorregresivo; evaluación habitual hasta 10 dias de plazo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de datos meteorológicos, no multilingüe) |
| Licencia | OGL v3.0 (pesos); scripts de inferencia AGPL v3.0 |
| Formato de pesos | no disponible (repo de 1,4 GB; framework Anemoi) |

## Arquitectura y entrenamiento
FastNet 2.0 sigue un esquema encoder-processor-decoder. El encoder es un grafo bipartito direccional que conecta el estado atmosférico actual definido sobre celdas de la rejilla de entrada con un espacio latente de menor resolución definido sobre nodos de una malla icosaédrica refinada seis veces. El processor avanza el estado latente en pasos de seis horas, y el decoder mapea dicho estado de vuelta al dominio de salida. El modelo usa formulación residual: el decoder produce el incremento a añadir al estado de entrada mediante conexiones skip, en lugar de predecir el campo completo desde cero. Durante el rollout, cada predicción se realimenta como entrada del siguiente paso.

El entrenamiento se realizó con una función de pérdida en espacio wavelet que penaliza de forma separada errores a distintas escalas espaciales, lo que mejora la fidelidad espectral frente a modelos deterministas similares. El modelo se entrenó exclusivamente con ERA5 (1980-2022) y se inicializa con ERA5; no se ha entrenado con análisis del Met Office, y la versión publicada es solo de inferencia (no se soportan entrenamiento ni fine-tuning). No se han proporcionado datos sobre cantidad de tokens, composición del dataset ni uso de RLHF/DPO.

## Capacidades
- Predicción meteorológica global determinista a medio plazo, con plazos evaluados típicamente hasta 10 días.
- Generación autorregresiva en pasos de 6 horas sobre una malla icosaédrica.
- Salida de múltiples variables meteorológicas (la model card no detalla la lista concretas).
- Mejora de la fidelidad espectral y de la representación de pequeñas escalas gracias a la pérdida wavelet.
- Integración con el framework Anemoi para inferencia.
- Experimentos de sensibilidad (por ejemplo, perturbación de campos de entrada) y análisis de casos de estudio.
- Benchmarking frente a líneas base.
- No soporta tool calling ni razonamiento multi-paso en el sentido de LLM.

## Casos de uso
- Benchmarking frente a modelos NWP deterministas: FastNet 2.0 se puede usar como línea base global determinista en estudios comparativos con otros modelos de NWP por IA, dado que se libera con pesos y scripts de inferencia.
- Experimentos de sensibilidad: se pueden perturbar campos de entrada (temperatura, viento, presión) y lanzar rollouts autorregresivos para analizar la respuesta del modelo a cambios en las condiciones iniciales.
- Análisis de casos de estudio: para eventos meteorológicos notables, el modelo puede generar predicciones deterministas hasta 10 días usando ERA5 como condición inicial.
- Investigación sobre fidelidad espectral de modelos NWP con IA: al usar pérdida wavelet y grafo jerárquico, permite estudiar cómo distintas arquitecturas representan escalas pequeñas.
- Prototipado de sistemas de predicción en entornos académicos o de investigación: el modelo tiene requisitos de 30 GB de VRAM y se ejecuta en GPU A100 o superior, lo que encaja en clústeres de investigación.
- Evaluación de la transferencia de ERA5 a otros reanálisis: al liberarse solo con inicialización ERA5, permite cuantificar el impacto de inicializar con análisis del Met Office u otras fuentes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica mejoras en RMSE respecto a FastNet 1.1 y mejor fidelidad espectral, pero no incluye tablas numéricas de MMLU, HumanEval, GSM8K u otras métricas.

## Requisitos de hardware
- VRAM para inferencia: 30 GB de memoria GPU según la model card.
- GPU recomendadas: Nvidia con compute capability 8.0 o superior (A100 equivalente o superior); dispositivos con menor compute capability no han sido probados.
- Soporte AMD: experimental.
- Cabe en GPU de consumo? No de forma fiable: una RTX 4090 con 24 GB queda por debajo de los 30 GB indicados; el modelo no está pensado para GPUs de consumo.
- Despliegue: framework Anemoi (anemoi.readthedocs.io), con scripts de inferencia en el repo; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Arquitectura | Parametros | Contexto / plazo | Licencia | Notas |
|---|---|---|---|---|---|
| FastNet 2.0 | GNN encoder-processor-decoder (graph transformer) | no disponible | hasta 10 dias evaluados | OGL v3.0 + AGPL v3.0 scripts | Global determinista, inicializado con ERA5 |
| FastNet 1.1 (FastNet-global) | GNN encoder-processor-decoder | no disponible | no disponible | no disponible en la informacion proporcionada | Predecesor; FastNet 2.0 reporta mejor RMSE y mas variables |
| Otros modelos NWP por IA (p.ej. Pangu-Weather, GraphCast, FourCastNet) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | No se proporcionan datos comparativos en la ficha |

## Limitaciones y advertencias
- Entrenado solo con ERA5 (1980-2022): hereda sesgos, características y limitaciones de ERA5.
- ERA5 tiene espaciado de rejilla de ~30 km; la resolución efectiva de características no ligadas a la rejilla es varias veces mayor, por lo que no representa bien precipitación convectiva localizada u otros fenómenos de alta resolución.
- Riesgo de no representar bien eventos sin precedentes asociados al cambio climático reciente, al entrenarse solo con datos históricos hasta 2022.
- No entrenado ni fine-tuneado con análisis del Met Office: su rendimiento puede diforir al inicializarse con análisis del Met Office en lugar de datos consistentes con ERA5.
- Salida tratada como "analysis-ready" según la Met Office, no como salida operativa.
- Modelo determinista: no proporciona indicación de incertidumbre.
- Uso fuera de alcance: no destinado a predicción operativa, decisiones críticas para la seguridad ni emisión de avisos públicos.
- Licencia: pesos bajo OGL v3.0 (permite uso comercial con atribución según la licencia); scripts de inferencia bajo AGPL v3.0, lo que puede afectar a la reutilización en productos derivados.
- Repositorio sin apenas tracción (0 descargas, 2 likes): no hay evidencia pública de validación independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MetOffice/FastNet-2
- FastNet 1.1: https://huggingface.co/MetOffice/FastNet-global
- Framework Anemoi: https://anemoi.readthedocs.io/en/latest/
- Paper (optimización scale-aware): https://arxiv.org/abs/2610.37325
- Technical overview (arquitectura FastNet v2.0): https://arxiv.org/abs/2612.26768
- Licencia OGL v3.0: https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/
- Data readiness (Met Office): https://reference.metoffice.gov.uk/DataCategories/data-readiness
