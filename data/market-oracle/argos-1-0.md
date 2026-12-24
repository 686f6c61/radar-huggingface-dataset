# market-oracle/Argos-1.0

## Resumen
Argos-1.0 es un adaptador LoRA de PEFT publicado por market-oracle sobre el modelo base Qwen/Qwen3.5-9B, orientado a analisis financiero, gestion de carteras, gestion de activos y analisis de escenarios. Resuelve la necesidad de un asistente especializado en dominios de mercados de capitales (equity, riesgo, escenarios) que pueda invocar herramientas (tool calling) dentro de flujos de trabajo financieros, sin necesidad de entrenar un modelo fundacional desde cero.

Al tratarse de un adaptador y no de un modelo completo, hereda la arquitectura, tamano y ventana de contexto del base Qwen3.5-9B, pero no se publican en la informacion disponible las cifras concretas de parametros, contexto ni cuantizaciones especificas del adaptador. Su relevancia actual radica en la proliferacion de adaptadores especializados de bajo coste para nichos verticales, con licencia Apache 2.0, aunque el acceso esta restringido (gated) y el modelo es muy reciente (creado el 19 de diciembre de 2026), con cero descargas registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-9B |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en); metadatos tambien listan es |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador PEFT/LoRA (libreria peft); formato del base no disponible |

## Arquitectura y entrenamiento
Argos-1.0 no es un modelo fundacional, sino un adaptador de bajo rango (LoRA) cargado mediante la libreria PEFT sobre el checkpoint Qwen/Qwen3.5-9B. La arquitectura subyacente corresponde, por tanto, al transformer del modelo base de Qwen, aunque los detalles concretos de capas, atencion y dimensiones no se detallan en la informacion proporcionada. El adaptador anade capacidades especificas de dominio financiero (financial-analysis, equity-capital-markets, risk-management, scenario-analysis) y de invocacion de herramientas (tool-calling).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o supervisado. Tampoco se documentan innovaciones tecnicas adicionales del adaptador (por ejemplo, decodificacion especulativa o atencion lineal), por lo que deben considerarse no disponibles.

## Capacidades
- Generacion de texto especializada en analisis financiero y mercados de capitales (equity, acciones, riesgo, escenarios).
- Gestion de carteras y activos (portfolio-management, asset-management) como ambito declarado en las etiquetas.
- Tool calling / function calling para integrar el modelo en pipelines que consulten datos de mercado o ejecuten calculos.
- Analisis de escenarios y gestion de riesgo.
- Capacidades multilingues limitadas: ingles como idioma principal; espanol aparece en los metadatos de idiomas, pero no hay evaluacion publicada.
- Capacidades heredadas del base Qwen3.5-9B no verificadas en la informacion disponible (razonamiento, codigo, matematicas, etc.).

## Casos de uso
- Analisis de carteras automatizado: el adaptador puede evaluar composicion, exposicion sectorial y metricas de riesgo de una cartera, gracias a su especializacion declarada en portfolio-management y asset-management.
- Generacion de informes de escenarios: para pruebas de estres o análisis what-if sobre una cartera, invocando herramientas para obtener precios y factores y razonando sobre los resultados.
- Asistente de research de renta variable: resumir y contrastar informacion de acciones y sectores en flujos de analisis de equity capital markets.
- Automatizacion de alertas de riesgo: integrar el modelo en un pipeline que invoque funciones de calculo de VaR o drawdown mediante tool calling y devuelva explicaciones.
- Copiloto en plataformas de trading o wealth management: conversaciones multi-turno donde el modelo decide que herramienta invocar para consultar datos y responde con contexto financiero.
- Extraccion y estructuración de datos financieros: llamar a funciones para normalizar posiciones, transacciones o exposiciones antes de entregar un resumen al usuario.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Al apoyarse en un modelo base de 9.000 millones de parametros (Qwen3.5-9B), cabria esperar requisitos propios de ese tamano, pero no se confirman en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (dependera del modelo base y de la cuantizacion elegida, no documentada).
- Opciones de despliegue: la libreria listada es PEFT; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de informacion sobre modelos comparables en la informacion proporcionada.

| Modelo | Base | Ambito | Licencia | Disponibilidad |
|---|---|---|---|---|
| Argos-1.0 (market-oracle) | Qwen/Qwen3.5-9B | Finanzas/carteras/tool calling | Apache 2.0 | Gated en Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Al ser un adaptador LoRA, su comportamiento depende estrechamente del modelo base Qwen3.5-9B; cualquier limitacion del base se hereda.
- No hay datos publicados sobre sesgos, tasa de alucinacion ni evaluaciones de calidad financiera, lo que supone un riesgo relevante en un dominio de alto impacto como el financiero.
- El idioma principal es el ingles; el soporte en espanol figura en metadatos pero no esta verificado.
- El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar, lo que puede complicar el uso automatico en produccion.
- Modelo muy reciente (creado el 19 de diciembre de 2026) con cero descargas, sin senales de madurez, mantenimiento ni comunidad.
- Licencia Apache 2.0 con el modelo base sujeto a sus propios terminos; conviene revisar las restricciones del base antes de uso comercial.
- No debe usarse como asesoramiento financiero autonomo sin supervision humana y validacion de datos externos.

## Enlaces
- Hugging Face: https://huggingface.co/market-oracle/Argos-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
