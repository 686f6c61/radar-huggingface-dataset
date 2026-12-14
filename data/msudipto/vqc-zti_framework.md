# msudipto/VQC-ZTI_Framework

## Resumen

VQC-ZTI es un modelo híbrido cuántico-clásico para la detección de anomalías en tráfico de red cifrado, desarrollado por Mubassir Serneabat Sudipto (Iowa State University), Shakil Ahmed (Grand Valley State University) y Ashfaq Khokhar (Kansas State University). Se enmarca en una arquitectura de confianza cero (zero trust) de plano dividido para servicios de Internet táctil, donde la generación de evidencia se separa de la aplicación determinista de políticas. El modelo no es un LLM ni un modelo generativo: es un clasificador tabular binario que procesa 12 características numéricas independientes del payload y devuelve una puntuación continua de anomalía entre 0 y 1.

La implementación combina un embedder clásico entrenable con un circuito variacional de 12 cúbits y 2 capas, codificación por rotaciones RY y entrelazamiento CNOT entre vecinos, medido en dos cúbits de salida mediante valores esperados de Pauli-Z. Todo el grafo se entrena de extremo a extremo con PyTorch y PennyLane. El modelo se ha evaluado sobre 4.875 registros agregados derivados de CESNET, con etiquetas generadas por un procedimiento estadístico de cuantiles robustos.

Su relevancia actual es doble: por un lado, ilustra un patrón de despliegue práctico para inferencia cuántica probabilística fuera de la ruta crítica de latencia; por otro, publica un artefacto reproducible (código y pesos) para un caso de ciberseguridad concreto. La licencia MIT y la aceptación en IEEE GLOBECOM 2026 facilitan su reutilización, aunque el alcance experimental es todavía reducido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida cuántico-clásica: embedder clásico + circuito variacional cuántico (VQC/QNN) + cabeza clásica |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular fija de 12 características) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo tabular, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | no disponible (implementación PyTorch/PennyLane; no se detalla el formato de serialización) |

Parámetros adicionales del circuito: 12 cúbits, 2 capas variacionales, codificación RY, entrelazamiento CNOT vecinal, medición de Pauli-Z en 2 cúbits de salida, 12 características de entrada, salida de 2 logits.

## Arquitectura y entrenamiento

El pipeline consta de cinco etapas. Primero, un preprocesado robusto de estadísticas de flujo cifrado independientes del payload (12 características: estadísticas de paquetes y bytes, diversidad de destinos, ratios de tráfico, duración media de flujo, TTL medio y agregados relacionados). Segundo, un embedder clásico entrenable que proyecta el vector procesado a una representación de 12 dimensiones. Tercero, codificación cuántica de características sobre 12 cúbits partiendo del estado todo-ceros, mediante rotaciones Pauli-Y. Cuarto, un circuito variacional de 2 capas con rotaciones de un cúbit entrenables y CNOT de entrelazamiento entre vecinos. Quinto, medición de valores esperados de Pauli-Z en dos cúbits, que una cabeza clásica mapea a dos logits de clase; la probabilidad de la clase 1 se usa como puntuación continua de anomalía.

El entrenamiento se realiza de extremo a extremo a través del grafo computacional PyTorch-PennyLane, lo que permite retropropagar gradientes desde la cabeza clásica hasta los parámetros del embedder y del circuito. El conjunto de evaluación son 4.875 registros agregados derivados de CESNET con etiquetas construidas mediante un procedimiento controlado de anomalía estadística basado en normas de características escaladas de forma robusta y cuantiles empíricos, que separa registros normativos, sospechosos y de alta anomalía; para la evaluación binaria, sospechosos y alta anomalía se agrupan en la clase positiva. No se detallan en la información disponible el número de tokens (no aplica), la composición completa del dataset ni si hubo RLHF/DPO (no aplica a este tipo de modelo). La innovación destacable es arquitectónica y de despliegue: separación entre generación de evidencia fuera de ruta y aplicación determinista en ruta mediante PEPs con acciones cacheables de concesión, restricción, escalado o denegación.

## Capacidades

- Clasificación binaria tabular de flujos de red cifrados a partir de 12 características agregadas independientes del payload.
- Producción de una puntuación continua de anomalía en el rango [0, 1] a partir de la probabilidad de la clase 1.
- Detección de anomalías estadísticas en tráfico agregado, orientada a señalar registros sospechosos o de alta anomalía.
- Integración en arquitecturas zero trust como generador de evidencia para políticas de concesión, restricción, escalado o denegación.
- Entrenamiento e inferencia diferenciables de extremo a extremo mediante PyTorch y PennyLane.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, generación de texto, código, matemáticas, visión ni audio.
- No tiene capacidades multilingües: no procesa lenguaje natural.

