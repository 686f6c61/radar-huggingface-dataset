# At1uri/meta-labeling-probability-engine

## Resumen

Meta-Labeling Probability Engine (Domain #50) es un clasificador tabular de tipo gated residual MLP publicado por At1uri en Hugging Face. Su proposito es predecir la probabilidad calibrada de que una operacion de trading alcance el take-profit antes que el stop-loss, siguiendo el marco de triple barrera y meta-etiquetado habitual en investigacion de alfa cuantitativa.

El modelo resuelve un problema concreto: dado un conjunto de 8 caracteristicas de entrada, estima P(hit de take-profit antes que stop-loss) para dimensionar apuestas (bet sizing) y filtrar senales primarias. Es relevante para desarrolladores e investigadores de finanzas cuantitativas porque el artefacto es pequeno (5.402 parametros), se distribuye en safetensors y puede ejecutarse en NumPy puro sin GPU.

La arquitectura es un MLP residual con compuerta sigmoidea y conexion skip lineal, entrenado con entropia cruzada binaria. La model card declara metricas fuera de muestra sobre 2.000 observaciones, aunque no se especifican detalles del dataset de entrenamiento ni del protocolo de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gated_residual_mlp_classifier` (input_dim=8, hidden_dim=64, output_dim=1, skip lineal + compuerta residual sigmoidea) |
| Parametros totales | 5.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (modelo de 5.402 parametros; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json`, `meta_label_model.py` e `inference.py` |

## Arquitectura y entrenamiento

El modelo es un clasificador tabular `gated_residual_mlp_classifier` con `input_dim=8`, `hidden_dim=64` y `output_dim=1`. Combina una conexion skip lineal con una compuerta residual sigmoidea, lo que permite que la salida sea una combinacion aprendida entre una proyeccion lineal de la entrada y la rama MLP no lineal. La salida es una probabilidad escalar obtenida tras la activacion sigmoidea final.

El entrenamiento se realizo con entropia cruzada binaria para predecir la probabilidad calibrada de que se alcance el take-profit antes del stop-loss en un esquema de triple barrera. La model card indica un mejor Brier de validacion de 0,074502 en la epoca 20, pero no detalla el numero de tokens, la composicion del dataset, el numero de epocas totales, la tasa de aprendizaje, el regimen de regularizacion ni si se aplicaron tecnicas de calibracion post-entrenamiento. Tampoco se documenta el origen de las 8 caracteristicas de entrada.

## Capacidades

- Clasificacion binaria tabular con salida de probabilidad calibrada para meta-etiquetado de triple barrera.
- Prediccion de P(take-profit antes que stop-loss) a partir de 8 caracteristicas numericas.
- Soporte de bet sizing dinamico a partir de la probabilidad estimada.
- Inferencia en NumPy puro mediante el script `inference.py` incluido en el repositorio.
- Integracion con el ecosistema safetensors para carga de pesos y configuracion.
- No se documentan capacidades de generacion de texto, codigo, vision, audio, tool calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues.

## Casos de uso

- Filtrado de senales primarias en estrategias sistematicas: el modelo recibe 8 caracteristicas de la senal y devuelve una probabilidad de exito; las senales con probabilidad inferior a un umbral (por ejemplo, tau=0,55) se descartan antes de enviar la orden.
- Dimensionamiento de posiciones (bet sizing): la probabilidad calibrada se puede mapear a un tamano de apuesta proporcional mediante una funcion de utilidad o un esquema tipo Kelly fraccional.
- Backtesting de investigacion de alfa: el modelo se integra en un pipeline de triple barrera para generar meta-etiquetas y comparar el filtrado con reglas heuristicas.
- Seleccion de regimen operativo: al evaluar la probabilidad media por periodo, un desk puede ajustar la exposicion agregada segun la confianza del modelo en el regimen actual.
- Prototipado rapido en notebooks: al tener 5.402 parametros y dependencias minimas, se puede cargar y ejecutar en un portatil sin GPU para validar ideas antes de entrenar modelos mayores.
- Auditoria de calibracion: el Brier score y la curva de fiabilidad se pueden recalcular sobre datos propios para verificar si la calibracion declarada se mantiene en un mercado distinto.
- Educacion e investigacion reproducible: el repositorio incluye `meta_label_model.py` e `inference.py`, lo que facilita reproducir el flujo de meta-etiquetado en cursos o articulos tecnicos.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card. No verificados por el Hub (`verified: false`).

| Metrica | Valor | Conjunto |
|---|---|---|
| OOS ROC-AUC | 0,9491 | `At1uri/triple-barrier-meta-benchmarks` (n=2.000) |
| OOS Brier Score | 0,08400 | `At1uri/triple-barrier-meta-benchmarks` (n=2.000) |
| True Probability Calibration IC (Pearson r) | 0,9987 | `At1uri/triple-barrier-meta-benchmarks` (n=2.000) |
| Classification Accuracy (tau=0,55) | 88,00 % | `At1uri/triple-barrier-meta-benchmarks` (n=2.000) |
| Best Validation Brier (epoca 20) | 0,074502 | Validacion (tamano no disponible) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula. Con 5.402 parametros en precision de 32 bits, los pesos ocupan aproximadamente 21,6 KB; la inferencia se realiza en NumPy puro sobre CPU.
- GPU recomendadas: no se requiere GPU. El modelo cabe en cualquier CPU moderna, incluidos entornos sin aceleracion.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en entornos sin GPU; no hay requisito de VRAM significativo.
- Opciones de despliegue: carga directa con `safetensors` y NumPy mediante `inference.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un clasificador tabular de este tamano.
- Latencia y throughput estimados: no disponibles. Por el tamano del modelo, la latencia esperada por inferencia es de microsegundos a milisegundos en CPU, aunque el autor no publica mediciones.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria en la busqueda realizada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| At1uri/meta-labeling-probability-engine | 5.402 | no aplica (tabular) | OOS ROC-AUC 0,9491; Brier 0,084 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las metricas declaradas (ROC-AUC 0,9491, Brier 0,084, IC 0,9987, accuracy 88 %) no estan verificadas por el Hub y proceden de un unico conjunto de evaluacion de 2.000 observaciones; el rendimiento real en otros mercados, activos o periodos puede diferir.
- No se documenta el dataset de entrenamiento, la composicion de las 8 caracteristicas ni el protocolo de separacion train/validacion/test, por lo que no es posible evaluar el riesgo de fuga de informacion o de sobreajuste.
- La prediccion se basa exclusivamente en 8 caracteristicas tabulares; el modelo no incorpora contexto secuencial ni informacion de mercado en tiempo real mas alla de esas entradas.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a cambios de regimen o distribuciones fuera de muestra distintas a las del benchmark declarado.
- Existe riesgo de sobreconfianza: un Brier de 0,084 con un modelo de 5.402 parametros entrenado en un unico conjunto puede no generalizar a otros activos o marcos temporales.
- La licencia MIT permite uso comercial, pero el modelo se distribuye sin garantias y no constituye asesoramiento financiero; su uso en produccion requiere validacion independiente.
- No se documentan limitaciones de idioma porque el modelo no procesa texto; las entradas son numericas.
- No se documentan restricciones de cuantizacion ni tamanos de lote; la ausencia de pruebas con datos reales de produccion limita la estimacion de latencia y estabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/At1uri/meta-labeling-probability-engine
- Dataset de benchmark: https://huggingface.co/datasets/At1uri/triple-barrier-meta-benchmarks
- Studio interactivo: https://huggingface.co/spaces/At1uri/triple-barrier-meta-labeling-studio
- Research Vault: https://huggingface.co/At1uri/quant-triple-barrier-vault
