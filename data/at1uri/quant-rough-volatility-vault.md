# At1uri/quant-rough-volatility-vault

## Resumen

At1uri/quant-rough-volatility-vault no es un modelo de lenguaje ni una red neuronal entrenada, sino una libreria de investigacion en Python (NumPy puro) publicada en Hugging Face bajo el identificador `At1uri/quant-rough-volatility-vault`. Su proposito es cubrir el "Domain #47: Rough Volatility & rBergomi Implied-Volatility Skew Calibration", es decir, la generacion de trayectorias de volatilidad fraccional rugosa mediante kernels de Volterra y la calibracion de la sonrisa/sesgo de volatilidad implicita en el modelo rBergomi.

El repositorio incluye modulos concretos: `src/rough_fbm.py` para generar trayectorias de fBm rugoso con kernel de Volterra, `src/rbergomi_skew.py` para calcular la curva asintotica de sesgo ATM con ley de potencias psi(tau) y estimar el parametro de Hurst por regresion log-log, y `benchmarks/eval_rough_vol.py` con una suite de verificacion analitica y de simulacion. Ademas, `MANIFEST.json` contiene checksums SHA-256 y tamanos en bytes de los ficheros verificados del vault.

El proyecto resulta relevante para investigadores cuantitativos que necesiten implementaciones reproducibles y ligeras de volatilidad rugosa sin dependencias pesadas, pero conviene subrayar que no se trata de un modelo de IA: no hay pesos, no hay parametros entrenados, no hay contexto ni capacidades linguisticas. Cualquier evaluacion debe hacerse en clave de libreria cientifica, no de modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (libreria numerica en NumPy puro; no es un modelo neuronal) |
| Parametros totales | No disponible (no existen parametros entrenados) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no hay pesos que cuantizar) |
| Idiomas soportados | No disponibles (no aplica a una libreria matematica) |
| Licencia | MIT |
| Formato de pesos | No disponible; el repositorio contiene scripts `.py` y un `MANIFEST.json` con checksums SHA-256 |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento. La "arquitectura" del proyecto es un conjunto de modulos Python que implementan matematicas de volatilidad rugosa: un generador de trayectorias de movimiento browniano fraccional rugoso basado en kernel de Volterra (`rough_fbm.py`) y un modulo de calibracion de sesgo ATM para el modelo rBergomi (`rbergomi_skew.py`), con estimacion del parametro de Hurst mediante regresion log-log sobre la curva psi(tau).

La suite `benchmarks/eval_rough_vol.py` realiza verificacion analitica de recuperacion del Hurst y simulaciones. No consta uso de RLHF, DPO, datasets de texto ni tecnicas de alineacion, porque el objeto no es un modelo generativo. Tampoco se documenta innovacion adicional mas alla de la implementacion de referencia en NumPy puro.

## Capacidades

- Generacion de trayectorias de volatilidad fraccional rugosa mediante kernel de Volterra (`rough_fbm.py`).
- Calculo de la curva asintotica de sesgo ATM psi(tau) con comportamiento de ley de potencias (`rbergomi_skew.py`).
- Estimacion del exponente de Hurst por regresion log-log.
- Verificacion analitica de recuperacion del Hurst y validacion por simulacion (`benchmarks/eval_rough_vol.py`).
- Integridad de ficheros mediante `MANIFEST.json` con checksums SHA-256 y tamanos en bytes.
- No soporta generacion de texto, codigo, razonamiento, vision, audio, tool calling ni agentes: no es un modelo de lenguaje.
- No consta soporte multilingue ni capacidades especiales tipo modo pensamiento.

## Casos de uso

- Investigacion academica en volatilidad rugosa: usar `rough_fbm.py` para generar trayectorias sinteticas de volatilidad y comparar propiedades estadisticas con series de volatilidad realizada de mercado.
- Calibracion de sesgo de volatilidad implicita: emplear `rbergomi_skew.py` para ajustar la curva asintotica psi(tau) a datos de opciones y estimar el parametro de Hurst de un subyacente.
- Validacion metodologica: ejecutar `benchmarks/eval_rough_vol.py` para comprobar la recuperacion del Hurst en entornos controlados antes de aplicar el metodo a datos reales.
- Docencia en finanzas cuantitativas: proyecto autocontenido en NumPy puro que ilustra la construccion de fBm rugoso via kernels de Volterra sin dependencias pesadas.
- Reproducibilidad de estudios: verificar integridad de scripts y datos mediante los checksums SHA-256 de `MANIFEST.json`.
- Prototipado de modelos de pricing de opciones: servir como bloque base para experimentar con dinamicas de volatilidad rugosa antes de portar la logica a un motor de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia a evaluacion es el propio script `benchmarks/eval_rough_vol.py`, descrito como suite de verificacion de recuperacion analitica del Hurst y simulacion, pero sin cifras publicadas.

## Requisitos de hardware

- No requiere GPU: la libreria esta implementada en NumPy puro y se ejecuta en CPU.
- VRAM estimada: no aplica (no hay inferencia de red neuronal).
- GPU recomendadas: no aplica; cualquier CPU con Python y NumPy suficiente.
- Cabe en cualquier equipo consumer o incluso en entornos ligeros, en funcion del numero y longitud de trayectorias simuladas.
- Opciones de despliegue: ejecucion directa con Python/NumPy; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del numero de trayectorias, pasos temporales y precision numerica elegidos por el usuario.

## Comparativa con modelos similares

| Proyecto | Tipo | Licencia | Disponibilidad | Comparativa |
|---|---|---|---|---|
| At1uri/quant-rough-volatility-vault | Libreria NumPy (rBergomi y rough volatility) | MIT | Hugging Face | Implementacion propia en NumPy puro con checksums SHA-256 |
| rough_bergomi (referencia publica del sector) | Implementacion Python de rBergomi | No disponible | Repositorios publicos | No disponible en la informacion proporcionada |
| Librerias de volatilidad estocastica (p. ej., QuantLib) | Suite cuantitativa amplia | No disponible | Repositorios publicos | No disponible en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa fiable; los proyectos alternativos citados se incluyen solo como referencia de categoria.

## Limitaciones y advertencias

- No es un modelo de IA: no tiene pesos, parametros entrenados, contexto ni capacidades linguisticas; no debe evaluarse como si lo fuera.
- No se han publicado benchmarks ni cifras de rendimiento; la validacion se limita al script incluido en el propio repositorio.
- No consta documentacion sobre precision numerica, convergencia del estimador de Hurst ni rangos validos de parametros.
- Ausencia de tests externos o revision por pares conocida en la informacion disponible.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de adopcion verificable.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero conviene revisar la ausencia de garantias implicitas habitual en MIT.
- Al tratarse de una libreria de investigacion, cualquier uso en produccion financiera requiere validacion independiente y auditoria de los metodos implementados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/At1uri/quant-rough-volatility-vault
