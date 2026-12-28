# At1uri/quant-avellaneda-stoikov-vault

## Resumen

El repositorio `At1uri/quant-avellaneda-stoikov-vault` no contiene un modelo de lenguaje ni pesos neuronales, sino una librería de investigación en Python (etiquetada como "pure-NumPy") para el problema de market making óptimo formulado por Avellaneda y Stoikov, con gestión del riesgo de inventario. Lo publica el usuario At1uri en Hugging Face y se enmarca en el "Domain #46" de su catálogo de investigación cuantitativa.

El paquete reúne tres componentes: cálculo de precio de reserva `r(s,q,t)`, spread óptimo bid/ask e intensidad de llegada exponencial `λ(δ)=Ae^{-kδ}`; un simulador Monte Carlo que compara el sesgo de cotización Avellaneda-Stoikov frente a un quoting simétrico ingenuo; y una batería de verificación de monotonicidad analítica y reducción de varianza del riesgo de inventario, más un `MANIFEST.json` con hashes SHA-256 y tamaños de todos los ficheros.

Es relevante para desarrolladores e investigadores de finanzas cuantitativas que quieran una implementación de referencia reproducible y auditable (verificable por hashes) de la estrategia de quoting con riesgo de inventario, sin dependencias pesadas más allá de NumPy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; librería Python/NumPy de investigación) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (no hay pesos; el repositorio contiene código `.py`, `MANIFEST.json` y benchmarks) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento supervisado. El repositorio implementa una formulación matemática en NumPy del modelo de market making Avellaneda-Stoikov: precio de reserva `r(s,q,t)`, cotización óptima bid/ask derivada de la función de utilidad exponencial y del riesgo de inventario `q`, y una intensidad de llegada de órdenes exponencial `λ(δ)=Ae^{-kδ}` parametrizada por amplitud `A` y decaimiento `k`.

Sobre esa base, `src/mm_simulator.py` ejecuta una simulación Monte Carlo que compara la estrategia con skewing de inventario frente a un quoting simétrico ingenuo, mientras que `benchmarks/eval_avellaneda_stoikov.py` verifica propiedades analíticas de monotonicidad y cuantifica la reducción de varianza del riesgo de inventario. La integridad de los ficheros se documenta mediante hashes SHA-256 y tamaños en bytes en `MANIFEST.json`.

## Capacidades

- Cálculo del precio de reserva `r(s,q,t)` como función del precio medio, el inventario y el tiempo.
- Cálculo del spread óptimo bid/ask a partir de la intensidad de llegada exponencial `λ(δ)=Ae^{-kδ}`.
- Simulación Monte Carlo de market making con comparativa entre skewing Avellaneda-Stoikov y quoting simétrico.
- Verificación de monotonicidad analítica de las cotizaciones.
- Medición de la reducción de varianza del riesgo de inventario frente a la alternativa ingenua.
- Verificación de integridad del repositorio mediante `MANIFEST.json` (SHA-256 y tamaños).
- No dispone de: generación de texto, razonamiento, código generativo, visión, audio, tool calling ni capacidades de agente (no aplica a este artefacto).

## Casos de uso

- Investigación y docencia en market making: sirve como implementación de referencia para ilustrar cómo el parámetro de aversión al riesgo modifica el precio de reserva y el spread; adecuado porque expone explícitamente las fórmulas `r(s,q,t)` y `λ(δ)`.
- Evaluación de estrategias de quoting antes de pasar a producción: el simulador Monte Carlo permite comparar el skewing de inventario con un quoting simétrico bajo las mismas condiciones de llegada de órdenes.
- Auditoría y reproducibilidad de resultados: el `MANIFEST.json` con hashes SHA-256 permite verificar que los ficheros usados en un experimento no han sido alterados, útil en entornos de cumplimiento.
- Validación de implementaciones propias: la batería de monotonicidad analítica y de reducción de varianza del inventario puede reutilizarse como tests de regresión si se portan las fórmulas a otro lenguaje o framework.
- Diseño de experimentos de sensibilidad: al ser código NumPy puro y ligero, se puede barrer `A`, `k` y el parámetro de riesgo en lotes sin dependencias de GPU ni de frameworks de deep learning.
- Formación de equipos de trading cuantitativo: permite mostrar de forma cuantitativa por qué el quoting simétrico acumula inventario no deseado frente a la formulación con precio de reserva dependiente de `q`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe un script de verificación (`benchmarks/eval_avellaneda_stoikov.py`) para monotonicidad y reducción de varianza, pero no incluye cifras numéricas de resultados.

## Requisitos de hardware

- VRAM para inferencia: no aplica; no hay pesos ni inferencia de red neuronal.
- GPU recomendadas: no aplica; el repositorio se declara "pure-NumPy", por lo que puede ejecutarse en CPU.
- Cabe en consumer GPU: no aplica (no requiere GPU).
- Opciones de despliegue: ejecución directa de los scripts Python (`src/as_quotes.py`, `src/mm_simulator.py`, `benchmarks/eval_avellaneda_stoikov.py`) con NumPy; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables.
- Latencia y throughput estimados: no disponibles; dependen del número de trayectorias Monte Carlo y de los parámetros de simulación, que no se detallan.

## Comparativa con modelos similares

No se dispone de información sobre repositorios comparables en la información proporcionada, por lo que la comparativa no está disponible. Como referencia conceptual, la formulación Avellaneda-Stoikov se publica habitualmente en librerías de investigación de market making, pero no se aportan en esta ficha datos verificables de alternativas concretas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no realiza generación de texto, razonamiento ni ninguna tarea asociada a un LLM.
- La model card advierte de que se trata de una librería de investigación; no se documenta que haya sido validada en producción ni con datos de mercado reales (solo se menciona simulación Monte Carlo).
- El resultado depende críticamente de los parámetros `A` y `k` de la intensidad de llegada y del parámetro de aversión al riesgo; no se documentan valores calibrados.
- No se especifican los supuestos del simulador (proceso de precio del activo, horizonte temporal, tamaño de las trayectorias), lo que limita la interpretación de los resultados de reducción de varianza.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia externa de uso ni de revisión por la comunidad.
- Idiomas no declarados; el contenido está en inglés.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía; el código se distribuye "tal cual", sin garantía de idoneidad para decisiones de inversión.
- Riesgo de alucinación: no aplica como tal, pero cualquier uso de los resultados en una estrategia real requiere validación independiente y gestión de riesgo propia.

## Enlaces

- Hugging Face: https://huggingface.co/At1uri/quant-avellaneda-stoikov-vault
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
