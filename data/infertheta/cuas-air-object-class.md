# InferTheta/cuas-air-object-class

## Resumen

C-UAS Air Object Class es una red bayesiana discreta desarrollada por InferTheta que fusiona votos contradictorios de multiples sensores en una unica etiqueta de objeto aereo (`Rotary`, `Fixed`, `Bird`, `Other`, `Unknown`). El modelo esta disenado para pipelines C-UAS y estilo SAPIENT, donde un track ya asociado entre sensores recibe clasificaciones heterogeneas (radar, cyber/Remote ID, RF pasivo, EO y acustica) que deben reconciliarse en un posterior calibrado.

No es un modelo neuronal ni un LLM: es un grafo probabilistico causal con inferencia exacta (enumeracion o variable elimination) sobre nodos discretos. Su propuesta de valor es ser ultraligero, explicable y capaz de abstenerse explicitamente mediante el estado `Unknown` cuando la evidencia es escasa o debil, evitando forzar una clasificacion Rotary/Fixed en escenarios ambiguos.

El artefacto principal es `cuas-air-object-class.json`, que contiene nodos, estados, CPTs, aristas y escenarios de prueba. Se importa en InferTheta Studio (app.infertheta.com) para fijar evidencia y leer `P(AirObjectClass)`. El modelo se distribuye con licencia MIT y no requiere GPU ni infraestructura de inferencia neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red bayesiana discreta causal (grafo probabilistico) |
| Parametros totales | no disponible (no es un modelo neuronal; se define por CPTs) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (etiquetas de estados en ingles) |
| Licencia | MIT |
| Formato de pesos | JSON (`cuas-air-object-class.json`) con nodos, estados, CPTs, aristas y escenarios |

## Arquitectura y entrenamiento

El modelo es una red bayesiana generativa donde la clase latente `AirObjectClass` causa cada voto de sensor. Los nodos de evidencia son `RadarClass` (Rotary, Fixed, Bird, Other, Silent), `CyberClass` (Rotary, Fixed, None), `RfClass` (UavLink, None, Ambiguous), `EoClass` (Rotary, Fixed, Bird, None), `AcousticCue` (RotorLike, None, Weak) y `SpeedProfile` (Hover, Cruise, Fast, Erratic). Las modalidades ausentes permanecen sin fijar y se marginalizan durante la inferencia exacta (enumeracion o variable elimination).

No hay entrenamiento con datos ni ajuste por RLHF/DPO: los priors estan codificados manualmente en las CPTs. Estos priors reflejan conocimiento de dominio: el radar es sensible pero confunde pequenos rotores con aves; cyber/Remote ID casi nunca se activa en aves, lo que aporta alta precision para UAS; un enlace RF pasivo `UavLink` (OcuSync, Wi-Fi de dron, transmisor UAV) reduce fuertemente `P(Bird)`; `Hover` favorece Rotary, vuelo rapido y estable favorece Fixed, y trayectoria erratica favorece Bird. El silencio total de sensores inclina el posterior hacia `Unknown` en lugar de Bird.

## Capacidades

