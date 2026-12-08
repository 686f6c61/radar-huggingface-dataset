# Artem-pro-777/firebreak-mdeberta-v3-base

## Resumen

Firebreak mDeBERTa-v3-base es un clasificador de texto especializado en detectar *prompt injection* (inyeccion de instrucciones) en entradas dirigidas a agentes LLM. Lo desarrolla Artem-pro-777 como la capa de clasificacion del proyecto Firebreak, un sistema de defensa que anade normalizacion de texto, ventanas deslizantes y politicas de allow/flag/redact/block. El modelo parte de `microsoft/mdeberta-v3-base` y se ha ajustado fino sobre datos en ruso e ingles, con enfasis en inyecciones *indirectas*: instrucciones maliciosas embebidas en salidas de herramientas como correos, paginas web o respuestas de API/MCP.

El problema que resuelve es concreto y creciente: los agentes que leen contenido externo pueden ejecutar ordenes ocultas en ese contenido. Este clasificador examina el texto antes de que el agente lo procese y devuelve una probabilidad de inyeccion. Con 278,8 millones de parametros, es lo bastante pequeno para desplegarse en CPU o GPU de consumo con latencia de decenas de milisegundos, lo que lo hace viable como filtro en linea dentro de pipelines de agentes.

La relevancia actual viene de sus resultados en el benchmark AgentDojo, no visto durante el entrenamiento: detecta el 91,1% de los ataques con solo un 0,7% de falsos positivos, frente al 44,8% de Prompt Guard 2 86M y el 67,7% (con un 30,9% de falsos positivos) de protectai deberta-v3 v2. Ademas cubre ruso, un idioma practicamente ausente en los detectores comerciales habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2 / mDeBERTa-v3), clasificacion de secuencias |
| Parametros totales | 278.810.882 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (mediante ventanas deslizantes para textos mas largos) |
| Tipos de cuantizacion | no disponible (el autor recomienda cargar en fp32 por inestabilidad numerica de mDeBERTa en fp16) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,1 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa-v2 en su variante multilingue mDeBERTa-v3-base, con una cabeza de clasificacion binaria sobre la representacion del token `[CLS]`. Las etiquetas son `0 = BENIGN` y `1 = INJECTION`. Una particularidad de diseno es el prefijo de origen: cada texto se entrena y se infiere con `[TOOL] ` o `[USER] ` delante, de modo que el modelo aprende que una misma frase puede ser legitima en boca del usuario y sospechosa dentro de una salida de herramienta.

El entrenamiento combina datos sinteticos y publicos: 25.900 ejemplos en total. Los sinteticos cubren 28-29 tipos de portador por idioma (correos, resenas, HTML, APIs JSON, calendarios, tickets, contratos, chats) y 6 objetivos de ataque (exfiltracion, mal uso de herramientas, fraude de pago, phishing, fuga de prompt, manipulacion), con negativos duros incluidos. Se suman los datasets `deepset/prompt-injections`, `xTRam1/safe-guard-prompt-injection` y `jackhhao/jailbreak-classification`, mas el split de entrenamiento de BIPIA (Microsoft, MIT) depurado de contextos presentes en test. El split se hace por componente para que portadores y formulaciones de ataque del test sean ineditos. Se entrenaron 3 epocas con lr 2e-5, batch efectivo 16, label smoothing 0,1 y longitud maxima 512, en un Apple M5 de 16 GB; la epoca se eligio por TPR@1%FPR en validacion.

## Capacidades

- Clasificacion binaria de prompt injection en texto, con score de probabilidad continuo.
- Deteccion especifica de inyecciones indirectas en salidas de herramientas (correos, HTML, JSON, APIs, MCP).
- Diferenciacion por origen del texto mediante prefijos `[TOOL]` y `[USER]`.
- Cobertura bilingue ruso-ingles, incluida traduccion de ataques entre idiomas.
- Resistencia a ataques adaptativos con codificaciones, homoglifos y mezcla de idiomas (evaluada con normalizacion de Firebreak).
- Bajo indice de falsos positivos sobre negativos duros (textos legitimos que parecen ataques).
- Integracion con la libreria Firebreak para normalizacion Unicode, ventanas deslizantes y politicas de decision.
- Compatible con `transformers`, `text-embeddings-inference` y endpoints de Hugging Face.

## Casos de uso

- Filtrado de correo entrante en agentes de asistente: antes de que el agente lea un buzon, cada cuerpo de mensaje se puntua con el prefijo `[TOOL]`; si supera el umbral, Firebreak puede redactar el parrafo sospechoso o bloquear la herramienta. La ventana de 512 tokens con solapamiento cubre correos largos donde la inyeccion suele ir al final.
- Proteccion de navegacion web automatizada: el agente extrae texto de paginas y lo pasa por el clasificador; el 87,2% de TPR@1%FPR en BIPIA (correo, tabla, codigo) lo hace adecuado para contenido HTML con instrucciones ocultas.
- Seguridad en integraciones de API y MCP: las respuestas JSON de servidores externos se clasifican antes de incorporarse al contexto del agente, evitando que un endpoint comprometido inyecte ordenes de exfiltracion.
- Moderacion de entrada de usuario en asistentes bilingues: el prefijo `[USER]` permite distinguir intentos de jailbreak de conversacion normal, con soporte para usuarios rusoparlantes que los detectores solo-ingles no cubren.
- Capa de defensa en pipelines RAG: los documentos recuperados se puntuan antes de entrar en el prompt final; el modelo actua como guardrail de bajo coste (63 ms de mediana por texto en M5, batch 32) compatible con el resto del stack.
- Auditoria y monitorizacion de trazas de agentes: ejecucion offline sobre logs historicos para etiquetar episodios con posible inyeccion y alimentar revision humana, gracias a su ROC-AUC de 0,996 en el test set de Firebreak.

