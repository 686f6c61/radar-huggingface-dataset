# maxgfr/s6-cast2-pico

## Resumen

s6-cast2-pico es un modelo de predicción de series temporales probabilística desarrollado por maxgfr dentro del proyecto skycmd, escrito íntegramente en Rust y publicado en formato GGUF con cuantización ternaria. Se trata de la segunda iteración de la línea s6-cast, un experimento de investigación que busca un predictor de series temporales extremadamente compacto: 377.568 parámetros y 148.512 bytes de peso. Dado un contexto de hasta 2.048 puntos pasados, devuelve nueve cuantiles (los deciles) para cada uno de los 64 pasos futuros, y horizontes mayores mediante roll-out iterativo.

La relevancia de esta ficha es doble. Por un lado, documenta un resultado negativo publicado de forma deliberada: el modelo no superó su puerta de validación pre-registrada (G1) frente a la referencia de FLAIR sin entrenamiento, y el autor lo publica como evidencia verificable, no como herramienta lista para producción. Por otro, sirve como caso de estudio metodológico sobre pre-registro, divulgación de sesgo de diseño y evaluación honesta en forecasting.

El modelo incorpora un front-end de periodicidad sobre el codificador de su predecesor (s6-cast-pico): un detector de periodos de cero parámetros al estilo de TinyCast, fases seno y coseno de hasta cuatro periodos detectados inyectadas en cada patch, y un borrador estacional en espacio de valores proyectado en cada consulta del decodificador. Está entrenado sobre el dataset skycmd-series y una muestra sintética fija.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de forecasting con front-end de periodicidad (detector de periodos de cero parámetros, fases seno/coseno, borrador estacional en espacio de valores); implementación en Rust |
| Parametros totales | 377.568 (el dato de safetensors de 106.272 no coincide con la model card; se documenta la discrepancia) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 puntos pasados de entrada; horizonte de predicción de 64 pasos, ampliable por roll-out |
| Tipos de cuantizacion | Ternaria (pesos de 2 bits con escala), empaquetada en 148.512 bytes; formato GGUF |
| Idiomas soportados | no disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Salida | 9 cuantiles (deciles) por paso futuro |
| Tamaño del repositorio | 0,0 GB (inferior a 1 MB) |

## Arquitectura y entrenamiento

La arquitectura parte del codificador de s6-cast-pico y añade un front-end de periodicidad. Sobre cada contexto se ejecuta un detector de periodos de cero parámetros (el de TinyCast), y las fases seno y coseno de hasta cuatro periodos detectados se incorporan a cada patch de entrada. Además, un borrador estacional en espacio de valores (el valor de un periodo anterior y la media de puntos pasados en la misma fase) se proyecta en cada consulta del decodificador. La salida es una distribución cuantílica de nueve deciles por paso, lo que permite predicción probabilística.

El entrenamiento se realizó sobre el dataset skycmd-series, con datos sintéticos de apoyo (skycmd-cast-synth) y series subhorarias USCRN de cinco minutos reconstruidas desde NOAA. La versión 2 añade datos en las bandas de frecuencia que evalúa GIFT-Eval y amplía el presupuesto de entrenamiento de 480 a 720 minutos de trabajo. No se documenta RLHF ni DPO (no aplica a forecasting). El diseño de v2 se derivó de un estudio de los errores de v1 ventana a ventana sobre las mismas 97 configuraciones de GIFT-Eval, lo que el autor declara explícitamente como contaminación parcial de diseño (aunque no de pesos: ninguna serie de GIFT-Eval se usa en entrenamiento). La pre-registración incluye tres enmiendas previas al entrenamiento.

## Capacidades

- Predicción probabilística de series temporales: nueve cuantiles (deciles) por cada paso futuro.
- Horizonte corto de 64 pasos con salida directa; horizontes mayores mediante roll-out iterativo con salida tras cada bucle.
- Detección automática de periodicidad en el contexto de entrada (hasta cuatro periodos) y uso de fases seno/coseno.
- Borrador estacional en espacio de valores para guiar la decodificación.
- Contexto de hasta 2.048 puntos pasados; las ventanas sin observación en ese rango se resuelven con el naive estacional.
- Inferencia en Rust y compilación a WebAssembly (WASM), lo que permite ejecución en navegador.
- No soporta tool calling, function calling, agentes, visión, audio ni capacidades multilingües: es un modelo numérico especializado, no un LLM de texto.

