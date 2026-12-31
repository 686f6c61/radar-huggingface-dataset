# IVD-AntibodyLab/selabgen

## Resumen
SelAbGen es el componente de generación de pares VH/VL condicionado por antígeno del flujo AbGROLoop, desarrollado por IVD‑AntibodyLab. No se distribuye como modelo fundacional autónomo, sino como un adaptador de inferencia (AbGROLoop_SelAbGen_adapter.pt) que debe ejecutarse junto con una instantánea oficial concreta de MAGE y la implementación de ProGen2 fijadas por revisión inmutable y SHA‑256 en el release lock del repositorio de GitHub.

Su propósito es generar secuencias de anticuerpos candidatas (cadenas pesada y ligera) a partir de un antígeno dado, dentro de un pipeline más amplio que incluye comprobaciones de secuencia, validación ANARCII/IMGT y la etapa de ranking ACRRank. Es relevante porque publica un mecanismo de reproducibilidad estricto (revisiones y hashes por fichero) y porque separa explícitamente la generación computacional de cualquier afirmación de afinidad, seguridad o eficacia experimental.

El repositorio ocupa 0,1 GB y contiene únicamente los tensores del adaptador y la configuración de inferencia sin rutas locales; no incluye pesos base de terceros ni datos de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador de inferencia sobre MAGE (base) y ProGen2 (implementación de referencia); arquitectura interna no detallada en la información disponible |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (solo se publica el adaptador en .pt) |
| Idiomas soportados | No disponible (salida en alfabeto de secuencia proteica/anticuerpo) |
| Licencia | AbGROLoop Use-Only License 1.0 (uso sin modificar permitido; modificación y redistribución no permitidas) |
| Formato de pesos | PyTorch (.pt) para el adaptador; pesos base no incluidos en el repositorio |

## Arquitectura y entrenamiento
SelAbGen funciona como un adaptador condicionado por antígeno para la generación de VH/VL. La información disponible indica que depende en tiempo de ejecución de una instantánea concreta de MAGE y de la implementación de ProGen2 identificadas por revisión inmutable y SHA‑256 por fichero en el release lock de AbGROLoop. No se publican detalles sobre número de parámetros del adaptador, dimensiones de las capas, número de tokens de entrenamiento, composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO.

El adaptador liberado contiene solo los tensores y la configuración de inferencia sin rutas; no incluye ejemplos de entrenamiento, estado del optimizador ni pesos base de terceros. El flujo del que forma parte aplica comprobaciones de secuencia en ejecución y validación ANARCII/IMGT a todos los pares VH/VL únicos generados antes de pasarlos a ACRRank, sin imponer un número fijo de candidatos: el parámetro raw_draws define el número máximo de intentos de muestreo y el resumen de ejecución informa de cuántos fueron únicos y válidos.

## Capacidades
- Generación de secuencias de anticuerpos: produce pares VH/VL condicionados por antígeno como candidatos computacionales.
- Integración en pipeline: se ejecuta exclusivamente dentro del flujo AbGROLoop, con comprobaciones de secuencia y validación ANARCII/IMGT antes del ranking ACRRank.
- Muestreo configurable: número de intentos de muestreo controlado por raw_draws, con filtrado de unicidad y validez.
- Reproducibilidad: emparejamiento con revisiones inmutables y hashes SHA‑256 de MAGE y ProGen2.
- No se documentan capacidades de tool calling, agentes, visión, audio, razonamiento multi‑paso ni modo de pensamiento.
- Multilingüismo no aplica: la salida es secuencia proteica, no texto natural.

## Casos de uso
- Diseño inicial de bibliotecas de anticuerpos: generar pares VH/VL únicos y válidos (filtrados por las comprobaciones de secuencia y ANARCII/IMGT) para construir bibliotecas candidatas previas a cribado experimental.
- Integración en flujos de descubrimiento guiado por antígeno: usar el adaptador dentro de AbGROLoop para obtener candidatos condicionados a una diana concreta y ordenarlos con ACRRank.
- Reproducción de resultados publicados: fijar la revisión del release lock y los SHA‑256 para reproducir exactamente las secuencias informadas en un estudio.
- Priorización antes de síntesis: reducir el espacio de candidatos pasando únicamente los pares VH/VL que superan las comprobaciones de validez antes de encargar síntesis o ensayos de unión.
- Auditoría de pipelines de generación: verificar que las secuencias reportadas proceden del adaptador y de las instantáneas base correctas mediante hashes.
- Evaluación comparativa interna: ejecutar el mismo número de intentos de muestreo (raw_draws) con distintas configuraciones para medir la proporción de candidatos únicos y válidos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de generación, valores de afinidad ni comparaciones con otros modelos.

## Requisitos de hardware
- VRAM para inferencia: no disponible; depende de la instantánea de MAGE y de ProGen2 que se carguen en tiempo de ejecución, cuyos tamaños no se indican.
- GPUs recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: únicamente el flujo oficial de AbGROLoop descrito en su repositorio de GitHub con el release lock; no se documentan servidores de inferencia tipo vLLM, Ollama o TGI, ni conversiones a GGUF.
- Latencia y throughput: no disponibles. El coste está acotado por el número de intentos de muestreo configurado en raw_draws.

## Comparativa con modelos similares
No disponible: la información proporcionada no incluye modelos comparables de generación de anticuerpos condicionados por antígeno, ni datos de rendimiento que permitan establecer una comparación.

## Limitaciones y advertencias
- Salida puramente computacional: no constituye evidencia medida de afinidad, seguridad, eficacia ni validez clínica.
- Dependencia estricta de versión: es obligatorio usar la instantánea oficial de MAGE y la implementación de ProGen2 fijadas por revisión y SHA‑256; sustituciones por modelos de nombre similar o versiones más recientes invalidan los resultados.
- No es un modelo fundacional independiente: requiere el código de AbGROLoop para ejecutarse.
- Licencia restrictiva: la AbGROLoop Use-Only License 1.0 permite el uso sin modificar, pero prohíbe la modificación y la redistribución.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de texto libre, pero las secuencias generadas pueden ser inválidas o no funcionales; debe mantenerse el filtrado por comprobaciones de secuencia y ANARCII/IMGT.
- Trazabilidad: hay que conservar la revisión del model lock junto con los resultados informados.
- Contexto y cobertura idiomática: no disponibles.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/IVD-AntibodyLab/selabgen
- Repositorio de código AbGROLoop: https://github.com/IVD-AntibodyLab/AbGROLoop
- Licencia AbGROLoop Use-Only License 1.0: https://github.com/IVD-AntibodyLab/AbGROLoop/blob/main/LICENSE
