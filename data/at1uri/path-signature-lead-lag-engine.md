# At1uri/path-signature-lead-lag-engine

## Resumen

`At1uri/path-signature-lead-lag-engine` es un modelo de regresion tabular desarrollado por el usuario At1uri que predice el retorno futuro (en puntos basicos) de un activo seguidor dentro de una relacion de lead-lag de microestructura de mercado. En lugar de una red neuronal sobre series temporales crudas, el modelo consume firmas de camino (path signatures) de nivel 1 y 2, junto con areas de Levy con signo calculadas mediante la identidad de Chen sobre trayectorias de precios multidireccionales.

Resuelve un problema concreto de finanzas cuantitativas: detectar de forma sistematica si el movimiento reciente de un activo lider va a ser replicado, en la siguiente marca de cotizacion, por un activo seguidor correlacionado. La representacion por firmas captura interacciones de orden superior (productos cruzados `sig_xy` y `sig_yx`, area firmada) que las correlaciones lineales no pueden expresar.

Es relevante porque demuestra que una arquitectura minima (MLP residual con estado oculto de 40 dimensiones y 2.417 parametros totales) acoplada a una buena representacion geometica del camino puede obtener resultados muy altos en la tarea declarada, con un tiempo de inferencia y unos requisitos de hardware triviales. El autor declara un coeficiente de informacion fuera de muestra de 0,9504 y una tasa de acierto direccional del 97,29 %. Se publica con licencia MIT, pesos en `safetensors` y un runtime autonomo de NumPy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `path_signature_lead_lag` (MLP residual con compuertas, `hidden_dim = 40`) sobre caracteristicas de firmas de camino de nivel 1 y 2 y areas de Levy |
| Parametros totales | 2.417 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica: modelo tabular no autoregresivo; la ventana de memoria depende de la longitud del camino sobre el que se calculan las firmas, no especificada |
| Tipos de cuantizacion | no disponible (pesos en precision nativa `float32` segun el ejemplo de inferencia) |
| Idiomas soportados | no disponible (modelo numerico, no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`model.safetensors`) + `config.json` + runtime NumPy (`signature_model.py`, `inference.py`) |

## Arquitectura y entrenamiento

El modelo no es un transformer ni un modelo de lenguaje. Se trata de un motor de regresion tabular que toma 8 caracteristicas por observacion: las firmas de primer nivel `sig_x` y `sig_y`, las firmas de segundo nivel `sig_xx`, `sig_yy`, `sig_xy` y `sig_yx`, el area de Levy con signo `levy_area_xy` y el ultimo impulso del lider `last_leader_impulse`. La salida es un unico escalar, `follower_next_return_bps`, que representa el retorno esperado del activo seguidor en la siguiente marca de cotizacion, expresado en puntos basicos.

Las firmas de camino se calculan mediante la identidad de Chen de forma exacta sobre caminos multidireccionales en flujo continuo, lo que permite actualizar las caracteristicas de manera incremental a medida que llegan nuevas observaciones de microestructura. El area de Levy firmada aporta informacion sobre la antisimetria del movimiento conjunto de ambos activos, que es precisamente la senal de lead-lag que se quiere explotar. La red que procesa estas caracteristicas es un MLP residual con compuertas y dimension oculta de 40 neuronas, con 2.417 parametros totales.

No se dispone de informacion sobre el numero de tokens o de muestras usado en el entrenamiento, ni sobre la composicion del conjunto de datos, ni sobre si se aplicaron tecnicas de ajuste como RLHF o DPO (no aplicables a un problema de regresion numerica de este tipo). El autor indica que el benchmark se evalua sobre 1.500 trayectorias de marcas fuera de muestra con umbral de entrada de 0,6 puntos basicos y coste de transaccion de 0,25 puntos basicos, pero no detalla el protocolo completo de entrenamiento.

## Capacidades

- Prediccion del retorno del siguiente tick del activo seguidor en puntos basicos a partir de la trayectoria reciente de un par lider-seguidor.
- Calculo y consumo de firmas de camino truncadas de nivel 1 y 2 mediante la identidad de Chen (exactas).
- Uso del area de Levy con signo para capturar interacciones antisimetricas entre dos series de precios.
- Integracion de un termino de impulso reciente del activo lider (`last_leader_impulse`).
- Regresion tabular en inferencia de baja latencia con NumPy puro.
- Compatibilidad con el formato `safetensors` para carga de pesos y con un `config.json` estandar.
- No dispone de generacion de texto, codigo, matematicas simbolicas, vision, audio ni tool calling.
- No dispone de modo de razonamiento explicito ni de etiquetas think.
- No dispone de capacidades multilingues.

## Casos de uso

