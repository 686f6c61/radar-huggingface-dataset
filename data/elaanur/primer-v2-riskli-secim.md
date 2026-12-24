# elaanur/primer-v2-riskli-secim

## Resumen

`elaanur/primer-v2-riskli-secim` es un clasificador tabular binario de tamano minimo (613 bytes) que predice la probabilidad de que un jugador elija la opcion arriesgada en un juego educativo de ingenieria del software denominado SE Primer. Lo desarrolla la autora elaanur (GitHub `elanurdogan`) como componente interno del propio juego, no como un modelo de proposito general.

Tecnicamente es un `StandardScaler` seguido de una `LogisticRegression(class_weight="balanced")` de scikit-learn 1.9.1 exportado a ONNX (opset 17). Recibe una matriz `float32` de forma `[n, 9]` con nueve variables de comportamiento del jugador (nivel declarado, rol, tiempo de lectura, decisiones previas, mensajes al tutor) y devuelve `probabilities` de forma `[n, 2]`. Si la probabilidad de la clase arriesgada supera el umbral 0,50, el juego muestra una tarjeta de pregunta adicional que no revela la respuesta.

Su relevancia es sobre todo metodologica: es un ejemplo documentado de model card con umbrales de aceptacion fijados antes del entrenamiento, particion por sesion, entrenamiento exclusivamente con datos sinteticos y trazabilidad completa de reproducibilidad. No es un modelo util fuera de su juego, y la propia autora advierte que sus metricas miden el generador sintetico, no a personas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica binaria con estandarizacion previa (`StandardScaler` + `LogisticRegression`), exportada a ONNX opset 17 |
| Parametros totales | 9 coeficientes mas termino independiente y parametros de escalado (modelo de 613 bytes en ONNX) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo tabular sin secuencia; 9 caracteristicas por instancia) |
| Tipos de cuantizacion | No disponible; el artefacto se distribuye en float32 |
| Idiomas soportados | Turco (`tr`); las variables de entrada incluyen metadatos de texto en turco, pero el modelo no procesa lenguaje natural |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`, opset 17) |
| Entrada | `input`: float32 `[n, 9]`, orden de columnas definido en `config.json` → `ozellikler` |
| Salida | `probabilities`: float32 `[n, 2]`; probabilidad de riesgo en `probabilities[:, 1]` |
| Umbral de decision | 0,50 (`config.json` → `karar_esigi`) |
| Tamano del repositorio | Indicado como 0.0 GB en Hugging Face |
| Libreria | `onnx` (inferencia en navegador con `onnxruntime-web`) |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal de dos clases sobre nueve caracteristicas tabulares. La tuberia de scikit-learn aplica `StandardScaler` y luego `LogisticRegression` con `class_weight="balanced"` para compensar que la clase arriesgada representa aproximadamente el 34 % de los datos. Se exporta a ONNX con opset 17 y se ejecuta en el navegador del jugador mediante `onnxruntime-web`, de modo que las entradas no salen del dispositivo.

El entrenamiento se realizo unicamente con datos sinteticos: 400 sesiones por 3 decisiones, es decir, 1200 filas, generadas por el script `data/uret.py` con semilla 13 y etiqueta `kaynak = sentetik`. El generador sintetico se basa en 10 supuestos de comportamiento (V1-V10), escritos y versionados antes del entrenamiento, e incluye deliberadamente una variable latente de "atencion" no observable por el modelo y un efecto no lineal (decision previa demasiado rapida) que el modelo lineal no puede capturar. El hash SHA-256 del fichero de datos se registra en `config.json` → `veri.sha256`.

La evaluacion separo las sesiones con `GroupShuffleSplit` (30 %, 120 sesiones y 360 decisiones), de forma que las decisiones de un mismo jugador no aparecen en entrenamiento y test a la vez. Los umbrales de aceptacion se fijaron antes del entrenamiento en `spec.md` §9.3. El primer candidato, entrenado sin `class_weight`, alcanzo AUC 0,80 pero recall 0,596 y quedo descartado; la correccion se selecciono solo con validacion cruzada de 5 pliegues agrupada por sesion en el conjunto de entrenamiento y el test se midio una unica vez. La reproducibilidad se verifico ejecutando `python train.py` dos veces: `model.onnx` y `config.json` son identicos byte a byte, y la diferencia maxima entre las probabilidades de ONNX y las de scikit-learn es de 1,0 x 10^-7.

## Capacidades

- Clasificacion binaria tabular: estima la probabilidad de que la siguiente decision del jugador sea la opcion arriesgada.
- Entrada de 9 caracteristicas: `seviye` (nivel de experiencia autodeclarado 0/1/2), `rol_backend`, `rol_qa`, `hedef_eslesme`, `karar_no` (1, 2 o 3), `onceki_riskli` (numero de elecciones arriesgadas previas), `onceki_karar_sn` (segundos en la pantalla de decision anterior), `okuma_sn` (segundos en la pantalla de texto inmediatamente anterior) y `tutor_mesaj` (numero de mensajes escritos al tutor).
- Inferencia en navegador: el modelo se ejecuta en el cliente con `onnxruntime-web`, sin envio de datos a servidor.
- Decision con umbral configurable: la probabilidad se compara con 0,50, valor tambien presente en `config.json`.
- Modo degradado: si el modelo no se puede descargar, el juego continua con las reglas v1 sin tarjetas de pregunta.
- No procesa lenguaje natural, imagenes ni audio; no hace generacion de texto ni razonamiento multi-paso.
- No tiene soporte de tool calling, function calling ni capacidades de agente.

## Casos de uso

- Activacion de tarjetas de pregunta dentro de SE Primer: el modelo decide en la apertura de cada pantalla de decision si se muestra al jugador una pregunta de reflexion; con recall 0,829 en el conjunto de test sintetico, prioriza no dejar pasar elecciones arriesgadas.
- Senal de telemetria educativa agregada: el juego puede registrar la probabilidad estimada por sesion para analizar patrones de comportamiento agregados, siempre que no se use para evaluar personas individualmente.
- Prototipo de model card reproducible en docencia: el repositorio incluye `spec.md` con umbrales previos, informe de evaluacion y script de entrenamiento determinista, lo que lo convierte en un ejemplo practico de documentacion y gobierno de modelos.
- Pruebas de integracion de ONNX en el navegador: el artefacto de 613 bytes y la comparacion con scikit-learn a 1,0 x 10^-7 sirven de caso de prueba para pipelines de exportacion ONNX y de verificacion numerica.
- Investigacion sobre recogida de datos en modo sombra: la propia autora planea recoger v2.1 con la tarjeta desactivada (`?veri=1`) para evitar el sesgo de intervencion, un diseno reutilizable en estudios con modelos que influyen en el comportamiento observado.
- Control de calidad de sesgos en clasificadores lineales: el modelo documenta explicitamente su dependencia de la variable de experiencia autodeclarada (tarjeta mostrada al 83 % de los que dicen ser expertos frente al 31 % de los que dicen ser principiantes), lo que permite ejercicios de auditoria de sesgo sobre un caso real y pequeno.

## Benchmarks y rendimiento

Datos de evaluacion sobre el conjunto de test sintetico (120 sesiones, 360 decisiones), con umbral de decision 0,50:

| Metrica | Umbral exigido | Resultado |
|---|---|---|
| ROC-AUC | >= 0,75 | 0,803 |
| Recall (p >= 0,50) | >= 0,70 | 0,829 |
| Precision (p >= 0,50) | >= 0,40 | 0,611 |
| Mejora sobre linea base (solo `seviye`, AUC 0,651) | >= +0,05 | +0,152 |

Matriz de confusion en test con umbral 0,50: 137 verdaderos negativos, 77 falsos positivos, 25 falsos negativos y 121 verdaderos positivos. La tarjeta se muestra en el 55 % de las decisiones de test, frente a una tasa real de riesgo del 41 %.

Distribucion de la tarjeta segun nivel autodeclarado: 83 % para "soy experto", 57 % para "tengo algo de experiencia" y 31 % para "estoy empezando".

Peso de coeficiente estandarizado mas alto: `okuma_sn` con -1,00.

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU o en navegador: el artefacto ONNX ocupa 613 bytes en float32, por lo que el consumo de memoria es despreciable y no requiere GPU.
- GPU recomendadas: ninguna; el modelo se ejecuta en CPU del cliente mediante `onnxruntime-web`.
- Compatibilidad con GPU de consumo: irrelevante dado el tamano; cabe en cualquier dispositivo con un navegador moderno que soporte WebAssembly.
- Opciones de despliegue: `onnxruntime-web` en navegador (diseno previsto), cualquier runtime compatible con ONNX opset 17 (entre ellos ONNX Runtime en Python, C++ o Java). No se menciona soporte de llama.cpp, vLLM, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible. El modelo ejecuta una multiplicacion de matriz de 9 entradas por 2 salidas por instancia, con coste despreciable frente al resto del juego.
- Nota de despliegue: los consumidores deben descargar el modelo desde una URL de `resolve` fijada a un commit concreto, no desde la rama `main`, con un plan de commit fijo y vuelta atras recogido en el repositorio de GitHub.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables en la misma categoria (clasificacion tabular de comportamiento en juegos educativos con licencia abierta). Como referencia interna, la propia model card cita una linea base que usa unicamente la variable `seviye`, con AUC 0,651 frente al 0,803 del modelo completo.

| Modelo | Tipo | Parametros | Contexto | ROC-AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `elaanur/primer-v2-riskli-secim` | Clasificador tabular ONNX | 613 bytes | No aplica | 0,803 (test sintetico) | MIT | Hugging Face y GitHub |
| Linea base `seviye` | Regla/estadistico interno | No disponible | No aplica | 0,651 | No disponible | Referenciada en la model card |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las metricas miden el generador sintetico, no a jugadores reales: el modelo se evaluo comprobando si recuperaba los supuestos V1-V10 escritos por la autora. En sesiones reales el AUC podria ser muy inferior; la version v2.1 se volvera a medir con las mismas puertas de aceptacion y no se publicara si no las supera.
- Alta tasa de tarjetas mostradas: el 55 % de las decisiones de test activa la tarjeta frente a una tasa real de riesgo del 41 %, con precision 0,611. Existe riesgo de fatiga de alertas que debe vigilarse con jugadores reales.
- Fuerte dependencia de la experiencia autodeclarada: el modelo muestra la tarjeta al 83 % de quienes se declaran expertos, lo que puede etiquetar como "arriesgado" a un jugador experimentado por el mero hecho de declararse como tal. Esto proviene en parte del supuesto V3 del generador; v2.1 medira precision por nivel.
- Senales de comportamiento ruidosas: `okuma_sn` es la variable con mayor peso (-1,00), pero un jugador que deja la pantalla abierta y se distrae aparece como "lectura larga".
- Bucle de retroalimentacion: mostrar la tarjeta puede cambiar la decision del jugador y, por tanto, los datos futuros. Por eso v2.1 se recogera en modo sombra con el parametro `?veri=1`.
- Sesgo de representacion: el modelo no ha visto datos de jugadores reales y hereda los sesgos de los supuestos del generador sintetico.
- Restricciones de uso recogidas en la model card: no debe usarse para evaluar la capacidad de ingenieria del software, la tolerancia al riesgo ni el caracter de una persona; tampoco en examenes, seleccion, calificacion o cualquier tipo de ordenacion, ni en juegos distintos de SE Primer, ni para extraer conclusiones sobre "como se comportan los jugadores" sin validacion con datos reales.
- Ambito muy limitado: el modelo solo es aplicable a las tres pantallas de decision de SE Primer; las caracteristicas de entrada estan definidas para esa interfaz concreta.
- Licencia MIT: permite uso comercial con atribucion y sin garantia. La model card no anade clausulas de uso prohibido, pero las limitaciones descritas arriba se aplican igualmente como advertencia tecnica.
- Trazabilidad de despliegue: si se integra en produccion, hay que fijar la descarga a un commit concreto (`resolve` URL) y disponer de un plan de vuelta atras y de un modo degradado sin modelo, tal como se describe en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elaanur/primer-v2-riskli-secim
- Repositorio GitHub citado en la model card: `elanurdogan/primer-v2` (archivos `train.py`, `spec.md` §9, `data/uret.py`, `data/SOZLUK.md`, `model/egitim_gunlugu.txt`)
- Referencia metodologica citada: Mitchell et al. (2019), *Model Cards for Model Reporting*