## Casos de uso

- Predicción de demanda energética a corto plazo: con 2.048 puntos de histórico (por ejemplo, lecturas de cinco minutos) el modelo devuelve deciles de consumo para las próximas 64 ventanas, útiles para dimensionar reservas con intervalos de incertidumbre.
- Monitorización de sensores industriales: al ser un modelo de 149 KB ejecutable en Rust/WASM, puede desplegarse en el borde (edge) o en el navegador de un operador para detectar desviaciones previstas sin infraestructura de GPU.
- Forecasting meteorológico de alta frecuencia: entrenado en parte con series USCRN de cinco minutos, es adecuado para predecir variables ambientales con estacionalidad diaria y semanal detectada automáticamente.
- Evaluación metodológica y reproducción de investigación: su valor principal es como artefacto verificable de un resultado negativo pre-registrado; sirve para auditar protocolos de evaluación en forecasting.
- Docencia y experimentación sobre cuantización ternaria: con 377.568 parámetros y pesos de 2 bits, es un banco de pruebas para estudiar el impacto de la cuantización extrema en modelos de series temporales.
- Línea base rápida en pipelines de MLOps: integrable como referencia ligera en un harness de evaluación (gluonts) para comparar modelos mayores antes de desplegarlos.
- Prototipado en WebAssembly: la demo en Hugging Face Spaces permite comparar sus predicciones con TinyCast y el naive estacional directamente en el navegador.

## Benchmarks y rendimiento

Evaluación sobre GIFT-Eval: 97 configuraciones, 371.330 ventanas, protocolo oficial (gluonts `evaluate_model`, 9 deciles). Cada métrica se divide por el naive estacional y se promedia geométricamente; menor es mejor. 2.017 ventanas en 12 configuraciones sin observación en los últimos 2.048 puntos se predicen con el naive estacional.

| Modelo | nGMASE | nWQL | nMSIS |
|---|---:|---:|---:|
| s6-cast2-pico, sin flip (modelo con puerta) | 0,8847 | 0,6190 | 0,6848 |
| s6-cast2-pico, con flip | 0,8692 | 0,6071 | 0,6735 |
| s6-cast-pico (v1), sin flip | 0,9471 | 0,6646 | 0,7190 |
| s6-cast-pico (v1), con flip | 0,9099 | 0,6417 | 0,6860 |
| Barra G1: FLAIR sin entrenamiento (paper TinyCast) | 0,838 | 0,587 | no disponible |
| TinyCast, port del proyecto, con flip | 0,7856 | 0,5570 | 0,5781 |
| TinyCast, port del proyecto, sin flip | 0,7918 | 0,5622 | 0,5865 |
| Naive estacional, harness del proyecto | 0,9999 | 0,8876 | 2,6778 |

Resultados por término (ratio MASE / WQL frente al naive estacional):

| Término | Configuraciones | v1 | v2 | Port de TinyCast |
|---|---:|---|---|---|
| Corto | 55 | 0,860 / 0,638 | 0,833 / 0,610 | no disponible |
| Medio | no disponible | 0,928 (MASE) | 0,928 (MASE) | no disponible |
| Largo | no disponible | 0,988 (MASE) | 0,988 (MASE) | no disponible |

Veredicto de la puerta pre-registrada: G1 falla en ambas métricas (nGMASE 0,8847 frente a ≤ 0,838; nWQL 0,6190 frente a ≤ 0,587), también con flip (0,8692 / 0,6071). G2 se cumple: el ratio MASE frente al naive estacional es inferior a 1,00 en cada término (corto 0,833, medio 0,928, largo 0,988). G3, sobre Chronos-ZS, se descartó antes del entrenamiento (enmienda 2) porque el harness no reproducía el TinyCast publicado; se reporta igualmente.

## Requisitos de hardware

