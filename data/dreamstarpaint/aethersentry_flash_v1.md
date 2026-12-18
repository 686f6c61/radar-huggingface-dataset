# DreamStarPaint/AetherSentry_Flash_V1

## Resumen

AetherSentry V1 · Flash es un modelo de detección de anomalías en red no supervisado, publicado por el usuario DreamStarPaint en Hugging Face bajo licencia CC-BY-4.0. No es un modelo de lenguaje: se trata de un modelo físico ligero (menos de 100K parámetros, en el rango de 20.424 a 57.518 según la variante) que trata cada flujo de red como un sistema dinámico sujeto a leyes físicas y mide la desviación de los flujos nuevos respecto a la variedad de tráfico normal mediante la norma de un campo de deriva.

El modelo se entrenó únicamente con tráfico normal sobre los conjuntos NSL-KDD y CIC-IDS2017, sin etiquetas de ataque, lo que encaja con escenarios reales donde las muestras maliciosas son escasas. Su relevancia práctica está en la eficiencia: inferencia de 4,8 a 10,8 ms por flujo (p50), hasta 240.000 flujos por segundo en procesamiento por lotes y un pico de memoria inferior a 0,2 GB, lo que permite entrenar y desplegar en GPUs de 4 GB como una RTX 3050 de portátil.

