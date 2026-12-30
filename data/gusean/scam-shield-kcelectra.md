# gusean/scam-shield-kcelectra

## Resumen
Scam Shield KcELECTRA es un clasificador binario de texto en coreano que distingue mensajes de estafa (phishing y smishing) de mensajes normales. Lo publica el usuario gusean como componente del proyecto Scam Shield, cuyo servidor lo invoca para aquellos textos que sus reglas deterministas no consiguen dirimir. Se construye sobre el checkpoint preentrenado beomi/KcELECTRA-base y se distribuye ya convertido a ONNX en precision int8, con un tamaño de aproximadamente 110 MB, pensado para inferencia en CPU.

Su relevancia practica reside en el binomio coste/precision: al operar en un contenedor ligero y sin GPU, puede incrustarse como servicio de filtrado en filtros de SMS, chats de soporte o pasarelas de mensajeria, complementando reglas heuristicas con un juicio semantico. El autor reporta metricas del sistema final (reglas mas modelo), no del clasificador aislado: 89,6 % de mensajes fraudulentos detectados sobre 393 casos y 0,4 % de falsos positivos sobre 4.333 mensajes legitimos.

El repo tiene 0 descargas y 0 likes en el momento de la consulta, con una huella de disco de 0,1 GB y licencia MIT. La model card esta redactada en coreano y no incluye detalles sobre hiperparametros, epocas ni protocolo de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer codificador KcELECTRA (ELECTRA con generador y discriminador, preentrenado sobre coreano) con cabeza de clasificacion binaria |
| Parametros totales | No disponible (el checkpoint base KcELECTRA-base no declara cifra en la informacion proporcionada; el artefacto ONNX int8 ocupa aproximadamente 110 MB) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible (heredada de KcELECTRA-base, no se explicita en la model card) |
| Tipos de cuantizacion | int8 ONNX |
| Idiomas soportados | Coreano (ko) |
| Licencia | MIT |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento
El modelo parte de beomi/KcELECTRA-base, un discriminador ELECTRA preentrenado en coreano que substituye los tokens corruptos por vocabulario nativo en lugar de predecir los originales, lo que reduce el coste de preentrenamiento frente a BERT en corpus coreanos. Sobre ese checkpoint se anade una cabeza de clasificacion con dos salidas, `logits` en el orden [normal, estafa], y se ajustan los pesos para la deteccion de fraude en mensajeria.

Los datos de ajuste provienen de dos fuentes declaradas por el autor: frases sinteticas escritas especificamente (no mensajes reales de victimas) y la particion de conversaciones cotidianas de songys/Chatbot_data bajo licencia MIT. No se informa del numero de ejemplos, de la epocas, ni de si se aplico tecnicas de desbalanceo o aumentacion, y no hay referencia a RLHF o DPO, lo cual es coherente con un encoder discriminativo. La innovacion operativa del artefacto es la exportacion a ONNX int8: el modelo se ejecuta en CPU sin acelerador, y el pipeline previsto exige un preprocesado de normalizacion en dos pasos, `mask_text` y `rule_view`, que enmascara numeros de telefono y de cuenta y revierte caracteres ofuscados (leetspeak o homoglifos) antes de la tokenizacion.

## Capacidades
- Clasificacion binaria de texto coreano: etiqueta estafa frente a normal mediante dos logits.
- Deteccion de phishing y smishing en mensajes de texto y chat.
- Inferencia en CPU con el peso int8 de aproximadamente 110 MB, apta para entornos donde no hay GPU.
- Integracion como segunda linea de defensa detras de un motor de reglas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; es un modelo encoder con salida directa de logits.
- Capacidades multilingues: limitadas al coreano.
- Capacidades de vision o audio: no disponibles.

## Casos de uso
- Filtrado de SMS en pasarela de operador: procesar cada mensaje entrante con el ONNX int8 en CPU antes de entregarlo al usuario, usando la etiqueta de estafa como senal de bloqueo o marca de advertencia; encaja porque el throughput en CPU es suficiente para volumenes por lotes y el coste marginal es bajo.
- Moderacion de chats de atencion al cliente: el modelo recibe el texto normalizado con `mask_text` y `rule_view` y marca mensajes sospechosos para revision humana antes de que el agente interactue con enlaces o numeros de cuenta implicados.
- Enrutado posterior al motor de reglas: en el servidor de Scam Shield, solo los textos que no casan con patrones deterministas se envian al clasificador; esto reduce la carga y aprovecha la sensibilidad semantica del encoder para casos que las reglas no cubren.
- Deteccion de smishing en aplicaciones de banca movil: integrar el modelo en el cliente o en el backend para advertir al usuario al recibir mensajes con solicitudes de transferencia o credenciales, con el umbral ajustado para priorizar el bajo falso positivo (0,4 % reportado en el sistema completo).
- Analisis forense de lotes de mensajes: clasificar conjuntos de reportes de victimas offline para priorizar denuncias o construir conjuntos de aprendizaje posterior, usando el modelo como etiquetador debil sobre miles de filas en CPU.
- Filtro preventivo en tiendas de aplicaciones o plataformas de anuncios: evaluar mensajes directos que contienen palabras relacionadas con dinero (creditos, cuotas, financiacion) y derivar a revision manual los que el modelo marque como estafa.
- Monitorizacion de canales de mensajeria en comunidades coreanas: cola de consumo en Kafka o Redis donde un worker con ONNX Runtime clasifica y empuja alertas al panel de seguridad.

