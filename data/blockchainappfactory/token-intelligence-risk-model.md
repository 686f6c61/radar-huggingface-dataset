# blockchainappfactory/token-intelligence-risk-model

## Resumen

Token Intelligence & Risk Screening Model es un modelo de análisis de riesgo de tokens cripto mantenido por Blockchain App Factory. No es un modelo de lenguaje generativo, sino un sistema de scoring especializado en la detección de fraudes y la evaluación de riesgos en tokens de las redes Solana y EVM. El modelo procesa un vector de 16 características extraídas de APIs públicas (DexScreener, Solana RugCheck y, opcionalmente, Mobula) para producir una puntuación de riesgo global, cuatro sub-puntuaciones ponderadas y una recomendación de trading en cinco clases.

Su relevancia radica en la proliferación de estafas tipo honeypot, rug pull y manipulación de liquidez en el ecosistema DeFi, donde los inversores necesitan herramientas automatizadas de screening previo a la operación. El modelo encapsula reglas de seguridad deterministas ("hard-fail safety gates") que limitan la puntuación ante señales críticas como honeypots, autoridad de mint activa o liquidez bloqueada.

La información pública disponible es muy limitada: el repositorio tiene 0 descargas y 0 likes, no se especifican parámetros totales, arquitectura interna de red neuronal, longitud de contexto ni idiomas soportados. Los detalles técnicos disponibles se limitan a la descripción de características de entrada, cabezas de salida y reglas de puntuación en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de scoring con 4 cabezas sub-score y 1 cabeza de recomendacion de 5 clases; red neuronal subyacente no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de vector de 16 caracteristicas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (library_name: pytorch) |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card se organiza en torno a un vector de entrada de 16 características que cubren: autoridades de contrato, flags de honeypot y tasas de impuestos, concentración de holders, ratio liquidez-a-FDV y actividad de snipers en los bloques 0 y 1. A partir de esta entrada, el modelo produce cuatro sub-puntuaciones ponderadas: seguridad de contrato (35 %), salud de liquidez (30 %), concentración de holders (20 %) y rush de lanzamiento (15 %).

Además, incorpora "hard-fail safety gates" deterministas que limitan la puntuación global ante condiciones críticas: honeypots (puntuación ≤ 10), autoridad de mint activa (≤ 35) y liquidez bloqueada (≤ 40). La salida final incluye una cabeza de recomendación de trading en cinco clases: `SHOULD_BUY`, `ACCUMULATE_WATCHLIST`, `CAUTION_SPECULATIVE`, `AVOID_HIGH_RISK` y `AVOID_CRITICAL_SCAM`.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o muestras utilizadas, la composición del corpus, ni sobre si se aplicó RLHF, DPO o algún proceso de ajuste supervisado. Tampoco se detalla la arquitectura interna de la red (capas, funciones de activación, mecanismo de atención, etc.). El modelo depende en tiempo de ejecución de APIs externas públicas (DexScreener, Solana RugCheck) y opcionalmente de Mobula (mediante `MOBULA_API_KEY`) para la obtención de características.

## Capacidades

- Análisis de riesgo de tokens en redes Solana y EVM.
- Detección de honeypots, tasas de impuestos abusivas y flags de seguridad de contrato.
- Evaluación de concentración de holders y salud de liquidez (ratio liquidez-a-FDV).
- Detección de actividad de snipers en los bloques 0 y 1 del lanzamiento.
- Puntuación global de riesgo con cuatro sub-puntuaciones ponderadas.
- Recomendación de trading en cinco clases discretas.
- Aplicación de reglas de seguridad deterministas ("hard-fail safety gates") ante señales críticas.
- Integración con APIs públicas de datos on-chain (DexScreener, Solana RugCheck) y enriquecimiento opcional vía Mobula.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, no tiene capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Screening previo a la compra de tokens: un bot de trading consulta el modelo antes de ejecutar una orden y descarta automáticamente tokens con recomendación `AVOID_HIGH_RISK` o `AVOID_CRITICAL_SCAM`, reduciendo la exposición a rug pulls.
- Monitorización de lanzamientos en Solana: el modelo evalúa la actividad de snipers en los bloques 0 y 1 y la salud de liquidez inicial para alertar a los operadores sobre lanzamientos manipulados.
- Panel de analítica on-chain: integrado en un dashboard que muestra la puntuación de riesgo y las cuatro sub-puntuaciones por token, permitiendo a analistas priorizar su investigación manual.
- Filtrado en agregadores DeFi: el modelo actúa como capa de seguridad que bloquea o marca tokens con honeypot o autoridad de mint activa antes de que aparezcan en la interfaz del usuario.
- Cumplimiento y auditoría interna: un exchange o custodio usa el modelo para clasificar tokens listados y documentar el riesgo asociado a cada activo en sus informes.
- Investigación de fraudes: analistas forenses consultan las sub-puntuaciones (especialmente concentración de holders y rush de lanzamiento) para caracterizar patrones de estafa en tokens ya caídos.
- Automatización de watchlists: el modelo clasifica tokens en `ACCUMULATE_WATCHLIST` o `CAUTION_SPECULATIVE` para alimentar listas de seguimiento dinámicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifican parámetros ni tamaño del modelo; por la naturaleza de scoring sobre vectores de 16 características, es previsible que sea muy reducido, pero no hay dato confirmado).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se distribuye como librería Python con PyTorch (`token_intelligence_hf.py`), instalable vía `pip install requests` y ejecutable en CPU o GPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible; la latencia vendrá dominada por las llamadas a las APIs externas (DexScreener, RugCheck, Mobula) más que por la inferencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Existen otras herramientas de screening de tokens (por ejemplo, GoPlus Security API, Token Sniffer o Honeypot.is), pero no son modelos publicados en Hugging Face con especificaciones comparables verificables en esta ficha.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Token Intelligence & Risk Screening Model | no disponible | no aplica | no disponible | MIT | Hugging Face (0 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es informativo únicamente; la model card declara explícitamente que no constituye asesoramiento financiero ni de inversión.
- Depende de APIs externas (DexScreener, Solana RugCheck) y de una clave opcional de Mobula; si estas APIs fallan o cambian su esquema, el modelo puede degradarse o fallar.
- No se documenta el dataset de entrenamiento ni el proceso de validación, por lo que no es posible evaluar sesgos ni tasas de falsos positivos/negativos.
- Las reglas "hard-fail" son deterministas y pueden producir falsos positivos en tokens legítimos con autoridades de mint activas por razones operativas.
- No hay información sobre idiomas, contexto ni capacidades de lenguaje: no debe usarse para tareas de NLP.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria y de casos de uso en producción documentados.
- Licencia MIT: permite uso comercial, modificación y redistribución, pero sin garantía alguna.
- No se especifican limitaciones de contexto porque el modelo no procesa texto; la "ventana" es un vector fijo de 16 características.

## Enlaces

- Hugging Face: https://huggingface.co/blockchainappfactory/token-intelligence-risk-model
- Sitio del autor: https://www.blockchainappfactory.com/