## Casos de uso

- Detección de anomalías en tráfico cifrado empresarial: el modelo consume estadísticas agregadas de flujo (paquetes, bytes, diversidad de destinos, TTL) sin inspección de payload, lo que permite monitorizar tráfico TLS sin romper el cifrado y generar alertas con una puntuación continua.
- Evidencia para políticas zero trust: la puntuación de anomalía se usa como señal de entrada para que un motor de políticas decida entre conceder, restringir, escalar autenticación o denegar, manteniendo la inferencia cuántica fuera de la ruta crítica de latencia.
- Protección de servicios de Internet táctil: en escenarios de control háptico y baja latencia, el diseño de plano dividido permite que los PEPs apliquen decisiones cacheadas de forma determinista mientras la evidencia se recalcula fuera de ruta.
- Investigación en QML aplicado a ciberseguridad: sirve como referencia reproducible (código y pesos con licencia MIT) para comparar circuitos variacionales de 12 cúbits y 2 capas frente a baselines clásicos en clasificación tabular.
- Filtrado previo en SOC y sistemas SIEM: la puntuación continua permite priorizar alertas y reducir el volumen de eventos que llegan a analistas, usando características agregadas de bajo coste computacional.
- Monitorización de segmentos de red con recursos limitados: al depender solo de estadísticas agregadas y de un circuito pequeño, el modelo puede ejecutarse en entornos con capacidad de cómputo moderada, incluidos simuladores cuánticos en CPU.
- Evaluación de arquitecturas de seguridad en entornos de laboratorio: útil para probar pipelines completos de evidencia y aplicación de políticas antes de desplegar sensores en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que el rendimiento reportado mide la concordancia con un benchmark estadístico construido mediante pseudo-etiquetas, no con anotaciones verificadas de ataques, pero no incluye cifras concretas (accuracy, F1, AUC) en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El circuito es pequeño (12 cúbits, 2 capas) y el embedder clásico es de dimensión 12, por lo que la huella debería ser reducida, pero no se publican cifras.
- GPU recomendadas: no disponible. Para simulación de circuitos cuánticos con PennyLane, una GPU consumer moderna puede ser suficiente, pero no se especifica en la documentación.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del circuito, aunque no está confirmado en la información disponible.
- Opciones de despliegue: PyTorch y PennyLane como stack principal; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo tabular de este tipo.
- Latencia y throughput estimados: no disponibles. El diseño asume que la inferencia cuántica no se sitúa en la ruta crítica de latencia, lo que sugiere latencias no aptas para control en tiempo real estricto.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros clasificadores tabulares híbridos cuántico-clásicos ni con baselines clásicos (por ejemplo, gradient boosting o redes neuronales tabulares) en términos de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Las etiquetas del conjunto de evaluación son pseudo-etiquetas estadísticas, no anotaciones verificadas de ataques; el rendimiento reportado mide concordancia con ese benchmark construido, no capacidad real de detección de intrusiones.
- La puntuación de anomalía no debe interpretarse como una probabilidad calibrada de que un flujo sea malicioso.
- El modelo solo acepta 12 características tabulares agregadas; no procesa payload, texto, imágenes ni audio.
- El conjunto de evaluación es reducido (4.875 registros) y derivado de una única fuente (CESNET), lo que limita la generalización a otras redes y distribuciones de tráfico.
- No se documentan sesgos específicos, pero al depender de un procedimiento de etiquetado por cuantiles, el modelo hereda los sesgos de ese procedimiento y de la distribución de los datos de origen.
- Riesgo de deriva (drift): al ser un clasificador estadístico sobre tráfico agregado, cambios en la red o en los patrones de tráfico pueden degradar la calibración de la puntuación.
- La licencia MIT permite uso comercial, pero no se ofrecen garantías ni soporte; el autor no documenta limitaciones de contexto o idioma porque no aplican.
- Para producción, es necesario validar el modelo con datos propios y anotaciones reales antes de integrarlo en decisiones de seguridad automatizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/msudipto/VQC-ZTI_Framework
- Paper en arXiv: https://arxiv.org/abs/2608.18572
- Página del paper en Hugging Face: https://huggingface.co/papers/2608.18572
- DOI: https://doi.org/10.48550/arXiv.2608.18572
- Código fuente: https://github.com/msudipto/VQC-ZTI_Framework
