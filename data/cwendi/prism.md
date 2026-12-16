# cWendi/PRISM

## Resumen

PRISM es un sistema de determinación universal de estructuras cristalinas a partir de difracción de polvo de rayos X (PXRD) mediante aprendizaje profundo y un marco agéntico de bucle cerrado, desarrollado por Wendi Cai y Fanyang Mo (arXiv:2612.11138). El repositorio `cWendi/PRISM` publica cuatro checkpoints congelados de pesos EMA en FP32 para inferencia, que corresponden a los modelos evaluados en el manuscrito: dos predictores de simetría y posiciones de Wyckoff (57,54 M y 57,81 M de parámetros) y dos generadores de variedades de simetría basados en rectified flow (433,50 M y 382,02 M de parámetros).

El problema que resuelve es el de la determinación estructural cristalográfica a partir de un difractograma de polvo, una tarea inversa con ambigüedad de fases y gran coste computacional en cristalografía tradicional. PRISM combina un predictor multimodal que integra el patrón PXRD con la composición química, y un generador condicionado por difracción que muestrea estructuras dentro de la variedad de simetría predicha. Los modelos se entrenaron sobre un corpus unificado y deduplicado por identidad de 1.151.473 estructuras cristalinas procedentes de 17 repositorios curados.

La relevancia actual radica en la disponibilidad abierta (MIT) de checkpoints entrenados a escala de más de un millón de estructuras, junto con un benchmark experimental no visto (COD-206) distribuido en el repositorio de código, lo que permite reproducir y evaluar el pipeline sin depender de datos propietarios del CSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos componentes: predictor de simetría y Wyckoff (`SymmetryWyckoffPredictor` / `ChemistryOnlySymmetryPredictor`) y generador de variedad de simetría `OrbitDiT` con rectified flow (`UnconditionedOrbitDiT` en la variante sin PXRD) |
| Parametros totales | 57,54 M (P-PXRD); 57,81 M (P-noPXRD); 433,50 M (G-PXRD); 382,02 M (G-noPXRD) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No disponible; los checkpoints se distribuyen en FP32 con pesos EMA solo para inferencia |
| Idiomas soportados | No aplica (modelo de dominio científico, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`), cargables con `torch.load(..., weights_only=True)`; repositorio de 3,7 GB |

## Arquitectura y entrenamiento

PRISM se descompone en dos etapas. La primera es un predictor de simetría y posiciones de Wyckoff que, en la variante `P-PXRD`, procesa de forma multimodal tanto el difractograma de polvo como la composición química; la variante `P-noPXRD` es una ablación que utiliza únicamente información química. La segunda etapa es un generador `OrbitDiT` (Diffusion Transformer sobre órbitas cristalográficas) entrenado con rectified flow, condicionado por la difracción en `G-PXRD` y sin condicionamiento en `G-noPXRD` (ablación). El generador muestrea posiciones atómicas dentro de la variedad de simetría determinada por el predictor.

El entrenamiento se realizó sobre un corpus unificado y deduplicado por identidad de 1.151.473 estructuras cristalinas compiladas a partir de 17 repositorios curados, con especial peso de CSD, COD, MC3D, CoRE MOF 2019, CURATED COFs y HOIP. No se detalla en la información disponible el número de tokens ni el uso de RLHF o DPO, que no aplican a este tipo de modelo. Los cuatro checkpoints publicados corresponden a los modelos evaluados en el manuscrito y en la información suplementaria, y almacenan pesos EMA congelados en FP32 para inferencia. El marco completo incluye un componente agéntico de bucle cerrado descrito en el artículo, cuyos detalles de implementación no se recogen en la model card.

## Capacidades

- Predicción de grupo espacial y posiciones de Wyckoff a partir de un patrón PXRD y la composición química.
- Generación de estructuras cristalinas completas (posiciones atómicas) condicionadas por difracción mediante rectified flow.
- Modo multimodal: integración conjunta de señal difractométrica y composición química en `P-PXRD` y `G-PXRD`.
- Variantes de ablación (`P-noPXRD`, `G-noPXRD`) para aislar la contribución de la información de difracción frente a la química.
- Integración en un marco agéntico de bucle cerrado descrito en el artículo para refinamiento iterativo de la solución estructural.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: no aplica.
- Capacidades especiales: inferencia con pesos EMA en FP32, carga segura con `weights_only=True`.

## Casos de uso

- Determinación estructural de fases desconocidas en laboratorio: dado un difractograma PXRD experimental y la composición elemental, el pipeline predice el grupo espacial y genera candidatos estructurales para refinamiento posterior con Rietveld.
- Cribado de materiales porosos: aplicable a MOFs y COFs, dado que el corpus de entrenamiento incluye CoRE MOF 2019 y CURATED COFs; permite proponer estructuras candidatas a partir de patrones de polvo antes de sintetizar.
- Análisis de perovskitas híbridas orgánico-inorgánicas: la inclusión de HOIP en el entrenamiento hace al modelo adecuado para determinar estructuras de esta familia a partir de datos de polvo.
- Validación de pipelines de caracterización: el benchmark COD-206, distribuido en el repositorio de GitHub, permite evaluar de forma reproducible el rendimiento del sistema sobre estructuras experimentales no vistas.
- Investigación metodológica en cristalografía computacional: las variantes de ablación `P-noPXRD` y `G-noPXRD` permiten cuantificar la aportación de la señal de difracción frente a la información química en estudios comparativos.
- Automatización agéntica de flujos de determinación estructural: el marco de bucle cerrado del artículo está pensado para encadenar predicción, generación y refinamiento sin intervención manual entre etapas.
- Docencia y prototipado en ciencia de materiales: al estar bajo licencia MIT y con checkpoints de tamaño moderado (hasta 433,50 M de parámetros), es viable ejecutar experimentos en una GPU de gama alta de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la existencia de un benchmark experimental no visto, COD-206, distribuido en el repositorio de GitHub, pero no incluye cifras de rendimiento en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,23 GB para los predictores de 57,5-57,8 M de parámetros y entre 1,5 y 1,7 GB para los generadores de 382-433,5 M de parámetros, sin contar activaciones ni el resto del pipeline.
- El repositorio completo ocupa 3,7 GB en disco, correspondiente a los cuatro checkpoints en FP32.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para los checkpoints individuales; el ejemplo de la model card utiliza `device="cuda"`. No se especifican modelos concretos como A100, H100 o RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí, dado el tamaño de los checkpoints; no se detallan modelos concretos ni requisitos mínimos verificados.
- Opciones de despliegue: carga directa con PyTorch mediante las utilidades `load_symmetry_predictor` y `load_structure_generator` del paquete `prism`; descarga con `huggingface_hub.snapshot_download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables de determinación estructural cristalina a partir de PXRD, ni de sus parámetros, contexto, rendimiento o licencia. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: el corpus de entrenamiento está dominado por CSD, COD, MC3D, CoRE MOF 2019, CURATED COFs y HOIP, por lo que el rendimiento puede degradarse en familias cristalinas poco representadas en esos repositorios.
- Riesgo de alucinación estructural: al ser un modelo generativo (rectified flow), puede producir estructuras plausibles pero incorrectas; se recomienda validación con refinamiento Rietveld o cálculo de factores de estructura antes de aceptar una solución.
- Datos propietarios: las estructuras del CSD no se redistribuyen; los usuarios deben obtenerlas directamente del Cambridge Crystallographic Data Centre bajo licencia.
- Limitaciones de contexto o idioma: no aplica en el sentido de lenguaje natural; no se documentan límites de tamaño de difractograma o de celdas unidad manejables.
- Restricciones de licencia: MIT, lo que permite uso comercial y modificación con atribución; no obstante, el uso de datos CSD subyacentes está sujeto a su propia licencia.
- Caveats para producción: los checkpoints son pesos EMA congelados en FP32 solo para inferencia, sin cuantizaciones publicadas; el pipeline completo depende del paquete `prism` del repositorio de GitHub y del componente agéntico descrito en el artículo, cuyos detalles de robustez en producción no se documentan. El modelo no tiene pipeline declarado en Hugging Face ni idiomas definidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cWendi/PRISM
- Artículo en arXiv: https://arxiv.org/abs/2612.11138
- Código y documentación: https://github.com/WENDI-CAI/PRISM
- Instalación del paquete PRISM: https://github.com/WENDI-CAI/PRISM#installation
