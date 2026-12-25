# ghostcitadel/the-empty-seat-choice-model

## Resumen

The Empty Seat Choice Model (AltUtilityNet 1.1.0) es un modelo neuronal compacto de eleccion discreta desarrollado por Ghost Citadel. Estima la utilidad de cada alternativa disponible en un conjunto de opciones de agencia de viajes simuladas para el mercado Madrid–Barcelona (por ejemplo, distintos billetes de tren o la opcion de no viajar), y aplica un softmax enmascarado para producir probabilidades que suman uno sobre las alternativas disponibles. Con solo 11.196 parametros entrenables, es un artefacto de investigacion sobre datos sinteticos, no un sistema de pricing ni de prevision de demanda listo para produccion.

Su interes actual es metodologico: muestra como imponer restricciones estructurales (coeficiente precio-utilidad positivo con softplus que entra con signo negativo, monotonia propia respecto al precio, consistencia ante permutaciones y alternativas no disponibles con probabilidad exactamente nula) sin renunciar a una red neuronal. Incluye evaluacion independiente en semillas posteriores y en escenarios de interrupcion ferroviaria, ademas de comparaciones honestas frente a una logit multinomial clasica.

El modelo esta publicado en Hugging Face con licencia Apache 2.0, en ingles y con pesos en safetensors. La model card advierte explicitamente de que las cuotas agregadas de mercado no identifican preferencias individuales y de que los resultados no deben interpretarse como decisiones economicas fiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de utilidad especifica por alternativa (AltUtilityNet 1.1.0) con codificador compartido, pooling enmascarado del conjunto de alternativas y agregacion enmascarada de contexto; softmax enmascarado sobre utilidades |
| Parametros totales | 11.196 parametros entrenables (los metadatos del Hub indican 11.244) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica como ventana de tokens: la entrada es un tensor [batch, alternativas, 24] con mascara booleana [batch, alternativas] de disponibilidad; el numero de alternativas es variable |
| Tipos de cuantizacion | No disponible (modelo de 11.196 parametros; no se documenta cuantizacion) |
| Idiomas soportados | Ingles (segun metadatos y model card); las variables de entrada son numericas y categoricas, no texto libre |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Pytorch) |

## Arquitectura y entrenamiento

AltUtilityNet 1.1.0 es una red de utilidad para modelos de eleccion discreta. Un codificador de alternativas con anchura oculta 48 procesa cada alternativa a partir de 24 caracteristicas ordenadas (precio, tiempo puerta a puerta, penalizaciones de horario y fiabilidad, flexibilidad y fidelidad, beneficios incluidos, indicadores de modo, antelacion, party y equipaje, proxies de preferencia observables, hora deseada, carga observada, condiciones de mercado competidor y ferroviario, y promocion). Una capa de pooling enmascarado sobre el conjunto de alternativas y otra de agregacion de contexto enmascarada producen una representacion invariante a permutaciones; una cabeza escalar emite una utilidad por alternativa y se aplica un softmax enmascarado de modo que las alternativas no disponibles o de relleno reciben probabilidad exactamente cero. El coeficiente de precio se parametriza con softplus positivo que entra con signo negativo, lo que impone monotonia propia respecto al precio manteniendo fijos el resto de inputs y la disponibilidad. Existen alternativas explicitas de espera (outside option).

El entrenamiento usa 15.914 elecciones de agencia sinteticas para entrenamiento y 3.973 para validacion, depuradas por viaje, procedentes de un mercado simulado calibrado con estadisticas agregadas publicas seleccionadas. Se optimiza con Adam (learning rate 0.002, batch 512, 20 epocas) seleccionando el mejor checkpoint por NLL de validacion. La evaluacion independiente emplea 10.913 elecciones base de semillas posteriores y 11.343 elecciones emparejadas con interrupcion ferroviaria. No se documenta RLHF ni DPO; el modelo no maneja lenguaje natural, solo caracteristicas estructuradas de eleccion.

## Capacidades