- VRAM para inferencia: inferior a 1 MB de pesos; cabe holgadamente en cualquier GPU, CPU o incluso en memoria de un microcontrolador con suficiente RAM.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En GPU (A100, H100, RTX 4090) el cuello de botella sería el batching, no la memoria.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU, y en entornos WASM en navegador.
- Opciones de despliegue: binario Rust del repositorio skycmd, compilación a WebAssembly, y artefacto GGUF (la librería declarada es gguf); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que están orientados a LLM de texto.
- Latencia y throughput: no disponibles en la información proporcionada; el tamaño (149 KB) sugiere latencia de milisegundos, pero no se aporta medición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | nGMASE (GIFT-Eval) | nWQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| s6-cast2-pico | 377.568 | 2.048 / 64 (roll-out) | 0,8847 | 0,6190 | Apache 2.0 | Hugging Face + demo |
| s6-cast-pico (v1) | no disponible | 2.048 / 64 (roll-out) | 0,9471 | 0,6646 | Apache 2.0 | Hugging Face |
| Port de TinyCast (skycmd) | no disponible | no disponible | 0,7918 | 0,5622 | no disponible | Repositorio skycmd |
| FLAIR (sin entrenamiento, referencia) | no disponible | no disponible | 0,838 | 0,587 | no disponible | Paper TinyCast |
| Naive estacional | 0 | — | 0,9999 | 0,8876 | — | Línea base |

El port de TinyCast del propio proyecto supera a s6-cast2-pico en ambas métricas y es, según la pre-registración, el predictor que el proyecto ofrece. FLAIR, sin entrenamiento, también queda por delante del modelo en las dos métricas de la puerta G1.

## Limitaciones y advertencias

- Resultado negativo: el modelo falla su puerta pre-registrada G1 y el autor lo publica como resultado verificable, no como herramienta para uso en producción. La línea s6-cast se detiene aquí por decisión de su pre-registro.
- Contaminación parcial de diseño: v2 se diseñó tras leer los resultados de v1 sobre las mismas 97 configuraciones de GIFT-Eval, por lo que el benchmark es parcialmente in-sample para las decisiones de diseño (no para los pesos). El propio autor lo declara.
- Sesgo de dominio: entrenado con series USCRN de cinco minutos y datos sintéticos; el rendimiento fuera de esas bandas de frecuencia y dominios no está garantizado.
- Ventanas sin observación: 2.017 ventanas en 12 configuraciones se resuelven con el naive estacional, lo que limita la utilidad en series con huecos largos.
- Horizonte base corto (64 pasos); los horizontes largos dependen de roll-out iterativo y acumulan error.
- Sin capacidades de texto, tool calling, agentes, visión ni audio; no es un LLM.
- Discrepancia de parámetros: la model card declara 377.568 parámetros y el dato de safetensors 106.272; conviene verificar el artefacto antes de integrarlo.
- Licencia Apache 2.0 permite uso comercial, pero la advertencia del autor sobre el fallo de la puerta desaconseja su uso en producción sin evaluación propia.
- Idiomas no aplicables ni documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxgfr/s6-cast2-pico
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/maxgfr/s6-cast2-pico
- Repositorio de código (Rust): https://github.com/maxgfr/skycmd
- Especificación: https://github.com/maxgfr/skycmd/blob/main/docs/SPEC-S6-CAST.md
- Pre-registro: https://github.com/maxgfr/skycmd/blob/main/docs/s6-cast2-prereg.md
- Estudio de diseño: https://github.com/maxgfr/skycmd/blob/main/docs/s6-cast2-study.md
- Benchmarks: https://github.com/maxgfr/skycmd/blob/main/BENCH.md
- Veredicto de la puerta: https://github.com/maxgfr/skycmd/blob/main/runs/s6-cast2-pico/GATE.md
- Página de resultados: https://maxgfr.github.io/skycmd/results/#s6-cast2-pico-failed
- Informe técnico: https://maxgfr.github.io/skycmd/paper/
- Página de forecasting del proyecto: https://maxgfr.github.io/skycmd/forecast/
- Space general del proyecto: https://huggingface.co/spaces/maxgfr/skycmd
- Dataset de entrenamiento: https://huggingface.co/datasets/maxgfr/skycmd-series
- Muestra sintética: https://huggingface.co/datasets/maxgfr/skycmd-cast-synth
