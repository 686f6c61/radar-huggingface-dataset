# HPAI-CS-BSC/FlowFloor

## Resumen

FlowFloor es un modelo generativo de 97,6 millones de parámetros, desarrollado por el grupo High Performance Artificial Intelligence (HPAI) del Barcelona Supercomputing Center (BSC), que genera floorplans de circuitos integrados VLSI. Dado un netlist (conectividad bloque-bloque y pin-bloque), presupuestos de área por bloque y restricciones de colocación, el modelo produce una posición y una forma para cada bloque. Se trata de un transformer entrenado con flow matching sobre el conjunto de entrenamiento de 1 millón de layouts del benchmark FloorSet-Lite de Intel Labs.

El modelo aborda la planificación de floorplan como un problema de transporte: cada bloque es un token y una EDO (ecuación diferencial ordinaria) desplaza un layout ruidoso dependiente de la instancia hacia uno de alta calidad en un número fijo de pasos. Como el muestreo es barato y estocástico, se generan muchos candidatos por circuito y se selecciona uno mediante una puntuación sin referencia (reference-free). Soporta todos los tipos de restricción de FloorSet-Lite: forma fija, precolocación, frontera, clúster y bloques de multi-instanciación (MIB).

Es relevante porque la planificación de floorplan es una de las primeras y más consecuentes etapas del diseño físico de chips, y FlowFloor ofrece una alternativa generativa y rápida frente a métodos heurísticos o de optimización combinatoria clásicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con flow matching |
| Parametros totales | 97,6 M (fp32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch checkpoints (.pt), ~1,17 GB por checkpoint (pesos ~390 MB) |

## Arquitectura y entrenamiento

FlowFloor es un transformer de 97,6 millones de parámetros entrenado con flow matching. El modelo trata cada bloque del circuito como un token y aprende un campo de velocidades que define una EDO capaz de transportar una distribución base informada por las restricciones (constraint-aware prior) hasta un layout de alta calidad en un número fijo de pasos (50 pasos midpoint en el ejemplo de la model card). Todos los checkpoints comparten la misma arquitectura y utilizan la distribución base informada por restricciones.

El entrenamiento sigue un currículum de tres fases, cada una partiendo de los mejores pesos de la fase anterior y añadiendo términos a la función de pérdida:

- `flow1.pt` (fase 1, desde cero): pérdida de velocidad, 120 épocas.
- `flow2_hpwl.pt` (fase 2): velocidad + HPWL (half-perimeter wirelength), 120 épocas.
- `flow3_const.pt` (fase 3): velocidad + HPWL + área de bloque + área del bounding-box + solapamiento, 160 épocas.

Los checkpoints son completos de entrenamiento (~1,17 GB cada uno) e incluyen los pesos EMA (decay 0,999) en `model_state_dict`, el estado del optimizador AdamW y del scheduler, y metadatos de entrenamiento. Se cargan con `torch.load(..., weights_only=True)`, por defecto en PyTorch 2.6 y posteriores. El entrenamiento se realizó sobre el conjunto de 1 millón de layouts de FloorSet-Lite.

## Capacidades

- Generación de floorplans VLSI: produce posición y forma para cada bloque a partir de un netlist, presupuestos de área y restricciones de colocación.
- Soporte de todos los tipos de restricción de FloorSet-Lite: forma fija (fixed-shape), precolocación (preplaced), frontera (boundary), clúster (cluster) y bloques de multi-instanciación (MIB).
- Muestreo estocástico y generación de múltiples candidatos por circuito, con selección mediante puntuación sin referencia.
- Modo de conjunto (ensemble): combinación de fases 2 y 3 en modo greedy por paso, o agrupación de candidatos de varios modelos por circuito.
- Análisis de flujos (flow analyses) y legalización opcional mediante el código asociado.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, matemáticas, visión, tool calling ni multilingües.

## Casos de uso

- Planificación de floorplan en diseño físico de chips: el modelo genera candidatos de layout para un circuito dado y el ingeniero selecciona el mejor según la puntuación de coste de FloorSet, acelerando una etapa tradicionalmente costosa.
- Exploración de espacio de diseño: al ser el muestreo barato y estocástico, permite generar muchos candidatos por circuito (hasta 200 en la configuración del paper) y explorar alternativas de colocación antes de fijar una solución.
- Optimización con restricciones de diseño: gracias al soporte de restricciones de forma fija, precolocación, frontera, clúster y MIB, se puede usar en circuitos con requisitos de colocación reales sin post-procesado manual extenso.
- Integración en pipelines de EDA: el código de FlowFloor permite construir las características de condicionamiento a partir de tensores de FloorSet-Lite, ejecutar el muestreador ODE y puntuar los layouts con la función de coste oficial de FloorSet.
- Investigación en generación combinatoria: el modelo sirve como caso de estudio de flow matching aplicado a optimización combinatoria con restricciones, con análisis de flujos incluidos en el repositorio.
- Evaluación comparativa de métodos de floorplanning: al usar el benchmark FloorSet-Lite (100 circuitos de test), permite comparar resultados (coste, wirelength, área, violaciones) frente a soluciones de referencia y otros métodos.
- Uso en CPU para prototipado: la configuración de inferencia reducida (4 circuitos x 5 candidatos) se ejecuta en CPU, lo que facilita pruebas rápidas sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que las ejecuciones escriben métricas por circuito (coste de FloorSet, wirelength, área, violaciones, comparadas con la solución de referencia), pero no se incluyen valores numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos ocupan ~390 MB en fp32, por lo que la inferencia cabe holgadamente en GPU consumer.
- GPU recomendadas: no disponible; la configuración del paper (100 circuitos x 200 candidatos) requiere GPU, mientras que la configuración reducida (4 circuitos x 5 candidatos) se ejecuta en CPU.
- Cabe en GPU consumer: sí, dado el tamaño de los pesos (~390 MB en fp32).
- Opciones de despliegue: inferencia mediante el código de FlowFloor (`FlowFloor_inference.py`), con PyTorch y Python 3.11 o superior; descarga de pesos vía `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El único punto de referencia mencionado es el benchmark FloorSet-Lite de Intel Labs, sobre el que se entrena y evalúa el modelo, pero no se incluyen resultados de otros métodos generativos para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlowFloor | 97,6 M | no disponible | no disponible | Apache-2.0 | Hugging Face + GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero los layouts generados pueden presentar solapamientos o violaciones de restricciones; la fase 3 incluye términos de pérdida de solapamiento y área, y el código calcula violaciones, pero no se garantiza legalidad sin el post-procesado opcional de legalización.
- Limitaciones de contexto o idioma: no aplica (modelo no lingüístico); la longitud de contexto no está definida.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantías; conviene revisar las condiciones del benchmark FloorSet-Lite y de los datos de entrenamiento asociados.
- Caveats para producción: el modelo requiere el código de FlowFloor (no es un paquete pip; `lite_floorplanning` debe ejecutarse desde la raíz del clon), Python 3.11 o superior, y FloorSet como submódulo git. Los checkpoints son completos de entrenamiento (~1,17 GB), no solo pesos. El paper aún no está publicado ("to be added once public"), lo que limita la verificabilidad de los resultados. No se proporcionan métricas de rendimiento en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/HPAI-CS-BSC/FlowFloor
- Repositorio de código: https://github.com/HPAI-CS-BSC/FlowFloor
- Tutorial de inferencia: https://github.com/HPAI-CS-BSC/FlowFloor/blob/main/tutorial_inference.md
- Benchmark FloorSet: https://github.com/IntelLabs/FloorSet
- Dataset en Hugging Face: IntelLabs/FloorSet
- Paper: pendiente de publicación (no disponible)