- Senal de microestructura en estrategias de arbitraje estadistico entre pares lider-seguidor: el motor transforma la trayectoria reciente de ambas series en 8 caracteristicas firmadas y devuelve el retorno esperado del seguidor en puntos basicos, que puede usarse como senal de entrada si supera el umbral configurado (el autor emplea 0,6 puntos basicos).
- Generacion de alfa para carteras sistematicas de alta frecuencia: al calcular las firmas de forma incremental con la identidad de Chen, la actualizacion por tick es barata y el modelo cabe en cualquier CPU.
- Filtro direccional en ejecucion algorítmica: la tasa de acierto direccional declarada del 97,29 % permite usarlo como capa de veto o confirmacion antes de enviar ordenes de un activo seguidor.
- Deteccion temprana de contagio en criptoactivos correlacionados: la combinacion de firmas cruzadas y area de Levy captura movimientos coordinados en ambos sentidos y puede aplicarse a pares de tokens DEX o CEX con relacion de liderazgo estable.
- Investigacion academica en rough paths aplicada a mercados: el modelo sirve como referencia reproducible para comparar representaciones por firmas frente a alternativas basadas en correlaciones rodantes o modelos autoregresivos.
- Backtesting de microestrategias sobre datos Level-1 y Level-2: el benchmark publicado sobre 1.500 trayectorias con coste de 0,25 puntos basicos ofrece una linea base para validar la viabilidad economica de la senal.
- Monitorizacion de riesgo en tiempo real: si el retorno predicho cambia de signo de forma brusca en un par correlacionado, puede alimentar alertas de regimen.

## Benchmarks y rendimiento

Datos declarados por el autor (marca `verified: false` en el model-index del Hub). Evaluacion sobre 1.500 trayectorias de marcas fuera de muestra, umbral de entrada de 0,6 puntos basicos y coste de transaccion de 0,25 puntos basicos.

| Metrica | Valor |
|---|---|
| Coeficiente de informacion fuera de muestra (Pearson IC) | 0,9504 |
| Tasa de acierto direccional lead-lag | 97,29 % |
| Error cuadratico medio de prediccion (bps^2) | 0,3873 |
| Operaciones activas sobre el seguidor | 1.144 / 1.500 |
| PnL medio neto despues de 0,25 bps de coste | +1,655 bps por operacion |
| Sharpe anualizado en walk-forward | 96,60 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula. Con 2.417 parametros, los pesos ocupan del orden de unos pocos kilobytes en `float32` (menos de 10 KB).
- GPU recomendadas: no se requiere GPU. Cualquier CPU moderna ejecuta la inferencia en microsegundos por observacion.
- GPU de consumo: cabe en cualquier GPU consumer e incluso en entornos sin GPU (Raspberry Pi, portatiles, contenedores sin acelerador).
- Opciones de despliegue: NumPy puro con el runtime incluido (`signature_model.py`, `inference.py`); no se publican integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explicita. El coste dominante no es la red sino el calculo incremental de las firmas por la identidad de Chen, que es O(1) por tick en el nivel 2 de truncamiento.

## Comparativa con modelos similares

No hay modelos comparables publicados en la informacion disponible que compartan exactamente el enfoque de firmas de camino para lead-lag de microestructura. A modo de referencia cualitativa:

| Modelo | Enfoque | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|
| `At1uri/path-signature-lead-lag-engine` | Firmas de camino nivel 1-2 + area de Levy + MLP residual | 2.417 | MIT | Hugging Face Hub |
| Modelos de regresion tabular genericos (p. ej. XGBoost, LightGBM sobre features de correlacion) | Features manuales lineales/rodantes | variable | diversa | amplia |
| Modelos de series temporales profundas (LSTM, Transformer temporal) | Aprendizaje directo sobre secuencias de precios | millones a miles de millones | diversa | amplia |

La principal diferencia del modelo de At1uri frente a esos enfoques es la representacion de la trayectoria (firmas + area firmada), que captura interacciones de orden superior sin recurrir a una red recurrente o a un transformer. No se dispone de cifras comparativas de rendimiento para esas alternativas en la misma tarea.

## Limitaciones y advertencias

- Todos los resultados declarados en el model-index tienen `verified: false`: son cifras propias del autor y no han sido reproducidas de forma independiente.
- Un coeficiente de informacion de 0,9504 y un Sharpe anualizado de 96,60 en datos de microestructura son valores extraordinariamente altos para el sector; conviene tratarlos con maxima cautela y exigir una replicacion sobre datos no utilizados en el diseno del benchmark.
- El benchmark se limita a 1.500 trayectorias de un unico conjunto de datos (`At1uri/path-signature-lead-lag-benchmarks`), lo que puede sobreestimar el rendimiento real en regimenes no representados.
- El umbral de entrada de 0,6 bps y el coste de 0,25 bps se han fijado a priori por el autor; cambios en la microestructura, en el spread o en la latencia de ejecucion pueden anular el margen neto de 1,655 bps por operacion.
- La evaluacion asume que la relacion de lead-lag entre activos es estable; en mercados reales esa relacion cambia y el modelo no tiene mecanismo de olvido ni de reentrenamiento expuesto.
- El calculo de las firmas exige datos Level-1 y Level-2 sincronizados de ambos activos; errores de sincronizacion introducen covariacion artificial en `sig_xy` y `sig_yx` y por tanto pueden sesgar la prediccion.
- No se documentan sesgos de datos, composicion del conjunto de entrenamiento ni analisis de robustez frente a regimenes (crisis, cambios de liquidez).
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion, sin garantia de ningun tipo.
- No apto para uso como asesoramiento financiero sin validacion propia y sin cumplimiento de la normativa aplicable (MIFID II, requisitos de pruebas de algoritmos, etc.).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/At1uri/path-signature-lead-lag-engine
- Dataset de benchmarks: https://huggingface.co/datasets/At1uri/path-signature-lead-lag-benchmarks
- Demo interactiva (Space): https://huggingface.co/spaces/At1uri/path-signature-lead-lag-studio
- Repositorio de investigacion: https://huggingface.co/At1uri/quant-path-signature-vault
