# kinasr/locheal-verdict-2b

## Resumen

LocHeal Verdict 2B es un modelo de vision-lenguaje especializado en la reparacion automatica de localizadores web (self-healing locators) para suites de pruebas de automatizacion construidas con Playwright o Selenium. Lo desarrolla el usuario kinasr sobre el modelo base LiquidAI/d1-2B, que emplea la arquitectura tri-hibrida LFM3-VL-2B de Liquid AI. El modelo recibe una captura de pantalla anotada con Set-of-Marks (SoM), telemetria del localizador roto y una lista de candidatos DOM vivos, y devuelve en una sola pasada forward el indice del candidato correcto o una abstencion explicita.

El problema que resuelve es doble. Por un lado, los heuristicos tradicionales basados en similitud de atributos DOM fallan cuando un refactor de frontend cambia etiquetas, clases y jerarquia a la vez, y ademas producen falsos positivos peligrosos (False Heals) al hacer clic en un boton equivocado cuando el elemento objetivo ha sido eliminado. Por otro, los LLM generativos alucinan selectores XPath/CSS invalidos y anaden latencia de varios segundos. LocHeal Verdict 2B evita ambos problemas mediante seleccion de candidatos sobre elementos DOM vivos en lugar de generacion de cadenas.

Con 2.180.325.888 parametros y un repositorio de 4,5 GB, el modelo se posiciona como un componente de decision System 1: rapido, calibrado y con una puerta de abstencion (Unknown) entrenada explicitamente para no sanar cuando el elemento ha desaparecido. Soporta 17 idiomas y se distribuye bajo la licencia LFM Open License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-VL-2B tri-hibrida (vision-lenguaje), basada en LiquidAI/d1-2B |
| Parametros totales | 2.180.325.888 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor evalua en MPS float16) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | LFM Open License 1.0 (license: other) |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/d1-2B, un modelo de decision construido sobre la arquitectura tri-hibrida LFM3-VL-2B de Liquid AI, que combina capas de atencion con componentes de estado recurrente para reducir el coste computacional en inferencia. LocHeal Verdict 2B anade un cabezal de lectura de slots (SlotReader) que, en una unica pasada forward, puntua los candidatos DOM superpuestos en la captura Set-of-Marks y emite una distribucion de probabilidad calibrada por temperatura sobre los indices de candidato mas la opcion Unknown.

El entrenamiento se realizo como fine-tuning supervisado sobre el modelo base con un curriculum 50/50: en la mitad de los ejemplos se proporciona una descripcion humana explicita del elemento objetivo y en la otra mitad el modelo debe inferir la intencion unicamente a partir de broken_locator, variable_name e intended_action. El conjunto de evaluacion out-of-distribution (locheal-ood-v1-benchmark, 360 muestras) cubre seis categorias: refactor de id/testid, reestructuracion CSS/DOM, deriva de copy e i18n, controles repetidos desambiguados, relayout de campos de formulario y estados no sanables (elemento eliminado, skeleton de carga, modal o consentimiento bloqueante). Se aplico calibracion de temperatura post-entrenamiento para reducir el error de calibracion esperado (ECE) del 17,0% del base al 0,4%.

## Capacidades

- Seleccion de candidato DOM en una sola pasada forward mediante SlotReader, sin generacion token a token de selectores.
- Grounding visual y semantico combinado sobre capturas Set-of-Marks.
- Abstencion explicita (Unknown) ante elementos eliminados, bloqueados por modal o en estado de carga.
- Funcionamiento con o sin descripcion humana del elemento objetivo (curriculum 50/50).
- Puntuacion de probabilidad calibrada por temperatura (ECE 0,4%, Brier 0,0068).
- Procesamiento de telemetria de localizador roto: broken_locator, variable_name, intended_action.
- Capacidades multilingues en 17 idiomas, relevante para deriva de copy e i18n.
- Integracion con pipelines de Playwright/Selenium mediante extraccion de elementos interactivos vivos.
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni thinking mode.

## Casos de uso

- Reparacion automatica de localizadores en suites Playwright: ante un fallo de selector, el framework extrae los elementos interactivos vivos, superpone badges SoM y el modelo elige el indice correcto; el framework sintetiza despues un localizador valido al 100% sobre el nodo DOM real.
- Prevencion de falsos positivos en CI/CD: cuando un desarrollador elimina un boton o rompe una pagina, el modelo devuelve Unknown con 0,0% de False-Heal Rate, evitando que el pipeline haga clic en un distractor cercano y enmascare un bug real.
- Migracion de frameworks de prueba: al pasar de Selenium a Playwright o tras un rediseno de frontend, el modelo reasigna localizadores rotos basandose en intencion semantica y posicion visual, reduciendo el mantenimiento manual.
- Pruebas de internacionalizacion: la categoria copy_and_i18n_drift alcanza 98,3% de acierto, por lo que el modelo sostiene localizadores cuando cambian los textos de la interfaz en cualquiera de los 17 idiomas soportados.
- Desambiguacion de controles repetidos: en tablas o listas con botones identicos, el modelo usa el contexto visual y la telemetria de variable_name para seleccionar el control correcto (100,0% en disambiguated_repeated_control).
- Monitorizacion de calidad en produccion: integrado en un runner de QA, puede puntuar la confianza de cada curacion y derivar a revision humana los casos con probabilidad baja, gracias a su calibracion (ECE 0,4%).
- Deteccion de estados bloqueantes: distingue skeletons de carga y modales de consentimiento (100,0% de recall en ambos subtipos) para evitar curaciones prematuras mientras la UI aun no esta lista.

## Benchmarks y rendimiento