- Estimacion de utilidades y probabilidades de eleccion condicionadas a un conjunto variable de alternativas, con manejo exacto de alternativas no disponibles.
- Consistencia ante permutaciones del orden de alternativas (discrepancia maxima 1.19e-7) y suma de probabilidades sobre alternativas disponibles igual a uno (error maximo 2.38e-7).
- Monotonia propia respecto al precio mediante restriccion softplus en el coeficiente de precio.
- Soporte de alternativas de espera u opcion externa explicitas.
- Evaluacion en escenarios de interrupcion ferroviaria (aunque las caracteristicas de interrupcion no varian en el entrenamiento, por lo que el modelo no puede aprender su efecto).
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto: no es un LLM, es un modelo tabular de eleccion discreta.

## Casos de uso

- Investigacion econometrica aplicada: util como referencia neuronal restringida frente a logit multinomial y logit anidado compatibles con RUM, permitiendo comparar NLL, Brier, Top-1, Top-3 y ECE en un mismo conjunto de elecciones simuladas.
- Docencia y estudio de redes neuronales en modelos de eleccion discreta: permite reproducir el ejemplo de inferencia enmascarada y las pruebas de permutacion descritas en la model card con un modelo diminuto y reproducible.
- Validacion de pipelines de datos de eleccion: sirve para comprobar que el esquema de 24 caracteristicas, las mascaras de disponibilidad y el preprocesamiento se gestionan correctamente antes de escalar a modelos mayores.
- Simulacion de sensibilidad al precio en un mercado de agencia controlado: la restriccion de monotonia propia permite analizar el efecto de variaciones de precio sobre la probabilidad de eleccion en datos sinteticos Madrid–Barcelona.
- Estudio de la identificabilidad con estadisticas agregadas: el artefacto ejemplifica por que las cuotas de mercado agregadas no identifican preferencias individuales, util como caso de advertencia en informes metodologicos.
- Prototipado de evaluacion con semillas independientes: la separacion entre semillas base y de interrupcion sirve como plantilla de evaluacion honesta para modelos de eleccion.

## Benchmarks y rendimiento

Resultados de agencia-tiempo independientes (columna combinada: semilla base posterior y semilla emparejada de interrupcion). Menor NLL, Brier y ECE es mejor.

| Modelo | NLL combinado | Brier | Top-1 | Top-3 | ECE |
|---|---:|---:|---:|---:|---:|
| Frecuencia empirica | 2.9557 | 0.9200 | 0.5829 | 0.5977 | 0.5061 |
| Logit multinomial historico (v1.0) | 2.0546 | 0.6526 | 0.5829 | 0.6540 | **0.0244** |
| Logit anidado compatible con RUM | 2.1081 | 0.6576 | 0.5829 | 0.6804 | 0.0629 |
| Red neuronal sin restricciones | 1.8890 | 0.6633 | 0.5834 | 0.6829 | 0.1279 |
| Red neuronal restringida (este repositorio) | **1.8073** | **0.6493** | 0.5829 | **0.7460** | 0.0876 |

Aviso de la model card: las dos filas de logit se detuvieron a las 20 epocas, antes de converger. La misma logit multinomial entrenada hasta convergencia obtiene NLL 1.685 en la semilla base posterior, donde este modelo obtiene 1.684 (diferencia 0.001, IC 95% de -0.007 a 0.008), por lo que en datos como los de entrenamiento no es mejor que una logit simple. En la semilla de interrupcion la logit convergida rinde mal (NLL 4.03), pero ningun modelo puede aprender el efecto de una interrupcion porque esas caracteristicas no varian en el entrenamiento. El Top-1 de aproximadamente 0.58 se debe a que el 58% de los clientes espera.

Resultados adicionales del modelo restringido: NLL 1.6842 en la semilla base posterior, 1.9256 bajo interrupcion ferroviaria y 1.8080 en las 31.847 elecciones de test de canal completo. Como comparacion de politica secuencial se ajusto una policy-MNL con nueva semilla (71), batch 512 y mejor checkpoint de validacion, con NLL/Brier/ECE agrupados de 2.0331/0.6524/0.0320; sus pesos, configuracion, historial y metricas estan en `policy_mnl/`.

