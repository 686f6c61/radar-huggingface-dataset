# At1uri/avellaneda-stoikov-quoting-engine

## Resumen

El avellaneda-stoikov-quoting-engine es una red neuronal de pequeno tamano (5.480 parametros) publicada por el usuario At1uri en Hugging Face, disenada para predecir los desplazamientos optimos de cotizacion (bid y ask, en puntos basicos) de un motor de creacion de mercado basado en el modelo de Avellaneda-Stoikov. El artefacto es un MLP residual con compuerta (gated residual MLP) que, a partir de ocho variables de estado del mercado, estima de forma simultanea `optimal_bid_offset_bps` y `optimal_ask_offset_bps`, condicionadas por el inventario `q`, la volatilidad realizada, la aversion al riesgo `gamma`, la liquidez del libro `k`, el tiempo restante, el desequilibrio de ordenes y la tasa de llegada `A`.

El modelo no es un modelo de lenguaje ni sigue la arquitectura transformer: es un regresor tabular multi-salida implementado en NumPy y serializado en `safetensors`. Su relevancia es acotada pero tecnica: proporciona una aproximacion aprendida de la solucion analitica del problema de cotizacion con riesgo de inventario, con una restriccion de seguridad que mantiene los offsets en valores estrictamente positivos (`>= 0,5 bps`). El autor declara metricas fuera de muestra muy altas sobre un conjunto de 2.000 muestras (IC de Pearson medio de 0,9993 y exactitud direccional del sesgo del 100 %), aunque dichas metricas no estan verificadas por terceros.

Se publica bajo licencia MIT, no declara idiomas (no es un modelo linguistico) y tiene 0 descargas y 0 likes en el momento de la consulta, con una actualizacion en la misma fecha de creacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated residual MLP (input_dim=8, hidden_dim=64, output_dim=2); conexion residual lineal mas compuerta sigmoide |
| Parametros totales | 5.480 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; el modelo recibe un vector de 8 caracteristicas por muestra |
| Tipos de cuantizacion | No disponible; artefacto en punto flotante `safetensors` sin cuantizaciones publicadas |
| Idiomas soportados | No disponibles (modelo tabular, no linguistico) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`model.safetensors`) acompanado de `config.json`, `as_quoting_model.py` e `inference.py` |
| Entrada | 8 caracteristicas: inventario `q`, volatilidad realizada, aversion al riesgo `gamma`, liquidez `k`, tiempo restante, desequilibrio de ordenes y tasa de llegada `A` (el desglose exacto de las 8 entradas no se detalla en la ficha) |
| Salida | 2 valores: `optimal_bid_offset_bps` y `optimal_ask_offset_bps`, recortados a `>= 0,5 bps` |
| Libreria | `safetensors` (implementacion en NumPy pura, segun la model card) |
| Dataset asociado | `At1uri/avellaneda-stoikov-mm-benchmarks` |

## Arquitectura y entrenamiento

La arquitectura declarada es un MLP residual con compuerta (`gated_residual_mlp`): dimension de entrada 8, dimension oculta 64 y dimension de salida 2. Combina una conexion residual lineal (skip connection) con una compuerta residual sigmoide, de modo que cada offset predicho es la suma de un termino lineal y un termino no lineal atenuado por la compuerta. La salida se pasa por una restriccion de seguridad que recorta los offsets a un minimo de 0,5 bps, evitando cotizaciones nulas o negativas.

No se especifican en la informacion disponible la composicion del conjunto de entrenamiento (numero de tokens no aplica; numero de muestras, semillas, regimen de mercado o generacion sintetica), el numero de epocas completo ni si se empleo regularizacion, validacion cruzada o ajuste de hiperparametros. La model card menciona un mejor MSE de validacion normalizado de 0,002637 en la epoca 240, lo que indica un entrenamiento de al menos 240 epocas. No hay indicios de RLHF, DPO ni tecnicas de alineacion, que no aplican a un modelo de regresion tabular. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Regresion tabular multi-salida: predice simultaneamente el offset optimo de bid y de ask en puntos basicos.
- Aproximacion de la politica de cotizacion de Avellaneda-Stoikov condicionada por inventario, volatilidad, aversion al riesgo, liquidez del libro, horizonte temporal, desequilibrio de ordenes y tasa de llegada.
- Codificacion implicita del sesgo de inventario (skew) direccional: el autor reporta 100 % de exactitud en la direccion del sesgo largo y corto en la muestra de evaluacion.
- Restriccion de seguridad integrada en la salida: los offsets nunca caen por debajo de 0,5 bps.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas conversacionales, vision ni audio.
- No soporta tool calling, function calling ni uso como agente multi-paso.
- No es multilingue por naturaleza: no procesa lenguaje natural.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Simulacion de estrategias de market-making en backtesting: el modelo permite sustituir la evaluacion cerrada de la formula de Avellaneda-Stoikov por una inferencia de 5.480 parametros en NumPy, reduciendo el coste computacional en simulaciones con millones de pasos de libro.
- Calibracion rapida de parametros en mesas de trading: dado un inventario y una aversion al riesgo, el motor devuelve offsets de bid y ask coherentes con el modelo clasico, util para validar configuraciones antes de desplegar una politica en produccion.
- Educacion e investigacion en microestructura de mercados: el repositorio expone `as_quoting_model.py` e `inference.py`, lo que facilita reproducir experimentos sobre el efecto del inventario y la tasa de llegada en los spreads cotizados.
- Generacion de etiquetas sinteticas para entrenar modelos mas grandes: los offsets predichos pueden servir como pseudo-etiquetas para aumentar el conjunto de entrenamiento del propio dataset de benchmarks.
- Integracion en un simulador de flujo de ordenes: al tener una salida acotada y determinista, puede incrustarse en un motor de matching para estudiar el impacto de distintas aversion al riesgo `gamma` o liquidez `k`.
- Prototipado de un componente de cotizacion en un sistema de HFT simulado: por su huella minima (5.480 parametros) y su dependencia exclusiva de NumPy, puede ejecutarse en entornos sin GPU y servir como linea base frente a heuristicas manuales.
- Evaluacion comparativa de politicas: el dataset `At1uri/avellaneda-stoikov-mm-benchmarks` permite contrastar el modelo con la solucion analitica y con heuristicas de spread fijo.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados por terceros) sobre `At1uri/avellaneda-stoikov-mm-benchmarks`, `n = 2.000`:

