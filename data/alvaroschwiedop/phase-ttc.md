# AlvaroSchwiedop/PHASE-TTC

## Resumen

PHASE-TTC es un sistema de estimación de tiempo-hasta-el-contacto (time-to-contact, TTC) con signo a partir de observaciones causales de cámara de eventos y fotogramas RGB. Lo desarrolla AlvaroSchwiedop (Kripta Studios) y se publica bajo licencia MIT en Hugging Face. El problema que resuelve es la predicción del instante de colisión en robótica y visión artificial, combinando dos modalidades con propiedades temporales muy distintas: la alta resolución temporal de una cámara de eventos y la riqueza espacial de un sensor RGB convencional.

El sistema liberado en este repositorio es la variante congelada PHASE_ONLY_EVENT_S7_TRAIN40_SCIENTIFIC_OOF, compuesta por nueve módulos: cuatro backbones de movimiento específicos de modalidad, dos readouts temporales por pares, dos refinadores temporales y una cabeza de fusión de fase de solo 1.955 parámetros. Admite hasta 650 ms de información causal. Es relevante porque su versión original quedó primera de tres entradas en el leaderboard archivado GarlTTC Test (28 de octubre de 2026) con 35,80145 Overall MiD, un 20,49% por debajo de la referencia Garl-TTC (45,03).

No obstante, el propio autor documenta que las variantes posteriores (basadas solo en la historia de las regiones de objeto suministradas, sin eventos ni imagen) obtienen puntuaciones sustancialmente mejores (23,47 y 27,98), lo que sugiere que la mayor parte de la precisión disponible en ese benchmark proviene del historial de regiones y no de la fusión evento-RGB. Esta ficha describe exclusivamente los pesos publicados en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema híbrido de nueve componentes: cuatro backbones de movimiento por modalidad (evento/RGB), dos readouts temporales por pares, dos refinadores temporales y una cabeza de fusión de fase de 1.955 parámetros |
| Parametros totales | No disponible (solo se especifica que la cabeza de fusión tiene 1.955 parámetros; el total del sistema no se declara) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No es un modelo de lenguaje; ventana causal de hasta 650 ms de observaciones |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) según metadatos; el modelo no procesa texto |
| Licencia | MIT |
| Formato de pesos | Pesos PyTorch (librería pytorch, custom-code); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

PHASE-TTC no es un transformer de lenguaje sino un sistema multimodal de percepción para robótica. Su diseño mide el movimiento de forma independiente en cada modalidad (eventos y RGB), refina esas mediciones a lo largo del tiempo y las combina en una representación física de fase con una corrección anclada en RGB. La fusión final se realiza mediante una cabeza de solo 1.955 parámetros, lo que indica que el grueso de la capacidad reside en los backbones y refinadores previos, no en el módulo de combinación.

El sistema liberado corresponde al checkpoint congelado PHASE_ONLY_EVENT_S7_TRAIN40_SCIENTIFIC_OOF, entrenado con semilla 7 sobre el conjunto TRAIN40. Admite hasta 650 ms de historia causal y utiliza las regiones de objeto suministradas por el benchmark. El autor documenta controles emparejados en el paper que no muestran beneficio atribuible al acceso a eventos ni a la parametrización de fase, por lo que la mejora frente a Garl-TTC no se atribuye a la fusión evento-RGB. La reproducibilidad está parcialmente verificada: el replay desde los endpoints congelados PHASE20 reproduce las 5.805 consultas físicas y el ZIP enviado byte a byte, pero un replay acotado de medios (12 consultas) no alcanza paridad extremo a extremo (0/12 en la puerta de endpoint a 1e-6 y 5/12 en la puerta de geometría-TTC a 1e-4 s).

## Capacidades

- Estimación de tiempo-hasta-el-contacto con signo a partir de secuencias de cámara de eventos y fotogramas RGB.
- Medición de movimiento independiente por modalidad (eventos y RGB) con refinamiento temporal.
- Fusión física de fase con corrección anclada en RGB.
- Procesamiento causal con ventana de hasta 650 ms de historia.
- Uso de regiones de objeto suministradas externamente como entrada auxiliar.
- Integración en pipelines de robótica (pipeline declarado: robotics).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Evitación de colisiones en robótica móvil: el sistema estima el TTC con signo a partir de eventos y RGB, lo que permite a un robot calcular el instante de impacto con un obstáculo usando hasta 650 ms de historia causal y reaccionar antes del contacto.
- Manipulación robótica de alta velocidad: en tareas de agarre o interceptación, la medición de movimiento por modalidad y la fusión de fase proporcionan estimaciones temporales que un controlador puede usar para sincronizar la acción.
- Vehículos autónomos y ADAS: la combinación de cámara de eventos (baja latencia, alto rango dinámico) con RGB permite estimar TTC en escenarios de iluminación variable donde un sensor convencional sola pierde información.
- Drones y UAV: la ventana causal corta (650 ms) y el procesamiento por eventos son adecuados para plataformas con recursos limitados y requisitos de latencia estrictos en maniobras de aproximación.
- Investigación en percepción neuromórfica: sirve como referencia reproducible (checkpoint congelado, semilla fija, protocolo documentado) para comparar estrategias de fusión evento-RGB en benchmarks de TTC.
- Evaluación comparativa en benchmarks de TTC: el sistema está preparado para el benchmark GarlTTC y su leaderboard en CodaBench, con paquetes de predicción y registros de envío verificables por SHA-256.
- Análisis de seguridad en entornos industriales: estimación del instante de contacto entre maquinaria y personas u objetos para disparar paradas de emergencia.

