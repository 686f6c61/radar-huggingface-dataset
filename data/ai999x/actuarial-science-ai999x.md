# AI999X/actuarial-science-ai999x

## Resumen
Actuarial Science and Insurance (actuarial-science-ai999x) es una librería de software especializada para resolver problemas de las ciencias actuariales y los seguros, publicada por AI999X y disponible en Hugging Face. Cubre 93 cálculos en 15 temas, incluyendo tablas de mortalidad, seguros de vida y rentas, primas netas y brutas, reservas y ecuación de Thiele, teoría de intereses, modelos de pérdidas con deducibles y límites, recursión de Panjer, VaR y TVaR, credibilidad y reservas de siniestros (chain-ladder, Bornhuetter-Ferguson, Cape Cod, Mack).

La librería prioriza la fiabilidad: cada cálculo incluye su fórmula, sus pasos y sus unidades, y devuelve una razón en texto en lugar de un número cuando falta una entrada o está fuera de rango. Todo funciona en local, sin conexión, mediante un único motor compilado que se ofrece como aplicación de escritorio (Windows y Linux), línea de comandos, interfaz web y paquete de Python.

Es relevante ahora porque el patrón actual de uso de modelos generativos para resolver problemas de matemática actuarial produce errores difíciles de detectar; esta librería ofrece un camino determinista y verificable para obtener respuestas reproducibles sin depender de un LLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible. La información describe un "motor compilado" (Rust y Python) y no un modelo de red neuronal con pesos |
| Parámetros totales | No disponible. El tamaño del repositorio es 0.1 GB, lo que incluye artefactos de distribución, no pesos de un modelo de lenguaje |
| Parámetros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (no aplica: no hay pesos cuantizables) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (no hay pesos publicados). La distribución se hace como aplicaciones compiladas (ZIP/TAR.GZ) y paquete Python (`pip install actuarial-science-ai999x`) |

## Arquitectura y entrenamiento
La información disponible no describe un modelo de aprendizaje automático, sino un motor de cálculo compilado que implementa 93 cálculos actuariales organizados en 15 temas. El motor ofrece cuatro vías de uso: aplicación de escritorio para Windows y Linux, línea de comandos (`actuarial-science`), interfaz web y librería de Python. En Windows y Linux x86-64, `pip` instala la misma versión compilada; en macOS y ARM instala una versión en Python puro que devuelve las mismas respuestas.

Cada cálculo devuelve su fórmula, sus pasos de resolución y sus unidades, y devuelve un mensaje explicativo en lugar de un número cuando una entrada falta o está fuera de rango. Los benchmarks declarados indican consistencia de resultados entre plataformas y versiones de Python.

## Capacidades
- Cálculos de vida: tablas de mortalidad, supervivencia, probabilidades de fallecimiento a partir de la tasa central de mortalidad.
- Seguros de vida y rentas: primas netas anuales de seguros de vida entera, rentas parciales, diferidas y bajo hipótesis de UDD.
- Primas: cálculo de primas netas y brutas.
- Reservas: reservas y ecuación de Thiele.
- Teoría de intereses: valores presentes y acumulados de anualidades ciertas.
- Modelos de pérdidas: deducibles ordinarios con pérdidas de Pareto; aplicación de límites y deducibles.
- Recursión de Panjer para distribuciones compuestas.
- Riesgo: cálculo de VaR y TVaR.
- Credibilidad: prima de credibilidad de Bühlmann con parámetros estructurales conocidos.
- Reservas de siniestros: chain-ladder, ultimate losses y reservas; Bornhuetter-Ferguson, Cape Cod y Mack.
- Respuestas con fórmula, pasos y unidades.
- Detección de entradas faltantes o fuera de rango con razonamiento textual.
- Ejecución completamente offline.
- Uso como aplicación de escritorio, CLI, navegador y Python.