Pruebas de comportamiento ejecutadas: probabilidad maxima asignada a una alternativa no disponible de 0; error maximo de suma de probabilidades de 2.38e-7; discrepancia maxima ante permutacion de alternativas de 1.19e-7.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (11.196 parametros en precision completa); el consumo real depende del tamano del batch y del numero de alternativas, pero cabe con holgura en cualquier GPU o incluso en CPU.
- GPU recomendadas: innecesarias; cualquier GPU consumer (RTX 4090, serie RTX 30, incluso integradas) ejecuta la inferencia sin limitacion practica.
- Cabe en consumer GPU: si, en todas, y tambien en CPU.
- Opciones de despliegue: Pytorch en Python (es el unico runtime documentado; se indican `training.py`, `config.json` y `preprocessing.json` del repositorio). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | NLL combinado | ECE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Red neuronal restringida (este modelo) | 11.196 | 24 caracteristicas por alternativa, conjunto variable | **1.8073** | 0.0876 | Apache 2.0 | Hugging Face |
| Red neuronal sin restricciones | No disponible | Misma entrada | 1.8890 | 0.1279 | No disponible | Citado en la model card |
| Logit multinomial historico (v1.0) | No disponible (pesos no publicados) | Misma entrada | 2.0546 | **0.0244** | No disponible | Pesos no publicados |
| Logit anidado compatible con RUM | No disponible | Misma entrada | 2.1081 | 0.0629 | No disponible | Citado en la model card |
| Policy-MNL | Misma arquitectura | Misma entrada | 2.0331 | 0.0320 | No disponible | Carpeta `policy_mnl/` del repositorio |

La model card aclara que la logit multinomial convergida iguala en NLL a este modelo en la semilla base posterior (1.685 frente a 1.684), por lo que la ventaja observada en la tabla combinada no debe extrapolarse fuera de los datos sinteticos de entrenamiento.

## Limitaciones y advertencias

- Es un artefacto de investigacion: no es un modelo de pricing aereo ni de prevision de demanda listo para produccion, segun la propia model card.
- Entrenado con datos sinteticos calibrados con estadisticas agregadas publicas; las cuotas de mercado agregadas no identifican preferencias individuales.
- Las caracteristicas de interrupcion ferroviaria no varian en el entrenamiento, por lo que el modelo no ha aprendido su efecto y su rendimiento bajo interrupcion (NLL 1.9256) no es extrapolable.
- El Top-1 de aproximadamente 0.58 refleja que el 58% de los clientes espera; una accuracy alta no es evidencia de buenas decisiones economicas.
- La calibracion (ECE) es peor que la de la logit multinomial historica (0.0876 frente a 0.0244).
- Dependencia fuerte del esquema ordenado de 24 caracteristicas y del preprocesamiento definido en `config.json` y `preprocessing.json`; cualquier cambio de orden o escala invalida el modelo.
- Solo ingles en metadatos; no hay soporte multilingue ni procesamiento de texto libre.
- No dispone de cuantizaciones publicadas ni de integracion documentada con motores de inferencia estandar.
- Sin garantias de sesgo documentadas; al tratarse de datos sinteticos, los sesgos provienen de los supuestos de calibracion y no estan auditados.
- Riesgo de alucinacion no aplicable: no genera texto, solo probabilidades sobre alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ghostcitadel/the-empty-seat-choice-model
- Dataset: https://huggingface.co/datasets/ghostcitadel/the-empty-seat
- ML Intern (herramienta de construccion): https://hf.co/chat?mode=ml-intern
- Reto de evaluacion contra linea base econometrica: https://hf.co/chat?mode=ml-intern&prompt=Evaluate%20ghostcitadel%2Fthe-empty-seat-choice-model%20against%20an%20econometric%20baseline
- Reproduccion del ejemplo de inferencia enmascarada: https://hf.co/chat?mode=ml-intern&prompt=Reproduce%20the%20masked%20inference%20example%20for%20ghostcitadel%2Fthe-empty-seat-choice-model
- Referencias arXiv citadas en metadatos: arXiv:2207.12877, arXiv:2404.13198, arXiv:2501.05221 (enlaces directos a los papers no proporcionados en la informacion disponible)