- Clasificacion de objetos aereos en cinco clases: `Rotary`, `Fixed`, `Bird`, `Other` y `Unknown`.
- Fusion de evidencia multi-sensor con votos potencialmente contradictorios (radar, cyber, RF, EO, acustica, cinematica).
- Inferencia exacta sobre redes bayesianas discretas (enumeracion y variable elimination).
- Marginalizacion automatica de modalidades ausentes (nodos sin evidencia fijada).
- Estado explicito de abstencion (`Unknown`) cuando la evidencia es debil o inexistente.
- Explicabilidad: el posterior y la estructura del grafo son inspeccionables y editables.
- No soporta tool calling, agentes, generacion de texto, vision ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Clasificacion de tracks en pipelines C-UAS: tras asociar detecciones entre sensores, se fijan los seis nodos de evidencia segun el track y se publica la moda del posterior como etiqueta (Rotary Wing UAS, Fixed Wing UAS, Bird, Other, Unknown).
- Integracion en arquitecturas SAPIENT: el modelo actua como nodo de decision support entre la capa de tracking y la capa de presentacion o alerta, mapeando detecciones SAPIENT a estados de evidencia mediante las guias de mapeo del model card.
- Desambiguacion radar-ave frente a dron pequeno: cuando el radar reporta `Bird` pero cyber y RF indican `Rotary` y `UavLink`, el posterior converge a Rotary cerca de 1.0, resolviendo un falso negativo clasico en entornos con aves.
- Gestion de falsas alarmas por abstencion: en escenarios de silencio total de sensores, el modelo devuelve `Unknown` con probabilidad aproximada de 0.66 en lugar de forzar una clase, reduciendo clasificaciones erroneas en produccion.
- Soporte a operadores en tiempo real: al ser ultraligero y no requerir GPU, puede ejecutarse embebido o en el borde junto al tracker, ofreciendo etiquetas explicables con latencia despreciable.
- Auditoria y ajuste de umbrales por sitio: las CPTs y los umbrales de `SpeedProfile` (Hover ≲ 3 m/s, Fast ≳ 15 m/s) son editables en InferTheta Studio para adaptarlos a las unidades del tracker y al perfil de clutter de cada emplazamiento.
- Validacion de pipelines de fusion: los cuatro escenarios incluidos (Rotary pese a radar bird, ave clasica, ala fija, abstencion) sirven como smoke tests para verificar la integracion antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model card incluye cuatro escenarios de smoke test con posteriores aproximados bajo inferencia exacta:

| Escenario | Evidencia | Moda esperada |
|---|---|---|
| Rotary pese a radar bird | Radar=Bird, Cyber=Rotary, RF=UavLink, EO=Rotary, Acoustic=RotorLike, Speed=Hover | Rotary ≈ 1.0 |
| Ave clasica | Radar=Bird, Cyber=None, RF=None, EO=Bird, Acoustic=None, Speed=Erratic | Bird ≈ 0.99 |
| Ala fija | Radar=Fixed, Cyber=None, RF=Ambiguous, EO=Fixed, Acoustic=None, Speed=Fast | Fixed ≈ 0.90 |
| Abstencion | Todos los sensores silenciosos (sin Speed) | Unknown ≈ 0.66 |

## Requisitos de hardware

- VRAM: no aplica; el modelo es un grafo JSON con CPTs discretas y no requiere GPU.
- GPU recomendadas: ninguna; la inferencia exacta sobre este grafo es trivial en CPU.
- Cabe en cualquier equipo, incluidos sistemas embebidos, por su caracter ultraligero.
- Opciones de despliegue: InferTheta Studio (app.infertheta.com) para uso interactivo; el JSON puede importarse en el motor bn-engine de InferTheta para integracion programatica.
- Latencia y throughput: no disponibles de forma explicita; al tratarse de inferencia exacta sobre un grafo de siete nodos, la latencia es despreciable frente a cualquier pipeline de tracking.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de redes bayesianas C-UAS con la misma estructura y licencia.

## Limitaciones y advertencias

- No es un tracker ni un controlador de efectores: el model card indica explicitamente que no debe usarse para tracking, GOSPA ni fire-control.
- Los priors de las CPTs estan codificados manualmente y reflejan supuestos de dominio; pueden no ajustarse a sensores, entornos o unidades de medida distintos sin recalibracion.
- Los umbrales de `SpeedProfile` (≲ 3 m/s para Hover, ≳ 15 m/s para Fast) son guias de sitio y deben retunearse segun las unidades del tracker y el perfil de clutter.
- Riesgo de clasificacion erronea si la evidencia se mapea incorrectamente a los estados; el model card proporciona guias de mapeo que conviene seguir al pie de la letra.
- Si el posterior es plano o el maximo de `P` es bajo, se recomienda publicar `Unknown` en lugar de forzar Rotary/Fixed.
- No hay datos de sesgo ni evaluacion con datasets reales; los unicos resultados son los cuatro escenarios de smoke test.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion.
- El modelo no procesa texto, imagen ni audio de forma nativa; solo consume etiquetas discretas de evidencia.

## Enlaces

- Hugging Face: https://huggingface.co/InferTheta/cuas-air-object-class
- InferTheta Studio: https://app.infertheta.com
