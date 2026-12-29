# At1uri/rough-vol-calibration-engine

## Resumen

`rough-vol-calibration-engine` es un modelo de regresión tabular desarrollado por el usuario At1uri que invierte la estructura temporal del skew de volatilidad implícita ATM y la curvatura del smile de opciones directamente en los tres parámetros del modelo rough Bergomi: `hurst_H`, `eta_vol_of_vol` y `rho_spot_vol`. El problema que resuelve es el de la calibración inversa de modelos de volatilidad rough, tradicionalmente costosa en cómputo cuando se aborda mediante optimización numérica iterativa sobre superficies de volatilidad implícita.

Técnicamente es un MLP residual con compuerta (`gated_residual_mlp`) de dimensión de entrada 9, dimensión oculta 64 y dimensión de salida 3, con conexión skip lineal y compuerta residual sigmoide. Sus pesos completos suman 5.689 parámetros, por lo que el artefacto es extremadamente ligero y se distribuye en formato `safetensors` con implementación en NumPy puro.

Es relevante ahora porque propone sustituir la calibración iterativa por una inferencia directa en un único paso, con métricas declaradas por el autor de correlación fuera de muestra muy alta (Pearson IC medio de 0,9997) sobre un conjunto de 2.000 muestras. Su uso está orientado a mesas de derivados e investigación cuantitativa institucional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gated_residual_mlp` (MLP residual con compuerta sigmoide y skip lineal) |
| Parametros totales | 5.689 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) con `config.json`, `rough_vol_model.py` e `inference.py` |

Dimensiones declaradas por el autor: `input_dim=9`, `hidden_dim=64`, `output_dim=3`. Restricciones de dominio de salida: `hurst_H ∈ [0.02, 0.495]`, `eta ∈ [0.20, 4.00]`, `rho ∈ [-0.99, -0.05]`.

## Arquitectura y entrenamiento

La arquitectura es un perceptrón multicapa residual con compuerta: una rama principal transforma las 9 características de entrada a través de una capa oculta de 64 unidades, y una conexión skip lineal se combina con la salida mediante una compuerta sigmoide que modula la contribución del residuo. La salida tiene 3 unidades correspondientes a los parámetros del rough Bergomi, con restricciones de dominio explícitas que acotan el espacio de soluciones físicamente admisibles.

El autor no documenta el número de tokens ni la composición del dataset de entrenamiento, ni si se empleó RLHF o DPO (no aplica en un modelo tabular de regresión). Los datos de entrenamiento y evaluación proceden del dataset `At1uri/rough-vol-calibration-benchmarks`, con un conjunto de evaluación fuera de muestra de `n = 2.000` y un mejor MSE de validación normalizado de 0,000666 en la época 240. No se detalla la estrategia de generación sintética de superficies de volatilidad ni el esquema de aumentación.

## Capacidades

- Regresión tabular multi-salida: estima simultáneamente `hurst_H`, `eta_vol_of_vol` y `rho_spot_vol` a partir de 9 características derivadas del skew ATM y la curvatura del smile.
- Inversión directa de superficies de volatilidad implícita en parámetros de rough Bergomi, sin optimización iterativa.
- Detección de régimen ultra-rough (`H < 0.18`) con exactitud declarada del 100 %.
- Restricción automática de salidas al dominio físico admisible del modelo rough Bergomi.
- Inferencia en NumPy puro, sin dependencias de frameworks de deep learning pesados.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo numérico especializado, no un modelo de lenguaje.

## Casos de uso

- Calibración en tiempo real de superficies de volatilidad en mesa de derivados: el modelo invierte el skew ATM y la curvatura del smile en menos de un milisegundo por observación, lo que permite recalibrar parámetros de rough Bergomi en cada tick sin resolver el problema de optimización no lineal.
- Detección de regímenes de volatilidad ultra-rough: con una exactitud declarada del 100 % para `H < 0.18`, se puede usar como filtro previo en estrategias de trading de volatilidad que cambian de comportamiento según el régimen de rugosidad.
- Generación de parámetros iniciales para calibradores numéricos: las predicciones del modelo sirven como punto de partida para optimizadores como Levenberg-Marquardt o differential evolution, reduciendo el número de iteraciones necesarias.
- Valoración de opciones exóticas y productos de volatilidad: obtener parámetros rough Bergomi calibrados rápidamente permite alimentar motores de pricing Monte Carlo o de expansión asintótica en producción.
- Investigación en modelos de volatilidad rough: el modelo y su dataset de benchmarks permiten reproducir y comparar metodologías de calibración inversa entre grupos de investigación.
- Construcción de superficies de volatilidad sintéticas: dado un conjunto de parámetros rough Bergomi, el modelo inverso permite validar simuladores forward y detectar inconsistencias en la generación de smiles.
- Control de riesgos de mesa: monitorizar desviaciones entre los parámetros calibrados por el modelo y los obtenidos por métodos tradicionales para detectar anomalías en los datos de mercado.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el dataset `At1uri/rough-vol-calibration-benchmarks` (conjunto fuera de muestra de 2.000 muestras). Ninguno de los resultados está verificado de forma independiente (`verified: false`).

| Parametro / Metrica | OOS Pearson IC | OOS MAE |
|---|---:|---:|
| `hurst_H` | 0,9999 | 0,00142 |
| `eta_vol_of_vol` | 0,9999 | 0,00965 |
| `rho_spot_vol` | 0,9993 | 0,00481 |
| **Media OOS Pearson IC** | **0,9997** | — |
| **Deteccion de regimen ultra-rough (`H < 0.18`)** | **100,00 %** | — |
| **Mejor MSE de validacion (normalizado, epoca 240)** | 0,000666 | — |

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos (5.689 parámetros en precisión completa); el consumo real depende del framework de ejecución y del tamaño del lote.
- GPU recomendadas: no requiere GPU; funciona en CPU con NumPy puro. Cualquier GPU consumer (RTX 3060, RTX 4090) es sobrada si se desea ejecución en GPU vía PyTorch o JAX.
- Cabe en cualquier consumer GPU, e incluso en Raspberry Pi o entornos sin acelerador.
- Opciones de despliegue: inferencia directa en Python con NumPy (`inference.py` proporcionado por el autor); exportación a otros formatos no disponible.
- Latencia y throughput: no se publican mediciones. Por el tamaño del modelo, la latencia esperada es de microsegundos a milisegundos por muestra en CPU convencional, aunque no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque de calibracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `rough-vol-calibration-engine` | Gated residual MLP | 5.689 | No aplica (tabular) | Inversion directa aprendida | MIT | Hugging Face |
| Calibracion numerica tradicional (Levenberg-Marquardt, differential evolution) | Optimizacion iterativa | No aplica | No aplica | Minimizacion de error sobre superficie IV | No aplica | Implementaciones abiertas multiples |
| Redes neuronales de calibracion de Heston/rough Heston (literatura) | MLP / CNN sobre superficies | No disponible | No aplica | Inversion aprendida | Variable segun trabajo | Publicaciones academicas |
| Simuladores forward rough Bergomi | Monte Carlo / expansion asintotica | No aplica | No aplica | Forward (parametros a superficie) | Variable | Implementaciones abiertas |

No se han identificado modelos comparables publicados en Hugging Face que aborden exactamente la misma tarea de inversion de superficies IV en parametros rough Bergomi. Los datos de la literatura academica sobre calibracion neuronal de modelos de volatilidad no estan disponibles en la informacion proporcionada para establecer una comparacion numerica rigurosa.

## Limitaciones y advertencias

- Las métricas declaradas (Pearson IC de 0,9997, MAE de 0,00142 para `hurst_H`) son autoinformadas por el autor y no han sido verificadas de forma independiente (`verified: false`). Valores tan proximos a 1 sugieren un conjunto de evaluacion generado sinteticamente con distribuciones similares a las de entrenamiento; la generalizacion a superficies de volatilidad reales de mercado no esta establecida.
- El modelo solo acepta 9 características de entrada; cualquier extensión de la representación (por ejemplo, incluir información de plazo adicional o de opciones no ATM) requeriria reentrenamiento.
- Las salidas estan restringidas a un dominio predefinido (`H ∈ [0.02, 0.495]`, `eta ∈ [0.20, 4.00]`, `rho ∈ [-0.99, -0.05]`). Parametros fuera de esos rangos no estan cubiertos.
- No hay modelo de lenguaje subyacente, por lo que no existe capacidad de explicacion, razonamiento textual ni trazabilidad de la prediccion.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre la idoneidad para decisiones de inversion; el uso en produccion financiera requiere validacion propia frente a calibradores numericos estandar y contra datos de mercado reales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopcion ni de evaluacion por terceros.
- La version de NumPy y las dependencias exactas para ejecutar `inference.py` no estan documentadas mas alla del requisito de NumPy puro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/At1uri/rough-vol-calibration-engine
- Dataset de benchmarks: https://huggingface.co/datasets/At1uri/rough-vol-calibration-benchmarks
- Studio interactivo: https://huggingface.co/spaces/At1uri/rough-volatility-skew-studio
- Repositorio de investigacion: https://huggingface.co/At1uri/quant-rough-volatility-vault
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