## Benchmarks y rendimiento

| Metrica | Resultado | Conjunto de evaluacion |
|---|---|---|
| Tasa de deteccion de estafas | 89,6 % | 393 mensajes fraudulentos, datos publicos no usados en entrenamiento |
| Tasa de falsas alertas sobre mensajes normales | 0,4 % | 4.333 mensajes legitimos, datos publicos no usados en entrenamiento |

Los valores corresponden al sistema final que combina reglas y modelo, no al clasificador evaluado de forma aislada, ni a metricas estandar como MMLU, HumanEval o GSM8K, que no se han publicado en la informacion disponible.

## Requisitos de hardware
- VRAM: no requiere GPU; el artefacto ONNX int8 de aproximadamente 110 MB se ejecuta en CPU.
- GPU recomendadas: no son necesarias; cualquier CPU moderna con soporte de instrucciones vectoriales es suficiente para uso en linea.
- Encaje en GPU de consumo: irrelavante para el diseno previsto, pero el checkpoint base KcELECTRA-base en precision completa podria cargarse en GPU consumer; el repo solo publica la variante int8 ONNX.
- Opciones de despliegue: ONNX Runtime (libreria declarada por el autor); otros servidores como vLLM, llama.cpp o TGI no aplicar, al ser un encoder de clasificacion y no un modelo generativo.
- Latencia y throughput: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gusean/scam-shield-kcelectra | Clasificador encoder coreano para estafa | No disponible (base KcELECTRA-base) | No disponible | 89,6 % deteccion / 0,4 % falso positivo (sistema con reglas) | MIT | ONNX int8 en Hugging Face |
| beomi/KcELECTRA-base | Checkpoint preentrenado coreano | No disponible | No disponible | No aplica como clasificador | No disponible en la informacion | Hugging Face |
| Clasificadores BERT/KcBERT ajustados a spam coreano | Encoder | Multiples variantes | No disponible | No disponible | Variables | Hugging Face |

La comparativa de rendimiento frente a otros clasificadores de spam coreanos no es posible con los datos disponible, ya que el autor no publica comparaciones con terceros y las metricas reportadas son del sistema mixto con reglas.

## Limitaciones y advertencias
- El umbral de falso positivo bajo depende de las reglas previas; el modelo aislado puede elevar la tasa de falsas alertas.
- Falsos positivos conocidos: anuncios legitimos con terminos monetarios como "a plazos" o "creditos para emprendedores" pueden clasificarse como estafa.
- No es un detector universal: espera texto coreano y puede degradarse con jerga, dialectos o dominios de dominio muy especifico no vistos en los datos sinteticos.
- El entrenamiento se basa en frases sinteticas y un dataset conversacional de proposito general (songys/Chatbot_data), no en mensajes reales reportados; el sesgo hacia los patrones redactados por el autor es previsible.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificacion erratica ante ofuscaciones no cubiertas por `rule_view`.
- El pipeline exige obligatoriamente el preprocesado `mask_text` y `rule_view`; omitirlo reduce la precision y puede exponer datos personales en el registro de inferencia.
- El autor advierte explicitamente de no tomar decisiones sobre personas o transacciones basandose solo en la salida del modelo; debe actuar como senal adicional con revision humana.
- Licencia MIT permite uso comercial, pero no existe garantia del autor ni auditoria de sesgos publicada.
- Repositorio sin traccion (0 descargas, 0 likes al consultar): ausencia de evidencia de uso en produccion y de problemas resueltos en issues.

## Enlaces
- Hugging Face: https://huggingface.co/gusean/scam-shield-kcelectra
- Repositorio del proyecto: https://github.com/gu-sean/scam-shield
- Checkpoint base: https://huggingface.co/beomi/KcELECTRA-base
- Dataset conversacional de referencia: https://huggingface.co/datasets/songys/Chatbot_data
