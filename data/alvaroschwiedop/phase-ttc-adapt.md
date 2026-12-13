# AlvaroSchwiedop/PHASE-TTC-Adapt

## Resumen

PHASE-TTC-Adapt es un modelo de estimación de tiempo hasta el contacto (time-to-contact, TTC) firmado, orientado a robótica y percepción visual, desarrollado por Álvaro Schwiedop Souto (Kripta Studios). El modelo combina observaciones causales de cámara de eventos con fotogramas RGB para medir el movimiento aparente de un objeto y estimar cuánto falta para una colisión. No es un modelo de lenguaje: es un sistema de visión y fusión sensorial especializado en una tarea geométrica concreta.

Esta ficha corresponde a la adaptación EvTTC publicada como PHASE-TTC-Adapt-20261031. Contiene el modelo original congelado de nueve componentes más un ensamblado de tres semillas de enrutadores de calidad de 688 parámetros. El adaptador combina las estimaciones nativas de TTC con la expansión causal de cajas delimitadoras en coordenadas de TTC inverso, y vuelve a la estimación nativa cuando no hay historial geométrico suficiente.

La relevancia del modelo es metodológica más que de escala: con un adaptador de apenas 688 parámetros por semilla, reduce el error absoluto relativo de TTC del 49,894 % al 17,250 % en una evaluación local de 434 consultas, partiendo de un modelo base congelado. El repositorio ocupa 0,1 GB y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo original de nueve componentes (eventos + RGB, fusión causal en representación de fase física) más ensamblado de tres enrutadores de calidad de 688 parámetros |
| Parametros totales | No disponible (los enrutadores suman 688 parámetros por semilla; el modelo base no declara recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana temporal de historial causal, no expresada en tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (metadatos; la tarea no es lingüística) |
| Licencia | MIT |
| Formato de pesos | Pesos PyTorch (librería pytorch; código personalizado, custom-code) |

## Arquitectura y entrenamiento

PHASE-TTC estima el TTC de forma causal a partir de observaciones de cámara de eventos y fotogramas RGB. Mide el movimiento de forma independiente en cada modalidad, refina esas mediciones a lo largo del tiempo y las combina en una representación de fase física con una corrección anclada en RGB. El adaptador añade una capa de enrutamiento de calidad que combina las estimaciones nativas con la expansión causal de cajas delimitadoras en coordenadas de TTC inverso, y recurre a la estimación nativa cuando falta historial geométrico adecuado.

Los enrutadores de la adaptación se ajustaron sobre 2.608 consultas de desarrollo: 2.531 consultas de carretera procedentes de 24 grabaciones y 77 consultas Slider-500. Las diez grabaciones de evaluación quedaron excluidas del ajuste final, aunque el conjunto de datos y el desarrollo previo del modelo estuvieron expuestos. Reajustes posteriores no superaron sus controles y no sustituyen a esta versión congelada. El modelo base original se evaluó en el leaderboard oficial GarlTTC con 35,80145 Overall MiD (primero de tres entradas, registro del 28 de octubre de 2026), resultado que pertenece al modelo original y no a esta adaptación.

## Capacidades

- Estimación de tiempo hasta el contacto (TTC) firmado a partir de secuencias causales de cámara de eventos y fotogramas RGB.
- Medición de movimiento independiente por modalidad y fusión en representación de fase física.
- Corrección de la estimación anclada en la rama RGB.
- Expansión causal de cajas delimitadoras en coordenadas de TTC inverso mediante el adaptador.
- Enrutamiento de calidad con retorno a la estimación nativa cuando no hay historial geométrico suficiente.
- Procesamiento causal en línea (sin acceso a observaciones futuras durante la inferencia).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo de percepción especializado.

## Casos de uso

- Frenada de emergencia en robótica móvil: el modelo estima el TTC de obstáculos a partir de eventos y RGB para decidir cuándo iniciar una maniobra de frenado, aprovechando la baja latencia de la rama de eventos.
- Evitación de colisiones en drones: la combinación de cámara de eventos (alta resolución temporal) y RGB permite estimar el tiempo hasta el impacto con obstáculos en escenarios de movimiento rápido.
- Asistencia a la conducción: estimación del TTC de vehículos y peatones en secuencias de carretera, con el adaptador ajustado específicamente sobre 2.531 consultas de carretera de 24 grabaciones.
- Manipulación robótica: estimación del instante de contacto entre efector y objeto para sincronizar agarres, usando la representación de fase física del modelo.
- Percepción con sensores híbridos: despliegue en plataformas que ya incorporan cámara de eventos y RGB, donde el modelo aporta una estimación geométrica interpretable en lugar de una caja negra de detección.
- Investigación en visión event-based: banco de pruebas reproducible para comparar estrategias de fusión causal evento-RGB en la tarea TTC, con código y bundle de reproducción publicados.

## Benchmarks y rendimiento

| Metrica | Original | Adaptado |
|---|---|---|
| MAE agrupado (434 consultas EvTTC locales) | 0,82498 s | 0,33590 s |
| Error absoluto relativo | 49,894 % | 17,250 % |
| Overall MiD en leaderboard GarlTTC | 35,80145 (modelo original) | No disponible (sin puntuación oficial verificada) |

| Comparación interna (protocolo de cuenta) | Overall MiD |
|---|---|
| Comparador solo cajas (`1063261`) | 27,97563 |
| RGB + geometría | 23,47238 |
| Brecha | 4,50325 puntos |

| Latencia aislada p95 (600 consultas TRAIN40, historial cacheado) | Valor |
|---|---|
| Modelo oficial RGB + geometría en GPU | 36,22 ms |
| Modelo solo cajas en CPU | 0,98 ms |
| Geometría robusta + escala de contenido de eventos en CPU | 83,79 ms |

En 597 consultas FCWD expuestas en desarrollo, la geometría robusta más escala de contenido de eventos registra un 16,1 % de error relativo de TTC frente al 26,8 % del modelo público Garl-TTC ejecutado localmente; los protocolos no están emparejados y no constituye generalización independiente. La proyección desde las anotaciones publicadas de TRAIN40 reprodujo 88.744/88.744 cajas enteras (IoU mediana previa al truncamiento 0,9878; error máximo de borde p95 de 0,987 px).

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB y los enrutadores son de 688 parámetros, por lo que el modelo base es el que determina el consumo.
- GPU recomendadas: no disponibles en la información proporcionada; se documenta ejecución en GPU para el modelo oficial RGB + geometría (36,22 ms p95) y en CPU para los comparadores (0,98 ms y 83,79 ms p95).
- Cabe en GPU de consumo: probablemente sí dado el tamaño del repositorio, pero no hay confirmación en la información disponible.
- Opciones de despliegue: PyTorch con código personalizado (custom-code); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 36,22 ms p95 en GPU para el modelo oficial RGB + geometría; 0,98 ms en CPU para solo cajas; 83,79 ms en CPU para geometría robusta más eventos. Son medidas de cómputo aislado con historial cacheado, sin lectura, colas ni producción de entrada.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PHASE-TTC-Adapt | TTC evento + RGB | No disponible (adaptador 688 por semilla) | No disponible | 17,250 % error relativo (434 consultas) | MIT | Hugging Face |
| PHASE-TTC (original) | TTC evento + RGB | No disponible | No disponible | 49,894 % error relativo; 35,80145 Overall MiD | MIT | Hugging Face |
| PHASE-TTC-Geo | TTC solo geometría | No disponible | No disponible | 23,47 Overall MiD | MIT | Hugging Face |
| Garl-TTC (modelo público de eventos) | TTC con eventos | No disponible | No disponible | 26,8 % error relativo en 597 consultas FCWD | No disponible | No disponible |

## Limitaciones y advertencias

- No existe puntuación oficial verificada en el leaderboard para esta adaptación; el resultado de 35,80145 Overall MiD pertenece al modelo original y se aporta como procedencia.
- El leaderboard mostraba, a 18 de noviembre de 2026, una variante de geometría sin entradas de eventos (PHASE-TTC-Geo, 23,47 Overall MiD) en lugar de este adaptador; son cabezas distintas.
- El postprocesado de interpolación de salidas negativas estilo organizador puede usar salidas futuras y es independiente de la inferencia causal; los resultados deben interpretarse con esa salvedad.
- Las diez grabaciones de evaluación se excluyeron del ajuste final, pero el conjunto de datos y el desarrollo previo estuvieron expuestos; no es una evaluación de generalización independiente.
- La comparación con Garl-TTC usa protocolos no emparejados.
- La comparación solo cajas frente a RGB + geometría es una comparación de protocolo dentro de la misma cuenta, no entre empresas ni entre sistemas de sensores emparejados de extremo a extremo.
- La réplica de medios acotada cubre 12/5.805 consultas físicas y conserva el tensor de eventos público congelado; no alcanza paridad de extremo a extremo.
- Slider-750 sigue siendo discrepante en la reconstrucción de puntuaciones.
- Las latencias son de cómputo aislado y no deben presentarse como latencias de extremo a extremo.
- El modelo solo declara inglés en metadatos y no tiene capacidades lingüísticas; no es apto para tareas de generación de texto, código o razonamiento.
- No se documentan sesgos, tasas de alucinación ni riesgos de licencia comercial más allá de la licencia MIT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlvaroSchwiedop/PHASE-TTC-Adapt
- Modelo original PHASE-TTC: https://huggingface.co/AlvaroSchwiedop/PHASE-TTC
- Paper y lector interactivo: https://schwiedop.com/papers/phase-ttc/
- Página del proyecto: https://schwiedop.com/PHASE-TTC/
- Código en GitHub: https://github.com/Kripta-Studios/phase-ttc
- Leaderboard oficial (Codabench): https://www.codabench.org/competitions/17289/#/results-tab
- Demo con ejemplos grabados: https://huggingface.co/spaces/AlvaroSchwiedop/PHASE-TTC
- Evidencia archivada (commit `90040a1b`): https://github.com/Kripta-Studios/phase-ttc/tree/90040a1b1de5f76d26bdc2c2491ff013d4a2ea1c/docs/sota_20261118
- Linaje y bundle de reproducción (commit `8fa8dda6`): https://github.com/Kripta-Studios/phase-ttc/tree/8fa8dda64bcdf846331191eb4ad4c8171b979699/docs/sota_20261121
- LinkedIn del autor: https://www.linkedin.com/in/%C3%A1lvaro-schwiedop-souto-92718b339/