## Benchmarks y rendimiento

| Benchmark | Metrica | PHASE-TTC (envio original) | Garl-TTC (referencia) | Delta |
|---|---|---|---|---|
| GarlTTC Test (28 oct 2026) | Overall MiD | 35,80145 | 45,03 | -20,49% |
| GarlTTC Test | Consultas fisicas puntuadas | 5.805 (+ alias hasta 6.762 tokens) | No disponible | No disponible |
| GarlTTC Test | Fallos definidos por el scorer | 0% | No disponible | No disponible |

Resultados de variantes posteriores del mismo autor, no correspondientes a estos pesos:

| Envio | Fecha | Overall MiD | Bandas crucial/small/large/negative |
|---|---|---|---|
| Geometria RGB + geometria (sin eventos) | 18 nov 2026 | 23,47 | 24,37 / 23,95 / 22,89 / 18,13 |
| Solo cajas (600 ms de historia) | 21 nov 2026 | 27,97563 | 26,38540 / 28,00007 / 32,93790 / 30,89121 |

El envío original quedó primero de tres entradas en el leaderboard archivado del 28 de octubre de 2026. El autor advierte que no se reclama el rango actual ni una evaluación nueva de esta release.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,1 GB, pero no se declara el tamaño de los backbones ni el pico de memoria en ejecución.
- GPU recomendadas: no disponible. El modelo requiere PyTorch y código personalizado (custom-code), pero la model card no especifica GPU objetivo ni requisitos mínimos.
- Compatibilidad con GPU de consumo: no confirmada. Dado el tamaño del repo (0,1 GB), es plausible que quepa en GPU de consumo, pero no hay datos publicados que lo verifiquen.
- Opciones de despliegue: PyTorch con el código del repositorio GitHub (Kripta-Studios/phase-ttc). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de percepción.
- Latencia y throughput: no disponibles. La ventana causal de 650 ms condiciona la latencia mínima de decisión, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto temporal | Overall MiD (GarlTTC Test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PHASE-TTC (estos pesos) | No disponible (cabeza de 1.955) | Hasta 650 ms causales | 35,80145 | MIT | Hugging Face + GitHub |
| Garl-TTC (referencia del benchmark) | No disponible | Dos observaciones separadas 0,1 s | 45,03 | No disponible | Referencia de los organizadores |
| PHASE-TTC-Adapt | No disponible | No disponible | No disponible | No disponible | Hugging Face (repo separado) |

La comparación con Garl-TTC no es de igualdad de condiciones: PHASE-TTC usa hasta 650 ms de historia causal y las regiones de objeto suministradas por el benchmark, mientras que Garl-TTC usa dos observaciones separadas 0,1 s. El propio autor señala que los controles emparejados no atribuyen la mejora a la fusión evento-RGB.

## Limitaciones y advertencias

- El autor documenta que los controles emparejados del paper no muestran beneficio del acceso a eventos ni de la parametrización de fase; la ventaja frente a Garl-TTC no se atribuye a la fusión evento-RGB.
- Las variantes posteriores sin eventos (23,47) y solo con cajas (27,98) superan ampliamente a estos pesos (35,80), lo que indica que la mayor parte de la precisión del benchmark proviene del historial de regiones suministradas.
- La reproducibilidad extremo a extremo no está demostrada: el replay de medios acotado falla las puertas de paridad (0/12 en endpoint a 1e-6, 5/12 en geometría-TTC a 1e-4 s), con deriva mediana/máxima de 1,893e-4/8,430e-4 s.
- Los seeds 13 y 21 muestran colas inestables al reajustar la cabeza de geometría; solo el seed 7 reproduce todas las predicciones físicas.
- El resultado de 35,80145 corresponde a un leaderboard archivado del 28 de octubre de 2026; no se reclama el rango actual ni una evaluación nueva de esta release.
- Depende de las regiones de objeto suministradas por el benchmark; su comportamiento fuera de ese protocolo no está caracterizado.
- El modelo solo procesa datos de percepción (eventos y RGB); no soporta texto, tool calling ni agentes.
- No se publican datos de sesgo, alucinación ni robustez fuera del benchmark; al ser un modelo de percepción, los riesgos relevantes son de dominio (iluminación, oclusión, distribución de escenas) y no están cuantificados.
- Licencia MIT: permite uso comercial, pero el código es personalizado (custom-code) y el autor no ofrece garantías de soporte ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/AlvaroSchwiedop/PHASE-TTC
- Variante Adapt: https://huggingface.co/AlvaroSchwiedop/PHASE-TTC-Adapt
- Paper y lector interactivo: https://schwiedop.com/papers/phase-ttc/
- Proyecto: https://schwiedop.com/PHASE-TTC/
- Código: https://github.com/Kripta-Studios/phase-ttc
- Leaderboard oficial (CodaBench): https://www.codabench.org/competitions/17289/#/results-tab
- Demo con ejemplos grabados: https://huggingface.co/spaces/AlvaroSchwiedop/PHASE-TTC
- Evidencia archivada del envío del 18 de noviembre: https://github.com/Kripta-Studios/phase-ttc/tree/90040a1b1de5f76d26bdc2c2491ff013d4a2ea1c/docs/sota_20261118
- Registro del envío del 21 de noviembre: https://github.com/Kripta-Studios/phase-ttc/tree/8fa8dda64bcdf846331191eb4ad4c8171b979699/docs/sota_20261118
