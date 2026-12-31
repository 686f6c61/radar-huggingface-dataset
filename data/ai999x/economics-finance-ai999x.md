# AI999X/economics-finance-ai999x

## Resumen

Economics and Finance (economics-finance-ai999x) es un motor de cálculo y resolución de problemas de economía y finanzas desarrollado por AI999X y distribuido a través de Hugging Face. No es un modelo de lenguaje generativo en sentido estricto: la model card lo describe como un "motor compilado" que resuelve 105 cálculos agrupados en 15 temáticas (valor del dinero en el tiempo, préstamos y anualidades, bonos, acciones y opciones, teoría de carteras, medidas de riesgo, matemática actuarial, microeconomía, macroeconomía y econometría), mostrando en cada caso la fórmula, los pasos y las unidades.

Su propuesta diferencial es la ausencia de alucinación: cuando falta un dato de entrada o está fuera de rango, el sistema devuelve una explicación en lenguaje natural en lugar de un número inventado. Todo el procesamiento ocurre en local, sin conexión, y se ofrece en cuatro formatos: aplicación de escritorio (Windows y Linux), línea de comandos, navegador y paquete de Python 3.10+.

El repositorio ocupa 0,1 GB y la librería declarada es `economics-finance-ai999x`, con licencia Apache 2.0 y soporte únicamente para inglés. El campo `inference: false` de la model card indica que no está pensado para inferencia mediante la infraestructura estándar de Hugging Face, sino para ejecutarse localmente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de cálculo compilado (no es un transformer; la model card lo describe como "one compiled engine") |
| Parametros totales | No disponible (el autor no declara número de parámetros; el recuento de la librería figura como no verificado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no hay pesos cuantizados; es un motor determinista) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible como pesos de red neuronal; se distribuye como binario compilado (ZIP/TAR.GZ para escritorio y CLI) y paquete pip (`economics-finance-ai999x`) |

## Arquitectura y entrenamiento

La model card no describe una arquitectura de red neuronal ni un proceso de entrenamiento con tokens, RLHF o DPO. El sistema se presenta como "one compiled engine" con implementación en Rust (etiqueta `rust` del repositorio) y cuatro interfaces: aplicación de escritorio para Windows y Linux, CLI `economics-finance`, versión web y paquete de Python. En Windows y Linux x86-64, `pip` instala el mismo motor compilado; en macOS y ARM instala una versión en Python puro que produce las mismas respuestas.

El catálogo cubre 105 cálculos en 15 temáticas. Cada cálculo incluye fórmula, pasos intermedios y unidades, y el sistema devuelve una razón explícita cuando una entrada falta o está fuera de rango, lo que respalda la etiqueta `zero-hallucination`. La evaluación declarada por el autor se realizó sobre 453 preguntas documentadas con respuestas "golden", en Windows y Linux con Python 3.10 a 3.14.

## Capacidades

- Resolución de 105 cálculos de economía y finanzas en 15 temáticas: valor del dinero en el tiempo, préstamos y anualidades, bonos, acciones y opciones, teoría de carteras, medidas de riesgo (incluido value-at-risk), matemática actuarial, microeconomía, macroeconomía y econometría.
- Cálculos concretos citados en la model card: pago de préstamo amortizable, tasa interna de retorno (IRR), precios de opciones Black-Scholes, precio de bono a partir de su rendimiento, equilibrio de mercado y excedente con curvas lineales, variaciones de coste estándar (precio y cantidad de materiales, tasa y eficiencia de mano de obra), seguro de dotación y cargo financiero de tarjeta de crédito por saldo diario medio.
- Soluciones paso a paso con fórmula, pasos intermedios y unidades.
- Gestión explícita de entradas ausentes o fuera de rango: devuelve una explicación en lugar de un valor numérico.
- Ejecución completamente offline en local.
- Cuatro interfaces: aplicación de escritorio (Windows, Linux), CLI, navegador y librería de Python.
- Generación de escenas y gráficos a partir del resultado calculado en la aplicación de escritorio.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento generativo; el pipeline declarado es `question-answering` sobre el dominio económico-financiero.

## Casos de uso

- Docencia universitaria de finanzas: el motor resuelve ejercicios de valor actual neto, IRR, anualidades y bonos mostrando fórmula y pasos, lo que permite al estudiante verificar el procedimiento además del resultado.
- Cálculo de cuotas de préstamos hipotecarios y personales: la función de préstamo amortizable devuelve la cuota, los intereses y el desglose por periodo, útil en herramientas internas de entidades financieras o asesorías.
- Valoración de opciones con Black-Scholes en mesas de análisis: al ejecutarse en local y ser determinista, encaja en entornos donde no se permite enviar datos a servicios en la nube.
- Cálculo de medidas de riesgo y VaR en informes de cartera: el motor cubre teoría de carteras y medidas de riesgo, y puede invocarse desde Python para integrarse en scripts de reporting.
- Modelización actuarial: los cálculos de seguros de dotación y matemática actuarial permiten construir calculadoras de primas y reservas sin dependencias externas.
- Análisis de equilibrio de mercado en microeconomía: el cálculo de equilibrio y excedente con curvas lineales sirve para materiales didácticos y simuladores interactivos en el navegador.
- Automatización de varianzas de coste estándar en contabilidad de gestión: el CLI permite procesar lotes de datos de materiales y mano de obra desde scripts.
- Evaluación de cargos financieros de tarjetas de crédito por saldo diario medio: útil en herramientas de educación financiera para consumidores.

