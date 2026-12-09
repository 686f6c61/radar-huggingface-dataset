# arhansuba/kev-0.8b-cfpb-lora

## Resumen

kev-0.8b-cfpb-lora es un adaptador LoRA de 11,3 millones de parametros entrenables (rank 16) construido sobre el modelo base jaredpalmer/kev-0.8b, un modelo de decision de 0,8 mil millones de parametros con licencia Apache-2.0. Lo desarrolla Umut Arhan Subasi (usuario arhansuba en Hugging Face) como un estudio de viabilidad de ajuste fino sobre hardware Apple Silicon (MPS), orientado a una unica tarea real de clasificacion en 8 clases: asignar la narrativa de una queja de consumo del CFPB (Consumer Financial Protection Bureau) a su categoria de producto financiero.

El modelo resuelve un problema concreto de clasificacion de texto multietiqueta balanceada sobre narrativas de quejas financieras, y su relevancia radica en que demuestra que un ajuste fino LoRA local de una sola epoca puede alcanzar un rendimiento estadisticamente equivalente a una API alojada (0,807 frente a 0,818 de exactitud) manteniendo una calibracion superior (ECE 0,052 frente a 0,101). Todo el estudio se documenta con intervalos de confianza, pruebas de McNemar y analisis de varianza entre semillas, lo que lo convierte en un ejemplo metodologicamente riguroso de evaluacion de modelos pequenos.

