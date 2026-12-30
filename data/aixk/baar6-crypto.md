# aixk/BAAR6-crypto

## Resumen

BAAR6-crypto es un modelo de clasificación tabular publicado por el usuario aixk en Hugging Face, orientado a datos de criptoactivos. Se distribuye en formato ONNX y safetensors y se enmarca en la pipeline `tabular-classification`, por lo que no es un modelo de lenguaje: sus entradas son filas numéricas de 254 características y sus salidas son seis tensores (`p_l`, `p_s`, `std_l`, `std_s`, `er_l`, `er_s`).

La model card describe una arquitectura impulsada por árboles de decisión ("Trees=1,803") integrada en un esquema Denominado por el autor como "Unified v12.1 Dual-Head ONNX", con un tamaño de artefacto de 3,87 MB. El número total de parámetros de pesos registrado en los metadatos del Hub es de 179.019.

Su relevancia es limitada fuera del nicho de modelado financiero tabular: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y su propia evaluación fuera de muestra (partición 70/15/15) reporta 4 operaciones, 0,0 % de acierto, retorno de -2,91 %, factor de beneficio 0,00 y drawdown máximo de -2,91 %. Es decir, el autor documenta un rendimiento OOS negativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de arboles de decision (1.803 arboles) en formato ONNX; esquema "Unified v12.1 Dual-Head ONNX" segun el autor |
| Parametros totales | 179.019 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo tabular); entrada de 254 caracteristicas por fila (`N x 254`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo sigue un enfoque de aprendizaje automatico clasico para datos tabulares basado en arboles de decision, empaquetado como grafo ONNX para inferencia. La entrada declarada es una matriz de forma `N x 254` y la salida consta de seis componentes: `p_l`, `p_s`, `std_l`, `std_s`, `er_l` y `er_s`, que por su nomenclatura corresponden a probabilidades, desviaciones estandar y errores o retornos para dos cabezas (posiblemente posiciones larga y corta, aunque la model card no lo explicita). El autor indica un total de 1.803 arboles y un tamano de artefacto de 3,87 MB.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset (referenciado como `aixk/xx` con `Full Refit=False`), ni sobre tecnicas de regularizacion, calibracion o validacion mas alla de la particion 70/15/15 mencionada. Tampoco hay informacion sobre innovaciones tecnicas adicionales.

## Capacidades

- Clasificacion tabular sobre vectores de 254 caracteristicas numericas.
- Salida multi-cabeza con seis tensores (`p_l`, `p_s`, `std_l`, `std_s`, `er_l`, `er_s`), lo que permite obtener simultaneamente estimaciones de probabilidad, dispersion y error.
- Inferencia mediante ONNX Runtime, lo que facilita el despliegue en entornos con requisitos de portabilidad.
- Exportacion en safetensors ademas de ONNX.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No dispone de tool calling, soporte de agentes ni capacidades multilingues.

## Casos de uso

- Senalizacion en estrategias cuantitativas de criptoactivos: el modelo recibe una fila de 254 caracteristicas por instante y devuelve probabilidades (`p_l`, `p_s`) junto con dispersion (`std_l`, `std_s`), utiles para dimensionar posiciones o filtrar entradas.
- Gestion de riesgo: las salidas `std_l` y `std_s`, junto con `er_l` y `er_s`, permiten estimar incertidumbre y error esperado por operacion, lo que sirve para fijar limites de exposicion.
- Investigacion academica sobre modelos tabulares en finanzas: el paquete ONNX de 3,87 MB es ligero y reproducible, adecuado como linea base en experimentos de comparacion con otros ensamblados de arboles.
- Integracion en pipelines de backtesting: al ser un grafo ONNX, puede ejecutarse dentro de frameworks de simulacion sin dependencias de Python especificas del autor.
- Despliegue en entornos con recursos muy limitados: el modelo cabe en CPU y no requiere GPU, lo que permite ejecutarlo en contenedores pequenos o en el borde.
- Auditoria de modelos financieros: la licencia MIT y la ausencia de pesos opacos permiten inspeccionar el grafo ONNX y los arboles exportados.

## Benchmarks y rendimiento

La unica metrica proporcionada por el autor es la evaluacion fuera de muestra sobre una particion 70/15/15:

| Metrica | Valor |
|---|---|
| Trades | 4 |
| Win rate (WR) | 0,0 % |
| Retorno (Ret) | -2,91 % |
| Profit factor (PF) | 0,00 |
| Maximum drawdown (MDD) | -2,91 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de lenguaje. Tampoco hay comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo es un grafo ONNX de 3,87 MB y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Si se desea aceleracion, ONNX Runtime admite CPU, CUDA o DirectML sin requisitos especificos documentados.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Java), servidores de inferencia compatibles con ONNX, o carga directa del grafo en pipelines de datos.
- Latencia y throughput estimados: no disponibles. Dado el tamano (1.803 arboles, 254 caracteristicas), se espera una latencia por fila del orden de microsegundos a milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye referencias a modelos comparables de la misma categoria (clasificacion tabular financiera empaquetada en ONNX).

## Limitaciones y advertencias

- Rendimiento fuera de muestra documentado como negativo: 0,0 % de acierto sobre 4 operaciones y retorno de -2,91 %. La muestra es demasiado pequena para extraer conclusiones estadisticas.
- Riesgo elevado de sobreajuste: 1.803 arboles entrenados sin refit completo (`Full Refit=False`) sobre un dataset no descrito.
- Modelo de nicho sin traccion: 0 descargas y 0 likes en el Hub; no hay evidencia de uso en produccion ni de validacion independiente.
- Ausencia de documentacion sobre el dataset de entrenamiento (`aixk/xx`), lo que impide evaluar sesgos, fugas de datos o representatividad.
- Las salidas no estan calibradas de forma documentada; `p_l` y `p_s` no deben interpretarse como probabilidades calibradas sin validacion propia.
- La licencia MIT permite uso comercial, pero la ausencia de garantias y de documentacion tecnica traslada toda la responsabilidad de validacion al usuario.
- No apto para uso como asesoramiento financiero sin auditoria independiente y validacion en datos fuera de muestra mas amplios.

## Enlaces

- Hugging Face: https://huggingface.co/aixk/BAAR6-crypto
