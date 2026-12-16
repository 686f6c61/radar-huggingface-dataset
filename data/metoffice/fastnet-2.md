# MetOffice/FastNet-2

## Resumen

FastNet-2.0-det-global es un modelo global determinista de predicción meteorológica numérica (NWP) de rango medio desarrollado conjuntamente por la Oficina Meteorológica del Reino Unido (Met Office) y el Alan Turing Institute. Se enmarca dentro del framework Anemoi y es la segunda generación de la familia FastNet, tras FastNet 1.1, con mejoras en RMSE, un mayor número de variables y una mayor fidelidad espectral gracias a una función de pérdida basada en wavelets.

El modelo sigue una arquitectura encoder-processor-decoder con graph transformers sobre una malla icosaédrica refinada seis veces. El encoder proyecta el estado atmosférico desde la rejilla de entrada a un espacio latente de menor resolución sobre nodos de malla; el processor avanza ese estado latente en incrementos de seis horas; y el decoder devuelve la predicción al dominio de salida. Las predicciones se generan mediante rollout autorregresivo, con una formulación residual en la que el decoder predice el incremento a sumar al estado de entrada.

Su relevancia radica en que ofrece una alternativa determinista a los modelos NWP tradicionales, con una ventana de evaluación típica de hasta 10 días y un enfoque de optimización sensible a la escala espacial que reduce artefactos y mejora la representación de características de pequeña escala. Se publica únicamente para inferencia, no para entrenamiento ni ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-processor-decoder con graph transformers sobre malla icosaédrica refinada 6 veces |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de predicción meteorológica, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OGL v3.0 (pesos); scripts de inferencia bajo AGPL v3.0 |
| Formato de pesos | no disponible (tamaño del repo: 1,4 GB) |

## Arquitectura y entrenamiento

FastNet-2.0-det-global emplea una estructura encoder-processor-decoder en la que los tres componentes son graph transformers. El encoder es un grafo bipartito direccional que enlaza el estado atmosférico actual definido en las celdas de la rejilla de entrada con un espacio latente de menor resolución definido sobre nodos de malla. La malla es una malla icosaédrica refinada seis veces: partiendo de los vértices y aristas de un icosaedro, cada cara triangular se subdivide en cuatro y el proceso se repite seis veces. El processor avanza el estado latente en la malla en incrementos de seis horas. El decoder mapea la representación latente de vuelta al dominio de salida y la predicción se realimenta como entrada para los pasos siguientes durante el rollout autorregresivo.

El modelo utiliza una formulación residual: la salida del decoder representa el incremento que se suma al estado de entrada mediante conexiones skip-level, en lugar de predecir el campo completo desde cero. Se entrenó con una función de pérdida en el espacio de wavelets que penaliza por separado los errores a distintas escalas espaciales, lo que mejora la fidelidad espectral respecto a modelos deterministas similares. El entrenamiento se realizó exclusivamente con datos históricos de ERA5 del periodo 1980-2022, y el modelo se inicializa con ERA5. No se especifica el número de tokens ni la composición detallada del dataset más allá de la fuente ERA5.

## Capacidades

- Predicción meteorológica global determinista de rango medio, con evaluación típica hasta 10 días de horizonte temporal.
- Rollout autorregresivo en incrementos de seis horas.
- Generación de predicciones sobre múltiples variables atmosféricas (el modelo amplía las variables respecto a FastNet 1.1, aunque no se detalla la lista completa).
- Optimización sensible a la escala espacial mediante pérdida en espacio de wavelets, que reduce artefactos y mejora la representación de características de pequeña escala.
- Formulación residual con conexiones skip-level para predecir incrementos sobre el estado de entrada.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües ni de visión, audio o modo de razonamiento explícito.
- Soporta experimentos de sensibilidad (perturbación de campos de entrada) y análisis de casos de estudio de eventos notables.

## Casos de uso