La arquitectura subyacente es la del modelo base kev-0.8b (un transformer de 0,8B de parametros con un cabezal de puntero entrenado para tareas de decision de opcion multiple), sobre el que se aplica un adaptador PEFT. El contexto, los tipos de cuantizacion y los idiomas adicionales no estan detallados en la informacion disponible; la model card solo declara ingles como idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base kev-0.8b) con adaptador LoRA (PEFT); cabezal de puntero entrenado (`head.pt`) |
| Parametros totales | 0,8B en el modelo base; 11,3M entrenables en el adaptador LoRA (rank 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre jaredpalmer/kev-0.8b, un modelo de decision de 0,8B de parametros que sigue una convencion de servicio propia: se plantea una pregunta de tipo `choice` sobre una cadena fija de 8 categorias y se utiliza un cabezal de puntero entrenado (`head.pt`) para seleccionar la respuesta. El adaptador LoRA tiene rango 16 y 11,3 millones de parametros entrenables. No se detalla en la informacion disponible la composicion exacta del dataset de preentrenamiento del modelo base ni si hubo RLHF o DPO.

El ajuste fino se realizo sobre 1.403 registros de entrenamiento (1.408 en total con el conjunto de test) extraidos de una muestra de 1.760 narrativas del CFPB, con un split perfectamente balanceado (176/44 por categoria, semilla 20261206). Se entreno una sola epoca completa, con 176 pasos de optimizador, durante 73,4 minutos en Apple Silicon MPS, con un pico de RSS medido de 4,67 GB. El conjunto de test retenido es de 352 registros (8 clases balanceadas). Los datos subyacentes provienen de la base de datos publica de quejas del CFPB (dominio publico, 17 U.S.C. S 105), repackaged en el dataset davidheineman/consumer-finance-complaints-large con licencia Apache-2.0. El autor reporta que un entrenamiento de 3 epocas no mejoro el resultado (exactitud 0,793, calibracion degradada), lo que sugiere que el regimen de una epoca es el adecuado para esta receta.

## Capacidades

- Clasificacion de texto en 8 clases: asigna narrativas de quejas de consumo del CFPB a una de las siguientes categorias: Credit reporting, Debt collection, Credit card, Checking/savings account, Mortgage, Student loan, Vehicle loan/lease, Money transfer/virtual currency/money service.
- Clasificacion de opcion multiple mediante el mecanismo de pregunta `choice` con cabezal de puntero del modelo base.
- Calibracion de probabilidades: el adaptador es el backend mejor calibrado del estudio (ECE 0,052, Brier 0,283).
- Inferencia local en hardware de consumo: funciona en Apple Silicon con MPS, sin necesidad de GPU dedicada.
- No se documentan capacidades de generacion de texto abierto, razonamiento general, codigo, matematicas, vision, audio, tool calling ni agentes; el adaptador esta especializado exclusivamente en la tarea de clasificacion descrita.

## Casos de uso

- Triaje automatizado de quejas financieras: clasificar narrativas de consumidores en las 8 categorias de producto del CFPB para enrutarlas al equipo correspondiente, aprovechando la exactitud de 0,807 y la calibracion de 0,052 de ECE para priorizar casos con baja confianza.
- Analisis de volumen de reclamaciones regulatorias: procesar lotes de narrativas del CFPB para generar estadisticas por categoria de producto, con la ventaja de que el modelo corre en local y no depende de una API externa.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse enteramente en hardware local (pico de 4,67 GB de RSS), permite clasificar datos sensibles de consumidores sin enviarlos a un servicio en la nube.
- Prototipado rapido de clasificadores de dominio financiero: el adaptador sirve como punto de partida (11,3M de parametros entrenables, una epoca, 73 minutos en MPS) para equipos que quieran replicar la receta sobre sus propias taxonomias.
- Evaluacion comparativa de baselines: util como referencia metodologica para comparar un modelo pequeno ajustado frente a TF-IDF + regresion logistica (0,805 frente a 0,788 en 4.800 registros) y frente a APIs alojadas.
- Investigacion sobre calibracion en modelos pequenos: el estudio documenta ECE y Brier con intervalos de confianza y analisis de semillas, lo que lo hace util para estudiar la fiabilidad de las probabilidades en clasificadores de 0,8B.
- Filtrado previo en pipelines de compliance: usar la clasificacion con umbral de confianza para separar quejas que requieren revision humana de las que pueden procesarse automaticamente.

## Benchmarks y rendimiento

Resultados en el conjunto de test retenido (n = 352, 8 clases balanceadas):

| Backend | Exactitud | IC 95% | Macro-F1 | Brier | ECE |
|---|---|---|---|---|---|
| jev-hosted (TypeSafe System One API) | 0,818 | [0,773, 0,855] | 0,819 | 0,284 | 0,101 |
| kev-finetune (este adaptador) | 0,807 | [0,764, 0,847] | 0,808 | 0,283 | 0,052 |
| kev-zeroshot (base kev-0.8b sin ajuste) | 0,733 | [0,685, 0,778] | 0,732 | 0,405 | 0,048 |
| TF-IDF + regresion logistica | 0,767 | [0,722, 0,807] | 0,771 | 0,495 | 0,347 |

Datos adicionales reportados por el autor:

- La mejora frente al modelo base zero-shot es significativa (McNemar p = 0,0007; 41 aciertos exclusivos del adaptador frente a 15 del base).
- La paridad con la API alojada se mantiene (McNemar p = 0,64).
- Frente al baseline TF-IDF, la diferencia en 352 registros no es concluyente (p = 0,09); en una re-evaluacion con 4.800 registros frescos, el adaptador obtiene 0,805 frente a 0,788 (McNemar p = 0,0031), con una latencia de 227 ms frente a 0,07 ms (unas 2.700 veces mas lento).
- Varianza entre 3 semillas: exactitud entre 0,793 y 0,810 (media 0,802, desviacion 0,0087).
- El entrenamiento de 3 epocas dio exactitud 0,793, Brier 0,383 y ECE 0,179 (delta no significativo, p = 0,44).

## Requisitos de hardware

- VRAM/RSS estimada: pico medido de 4,67 GB de RSS durante el entrenamiento en Apple Silicon MPS; la inferencia deberia requerir menos, aunque no se reporta una cifra especifica de inferencia.
- GPU recomendadas: el estudio se ejecuto en Apple Silicon con MPS; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, segun el propio estudio, que menciona un guard de 12 GB y un intento con guard de 6 GB (descartado por un artefacto de medicion, no por presion real de memoria).
- Opciones de despliegue: PEFT + Transformers (carga del adaptador sobre el modelo base), y el wrapper `kev.serve` del modelo base jaredpalmer/kev para reproducir las cifras. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 227 ms de mediana por registro en la re-evaluacion con 4.800 registros (frente a 0,07 ms del baseline TF-IDF). No se reporta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud (tarea CFPB 8 clases) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kev-0.8b-cfpb-lora (este) | 0,8B base + 11,3M adaptador | No disponible | 0,807 (n=352) / 0,805 (n=4.800) | Apache-2.0 | Hugging Face |
| jaredpalmer/kev-0.8b (zero-shot) | 0,8B | No disponible | 0,733 (n=352) | Apache-2.0 | Hugging Face |
| jev-hosted (TypeSafe System One API) | No disponible | No disponible | 0,818 (n=352) | No disponible (servicio) | API alojada |
| TF-IDF + regresion logistica | No aplica (baseline clasico) | No aplica | 0,767 (n=352) / 0,788 (n=4.800) | No disponible | Local |

## Limitaciones y advertencias

- La tarea de clasificacion balanceada en 8 clases es mas facil que el suite `documents-v1` del propio Kev (0,851 de exactitud zero-shot en un conjunto de etiquetas distinto y mas dificil), por lo que las cifras no son directamente comparables.
- Solo se entreno una epoca; la perdida fue ruidosa y no monotona. Un entrenamiento de 3 epocas no mejoro el resultado y degrado la calibracion.
- La varianza entre semillas (1,71 puntos) es mayor que la diferencia frente al baseline TF-IDF en 352 registros; solo la re-evaluacion con 4.800 registros sostiene esa afirmacion.
- El autor no afirma que el adaptador supere a un clasificador ajustado para produccion; el baseline TF-IDF es rapido (0,07 ms) y competitivo, mientras que el adaptador es unas 2.700 veces mas lento.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al ser un clasificador de opcion multiple, el riesgo principal es la asignacion erronea de categoria, no la generacion de texto libre.
- Limitacion de idioma: solo se declara ingles; no se documenta soporte multilingue.
- Restricciones de licencia: Apache-2.0, sin restricciones para uso comercial segun la model card; los datos de entrenamiento son de dominio publico del gobierno de EE. UU. repackaged bajo Apache-2.0.
- Al ser un adaptador, requiere cargar el modelo base jaredpalmer/kev-0.8b y el wrapper de servicio especifico de Kev para reproducir los resultados; no es un modelo autonomo.
- Estudio de viabilidad con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arhansuba/kev-0.8b-cfpb-lora
- Modelo base: https://huggingface.co/jaredpalmer/kev-0.8b
- Dataset de entrenamiento: https://huggingface.co/datasets/davidheineman/consumer-finance-complaints-large
- Documentacion del wrapper de servicio de Kev: https://huggingface.co/jaredpalmer/kev
- Paper del estudio: `paper.pdf` (referenciado en la model card; no se proporciona URL directa)
- Repositorio del estudio: `ai-knowledges/research/2026-12-kev-decision-finetune` (referenciado en la model card; no se proporciona URL directa)
