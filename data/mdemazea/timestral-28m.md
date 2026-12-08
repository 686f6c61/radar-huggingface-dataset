# mdemazea/Timestral-28M

## Resumen

Timestral-28M es un modelo fundacional de series temporales para pronóstico zero-shot, desarrollado por el equipo de Mistral AI dentro de la familia Timestral (que incluye versiones de 5M, 28M, 123M y 209M parametros). Este checkpoint concreto resuelve el problema del pronóstico de series temporales sin entrenamiento especifico por dominio: dado un historico de valores (con posibles variables exogenas y valores faltantes), produce una distribucion predictiva cuantilica sobre el horizonte futuro.

La arquitectura es un transformer basado en parches (patch-based) con atencion temporal y atencion entre variables (time attention y variate attention), 12 capas y dimension de embedding 384. Cada parche agrupa 32 pasos temporales, lo que permite manejar contextos de hasta 32.768 pasos (1.024 parches) y horizontes de hasta 1.024 pasos en un solo forward pass. La salida son 21 cuantiles, lo que facilita la construccion de intervalos de prediccion.

Su relevancia actual radica en que compite en los tres benchmarks de referencia del area (GIFT-Eval, TIME y fev-bench) y, segun el autor, todos los modelos de la familia superan a cualquier otro modelo de su mismo tamano. Con solo 28M de parametros y un repo de 0,1 GB, es un candidato realista para despliegue en produccion con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en parches con time attention y variate attention, 12 capas, embedding de 384 |
| Parametros totales | 27.821.184 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 32.768 pasos temporales (1.024 parches de 32 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | Modified MIT (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 12 capas y dimension 384 que procesa la serie temporal mediante parches de 32 pasos. Cada parche se embebe a partir de sus valores y de los indicadores de valor faltante, de modo que el modelo aprende a tratar los NaN de forma nativa. Sobre esa representacion aplica dos mecanismos de atencion complementarios: atencion temporal (entre parches a lo largo del tiempo) y atencion entre variables (para capturar correlaciones entre series multivariantes y covariables). La entrada admite variables objetivo univariantes o multivariantes, covariables pasadas y covariables conocidas en el futuro, tanto numericas como categoricas (estas ultimas codificadas mediante target encoding).

El pronostico se emite como 21 cuantiles (0,01, 0,05, 0,1, 0,15, ..., 0,85, 0,9, 0,95, 0,99) en un unico forward pass de hasta 1.024 pasos (32 parches). Para horizontes mas largos, el modelo pronostica por bloques y anade la mediana de cada bloque al contexto antes de predecir el siguiente, una estrategia de decodificacion autorregresiva por bloques. La inferencia se ejecuta en PyTorch sobre CPU o GPU. No se han publicado en la informacion disponible detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Pronostico zero-shot de series temporales univariantes y multivariantes sin reentrenamiento por dominio.
- Manejo nativo de valores faltantes mediante indicadores de NaN en el embedding de cada parche.
- Soporte de covariables pasadas y covariables conocidas en el futuro, numericas y categoricas.
- Prediccion cuantilica probabilistica con 21 cuantiles, apta para intervalos de confianza y decisiones bajo incertidumbre.
- Contexto largo de hasta 32.768 pasos, adecuado para series con estacionalidades anuales o historicos extensos.
- Pronostico multi-paso mediante decodificacion por bloques con realimentacion de la mediana.
- Inferencia en CPU o GPU con PyTorch.
- No soporta generacion de texto, codigo, vision, tool calling ni razonamiento multi-paso: es un modelo puramente numerico.

## Casos de uso

- Prevision de demanda en retail: con contexto de hasta 32.768 pasos se puede modelar la estacionalidad semanal y anual de cada SKU, incorporando promociones como covariables conocidas en el futuro y generando intervalos de pedido con los cuantiles 0,1 y 0,9.
- Planificacion de capacidad en infraestructura: pronosticar metricas de carga (CPU, memoria, peticiones por segundo) a partir de historicos largos y calendarios de eventos, usando los cuantiles extremos para dimensionar con margen de seguridad.
- Gestion energetica: predecir consumo electrico o generacion renovable con covariables meteorologicas conocidas a futuro, aprovechando la atencion entre variables para capturar correlaciones entre sensores.
- Finanzas y tesoreria: proyeccion de flujos de caja o volumen de transacciones con bandas de incertidumbre, adecuado para escenarios de planificacion a medio plazo por su horizonte de 1.024 pasos por bloque.
- Monitorizacion industrial (predictive maintenance): pronosticar la evolucion de sensores de maquinaria y detectar desviaciones respecto al intervalo cuantilico esperado, con tratamiento nativo de huecos en la telemetria.
- Investigacion en series temporales: servir como baseline fundacional ligero (28M) en experimentos comparativos sobre GIFT-Eval, TIME o fev-bench, con un coste computacional muy inferior al de los modelos de 123M y 209M.
- Pronostico por lotes en entornos con recursos limitados: al caber en CPU y ocupar 0,1 GB en safetensors, permite ejecutar pipelines de forecasting en contenedores sin GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Timestral-5M | Timestral-28M | Timestral-123M | Timestral-209M |
|---|---|---|---|---|---|
| GIFT-Eval | MASE (menor mejor) | 0,705 | 0,678 | 0,659 | 0,658 |
| GIFT-Eval | CRPS (menor mejor) | 0,479 | 0,461 | 0,448 | 0,446 |
| TIME | MASE (menor mejor) | 0,652 | 0,638 | 0,628 | 0,626 |
| TIME | CRPS (menor mejor) | 0,545 | 0,534 | 0,525 | 0,522 |
| fev-bench | SQL skill score (mayor mejor) | 46,19 | 48,42 | 50,18 | 50,39 |
| fev-bench | MASE skill score (mayor mejor) | 34,54 | 37,27 | 39,19 | 39,49 |

El autor afirma que todos los modelos de la familia superan a cualquier otro modelo de su mismo tamano en estos benchmarks, con Timestral-209M en estado del arte zero-shot. No se han publicado en la informacion disponible comparaciones directas con modelos de terceros en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los pesos (27,8M de parametros, unos 111 MB), con overhead adicional de activaciones segun el tamano del batch y del contexto.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 4090 o A100 no aportan ventaja por capacidad de memoria, pero aceleran el throughput en lotes grandes.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1-2 GB de VRAM; tambien funciona en CPU.
- Opciones de despliegue: PyTorch nativo (CPU o GPU) mediante la libreria `timestral`; no se ha documentado soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Timestral-28M | 27,8M | 32.768 pasos | Transformer patch-based con atencion temporal y entre variables | Modified MIT | Hugging Face |
| Timestral-5M | no disponible | no disponible | misma familia | Modified MIT | Hugging Face |
| Timestral-123M | no disponible | no disponible | misma familia | Modified MIT | Hugging Face |
| Timestral-209M | no disponible | no disponible | misma familia | Modified MIT | Hugging Face |

No se dispone en la informacion proporcionada de datos de modelos comparables de otros desarrolladores (parametros, contexto, rendimiento o licencia), por lo que la comparativa se limita a la propia familia Timestral.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y no han sido verificados de forma independiente.
- No se han publicado detalles sobre los datos de entrenamiento, lo que impide evaluar sesgos de dominio (por ejemplo, sobrerrepresentacion de series financieras o de retail).
- Riesgo de alucinacion en sentido estadistico: el modelo puede producir pronosticos plausibles pero incorrectos en regimenes no vistos, especialmente en series con cambios estructurales o eventos extremos.
- El pronostico por bloques realimenta la mediana, lo que puede acumular error en horizontes muy largos.
- La licencia se etiqueta como "other" en Hugging Face aunque el autor la describe como Modified MIT; conviene revisar el fichero LICENSE antes de un uso comercial. El autor prohibe expresamente usos que infrinjan derechos de terceros, incluida propiedad intelectual.
- No es un modelo linguistico: no procesa texto, codigo ni imagenes, y no admite tool calling ni razonamiento multi-paso.
- No se han documentado tipos de cuantizacion ni soporte en runtimes de inferencia alternativos a PyTorch.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mdemazea/Timestral-28M
- Pagina principal de la familia Timestral: https://huggingface.co/mistralai/Timestral-209M
- Timestral-5M: https://huggingface.co/mistralai/Timestral-5M
- Timestral-123M: https://huggingface.co/mistralai/Timestral-123M
- Licencia: https://huggingface.co/mistralai/Timestral-28M/blob/main/LICENSE
- Leaderboard GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Leaderboard TIME: https://huggingface.co/spaces/Real-TSF/TIME-leaderboard
- Leaderboard fev-bench: https://huggingface.co/spaces/autogluon/fev-bench