- Benchmarking frente a líneas base: el modelo puede utilizarse para comparar métricas RMSE frente a otros modelos NWP deterministas, gracias a su evaluación documentada hasta 10 días de horizonte.
- Experimentos de sensibilidad: al ser un modelo de inferencia pura, permite perturbar los campos de entrada (por ejemplo, condiciones iniciales) y observar el efecto en la predicción resultante.
- Análisis de casos de estudio de eventos meteorológicos notables: el modelo puede generar predicciones globales para episodios históricos concretos y compararlas con reanálisis ERA5.
- Investigación en predicción meteorológica basada en machine learning: sirve como referencia reproducible para estudiar arquitecturas graph transformer aplicadas a NWP.
- Evaluación de fidelidad espectral: su función de pérdida en wavelets lo hace adecuado para estudiar la representación de características de pequeña escala y la aparición de artefactos en modelos deterministas.
- Generación de predicciones globales a partir de reanálisis histórico o en tiempo real: el modelo acepta entradas de reanálisis atmosférico para producir patrones meteorológicos globales.
- Exploración de inicialización con distintos análisis: permite estudiar cómo varía el rendimiento al inicializar desde análisis del Met Office frente a datos consistentes con ERA5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 30 GB de memoria de GPU según la model card.
- GPU recomendadas: Nvidia con compute capability 8.0 o superior (equivalente a A100 o superior). Dispositivos con compute capability inferior no han sido probados.
- Soporte en GPU AMD: experimental.
- Cabe en GPU consumer: no disponible; los requisitos de 30 GB de VRAM y compute capability 8.0 excluyen las GPU consumer habituales según la información disponible.
- Opciones de despliegue: framework Anemoi (anemoi-inference) con Python 3.12 (requisito estricto: Python >=3.11, <3.13). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Dependencia opcional: la configuración de ejemplo de anemoi-inference descarga una porción de datos ERA5 del Copernicus Climate Data Store, lo que requiere registro y clave de API.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastNet-2.0-det-global | no disponible | no aplica | Mejora de RMSE respecto a FastNet 1.1 (sin cifras publicadas) | OGL v3.0 (pesos) / AGPL v3.0 (scripts) | Hugging Face (MetOffice/FastNet-2) |
| FastNet 1.1 (FastNet-global) | no disponible | no aplica | Línea base de la familia FastNet | no disponible | Hugging Face (MetOffice/FastNet-global) |
| Otros modelos NWP deterministas | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con FastNet 1.1, del que se indica que FastNet v2 mejora los RMSE y añade variables. No se proporcionan datos de otros modelos comparables.

## Limitaciones y advertencias

- Entrenado exclusivamente con ERA5, por lo que hereda sus características, sesgos y limitaciones.
- ERA5 tiene un espaciado de rejilla horizontal de aproximadamente 30 km; la resolución efectiva de características no ligadas a diferencias de escala de rejilla (como costas u orografía) es varias veces ese espaciado.
- No debe esperarse que represente con precisión fenómenos por debajo de esa escala, como precipitación convectiva localizada u otras características de alta resolución.
- Entrenado solo con datos históricos (1980-2022); puede no representar con precisión eventos sin precedentes que el cambio climático reciente haya hecho más probables.
- No ha sido entrenado ni ajustado con análisis del Met Office; su rendimiento al inicializarse desde análisis del Met Office puede diferir del obtenido con datos consistentes con ERA5.
- La salida se trata actualmente como "analysis-ready" según la clasificación del Met Office.
- Es un modelo determinista y no proporciona indicación de incertidumbre en sus salidas.
- Se publica solo para inferencia: no se soportan entrenamiento ni ajuste fino en esta versión.
- Fuera de alcance: no está destinado a predicción operativa, toma de decisiones críticas para la seguridad ni emisión de avisos públicos.
- Restricciones de licencia: los pesos están bajo OGL v3.0 y los scripts de inferencia bajo AGPL v3.0; debe revisarse el cumplimiento de la AGPL para uso en producción.
- Soporte en AMD GPUs experimental; dispositivos con compute capability inferior a 8.0 no han sido probados.

## Enlaces

- Hugging Face: https://huggingface.co/MetOffice/FastNet-2
- FastNet 1.1: https://huggingface.co/MetOffice/FastNet-global
- Paper: https://arxiv.org/abs/2610.37325
- Documentación de Anemoi: https://anemoi.readthedocs.io/en/latest/
- Licencia OGL v3.0: https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/
- Clasificación data-readiness del Met Office: https://reference.metoffice.gov.uk/DataCategories/data-readiness
