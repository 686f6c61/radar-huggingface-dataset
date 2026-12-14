# KrononosFE/kronos-ml

## Resumen

KODEX es una familia de surrogates de IA/ML para fisica de fusion, publicada bajo el identificador `kronos-ml` por el autor KrononosFE. No es un modelo de lenguaje ni un transformer entrenado con texto: es un conjunto de 30 "codigos" (surrogates) que actuan como sustitutos rapidos y calibrados de codigos de simulacion de fisica de fusion computacionalmente caros. Todos comparten un unico contrato de interfaz, `predict(x) -> Prediction(y, uncertainty, in_domain)`, de modo que cualquier surrogate devuelve valor, incertidumbre calibrada y una etiqueta de dominio.

La propuesta tecnica se articula en tres capas: KHALO (calibracion de incertidumbre en cada prediccion), KGATE (puerta de abtencion o "trust boundary" que proyecta entradas fuera del dominio al envelope de validez) y un sistema de procedencia honesta mediante etiquetas `[T]` que nombran el codigo real al que el surrogate sustituye (`retired_by`). El objetivo declarado es que ningun surrogate se confunda con un codigo de alta fidelidad.

El proyecto se organiza en tres fases de despliegue (Fase 1 con datos, Fase 2 con datos parciales, Fase 3 en hoja de ruta) y se distribuye como paquete Python instalable (`pip install -e ".[ml,data,nn]"`), con nucleo que importa sin torch ni sklearn. La model card no proporciona parametros, arquitectura de red ni resultados de benchmarks en el sentido convencional de un modelo fundacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (suite de surrogates; nucleo sin torch ni sklearn, dependencias pesadas cargadas bajo demanda) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (paquete Python `kronos_ml`; no se distribuyen pesos en safetensors ni GGUF) |

## Arquitectura y entrenamiento

La informacion disponible no describe una arquitectura de red neuronal concreta (transformer, MoE, SSM u otra). Lo que se documenta es una arquitectura de software y de contrato: una suite de 30 surrogates agrupados en una "spine" de dos componentes transversales, KHALO (capa de incertidumbre) y KGATE (puerta de abtencion), y un conjunto de miembros por fase. La Fase 1 incluye KOIL (gemelo magnetico y quench), KFLOW (estimacion de estado), KMAT (cribado de materiales), KYRO (transporte CGYRO), KWARD (disrupciones), KORE (equilibrio), KAIROS (control) y KQUBIT (quantum-ML, sin ventaja demostrada). Las fases 2 y 3 incluyen codigos de breeder/burner/isotopo/neutronica, mas quantum (KQROSS, KSENSE, KTENSOR), multi-fidelidad (KFUSE) y codigos de hoja de ruta (KFORGE, KDRIVE, KLAW, KGEN, KPILOT).

Respecto al entrenamiento, no se especifican numero de tokens, composicion del dataset ni uso de RLHF/DPO, lo cual es coherente con el caracter de surrogates fisicos. La innovacion tecnica destacable es el mecanismo de calibracion de incertidumbre y abtencion: KGATE proyecta entradas fuera de rango sobre el envelope de validez (por ejemplo, `K.get("KGATE").clamp([2.0, 0.3, 9.0, 5.0, 0.9, 60.0])`), y la procedencia viaja con el valor mediante `p.as_tagged("CGYRO (nonlinear gyrokinetic)")`. Los resultados respaldados por CGYRO se declaran a "fidelidad representativa" con masa electronica reducida mu=400; el punto de validacion con masa real queda como unico item abierto.

## Capacidades

- Prediccion de transporte en fisica de plasma mediante KYRO, con entrada de dos variables (a/L_T y cizalladura magnetica) y salida de flujo de calor ionico Q_i con incertidumbre 1-sigma.
- Gemelo magnetico y analisis de quench (KOIL), estimacion de estado (KFLOW), cribado de materiales (KMAT), prediccion de disrupciones (KWARD), equilibrio (KORE) y control (KAIROS).
- Incertidumbre calibrada por prediccion a traves de la capa KHALO.
- Abtencion explicita: KGATE proyecta entradas fuera del envelope de validez en lugar de devolver una prediccion no fiable.
- Procedencia tipada: cada surrogate lleva etiqueta `[T]` con el codigo real sustituido (`retired_by`), evitando confusion con alta fidelidad.
- Descubrimiento programatico de la flota: `K.list_surrogates()` y `K.fleet(phase=1)`.
- Calculo tecno-economico generico con KECON, con "cortafuegos financiero" que excluye datos de coste, precio o valoracion de Kronos.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni agentes multi-paso.

## Casos de uso

- Exploracion rapida de transporte en disenos de reactor: usar KYRO con pares (a/L_T, cizalladura magnetica) para obtener Q_i con incertidumbre antes de lanzar simulaciones CGYRO completas, reduciendo coste computacional en barridos parametricos.
- Filtrado previo de candidatos en cribado de materiales para componentes de fusion: KMAT descarta combinaciones fuera del envelope y solo las prometedoras pasan a calculos de alta fidelidad.
- Monitorizacion de estabilidad en operacion de tokamak: KWARD evalua riesgo de disrupcion con una puerta de abtencion que evita predicciones cuando la entrada cae fuera de su dominio calibrado.
- Estimacion de estado en tiempo de ejecucion: KFLOW reconstruye magnitudes no medidas a partir de senales disponibles, con incertidumbre explicita para diagnostico.
- Control de escenarios: KAIROS genera senales de control dentro de los limites validados, y KGATE actua como salvaguarda proyectando consignas fuera de rango sobre el envelope seguro.
- Validacion de pipelines de simulacion: usar la etiqueta `[T]` y `retired_by` para auditar que ningun resultado de surrogate se propague como si fuera de alta fidelidad en informes cientificos o de ingenieria.
- Analisis de viabilidad economica generica: KECON permite calculos tecno-economicos abiertos sin incorporar datos financieros propietarios de Kronos.

## Benchmarks y rendimiento

La model card menciona la existencia de `BENCHMARKS.md` con "numeros honestos por codigo" y conserva explicitamente los fallos pre-registrados (KFLOW AC-18, aviso de KWARD por debajo de 30 ms, umbral del 1% en KORE). Sin embargo, no se proporcionan cifras concretas de benchmarks en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el nucleo importa sin torch ni sklearn; no se especifican requisitos de GPU).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: paquete Python instalable con `pip install -e ".[ml,data,nn]"`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles, salvo la referencia a un aviso de KWARD por debajo de 30 ms como objetivo pre-registrado no cumplido.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (surrogates de fisica de fusion con incertidumbre calibrada y abtencion).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica en el sentido de un LLM; el riesgo equivalente es la prediccion fuera de dominio, mitigado por KGATE pero no eliminado.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero no se detallan condiciones adicionales.
- Los resultados respaldados por CGYRO estan a fidelidad representativa (masa electronica reducida mu=400); la validacion con masa real es un item abierto.
- Se conservan fallos pre-registrados sin corregir (KFLOW AC-18, aviso de KWARD por debajo de 30 ms, umbral del 1% en KORE), lo que indica limites de precision documentados.
- KQUBIT se declara explicitamente sin ventaja cuantica demostrada.
- KECON excluye por diseno datos financieros de Kronos, por lo que no sirve para valoraciones de la empresa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KrononosFE/kronos-ml
- `BENCHMARKS.md` (referenciado en la model card): no disponible como URL directa en la informacion proporcionada
- `FAMILY.md` (nota tecnica, referenciado en la model card): no disponible como URL directa en la informacion proporcionada
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada
