# ColinHuang/LifeBoundary-Evo2

## Resumen

LifeBoundary-Evo2 (生命边界) es un checkpoint de PyTorch con ajuste fino completo sobre el modelo genomico Evo 2 7B de Arc Institute, publicado por el usuario ColinHuang. Su proposito es predecir 17 fenotipos microbianos a partir de fragmentos de ADN de 2.048 bases, cubriendo tareas de clasificacion (forma celular, tipo de energia, flagelos, tincion de Gram, motilidad, tolerancia al oxigeno, formacion de esporas), clasificacion multietiqueta (fuentes de carbono, aceptores y donadores de electrones, fuentes de nitrogeno) y regresion estandarizada (temperaturas, pH y salinidad optimos y rangos).

El modelo parte del backbone Evo 2 7B (6.594.478.217 parametros en los pesos) y anade una cabeza MLP compartida que lee la ultima posicion de ADN en `blocks.28.mlp.l3`, produciendo 68 salidas: 25 logits de clase, 31 logits multietiqueta y 12 extremos de regresion. El checkpoint corresponde al paso 3200 de una ejecucion denominada R10 frozen v1plus y se distribuye como snapshot completo de 13,2 GB con safetensors, sin registro en Transformers AutoModel y con un cargador PyTorch propio que depende del paquete Evo2.

Su relevancia es acotada pero concreta: es un ejemplo de ajuste fino supervisado de un modelo de lenguaje genomico para fenotipado microbiano, con resultados descriptivos publicados sobre 11.600 fragmentos evaluados. No obstante, el propio autor advierte de sesgo de seleccion (el paso 3200 se eligio por rango medio entre 17 checkpoints), de que el cargador independiente aun requiere validacion GPU de extremo a extremo y de que las predicciones son de investigacion, sin validacion experimental individual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Evo 2 (transformer genomico) con cabeza MLP compartida para 17 tareas |
| Parametros totales | 6.594.478.217 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 bases por fragmento de ADN (crop) |
| Tipos de cuantizacion | no disponible; el autor indica BF16 en GPU CUDA |
| Idiomas soportados | no aplica (modelo de secuencias de ADN, alfabeto A/C/G/T/N) |
| Licencia | no disponible para el ajuste fino; el modelo base Evo 2 7B es Apache 2.0 (LICENSE-Evo2.txt) |
| Formato de pesos | safetensors (checkpoint PyTorch completo, 13,2 GB) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura Evo 2 7B de Arc Institute, un transformer de lenguaje genomico entrenado sobre secuencias de ADN, y le anade una cabeza MLP compartida entre las 17 tareas de fenotipado. Cada tarea se condiciona con un prefijo propio de 10 caracteres seguido de 2.048 bases; el clasificador lee la ultima posicion de ADN en la capa `blocks.28.mlp.l3`. Las 68 salidas se reparten en 25 logits de clasificacion, 31 logits multietiqueta y 12 extremos de regresion estandarizada. La cabeza original de reconstruccion, no utilizada, se conserva para permitir una carga estricta del state dict.

El ajuste fino es supervisado y completo (full fine-tuning) sobre etiquetas de fenotipos derivadas de BacDive, segun la atribucion del autor. El checkpoint publicado corresponde al paso 3200 de la ejecucion R10 frozen v1plus. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifica si el backbone permanecio congelado durante el ajuste pese al nombre de la ejecucion. La prediccion de taxonomia se realiza con un modelo separado y queda fuera de esta release.

## Capacidades

- Prediccion de 7 fenotipos de clasificacion uniclase: cell_shape, energy_type, flagella, gram_stain, motility, oxygen_tolerance y spore_formation.
- Prediccion multietiqueta de 4 tareas: carbon_source, electron_acceptor, electron_donor y nitrogen_source, con probabilidades sigmoideas y etiquetas ordenadas.
- Regresion de 6 pares de extremos estandarizados: growth_temperature_opt_C, growth_temperature_range_C, pH_opt, pH_range, salinity_opt_wv_percent y salinity_range.
- Procesamiento de fragmentos de ADN de 2.048 bases con alfabeto A/C/G/T/N y prefijo de tarea de 10 caracteres.
- Salida de probabilidades locales por tarea, prediccion local y argmax global coherente con la regla de decision publicada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo especializado de biologia computacional.
- No incluye prediccion taxonomica (fuera del alcance de esta release).

## Casos de uso

- Anotacion preliminar de genomas microbianos: dado un fragmento de 2.048 bases, el modelo devuelve probabilidades para forma celular, tincion de Gram, motilidad o formacion de esporas, utiles como filtro previo antes de caracterizacion experimental.
- Priorizacion de cepas en cribados: la prediccion de tolerancia al oxigeno, temperatura optima y pH optimo permite ordenar candidatos de una coleccion antes de ensayos de laboratorio, reduciendo el numero de pruebas necesarias.
- Analisis de fuentes metabolicas: las salidas multietiqueta de carbon_source, electron_donor y electron_acceptor sirven para inferir perfiles metabolicos aproximados y orientar el diseno de medios de cultivo.
- Investigacion comparativa de genomas: al procesar multiples fragmentos por genoma, los resultados agregados permiten explorar variabilidad intragenomica en fenotipos como salinidad o rango de temperatura.
- Generacion de hipotesis para validacion: los extremos de regresion (pH_opt, growth_temperature_opt_C) se pueden usar como hipotesis cuantitativas que despues se contrastan con datos de BacDive o experimentos propios.
- Docencia y prototipado en bioinformatica: el cargador PyTorch incluido y el snapshot completo permiten reproducir el flujo de inferencia en entornos de investigacion con GPU CUDA BF16, sin depender de descargas adicionales del modelo base.
- Integracion en pipelines de anotacion funcional: las probabilidades por tarea pueden alimentar bases de datos internas o sistemas de decision, siempre que se trate cada salida como prediccion de investigacion y no como anotacion validada.

