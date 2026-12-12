# GlucoseDao/WHAT_IF_FORECAST-Timestral_28M-R.81-2h-announced_meals-physio_consistency

## Resumen

Timestral-28M (R.81) es un modelo de series temporales especializado en la predicción de glucosa a dos horas vista, con resolución de cinco minutos, desarrollado por GlucoseDao. Toma como entrada las últimas 72 horas de datos de monitorización continua de glucosa (CGM), insulina basal, bolos y carbohidratos, y devuelve la mediana de la predicción en mg/dL. Su particularidad es que responde a comidas anunciadas: si se declara una ingesta de carbohidratos, la predicción se eleva de forma fisiológicamente coherente.

El modelo parte de Timestral-28M, un modelo fundacional de series temporales, y se afina sobre los conjuntos MetaboNet, AI-READI y la parte del cohorte iLet excluida de evaluación (R.52e). Se publica como grafo ONNX de aproximadamente 0,1 GB, pensado para ejecutarse en un teléfono. Es un modelo de investigación, no un dispositivo médico.

Su relevancia es doble: por un lado, demuestra que es posible inyectar conocimiento fisiológico en un modelo de pronóstico sin degradar sustancialmente el error; por otro, su empaquetado ONNX lo hace desplegable en entornos de borde, algo poco habitual en modelos de series temporales clínicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de series temporales Timestral-28M (detalle interno no disponible) |
| Parametros totales | 28M (segun denominacion del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 72 horas de historial CGM a intervalos de 5 minutos (864 pasos) mas bloque de 2 horas de carbohidratos anunciados |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`model.onnx`) |
| Entradas | Historial de glucosa, insulina basal, bolos y carbohidratos; bloque de carbohidratos anunciados |
| Salida | Prediccion mediana de glucosa en mg/dL a 2 horas, cada 5 minutos |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo se basa en Timestral-28M, un modelo fundacional de series temporales, afinado sobre los conjuntos MetaboNet, AI-READI y la porcion del cohorte iLet excluida de evaluacion (R.52e). Sobre ese afinamiento se aplica una segunda fase (R.81) para ensenar al modelo a responder a comidas anunciadas: en una cuarta parte de las ventanas de entrenamiento se repite el pronostico anadiendo una comida, y la diferencia debe cumplir restricciones fisiologicas, a saber, sin cambio antes de la comida, sin caida despues y un incremento de al menos una decima parte del ascenso de libro en la ventana de 30 a 120 minutos.

Antes de esta fase, el modelo ignoraba las comidas anunciadas: una comida de 60 g elevaba su pronostico a dos horas en solo 1 mg/dL. Tras el ajuste, esa misma comida lo eleva unos 53 mg/dL. El coste aceptado fue un deterioro de hasta 1 punto de MARD. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO; el modelo es puramente numerico y no emplea tecnicas de decodificacion especulativa.

## Capacidades

- Prediccion de glucosa a 2 horas vista con resolucion de 5 minutos a partir de 72 horas de historial.
- Integracion de multiples senales: glucosa CGM, insulina basal, bolos registrados y carbohidratos.
- Respuesta fisiologica a comidas anunciadas: incremento de unos 53 mg/dL ante una comida de 60 g, sin cambio antes del evento.
- Coherencia temporal: una comida anunciada con una hora de antelacion no altera la prediccion antes de su ingesta.
- Empaquetado ONNX para inferencia en dispositivos de borde (telefono).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues por su naturaleza numerica.
- No dispone de entrada para dosis de insulina planificada; esa funcion corresponde al modelo KronLSTM (R.80).

## Casos de uso

- Prediccion en el propio telefono: el grafo ONNX permite ejecutar el pronostico localmente sin enviar datos fisiologicos a la nube, lo que resulta adecuado para aplicaciones de salud con requisitos de privacidad.
- Simulacion de escenarios de comida: un usuario o investigador puede introducir una comida hipotetica y observar el impacto previsto en la glucosa a dos horas, util para educacion en diabetes.
- Investigacion clinica en control glucemico: el modelo sirve como componente de pronostico en estudios que analizan la relacion entre carbohidratos anunciados y evolucion de la glucosa.
- Desarrollo de interfaces de anuncio de comidas: aplicaciones que registran ingestas pueden usar el modelo para mostrar al usuario una previsualizacion del efecto esperado.
- Evaluacion de algoritmos de control: el pronostico a dos horas puede integrarse en lazos de simulacion para probar estrategias de gestion sin riesgo para pacientes.
- Analisis retrospectivo de cohortes: sobre los datos de iLet, MetaboNet o AI-READI, el modelo permite estudiar discrepancias entre la fisiologia esperada y la observada ante comidas declaradas.
- Prototipado de asistentes de salud de borde: dado su reducido tamano (0,1 GB) y su formato ONNX, encaja en pruebas de concepto de asistentes que funcionan sin conectividad.

## Benchmarks y rendimiento

Evaluacion sobre 3.173 origenes de pronostico del conjunto corregido iLet:

| Metrica | R.81 sin carbohidratos anunciados | R.81 con carbohidratos anunciados | R.52e sin carbohidratos | R.52e con carbohidratos |
|---|---|---|---|---|
| MARD (30-120 min) | 18,20 % | 18,56 % | 18,22 % | 18,06 % |
| Incremento ante comida de 60 g (2 h) | no disponible | ~53 mg/dL | no disponible | ~1 mg/dL |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, dado que el modelo no es linguistico.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; el grafo ONNX ocupa aproximadamente 0,1 GB, por lo que cabe en memoria de movil o en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Una GPU consumer (por ejemplo, RTX 4090) solo aportaria velocidad marginal.
- Cabe en cualquier GPU consumer y en la mayoria de telefonos modernos mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (movil, escritorio o servidor); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MARD (30-120 min) | Respuesta a comidas | Licencia | Formato |
|---|---|---|---|---|---|---|
| R.81 (este modelo) | 28M | 72 h historial + 2 h anuncios | 18,20 % / 18,56 % | Si (~53 mg/dL ante 60 g) | no disponible | ONNX |
| R.52e (modelo padre) | no disponible | no disponible | 18,22 % / 18,06 % | No (~1 mg/dL ante 60 g) | no disponible | no disponible |
| R.80 KronLSTM | no disponible | no disponible | no disponible | Responde a dosis de insulina planificada | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de pronostico glucemico en la documentacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de investigacion; no es un dispositivo medico y no debe usarse para decidir dosis de insulina.
- No dispone de entrada para dosis de insulina planificada; un bolo ya registrado en el origen del pronostico mueve la prediccion menos de lo que dicta la fisiologia.
- La respuesta a comidas anunciadas implica un deterioro de hasta 1 punto de MARD respecto al modelo padre.
- El modo de relleno de huecos desde ambos lados no esta incluido en el grafo ONNX publicado.
- Las comprobaciones de conversion ONNX miden la fidelidad del grafo frente a PyTorch, no la precision del pronostico.
- No se dispone de informacion sobre sesgos poblacionales, aunque al entrenarse sobre cohortes concretas (MetaboNet, AI-READI, iLet) puede no generalizar a otras poblaciones.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Riesgo de alucinacion no aplicable en el sentido linguistico, pero si de predicciones fisicamente implausibles fuera de la distribucion de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlucoseDao/WHAT_IF_FORECAST-Timestral_28M-R.81-2h-announced_meals-physio_consistency
- Documentacion de entradas e inferencia: ONNX.md (dentro del repositorio del modelo)
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
