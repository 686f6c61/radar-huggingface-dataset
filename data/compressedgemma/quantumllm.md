# CompressedGemma/QuantumLLM

## Resumen

QuantumLLM (publicado bajo el identificador CompressedGemma/QuantumLLM) es un proyecto experimental del autor CompressedGemma que no es un modelo de lenguaje convencional, sino un marco de simulación cuántica construido alrededor de una representación alternativa de la computación cuántica: estados de producto matricial (MPS) expresados como atención lineal causal. El repositorio incluye dos sistemas complementarios: un simulador exacto de circuitos cuánticos basado en redes tensoriales (SMQ Quantum Transformer) y un modelo autorregresivo entrenable (SMQ Quantum LLM) que aprende distribuciones de medición cuántica a partir del simulador exacto.

La idea central es que un estado de producto matricial puede representarse como un cálculo de atención lineal causal, donde cada cúbit corresponde a un sitio de la red tensorial y la dimensión de enlace del MPS actúa como dimensión efectiva del estado de atención. Esto permite simular circuitos con muchos cúbits sin materializar el vector de estado de 2^n amplitudes, a un coste gobernado por la dimensión de enlace chi.

El modelo tiene licencia Apache 2.0, el repositorio ocupa 0.0 GB (sin pesos publicados) y no registra descargas ni interacciones. Es relevante como exploración de la intersección entre redes tensoriales, atención lineal y aprendizaje de distribuciones cuánticas, no como un LLM de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autorregresivo (SMQ Quantum LLM) y simulador de redes tensoriales MPS con atención lineal causal (SMQ Quantum Transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (definida por el número de cúbits del circuito serializado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio no contiene pesos publicados) |

## Arquitectura y entrenamiento

El SMQ Quantum Transformer es un simulador exacto implementado en `smq_transformer.py`. Evoluciona estados cuánticos mediante contracciones tensoriales locales y descomposiciones en valores singulares (SVD), usando aritmética complex128 y parámetros de truncado SVD configurables. Soporta un conjunto amplio de puertas: de un cúbit (I, X, Y, Z, H, S, SDG, T, TDG, SX, SXDG, RX, RY, RZ, P/U1, U2, U3), de dos cúbits (CX/CNOT, CY, CZ, CH, SWAP, ISWAP, CP, CRX, CRY, CRZ, RXX, RYY, RZZ) y de tres cúbits (CCX/Toffoli, CSWAP/Fredkin, CCZ). Además admite circuitos dinámicos con medición proyectiva y colapso de función de onda, reset a mitad de circuito, ejecución condicional clásica mediante `c_if`, feed-forward clásico y barreras. Importa y exporta OpenQASM 2.0.

El SMQ Quantum LLM, implementado en `smq_llm.py`, es un Transformer decoder-only entrenable que trata la ejecución cuántica como un problema de modelado de secuencias. El circuito se serializa en un flujo de tokens con la estructura BOS, número de cúbits, puertas, separador y bits de medición. Las identidades de puerta, operandos de cúbit y parámetros continuos se incluyen en la representación, y los ángulos continuos de las puertas rotacionales se codifican con embeddings de características de Fourier para preservar su periodicidad. El entrenamiento usa ejemplos generados por el simulador exacto, que proporciona la distribución de Born de referencia, y optimiza la divergencia KL directa entre la distribución exacta y la distribución autorregresiva normalizada del modelo. Los objetivos de medición se predicen bit a bit con una distribución binaria normalizada en cada paso.

## Capacidades

- Simulación exacta de circuitos cuánticos mediante redes tensoriales MPS, con coste gobernado por la dimensión de enlace chi (operaciones de análisis de estado del orden de O(n·chi^3)).
- Cálculo de amplitudes cuánticas individuales y por lotes, lectura secuencial del estado de atención y valores esperados de cadenas de Pauli y de hamiltonianos.
- Cálculo de productos internos, fidelidad de estado, matrices de densidad reducidas de un cúbit y entropía de entrelazamiento bipartita.
- Muestreo en la base computacional y diagnóstico de dimensiones de enlace, entropías de enlace, uso de memoria y truncado.
- Reconstrucción del vector de estado completo para sistemas pequeños.
- Soporte de circuitos dinámicos: medición con colapso, reset, condicionales clásicos y feed-forward.
- Importación y exportación de OpenQASM 2.0, con ejecución directa desde ficheros QASM mediante interfaz de línea de comandos.
- Modelado autorregresivo de distribuciones de medición cuántica aprendidas del simulador exacto.
- No se documentan capacidades de tool calling, agentes, razonamiento multilingüe, visión ni audio.

## Casos de uso

- Simulación de circuitos cuánticos de muchos cúbits con entrelazamiento moderado: el backend MPS evita asignar 2^n amplitudes y mantiene el cálculo tratable mientras la estructura de entrelazamiento admita una representación compacta con dimensión de enlace baja.
- Investigación en algoritmos cuánticos dinámicos: la medición con colapso, el reset a mitad de circuito y los condicionales clásicos permiten representar y ejecutar algoritmos como la teleportación cuántica.
- Análisis de entrelazamiento: el cálculo de entropía de entrelazamiento bipartita y de matrices de densidad reducidas sirve para estudiar la estructura de correlaciones de un estado preparado.
- Cálculo de valores esperados de hamiltonianos: útil en flujos de trabajo de química cuántica o materiales donde se necesita evaluar energías sobre estados preparados por circuito.
- Aprendizaje de distribuciones de medición: el SMQ Quantum LLM puede entrenarse para aproximar la distribución de Born de familias de circuitos, sirviendo como aproximador sustituto cuando el simulador exacto resulta costoso.
- Interoperabilidad con herramientas cuánticas existentes: la importación y exportación de OpenQASM 2.0 permite integrar el simulador en flujos que ya generan circuitos en ese formato.
- Docencia y validación: la reconstrucción del vector de estado en sistemas pequeños y el diagnóstico de truncado facilitan comparar la simulación MPS con la simulación statevector de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que los benchmarks del LLM están al final del documento, pero el contenido proporcionado se interrumpe antes de mostrarlos.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio no publica pesos ni guías de despliegue.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El proyecto se ejecuta como código Python con aritmética complex128, lo que en la práctica requiere soporte de precisión compleja en CPU o GPU.
- Latencia y throughput: no disponibles. El coste del simulador escala con O(n·chi^3) en las operaciones de análisis de estado, pero no se proporcionan cifras medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuantumLLM (SMQ) | Simulador MPS + LLM autorregresivo de circuitos | no disponible | no disponible | Apache 2.0 | Repositorio sin pesos |
| Qiskit Aer | Simulador statevector y MPS | no aplica | no aplica | Apache 2.0 | Código abierto consolidado |
| PennyLane | Framework de programación cuántica diferenciable | no aplica | no aplica | Apache 2.0 | Código abierto consolidado |
| Quimb | Librería de redes tensoriales para sistemas cuánticos | no aplica | no aplica | Apache 2.0 | Código abierto consolidado |

No se dispone de datos de rendimiento comparativos entre QuantumLLM y estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos publicados (tamaño de 0.0 GB), por lo que no es posible ejecutar el SMQ Quantum LLM tal cual.
- La model card advierte explícitamente de que la representación MPS no hace baratos los estados altamente entrelazados: la dimensión de enlace puede crecer sustancialmente con el entrelazamiento del circuito.
- El truncado SVD introduce error controlable pero no nulo; los resultados deben validarse contra simulación exacta en regímenes de entrelazamiento alto.
- No hay información sobre sesgos, alucinación o comportamiento en lenguaje natural porque el modelo no está orientado a texto general.
- No se documentan idiomas soportados ni evaluación multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero al no haber pesos ni pipeline definido, la aplicabilidad en producción es limitada.
- La fecha de creación del repositorio (2026-12-01) y la ausencia de descargas e interacciones sugieren un proyecto muy reciente y sin validación externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CompressedGemma/QuantumLLM
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