El repositorio ocupa 0,0 GB, no tiene descargas ni likes, y la model card describe una arquitectura de doble capa: detección por flujo (L1) combinada con un modelo de ventana temporal (L2) de 64 flujos consecutivos y una regla de comportamiento para PortScan.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo físico con seis componentes (energía, entropía espectral, sincronía de fase de osciladores, resonancia, ondas estacionarias y campo de deriva) más codificador/decodificador |
| Parámetros totales | 20.424 (L1 NSL-KDD), 34.814 (L1 CIC-IDS2017), 57.518 (L2 ventana) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; L2 agrega ventanas de W=64 flujos consecutivos |
| Tipos de cuantización | No disponible; la model card indica FP32 obligatorio para magnitudes físicas y FP16 opcional para el codificador |
| Idiomas soportados | No disponible (modelo no lingüístico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (.pt) más escaladores y alineación de columnas en .pkl |

## Arquitectura y entrenamiento

El modelo procesa cada flujo de red mediante una cadena de capas físicas: una capa de conservación de energía con media y desviación estándar mantenidas por EMA, una capa de entropía espectral basada en rFFT sobre segmentos de características, una capa de sincronía de fase con un modelo de Kuramoto de segundo orden (con término inercial) y parámetro de orden r, una capa de análisis de resonancia con respuesta de oscilador forzado amortiguado que modula el vector latente, una capa de detección de ondas estacionarias basada en la varianza de la segunda diferencia de la trayectoria de fase, y una capa de campo de deriva adaptativo con término de atracción y término de repulsión. La puntuación de anomalía es s(x) = ‖V‖₂ + λ·penalización de repulsión, y el umbral se fija en el dominio logarítmico como τ = expm1(μ_log + κ·σ_log), con κ por defecto 2,5.

La función de pérdida se aplica solo a muestras normales y combina L_drift (deriva de reconstrucción, deriva de la distribución generada hacia la variedad normal y repulsión anti-colapso), L_energy, L_stationary y L_entropy con pesos λ₁, λ₂ y λ₃. El entrenamiento es completamente no supervisado sobre tráfico normal de NSL-KDD (entrada de 122 dimensiones) y CIC-IDS2017 (entrada de 69 dimensiones). La variante L2 añade un modelo de ventana entrenado con 44.182 ventanas de 64 flujos consecutivos y una regla de comportamiento para PortScan (diversidad de puertos destino > 0,7 y proporción de SYN < 0,05). No se menciona RLHF, DPO ni datos etiquetados de ataque en la información disponible.

## Capacidades

- Detección de anomalías en flujos de red sin necesidad de etiquetas de ataque, entrenando solo con tráfico normal.
- Puntuación descomponible e interpretable: la anomalía se separa en energía, entropía, sincronía de fase y diferencia de ondas estacionarias.
- Detección de dos capas: L1 por flujo individual y L2 por ventana temporal de 64 flujos, más regla de comportamiento para PortScan.
- Captura de ataques de inundación (DoS Hulk, GoldenEye, DDoS, Slowloris, Slowhttptest) con tasa de detección de 1,000 en la evaluación de doble capa.
- Captura de ataques de baja velocidad y protocolo (PortScan, Patator, Bot) mediante la capa de ventana y la regla de comportamiento.
- Inferencia en tiempo real con latencia de milisegundos por flujo y procesamiento por lotes de alto rendimiento.
- Soporte de precisión mixta segura: FP32 forzado en magnitudes físicas y FP16 opcional en el codificador.
- Exportación de activos de despliegue (escalador, alineación de columnas y umbral) para integración en sistemas aguas abajo.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.

## Casos de uso

- Monitorización de tráfico en tiempo real en un IDS/IPS: el modelo puntúa cada flujo con latencia p50 de 4,8 a 10,8 ms y hasta 240.000 flujos por segundo por lotes, lo que permite inspeccionar tráfico de red en vivo sin etiquetas de ataque.
- Detección de ataques de denegación de servicio: la capa L1 más L2 alcanza una tasa de detección de 1,000 en DoS Hulk, GoldenEye, DDoS, Slowloris y Slowhttptest, adecuada para alertar sobre inundaciones de tráfico.
- Detección de escaneos de puertos y ataques de fuerza bruta: la capa L2 con ventana de 64 flujos y la regla de comportamiento elevan la detección de PortScan de 0,018 (solo L1) a 0,981, y la de Web Attack Brute Force a 0,961.
- Despliegue en equipos con recursos limitados: con un pico de memoria inferior a 0,2 GB y entrenamiento e inferencia posibles en 4 GB de VRAM, el modelo cabe en portátiles con RTX 3050 o en nodos edge con CPU.
- Integración en pipelines de seguridad como capa de pre-filtrado: la exportación de activos de despliegue (escalador, alineación de columnas y umbral) permite conectar el modelo a sistemas existentes de correlación de eventos.
- Investigación en detección no supervisada: el modelo sirve como línea base reproducible sobre NSL-KDD y CIC-IDS2017 con métricas publicadas (AUROC 0,956 en NSL-KDD y 0,763 en CIC-IDS2017) y un código de análisis de sensibilidad del umbral κ.
- Detección de botnets y tráfico de mando y control: la capa de ventana mejora la detección de Bot hasta 0,827, útil en escenarios donde el tráfico malicioso es de baja intensidad y se diluye por flujo individual.

## Benchmarks y rendimiento

Resultados publicados en la model card para L1 (flujo individual, entrenamiento no supervisado con tráfico normal):

| Conjunto | Entrada | Parámetros | AUROC | AUPRC | F1 | Recall | FPR |
|---|---|---|---|---|---|---|---|
| NSL-KDD (KDDTest+) | 122 dims | 20.424 | 0,956 | 0,946 | 0,887 | 0,850 | 8,9% |
| CIC-IDS2017 (756.556 pruebas) | 69 dims | 34.814 | 0,763 | 0,914 | 0,625 | no disponible | 3,8% |

Recuerdo por clase en NSL-KDD: neptune 1,000; mscan 0,998; apache2 0,997; processtable 1,000; guess_passwd 0,976; satan 0,946; saint 0,984.

Recuerdo por clase en CIC-IDS2017 con L1: DoS Slowhttptest 0,921; DoS GoldenEye 0,746; DoS Hulk 0,676; DDoS 0,635; PortScan 0,018; Patator <0,001; Bot 0,027.

Resultados de doble capa (L2, ventana W=64, 44.182 ventanas, 57.518 parámetros más regla PortScan):

| Tipo de ataque | Tasa de detección doble capa | Observación |
|---|---|---|
| PortScan | 0,981 | Complementado por la regla (L1 solo 0,018) |
| DoS Hulk / GoldenEye / DDoS / Slowloris / Slowhttptest | 1,000 | Complementariedad L1 + L2 |
| Web Attack Brute Force | 0,961 | Agregación por ventana |
| Bot | 0,827 | Refuerzo por agregación de ventana |
| Infiltration | 0,286 | Frecuencia muy baja y sin características de IP origen; punto abierto |

Entorno simulado real (dual_live_demo.py, pila completa sobre archivos de tráfico original): en el escenario PortScan de tarde, con 286.096 flujos, la tasa de detección por ventana de ataque fue del 98,9%, con un 0,83% de falsos positivos en ventanas normales y una latencia p50 de L1 de 4 ms (el dato de rendimiento queda truncado en la información disponible).

## Requisitos de hardware

- VRAM estimada para inferencia: pico inferior a 0,2 GB según la model card; entrenamiento e inferencia completos en 4 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor cita explícitamente la RTX 3050 de portátil como caso de uso válido. No se especifican modelos de gama alta porque no son necesarios.
- Cabe en GPU de consumo: sí, en tarjetas de 4 GB o más; también se ha probado en CPU (infer_demo.py --device cpu).
- Opciones de despliegue: PyTorch 2.x con CUDA o CPU; el repositorio incluye scripts de entrenamiento, evaluación, demostración en vivo y exportación de activos de despliegue. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y rendimiento: p50 de 4,8 a 10,8 ms por flujo; hasta 240.000 flujos por segundo en procesamiento por lotes.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia interna de la propia familia, la variante L1 de CIC-IDS2017 (34.814 parámetros) y la variante L2 de ventana (57.518 parámetros) operan de forma complementaria: L1 detecta inundaciones por flujo individual mientras que L2 y la regla de comportamiento cubren ataques de baja velocidad y protocolo. No se dispone de datos de modelos alternativos de detección de anomalías en red en la información proporcionada.

## Limitaciones y advertencias

- El repositorio está vacío (tamaño 0,0 GB, 0 descargas, 0 likes) y la model card está truncada en la sección de resultados del entorno simulado, por lo que no se puede verificar la disponibilidad real de los pesos ni de los scripts.
- La detección de ataques de infiltración es muy baja (0,286) y el modelo no dispone de características de IP origen para este caso.
- En L1, la detección de PortScan (0,018), Patator (<0,001) y Bot (0,027) es prácticamente nula; estos ataques solo se cubren con la capa L2 y la regla de comportamiento, que deben desplegarse conjuntamente.
- La tasa de falsos positivos en L1 es del 8,9% en NSL-KDD y del 3,8% en CIC-IDS2017, lo que puede generar volumen de alertas en producción si no se ajusta el coeficiente κ.
- El umbral depende de la distribución de puntuaciones del tráfico normal; cambios en la red o en la composición del tráfico pueden degradar la calibración y requieren reentrenamiento o reajuste de κ.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero no se han publicado términos adicionales de responsabilidad ni garantías.
- Al ser un modelo no lingüístico, no aplica ninguna de las limitaciones habituales de idioma, contexto o alucinación de modelos de lenguaje; en su lugar, el riesgo principal es el de falsos positivos y negativos en la clasificación de tráfico.
- No se especifican los datos de entrenamiento más allá de NSL-KDD y CIC-IDS2017, ni el número de tokens o épocas, por lo que la generalización a otras redes no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DreamStarPaint/AetherSentry_Flash_V1
- Dataset NSL-KDD: https://huggingface.co/datasets/DreamStarPaint/NSL-KDD
- Dataset CIC-IDS2017: https://huggingface.co/datasets/DreamStarPaint/CIC-IDS2017
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