## Benchmarks y rendimiento

Los únicos datos disponibles son los declarados por el autor en el `model-index` de la model card:

| Tarea | Dataset | Métrica | Valor | Verificado |
|---|---|---|---|---|
| Question answering en economía y finanzas | Golden answers (453 preguntas documentadas, Windows y Linux, Python 3.10-3.14) | Accuracy | 1,0 ("identical on every platform") | No (`verified: false`) |

No se han publicado resultados de benchmarks en la información disponible más allá de esta evaluación propia del autor sobre su propio conjunto de preguntas golden.

## Requisitos de hardware

- No aplica VRAM: el sistema no es un modelo de red neuronal con pesos, sino un motor compilado. El repositorio ocupa 0,1 GB.
- CPU: cualquier x86-64 en Windows o Linux ejecuta el binario compilado; en macOS y ARM se instala la versión en Python puro.
- GPU: no requiere GPU; el cálculo es determinista y se ejecuta en CPU.
- Memoria: no se publican requisitos mínimos de RAM en la model card.
- Opciones de despliegue: aplicación de escritorio (ZIP para Windows, TAR.GZ para Linux), CLI `economics-finance`, navegador en la página del modelo y paquete pip `economics-finance-ai999x` para Python 3.10+.
- Servidores de inferencia como vLLM, llama.cpp, Ollama o TGI no son aplicables, ya que no existen pesos en formatos safetensors o GGUF. El campo `inference: false` confirma que no está diseñado para la infraestructura de inferencia estándar de Hugging Face.
- Latencia y throughput: no disponibles. Al ser cálculos deterministas en CPU, no se publican métricas de rendimiento.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| economics-finance-ai999x (AI999X) | Motor de cálculo compilado (Rust / Python) | No disponible | No aplica | Accuracy 1,0 declarada por el autor sobre 453 preguntas golden (no verificada) | Apache 2.0 | Hugging Face, GitHub, web y pip |
| Wolfram Alpha / Wolfram Language | Motor simbólico de propósito general | No aplica | No aplica | No disponible | Propietaria | Servicio y licencia comercial |
| SymPy | Librería de matemáticas simbólicas en Python | No aplica | No aplica | No disponible | BSD | PyPI |
| Modelos LLM de finanzas (por ejemplo, variantes fine-tuneadas de 7B) | Transformer generativo | Miles de millones | Miles de tokens | No disponible | Variable | Hugging Face |

La comparativa con LLM financieros no es directa: un LLM generativo puede conversar y generalizar, pero tiende a alucinar en cálculos numéricos, mientras que este motor prioriza exactitud determinista sobre 105 cálculos acotados. Frente a SymPy o Wolfram, la diferencia es la especialización en temáticas económico-actuariales con fórmulas, pasos y unidades ya integradas, a cambio de un alcance más limitado y sin lenguaje natural libre.

## Limitaciones y advertencias

- Alcance cerrado: solo cubre 105 cálculos en 15 temáticas; no responde preguntas abiertas fuera de ese catálogo.
- Idioma: únicamente inglés; no hay soporte multilingüe declarado.
- La métrica de accuracy 1,0 está declarada por el autor sobre su propio conjunto de 453 preguntas golden y figura como no verificada en el `model-index`.
- No es un modelo generativo: no mantiene conversaciones multi-turno ni tiene ventana de contexto definida.
- No dispone de tool calling, agentes, visión ni audio.
- La model card no detalla sesgos, tasas de alucinación ni limitaciones de precisión numérica en entradas extremas más allá de la gestión de valores fuera de rango.
- En macOS y ARM la instalación usa una versión en Python puro; el autor afirma que produce las mismas respuestas, pero no se documentan diferencias de rendimiento.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y aviso de cambios; no se declaran restricciones adicionales.
- En producción conviene validar la evaluación golden de forma independiente, dado que no hay verificación externa de los resultados declarados.

## Enlaces

- Hugging Face: https://huggingface.co/AI999X/economics-finance-ai999x
- Página del modelo y demo en navegador: https://www.ai999x.com/models/economics-finance-ai999x/
- Capacidades del modelo: https://www.ai999x.com/models/economics-finance-ai999x/#capabilities
- Aplicación de escritorio Windows: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-economics-finance-1.6.8-windows-x86_64.zip
- Aplicación de escritorio Linux: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-economics-finance-1.6.8-linux-x86_64.tar.gz
- CLI Windows: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-cli-1.6.8-windows-x86_64.zip
- CLI Linux: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-cli-1.6.8-linux-x86_64.tar.gz
- Repositorio de escritorio: https://github.com/AI999X/ai999x-desktop
- Vídeo de demostración: https://www.ai999x.com/?ax_shot=economics-finance-ai999x/clip.mp4