| Metrica | Valor |
|---|---:|
| OOS Bid Offset Pearson IC | 0,9991 |
| OOS Ask Offset Pearson IC | 0,9995 |
| Mean OOS Pearson IC | 0,9993 |
| OOS MSE (bps²) | 2018,2822 |
| OOS MAE (bps) | 19,4875 |
| Long Skew Direction Accuracy | 100,00 % |
| Short Skew Direction Accuracy | 100,00 % |
| Best Validation MSE (normalizado, epoca 240) | 0,002637 |

No se han publicado resultados de benchmarks frente a otros modelos en la informacion disponible; las cifras anteriores solo comparan el modelo con las etiquetas de referencia del dataset del propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en punto flotante de 32 bits (5.480 parametros ocupan unos 22 KB); cabe en CPU sin GPU.
- GPU recomendadas: no se requiere GPU. Cualquier CPU moderna ejecuta la inferencia en microsegundos por muestra; GPU opcional para lotes grandes.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, iGPU) y en entornos sin acelerador.
- Opciones de despliegue: inferencia directa en NumPy segun los scripts del repositorio (`inference.py`); no hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un regresor tabular.
- Latencia y throughput estimados: no disponibles. Dado el tamano (dos capas ocultas de 64 unidades), se espera una latencia del orden de microsegundos por llamada en CPU, pero no se ha publicado una medicion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada / Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| avellaneda-stoikov-quoting-engine (At1uri) | Gated residual MLP tabular | 5.480 | 8 caracteristicas / 2 offsets (bps) | MIT | Hugging Face, 0 descargas |
| Solucion analitica Avellaneda-Stoikov | Formula cerrada | 0 | inventario `q`, `gamma`, `k`, `A`, `T`, volatilidad / bid y ask offset | No aplica (matematica publicada) | Libre |
| Heuristica de spread fijo | Regla | 0 | No aplica / spread constante | No aplica | Libre |

No se dispone de otros modelos comparables de la misma categoria en la informacion proporcionada; no se han encontrado alternativas publicadas con arquitectura o dataset equivalentes.

## Limitaciones y advertencias

- Metricas no verificadas: el `model-index` marca todos los resultados como `verified: false`; las cifras de IC de 0,9993 y el 100 % de exactitud direccional proceden del propio autor sobre su propio dataset y deben tratarse con cautela.
- Riesgo de sobreajuste o fuga de datos: un IC de Pearson tan cercano a 1,0 en regresion tabular sugiere que las etiquetas pueden provenir de la formula analitica exacta y que el modelo aproxima una funcion determinista; el autor no documenta si los datos de entrenamiento y evaluacion comparten generador.
- Sesgo de dominio: solo se ha evaluado sobre el dataset del autor (`At1uri/avellaneda-stoikov-mm-benchmarks`); no hay evidencia de generalizacion a datos reales de libro de ordenes o a regimenes de mercado distintos.
- Sin informacion sobre la distribucion de las 8 caracteristicas de entrada: la model card no detalla el rango de valores, el preprocesado ni la normalizacion aplicada, lo que dificulta su reproducibilidad.
- Restriccion de licencia: MIT permite uso comercial sin restricciones adicionales, pero no se ofrece garantia ni soporte.
- Sin documentacion de sesgos estadisticos mas alla del sesgo de inventario intrinseco del modelo.
- No apto para uso directo como componente de produccion sin validacion externa ni sin integrar controles de riesgo adicionales (limites de exposicion, circuit breakers).
- Repositorio con 0 descargas y 0 likes; sin comunidad ni mantenimiento documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/At1uri/avellaneda-stoikov-quoting-engine
- Dataset de benchmarks: https://huggingface.co/datasets/At1uri/avellaneda-stoikov-mm-benchmarks
- Studio interactivo (Space): https://huggingface.co/spaces/At1uri/avellaneda-stoikov-market-making-studio
- Vault de investigacion: https://huggingface.co/At1uri/quant-avellaneda-stoikov-vault
- Paper original de Avellaneda-Stoikov: no proporcionado en la informacion disponible
