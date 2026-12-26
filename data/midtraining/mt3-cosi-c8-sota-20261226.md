# midtraining/mt3-cosi-c8-sota-20261226

## Resumen

El repositorio `midtraining/mt3-cosi-c8-sota-20261226`, publicado por el usuario `midtraining` el 26 de diciembre de 2026, no contiene un modelo entrenado sino un kit de lanzamiento para un experimento de mid-training denominado COSI (variante C8, candidata a SOTA). El paquete define la configuracion estricta de entrenamiento: 8 ranks por brazo y un presupuesto de 8 000 millones de tokens ("8B body-token budget"), con dos brazos de mid-training (COSI y PackedPlain) pensados para ejecutarse de forma concurrente como dos trabajos disjuntos de 8 tarjetas cada uno en un nodo de 16 GPU.

La relevancia del repositorio es metodologica: fija una configuracion reproducible de comparacion entre tecnicas de mid-training en regimen estricto de bajo presupuesto, con scripts verificados (`make8.py`, `run26.sh`, `report12.py`) y un evaluador congelado. No se publican pesos, arquitectura ni evaluaciones de un modelo final; la model card actua como documentacion operativa de un experimento de investigacion reproducibe. Los idiomas declarados en los metadatos son chino (zh) e ingles (en) y la licencia es `other`, sin terminos detallados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio es un kit de entrenamiento, no un checkpoint de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en |
| Licencia | other (terminos no detallados en la model card) |
| Formato de pesos | no disponible (el repositorio no contiene pesos; incluye scripts `make8.py`, `run26.sh`, `report12.py`) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo subyacente en la informacion disponible. El material disponible describe el protocolo experimental del mid-training COSI C8: configuracion estricta de 8 ranks por brazo, presupuesto de 8 000 millones de tokens en el "cuerpo" del entrenamiento, y ejecucion concurrente de dos brazos (`COSI` y `PackedPlain`) en dos trabajos disjuntos de 8 tarjetas sobre un nodo de 16 GPU.

El kit impone restricciones operativas explicitas: no modificar el numero de ranks a 12 o 24, no lanzar C62, no reutilizar salidas R4/R5 y no sobrescribir la version v3. Se advierte de que un plazo de finalizacion de tres dias no es realista bajo el diseno estricto. Incluye un evaluador congelado y utilidades de reporte (`report12.py`) para comparar los brazos, pero no se proporcionan curvas de entrenamiento ni resultados numericos.

## Capacidades

No es posible enumerar capacidades de inferencia (generacion de texto, razonamiento, codigo, herramientas, agentes, vision, audio) porque el repositorio no distribuye un modelo usable. A partir de los metadatos y de la model card, el paquete ofrece:

- Reproducibilidad del protocolo de mid-training COSI C8 con 8 ranks por brazo y 8 000 millones de tokens de presupuesto.
- Ejecucion concurrente de dos brazos de comparacion (COSI y PackedPlain) en 16 tarjetas como dos trabajos de 8 tarjetas.
- Scripts verificados de generacion y lanzamiento (`make8.py`, `run26.sh`).
- Utilidades de evaluacion congeladas y de reporte (`report12.py`, evaluador congelado).
- Documentacion operativa en `C8_SOTA_README.md`, `16_24_card_plan.md` y `COSI_C8_SOTA_20261226/FORWARD_TO_COLLABORATOR.md`.
- Idiomas declarados en metadatos: chino e ingles.

## Casos de uso

- Reproduccion de un experimento de mid-training: un equipo de investigacion puede lanzar los brazos COSI y PackedPlain con los scripts `make8.py` y `run26.sh` sobre un nodo de 16 GPU y comparar metricas con `report12.py`.
- Validacion de configuraciones de bajo presupuesto: permite evaluar el efecto de tecnicas de mid-training bajo un presupuesto fijo de 8 000 millones de tokens y una topologia de 8 ranks por brazo.
- Auditoria de protocolos de evaluacion: el evaluador congelado facilita la comparacion reproducible entre brazos sin reentrenar el entorno de evaluacion.
- Formacion de colaboradores: los documentos `C8_SOTA_README.md`, `16_24_card_plan.md` y `FORWARD_TO_COLLABORATOR.md` sirven como guia de incorporacion a un equipo que ejecuta el kit.
- Control de integridad experimental: las reglas de no reutilizar salidas R4/R5, no lanzar C62 y no sobrescribir v3 evitan contaminacion de resultados en pipelines de investigacion.
- Planificacion de recursos en clusters de 16 tarjetas: el documento de plan permite estimar la asignacion de dos trabajos de 8 tarjetas concurrentes y ajustar expectativas de plazo (el kit descarta los tres dias como realistas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Topologia exigida por el diseno estricto: 16 tarjetas en total, divididas en dos trabajos disjuntos de 8 tarjetas (uno por brazo: COSI y PackedPlain).
- Numero de ranks por brazo: 8, fijado; el kit prohibe usar 12 o 24 ranks.
- Modelo de GPU concreto (A100, H100, etc.): no disponible.
- VRAM estimada para inferencia: no disponible, ya que el repositorio no contiene un checkpoint inferible.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; el material describe ejecucion de entrenamiento con `run26.sh`, no despliegue de inferencia.
- Latencia y throughput estimados: no disponibles. El kit indica que un plazo de finalizacion de tres dias no es realista bajo el diseno estricto.

## Comparativa con modelos similares

No disponible: el repositorio no publica un modelo comparable y no se dispone de informacion sobre brazos alternativos con especificaciones numericas. La unica comparacion interna prevista es entre los brazos COSI y PackedPlain, ejecutados en dos trabajos de 8 tarjetas con el mismo presupuesto de 8 000 millones de tokens.

## Limitaciones y advertencias

- Naturaleza del repositorio: es un kit de lanzamiento ("launch kit, not a model checkpoint"); no contiene pesos ni permite inferencia directa.
- Restricciones de configuracion: no se debe cambiar el numero de ranks a 12 o 24; la configuracion estricta exige 8 ranks por brazo y 16 tarjetas en dos trabajos disjuntos.
- Restricciones de ejecucion: no lanzar C62, no reutilizar salidas R4/R5 y no sobrescribir v3.
- Expectativa de plazo: el propio autor advierte que completar en tres dias no es realista bajo el diseno estricto.
- Licencia: `other`, sin terminos detallados en la model card; es necesario consultar los terminos completos antes de cualquier uso comercial.
- Idiomas: los metadatos solo declaran chino e ingles; no hay soporte declarado de castellano.
- Arquitectura, tamano, contexto, cuantizacion y pesos: no disponibles, lo que impide evaluar el rendimiento real del modelo subyacente.
- Ausencia de benchmarks: no hay resultados publicados para comparar con modelos existentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/midtraining/mt3-cosi-c8-sota-20261226
- Archivos de referencia citados en la model card (rutas internas del repositorio, sin URL directa proporcionada): `C8_SOTA_README.md`, `16_24_card_plan.md`, `COSI_C8_SOTA_20261226/FORWARD_TO_COLLABORATOR.md`
- Scripts citados en la model card (rutas internas del repositorio, sin URL directa proporcionada): `make8.py`, `run26.sh`, `report12.py` y evaluador congelado
- Paper, blog, demo o repositorio adicional: no disponible