## Casos de uso
- Resolución de ejercicios para estudiantes y profesionales de la profesión actuarial: la librería muestra fórmula, pasos y unidades en cada cálculo, lo que permite seguir el desarrollo y verificar manualmente el resultado en un problema de prima neta de vida entera o de reserva por chain-ladder.
- Automatización de cálculos repetitivos en una aseguradora: mediante el paquete Python se pueden integrar los cálculos de primas netas, reservas o VaR y TVaR en scripts de producción sin depender de servicios externos ni de conexión a internet.
- Auditoría y validación de modelos actuariales: la salida determinista y el registro de pasos permiten reproducir cada valor y compararlo con implementaciones propias.
- Formación en línea sin conectividad: la aplicación de escritorio y la CLI funcionan offline, lo que es útil en aulas o entornos con restricciones de red.
- Gestión de carteras de siniestros: el cálculo de reservas mediante chain-ladder, Bornhuetter-Ferguson y Cape Cod permite obtener reservas y valores finales a partir de datos de desarrollo.
- Evaluación de riesgos con colas pesadas: los cálculos de pérdidas con Pareto y recursión de Panjer, junto con VaR y TVaR, son adecuados para cuantificar exposición a siniestros extremos.
- Integración en herramientas internas: la vía de línea de comandos y el paquete Python permiten añadir el motor a flujos existentes de cálculo y generación de informes.

## Benchmarks y rendimiento

Los datos declarados por el autor en el `model-index` son los siguientes:

| Tarea | Conjunto de evaluación | Métrica | Valor | Verificado |
|---|---|---|---|---|
| Question answering (actuarial science and insurance) | Golden answers: 586 preguntas documentadas en Windows y Linux, Python 3.10-3.14 | Accuracy | 1.0 | No |

El valor se presenta en la model card como "identical on every platform". No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware
- No hay pesos que cagar; no se requiere GPU ni VRAM. El motor es un componente compilado que se ejecuta en CPU.
- Compatible con Windows y Linux x86-64; en macOS y ARM se distribuye una implementación en Python puro con las mismas respuestas.
- El paquete Python requiere Python 3.10 o superior.
- Opciones de despliegue: aplicación de escritorio (Windows y Linux), CLI `actuarial-science`, uso en navegador desde la página del modelo, y `pip install actuarial-science-ai999x`.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Herramienta | Naturaleza | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|
| actuarial-science-ai999x | Librería/motor de cálculo actuarial offline | 93 cálculos en 15 temas actuariales | Apache 2.0 | Hugging Face, GitHub, pip |
| Librerías matemáticas generales (por ejemplo, NumPy/SciPy) | Cálculo numérico general | No implementan fórmulas actuariales específicas | BSD | Ecosistema Python |
| LLM generales (no disponibles en esta información) | Modelos de lenguaje | Pueden responder preguntas actuariales, pero sin garantía de exactitud | Variable | Disponible en línea |

Nota: no se dispone en la información proporcionada de modelos comparables del mismo tipo ni de sus cifras; la tabla refleja únicamente categorías de alternativas.

## Limitaciones y advertencias
- La librería cubre un conjunto cerrado de 93 cálculos; no es un modelo de lenguaje que pueda interpretar enunciados arbitrarios ni razonar en texto libre.
- Las respuestas dependen de que las entradas estén dentro de rango; cuando no lo están, devuelve una razón explicativa en lugar de un resultado.
- El alcance lingüístico declarado es inglés; no se indica soporte de otros idiomas.
- El valor de exactitud de 1.0 proviene del conjunto de evaluación "Golden answers" del propio autor y figura como no verificado; no debe tomarse como una validación independiente.
- Aunque la licencia Apache 2.0 permite uso comercial, no se proporciona documentación sobre el soporte, frecuencia de actualizaciones ni garantía de corrección de los cálculos; conviene validar con casos propios antes de usar en producción.
- No hay pesos ni arquitectura de red neuronal, por lo que no debe evaluarse como un modelo generativo. El tamaño del repositorio (0.1 GB) no corresponde a un modelo grande de parámetros.

## Enlaces
- Hugging Face: https://huggingface.co/AI999X/actuarial-science-ai999x
- Página del modelo y demostración: https://www.ai999x.com/models/actuarial-science-ai999x/
- Aplicación de escritorio Windows: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-actuarial-science-1.6.8-windows-x86_64.zip
- Aplicación de escritorio Linux: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-actuarial-science-1.6.8-linux-x86_64.tar.gz
- CLI Windows: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-cli-1.6.8-windows-x86_64.zip
- CLI Linux: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-cli-1.6.8-linux-x86_64.tar.gz
- Vídeo de demostración: https://www.ai999x.com/?ax_shot=actuarial-science-ai999x/clip.mp4
