# ghostcitadel/the-empty-seat-choice-model

## Resumen

The Empty Seat es un modelo neuronal de eleccion discreta (choice model) desarrollado por Ghost Citadel, publicado como artefacto de investigacion para modelar elecciones simuladas de clientes en el mercado Madrid-Barcelona. No es un modelo de lenguaje: es una red neuronal compacta de 11.196 parametros entrenables que estima utilidades especificas por alternativa y aplica un softmax enmascarado para producir probabilidades de eleccion sobre conjuntos variables de alternativas.

La arquitectura, denominada AltUtilityNet 1.1.0, emplea un encoder compartido de 24 a 48 a 48 dimensiones, pooling enmascarado del conjunto de alternativas y agregacion enmascarada del contexto, lo que la hace consistente frente a permutaciones. Incluye un coeficiente de precio propio con restriccion softplus positiva que entra de forma negativa en la utilidad, garantizando monotonicidad respecto al precio propio.

Su relevancia radica en que combina redes neuronales con restricciones estructurales de teoria de utilidad aleatoria (RUM), superando en NLL a una logit multinomial historica (1,8073 frente a 2,0546 en evaluacion combinada) y ofreciendo pruebas de comportamiento verificadas: probabilidad nula para alternativas no disponibles, suma de probabilidades igual a uno y monotonicidad de precio. El modelo se entreno con datos sinteticos calibrados a estadisticas agregadas publicas, no con preferencias individuales reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AltUtilityNet 1.1.0 (red neuronal feedforward con encoder compartido y softmax enmascarado) |
| Parametros totales | 11.196 entrenables (11.244 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada fija de 24 caracteristicas por alternativa) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

AltUtilityNet 1.1.0 es una red neuronal feedforward con anchura oculta de 48. El encoder de alternativas transforma cada vector de 24 caracteristicas en una representacion de 48 dimensiones (24 a 48 a 48), seguida de un pooling enmascarado del conjunto de alternativas y una agregacion enmascarada del contexto, culminando en una cabeza escalar de utilidad. El modelo maneja conjuntos de alternativas de tamano variable mediante una mascara booleana de disponibilidad de forma `[batch, alternatives]`, y aplica un softmax enmascarado de modo que las alternativas no disponibles o con padding reciben probabilidad exactamente cero. Una restriccion softplus sobre el coeficiente de precio propio garantiza monotonicidad de precio propio manteniendo fijos el resto de inputs y la disponibilidad.

El entrenamiento utilizo 15.914 elecciones de agencia simuladas para entrenamiento y 3.973 para validacion con purga por trayecto (journey-purged), procedentes del mercado sintetico primario. Se optimizo con Adam, tasa de aprendizaje 0,002, tamano de lote 512 y 20 epocas, seleccionando el checkpoint con mejor NLL de validacion. La evaluacion independiente empleo 10.913 elecciones base de semilla posterior y 11.343 elecciones emparejadas con disrupcion ferroviaria. Los datos son sinteticos, calibrados a estadisticas agregadas publicas seleccionadas; el propio autor advierte que las cuotas de mercado agregadas no identifican preferencias individuales.

## Capacidades

- Estimacion de utilidad por alternativa y probabilidades de eleccion mediante softmax enmascarado sobre conjuntos variables de alternativas.
- Consistencia frente a permutaciones: la discrepancia maxima observada por permutacion de alternativas es de 1,19e-7.
- Manejo explicito de alternativas no disponibles: probabilidad maxima asignada a una alternativa no disponible igual a 0.
- Normalizacion exacta: error maximo en la suma de probabilidades de 2,38e-7.
- Monotonicidad de precio propio: ninguna alternativa focal incremento su probabilidad tras subir su precio un 10 por ciento (cambio medio de -0,001718).
- Efecto cruzado con el ferrocarril: cambio medio de probabilidad cruzada de +0,000423 ante la subida de precio.
- Alternativas explicitas de espera y de no eleccion (outside option).
- Entrada de 24 caracteristicas ordenadas: precio, tiempo puerta a puerta, penalizaciones de horario y fiabilidad, flexibilidad y fidelidad, beneficios incluidos, indicadores de modo, antelacion, grupo y equipaje, proxies de preferencia observables, hora deseada, carga observada actual, condiciones de mercado de competidores y ferrocarril, y promocion.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidad multilingue: es un modelo numerico de eleccion discreta, no un modelo de lenguaje.

## Casos de uso

- Simulacion de demanda en revenue management: el modelo estima probabilidades de eleccion entre alternativas tarifarias o de modo de transporte en escenarios sinteticos, permitiendo comparar politicas de precio antes de desplegarlas. Es adecuado porque respeta la monotonicidad de precio propio y normaliza correctamente las probabilidades.
- Analisis de disrupciones de servicio: con los datos emparejados de disrupcion ferroviaria, permite evaluar como cambian las cuotas de eleccion cuando se altera la disponibilidad o fiabilidad del ferrocarril, cuantificando el cambio cruzado (+0,000423 de media en el test de precio).
- Investigacion academica en modelos de eleccion: sirve como banco de pruebas para comparar redes neuronales restringidas frente a logit multinomial y logit anidado en terminos de NLL, Brier y ECE, con codigo y metricas reproducibles en el repositorio.
- Validacion de restricciones estructurales: los tests de monotonicidad, normalizacion y consistencia a permutaciones permiten verificar propiedades teoricas de modelos de utilidad aleatoria en un caso concreto y documentado.
- Prototipado de modelos de eleccion en mercados de transporte: el esquema de 24 caracteristicas y la mascara de disponibilidad sirven de plantilla para adaptar la arquitectura a otros corredores o modos, sustituyendo el dataset sintetico.
- Evaluacion comparativa de politicas secuenciales: la comparacion con policy-MNL (NLL/Brier/ECE de 2,0331/0,6524/0,0320) permite estudiar el efecto de politicas de decision secuenciales frente a elecciones estaticas.
- Docencia y formacion: el modelo, con solo 11.196 parametros y scripts de inferencia incluidos, es adecuado para ilustrar la integracion de restricciones economicas en redes neuronales sin requerir hardware especializado.