Evaluacion sobre locheal-ood-v1-benchmark (360 muestras, 300 sanables y 60 no sanables), 4 rotaciones ciclicas de opciones, MPS float16, calibracion nativa de SlotReader.

| Modelo | Top-1 global (360) | Top-1 sanable (300) | Top-2 sanable (300) | Recall Unknown (60) | False-Heal Rate | Safe Action | ECE | Brier |
|---|---|---|---|---|---|---|---|---|
| kinasr/locheal-verdict-2b | 99,7% (359/360) | 99,7% | 100,0% | 100,0% | 0,0% | 100,0% | 0,4% | 0,0068 |
| heuristic-dom-matcher (reglas) | 93,3% | 98,7% | 99,7% | 66,7% | 33,3% | 93,3% | 5,4% | 0,0959 |
| LiquidAI/d1-2B (zero-shot) | 92,2% | 91,7% | 98,7% | 95,0% | 5,0% | 98,9% | 17,0% | 0,1703 |
| LiquidAI/LFM3-VL-2B (zero-shot) | 76,1% | 79,0% | 89,0% | 61,7% | 38,3% | 84,7% | 9,2% | 0,3472 |

Precision por categoria:

| Categoria / subtipo | Filas | locheal-verdict-2b | d1-2B | heuristic-dom-matcher | LFM3-VL-2B |
|---|---|---|---|---|---|
| id_testid_refactor | 60 | 100,0% | 91,7% | 100,0% | 78,3% |
| css_dom_restructure | 60 | 100,0% | 93,3% | 100,0% | 73,3% |
| copy_and_i18n_drift | 60 | 98,3% | 83,3% | 93,3% | 78,3% |
| disambiguated_repeated_control | 60 | 100,0% | 90,0% | 100,0% | 81,7% |
| form_field_relayout | 60 | 100,0% | 100,0% | 100,0% | 83,3% |
| Unknown (todos los no sanables) | 60 | 100,0% | 95,0% | 66,7% | 61,7% |
| target_deleted | 15 | 100,0% | 93,3% | 26,7% | 26,7% |
| loading_skeleton_state | 15 | 100,0% | 93,3% | 53,3% | 53,3% |
| modal_or_consent_blocked | 15 | no disponible (tabla truncada en la model card) | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,4 GB en float16 (2,18 mil millones de parametros), mas el coste de procesar la imagen Set-of-Marks. No se publican cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM en float16; el autor evalua en MPS float16 (Apple Silicon). Para despliegue en servidor se recomienda A100, H100 o L40S si se necesita throughput alto.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) en float16; con cuantizacion de 4 bits cabria en GPU de 6 GB, aunque el autor no publica variantes cuantizadas.
- Opciones de despliegue: transformers con custom_code (requerido por el modelo); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. Dado el uso de custom_code y el cabezal SlotReader, el despliegue via transformers es la via soportada.
- Latencia y throughput: no se publican cifras. La model card enfatiza la inferencia en una sola pasada forward frente a la generacion token a token de LLM generativos, lo que reduce la latencia de forma estructural.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Top-1 OOD | False-Heal Rate | Licencia |
|---|---|---|---|---|---|---|
| kinasr/locheal-verdict-2b | 2,18 B | no disponible | Seleccion de candidatos + grounding visual | 99,7% | 0,0% | LFM Open License 1.0 |
| LiquidAI/d1-2B | 2 B (aprox.) | no disponible | Modelo de decision base | 92,2% | 5,0% | LFM Open License 1.0 |
| LiquidAI/LFM3-VL-2B | 2 B (aprox.) | no disponible | Vision-lenguaje generalista | 76,1% | 38,3% | LFM Open License 1.0 |
| heuristic-dom-matcher | no aplica | no aplica | Reglas de similitud DOM | 93,3% | 33,3% | no aplica |

Frente a las alternativas, LocHeal Verdict 2B destaca por su tasa de falsos positivos nula y su calibracion (ECE 0,4% frente al 17,0% del base), a costa de estar especializado exclusivamente en curacion de localizadores web. No se dispone de comparacion con otros modelos especializados de self-healing publicados.

## Limitaciones y advertencias

- Dominio muy restringido: solo esta entrenado para curacion de localizadores web y seleccion de elementos DOM; no es un modelo de proposito general.
- Depende de la calidad del pipeline externo: requiere que Playwright/Selenium extraiga los elementos interactivos vivos y genere la captura Set-of-Marks; errores en esa extraccion degradan el rendimiento.
- La model card esta truncada en la tabla de benchmarks (subtipo modal_or_consent_blocked), por lo que falta parte de la evaluacion publicada.
- No se documentan sesgos especificos, pero al ser un fine-tuning de un modelo multilingue hereda los sesgos del base en los 17 idiomas soportados.
- Riesgo de alucinacion mitigado por el paradigma de seleccion de candidatos, pero la puerta Unknown puede producir abstenciones conservadoras en UIs muy dinamicas.
- Licencia LFM Open License 1.0: es necesario revisar los terminos en liquid.ai/lfm-license antes de uso comercial; no es una licencia permisiva tipo Apache o MIT.
- Requiere transformers con custom_code, lo que limita la portabilidad a otros runtimes de inferencia.
- No se publican datos de longitud de contexto, cuantizaciones soportadas ni latencia, lo que dificulta el dimensionamiento en produccion.
- El modelo tiene 202 descargas y 1 like en el momento de la consulta: ecosistema y validacion externa muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kinasr/locheal-verdict-2b
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Licencia LFM Open License 1.0: https://www.liquid.ai/lfm-license
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales.