## Benchmarks y rendimiento

Evaluacion historica R10 v1plus mixed2500 sobre 11.600 fragmentos puntuados. El paso 3200 se selecciono por rango medio entre 17 checkpoints, por lo que las cifras son descriptivas y estan sujetas a sesgo de seleccion. En clasificacion se usa el argmax global de clase; Sample-F1@k emplea el numero real de etiquetas de cada fragmento como k (generalmente desconocido en inferencia); el RMSE de extremos agrupa ambos extremos sin procesar.

| Tarea | Fragmentos | Metrica | Valor |
|---|---:|---|---:|
| cell_shape | 866 | Accuracy | 50,35 % |
| energy_type | 228 | Accuracy | 84,21 % |
| flagella | 396 | Accuracy | 72,73 % |
| gram_stain | 400 | Accuracy | 98,00 % |
| motility | 400 | Accuracy | 87,00 % |
| oxygen_tolerance | 720 | Accuracy | 72,50 % |
| spore_formation | 400 | Accuracy | 93,00 % |
| carbon_source | 1699 | Sample-F1@k | 62,37 % |
| electron_acceptor | 606 | Sample-F1@k | 65,13 % |
| electron_donor | 860 | Sample-F1@k | 62,95 % |
| nitrogen_source | 811 | Sample-F1@k | 34,52 % |
| growth_temperature_opt_C | 844 | Endpoint RMSE | 7,786 |
| growth_temperature_range_C | 754 | Endpoint RMSE | 7,836 |
| pH_opt | 957 | Endpoint RMSE | 0,968 |
| pH_range | 703 | Endpoint RMSE | 1,058 |
| salinity_opt_wv_percent | 429 | Endpoint RMSE | 2,429 |
| salinity_range | 527 | Endpoint RMSE | 3,457 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 6,59 mil millones de parametros en BF16 el peso del modelo ronda los 13 GB, por lo que se requiere una GPU con al menos 16 GB de VRAM para cargar el checkpoint y algo mas para activaciones y el fragmento de 2.048 bases.
- GPU recomendadas: el autor indica una GPU CUDA con soporte BF16; por tamano encajan A100, H100, L40S o RTX 4090 (24 GB).
- GPU de consumo: cabe en RTX 4090 (24 GB) y en tarjetas de 16 GB en BF16 con margen ajustado; no se documentan pruebas en GPUs de 8-12 GB.
- Opciones de despliegue: el autor proporciona un cargador PyTorch propio (`lifeboundary.py`) que usa la arquitectura y el tokenizador del paquete Evo2, con PyTorch 2.7.1, CUDA 12.8 y FlashAttention 2.8.0.post2. No hay registro en Transformers AutoModel, por lo que no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor senala que el cargador independiente aun necesita validacion GPU de extremo a extremo.
- Entorno de referencia: Linux, Python 3.12, dependencias fijadas en `requirements.txt` y verificacion de integridad con `SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LifeBoundary-Evo2 | 6,59 B | 2.048 bases | 17 fenotipos microbianos | no disponible para el ajuste fino; base Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Evo 2 7B (arcinstitute) | 7 B (aprox.) | no disponible en la informacion | Modelo genomico base | Apache 2.0 | Hugging Face, modelo base |
| Modelo taxonomico separado del autor | no disponible | no disponible | Prediccion de taxonomia | no disponible | no incluido en esta release |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de rendimiento. La unica comparativa directa es con el modelo base Evo 2 7B, del que este checkpoint deriva mediante ajuste fino supervisado y al que anade cabezas de prediccion.

## Limitaciones y advertencias

- Sesgo de seleccion: el paso 3200 se eligio por rango medio entre 17 checkpoints sobre el mismo benchmark, por lo que las metricas publicadas estan sesgadas al alza.
- Un fragmento de 2.048 bases puede no ser representativo de un genoma completo; los resultados agregados dependen de como se muestreen los fragmentos.
- Predicciones de investigacion sin validacion experimental individual: no deben usarse como anotacion definitiva en contextos clinicos, regulatorios o de bioseguridad.
- Sample-F1@k usa el numero real de etiquetas como k, un dato desconocido en inferencia real, lo que limita la interpretabilidad de esas cifras.
- En multietiqueta, las etiquetas no observadas pueden corresponder a anotaciones ausentes y no a ausencias reales; el umbral de corte debe elegirse segun el caso de uso.
- En regresion, el intervalo de visualizacion (valores negativos sustituidos por cero y ordenados) puede alterar valores cientificamente significativos; para metricas deben usarse los extremos sin procesar.
- El cargador independiente aun requiere validacion GPU de extremo a extremo, segun el propio autor.
- No se declara licencia para las contribuciones del ajuste fino; solo se referencia la licencia Apache 2.0 del modelo base, por lo que el uso comercial del checkpoint derivado es incierto.
- No hay registro en Transformers AutoModel ni soporte documentado de frameworks de inferencia habituales, lo que complica la integracion en produccion.
- Metadatos del Hub sin pipeline, idiomas ni licencia declarados; 0 descargas y 0 likes en el momento de la consulta.
- El repositorio no incluye datos de entrenamiento, estado del optimizador ni credenciales; la reproducibilidad del ajuste fino no es completa con la informacion publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ColinHuang/LifeBoundary-Evo2
- Modelo base Evo 2 7B: https://huggingface.co/arcinstitute/evo2_7b