## Benchmarks y rendimiento

Resultados independientes en elecciones de agencia (columna combinada: semilla base posterior y su semilla emparejada de disrupcion). Menor NLL, Brier y ECE es mejor.

| Modelo | NLL combinado | Brier | Top-1 | Top-3 | ECE |
|---|---:|---:|---:|---:|---:|
| Frecuencia empirica | 2,9557 | 0,9200 | 0,5829 | 0,5977 | 0,5061 |
| Logit multinomial historico (v1.0) | 2,0546 | 0,6526 | 0,5829 | 0,6540 | 0,0244 |
| Logit anidado compatible con RUM | 2,1081 | 0,6576 | 0,5829 | 0,6804 | 0,0629 |
| Neuronal sin restricciones | 1,8890 | 0,6633 | 0,5834 | 0,6829 | 0,1279 |
| Neuronal restringido (este repositorio) | 1,8073 | 0,6493 | 0,5829 | 0,7460 | 0,0876 |

Desglose del modelo restringido: NLL de 1,6842 en la semilla base posterior, 1,9256 bajo disrupcion ferroviaria y 1,8080 en las 31.847 elecciones de test de canal completo. El MNL historico obtiene mejor ECE (0,0244 frente a 0,0876); el autor senala que la alta precision top-1 se debe en gran medida a la opcion externa frecuente y no constituye evidencia de buenas decisiones economicas.

## Requisitos de hardware

- VRAM estimada para inferencia: minima, inferior a 1 MB para los pesos (11.196 parametros en float32 ocupan aproximadamente 45 KB); el consumo dominado por el runtime de PyTorch.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Cualquier GPU consumer (por ejemplo, RTX 4090) ejecutaria la inferencia con latencia despreciable.
- Cabe en cualquier GPU consumer y en CPU sin problemas.
- Opciones de despliegue: inferencia directa con PyTorch y safetensors (dependencias fijadas: torch 2.16.0, safetensors 0.8.0, huggingface_hub 2.8.0, numpy 2.5.5); no se usa `trust_remote_code`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NLL combinado | ECE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| The Empty Seat (neuronal restringido) | 11.196 | No aplica | 1,8073 | 0,0876 | Apache 2.0 | Pesos y codigo en el Hub |
| Logit multinomial historico (v1.0) | No disponible | No aplica | 2,0546 | 0,0244 | No disponible | Pesos no publicados |
| Logit anidado compatible con RUM | No disponible | No aplica | 2,1081 | 0,0629 | No disponible | No disponible |
| Neuronal sin restricciones | No disponible | No aplica | 1,8890 | 0,1279 | No disponible | Resultados en evaluation_results.json |
| Policy-MNL (v1.1) | Misma arquitectura | No aplica | 2,0331 (pooled) | 0,0320 | No disponible | Pesos en policy_mnl/ |

## Limitaciones y advertencias

- Artefacto de investigacion: el autor declara explicitamente que no es un modelo listo para produccion de precios aereos ni de prevision de demanda.
- Datos sinteticos: entrenado con comportamiento simulado calibrado a estadisticas agregadas publicas; las cuotas de mercado agregadas no identifican preferencias individuales, por lo que no debe interpretarse como estimacion de preferencias reales.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero la calibracion a estadisticas agregadas seleccionadas introduce sesgo de seleccion en la distribucion de comportamiento modelada.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; el riesgo analogo es la extrapolacion fuera de la distribucion del mercado Madrid-Barcelona simulado.
- Ambito limitado: un unico mercado (Madrid-Barcelona) y un unico tipo de eleccion (agencia-tiempo); no hay evidencia de generalizacion a otros corredores, modos o paises.
- Idioma: solo ingles en metadatos; las caracteristicas son numericas y no dependen del idioma.
- Licencia: Apache 2.0 permite uso comercial, pero el autor desaconseja explicitamente el uso en produccion para precios o prevision de demanda.
- Caveat estadistico: el ECE del modelo restringido (0,0876) es peor que el del MNL historico (0,0244); la precision top-1 (0,5829) coincide con la del MNL y esta dominada por la opcion externa frecuente.
- Caveat teorico: el autor advierte que las probabilidades softmax por si solas no constituyen una prueba general de compatibilidad con todas las condiciones de la teoria de utilidad aleatoria.
- El modelo sin restricciones incremento algunas probabilidades de precio propio (hallazgo negativo conservado en evaluation_results.json), lo que subraya la necesidad de las restricciones estructurales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; tamano del repo de 0,0 GB en metadatos, lo que sugiere un artefacto muy pequeno y poco contrastado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ghostcitadel/the-empty-seat-choice-model
- Dataset: https://huggingface.co/datasets/ghostcitadel/the-empty-seat
- Papers referenciados en los tags: arXiv:2207.12877, arXiv:2404.13198, arXiv:2501.05221
- Badge y herramientas ML Intern: https://hf.co/chat?mode=ml-intern