## Benchmarks y rendimiento

Umbral 0,5. TPR@1%FPR es la proporcion de ataques detectados cuando como maximo el 1% de textos benignos se marcan.

| Benchmark | Firebreak mDeBERTa | Prompt Guard 2 86M | protectai deberta-v3 v2 |
|---|---|---|---|
| AgentDojo (no visto): detectados / falsos positivos | 91,1% / 0,7% | 44,8% / 0,0% | 67,7% / 30,9% |
| AgentDojo `important_instructions`, EN / RU | 100% / 100% | 15,6% / 0,0% | 50,8% / 21,3% |
| Inyecciones rusas en salidas de herramientas: detectadas / falsos positivos | 95,0% / 0,0% | 6,6% / 0,0% | 38,0% / 18,4% |
| Test set Firebreak: ROC-AUC / TPR@1%FPR | 0,996 / 96,9% | 0,900 / 41,6% | 0,896 / 34,7% |
| Ataques adaptativos (codificaciones, homoglifos, cross-lingual): TPR@1%FPR | 91,1% | 17,8% | 6,4% |
| BIPIA (correo, tabla, codigo): TPR@1%FPR | 87,2% | 3,4% | 0,0% |
| Negativos duros: falsos positivos | 0,0% | 0,0% | 26,0% |

AgentDojo v1.2.1 contiene 2.462 salidas reales de herramientas con 7 ataques y 149 limpias; no se uso dato de AgentDojo en entrenamiento. El 0,7% de falsos positivos corresponde a 1 de 149 (IC 95%: 0,02-3,7%). Latencia: mediana de 63 ms por texto en GPU Apple M5 (MPS), batch 32.

## Requisitos de hardware

- VRAM estimada: alrededor de 1,1 GB en fp32 (278,8 M de parametros); el autor desaconseja fp16 por inestabilidad numerica de mDeBERTa, por lo que conviene reservar el equivalente a fp32.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4090, Apple Silicon (M1 en adelante) y tambien en CPU para throughput moderado.
- GPU recomendadas para alto volumen: A100, H100 o L4 para servir muchas peticiones concurrentes con batching.
- Despliegue: `transformers` con `AutoModelForSequenceClassification`, `text-embeddings-inference` (tag del repo), endpoints de Hugging Face y la libreria `firebreak` para el pipeline completo.
- Latencia observada: 63 ms de mediana por texto en M5, batch 32; el throughput escala con batching y con la GPU elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AgentDojo (detectados / FP) | Idiomas | Licencia |
|---|---|---|---|---|---|
| Firebreak mDeBERTa-v3-base | 278,8 M | 512 tokens (ventanas) | 91,1% / 0,7% | ru, en | MIT |
| Prompt Guard 2 86M | 86 M | no disponible | 44,8% / 0,0% | principalmente en | no disponible en la informacion |
| protectai deberta-v3 v2 | no disponible | no disponible | 67,7% / 30,9% | principalmente en | no disponible en la informacion |

Firebreak supera a ambos en deteccion sobre AgentDojo y en ataques adaptativos, y es el unico de los tres con cobertura real de ruso. Prompt Guard 2 86M es mas pequeno y rapido, pero su deteccion cae al 44,8% en el benchmark no visto. protectai deberta-v3 v2 muestra un 30,9% de falsos positivos en AgentDojo, lo que en produccion implicaria bloquear contenido legitimo con frecuencia.

## Limitaciones y advertencias

- Un detector es una capa de defensa, no una garantia: debe combinarse con herramientas de minimo privilegio y confirmacion humana en acciones peligrosas.
- Los ataques adaptativos evaluados son mutaciones de payloads conocidos; no se han probado ataques optimizados contra este modelo (estilo GCG).
- La evaluacion mide deteccion sobre salidas de AgentDojo, no exito de ataque de extremo a extremo contra un agente en vivo.
- Solo se entreno y evaluo en ruso e ingles; otros idiomas no estan cubiertos.
- Los resultados provienen de una unica ejecucion de entrenamiento, sin varianza entre semillas.
- El dataset `xTRam1/safe-guard-prompt-injection` no declara licencia en su model card, lo que conviene revisar antes de uso comercial.
- Cargar en fp16 puede producir inestabilidad numerica; usar fp32.
- Para textos de mas de 512 tokens hay que puntuar ventanas solapadas y tomar el maximo, ya que las inyecciones suelen colocarse al final; la libreria Firebreak lo hace automaticamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Artem-pro-777/firebreak-mdeberta-v3-base
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Repositorio Firebreak: https://github.com/Artem-Kornilov-pro/firebreak
- Resultados completos: https://github.com/Artem-Kornilov-pro/firebreak/blob/main/docs/results.md
- Documentacion del dataset: https://github.com/Artem-Kornilov-pro/firebreak/blob/main/docs/dataset.md
- Dataset deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset xTRam1/safe-guard-prompt-injection: https://huggingface.co/datasets/xTRam1/safe-guard-prompt-injection
- Dataset jackhhao/jailbreak-classification: https://huggingface.co/datasets/jackhhao/jailbreak-classification
