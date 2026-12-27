# arunjmisra2273/nasa-ims-bearing-early-warning-mahalanobis

## Resumen

`nasa-ims-bearing-early-warning-mahalanobis` es un modelo de deteccion temprana de fallos en rodamientos de ejes rotativos, desarrollado por el usuario de Hugging Face arunjmisra2273. No es una red neuronal: es un artefacto estadistico en JSON/NumPy que combina un escalado logaritmico de caracteristicas fisicas, covarianza con regularizacion de Ledoit-Wolf y distancia de Mahalanobis mediante blanqueado ZCA. Se entrena y verifica sobre el NASA IMS Run-to-Failure Bearing Dataset (rodamientos Rexnord ZA-2115 a 2.000 RPM).

El problema que aborda es el aviso prematuro ante fallos de rodamiento en mantenimiento predictivo industrial. Segun la model card, el modelo logra 46,17 horas de antelacion antes del fallo confirmado en el rodamiento 1, frente a las 2,5 horas de una alarma estatica de 3x RMS, con 0,0 falsas alarmas por semana en una ventana de control sano de 10 dias (1.440 instantaneas) y un 70,98 % de atribucion de causa raiz al rodamiento defectuoso.

Su relevancia actual reside en el despliegue en entornos OT aislados: el artefacto pesa 2,89 KB, no requiere PyTorch, TensorFlow, ONNX ni pickle de scikit-learn en inferencia y puntua 982 instantaneas en 0,65 ms de nucleo (15,84 ms de extremo a extremo con lectura de CSV y preprocesado) sobre CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo estadistico no neuronal: espacio de caracteristicas fisicas de 44 dimensiones (11 por rodamiento x 4), manifold compartido de 11-D, covarianza Ledoit-Wolf con shrinkage 0,00020 y blanqueado ZCA |
| Parametros totales | No disponible como recuento de parametros; artefacto de 2,89 KB en JSON/NumPy |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa instantaneas de 1 segundo muestreadas cada 10 minutos, con suavizado EMA causal de span 6 (60 minutos) |
| Tipos de cuantizacion | No aplica; los parametros son JSON/NumPy en precision nativa |
| Idiomas soportados | No disponible (modelo numerico sobre series temporales, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON/NumPy (`model.json`); sin PyTorch, TensorFlow, ONNX ni pickle de scikit-learn |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura de transformer, MoE ni SSM. Es un detector de anomalias determinista construido sobre fisica de senal: cada instantanea de 1 segundo a 20 kHz se condensa en 11 caracteristicas fisicas por rodamiento (AC RMS, pico a pico, curtosis excedida de Fisher, factor de cresta, asimetria, tres bandas de energia FFT con ventana Hann y Parseval en 10-1.000 Hz, 1-4 kHz y 4-9,5 kHz, y tres armonicos de fallo por envolvente demodulada de Hilbert: BPFO 236,4 Hz, BPFI 296,9 Hz y BSF 139,9 Hz en ordenes 1x a 3x), ajustadas a la geometria del Rexnord ZA-2115 a 2.000 RPM. Los 4 rodamientos dan lugar a 44 caracteristicas, pero el manifold de salud se entrena compartido en 11-D (ponderacion 50/50 entre las ventanas sanas del Test Set 1 en X+Y y del Test Set 3) para absorber los desplazamientos de montaje del acelerometro entre runs, evaluando B1-B4 de forma simetrica en paralelo.

El preprocesado incluye centrado de media para eliminar el sesgo DC del hardware (desviacion de -0,094 g en el Test Set 1 frente a -0,002 g en los Sets 2 y 3) y filtrado automatico de filas detenidas (`max(b1..b4_rms) < 0,02 g`). Las 8 caracteristicas positivas de amplitud y energia se transforman con `log(max(x, 1e-10))`; sobre ellas se ajusta la covarianza con shrinkage de Ledoit-Wolf y se calcula la matriz de blanqueado ZCA `W = Sigma^(-1/2)`, de modo que los residuos al cuadrado por caracteristica `e = (W (x - mu))^2` suman exactamente la distancia de Mahalanobis al cuadrado `D^2`. Esto permite atribucion de causa raiz Top-3 por instantanea sin KernelSHAP. La puntuacion se estandariza con `z = (raw_score - 41,063438) / 12,486834`, se suaviza con EMA causal (sin look-ahead) y se convierte en un indice de salud monotono `health = clip(100 * exp(-0,107696 * max(0, z_smooth)), 0, 100)`, con umbral de alerta en `health = 65` (`z_alert = 4,0`), requisito de 3 instantaneas consecutivas (30 minutos) y enfriamiento de 6,0 horas para agrupar episodios. El split es estricto y sin fuga de datos: todos los escaladores, la covarianza, las constantes de calibracion y los umbrales RMS estaticos se ajustan con lineas base sanas tempranas de los Sets 1 y 3, y el 100 % del Test Set 2 y la ventana de control sano de 10 dias del Set 3 quedan bloqueados. La model card menciona ademas un benchmark exhaustivo de 4 arquitecturas no supervisadas, cuyo detalle no aparece completo en la informacion disponible.

## Capacidades

- Deteccion temprana de anomalias en series temporales de vibracion de rodamientos, con aviso de 46,17 horas (1,92 dias) antes del fallo confirmado en la prueba bloqueada.
- Atribucion de causa raiz explicable mediante Top-3 de caracteristicas impulsoras con porcentajes (`share_pct`) que suman 100 %, derivada de forma directa del desglose aditivo de `D^2`.
- Indice de salud continuo de 0 a 100 con suavizado causal, persistencia de 30 minutos y enfriamiento de 6,0 horas para evitar fatiga de alertas.
- Filtrado automatico de registros con la maquina detenida o en coast-down.
- Robustez frente a cambios de montaje del acelerometro entre ejecuciones mediante el manifold compartido de 11 dimensiones.
- Inferencia determinista en CPU sin dependencias de deep learning, pensada para entornos OT aislados.
- No dispone de generacion de texto, razonamiento linguistico, codigo, matematicas, vision, tool calling, capacidades de agente ni funciones multilingues.

## Casos de uso

- Monitorizacion en linea de activos criticos en planta: servir el detector sobre el flujo de instantaneas de 1 segundo cada 10 minutos de un rodamiento Rexnord ZA-2115 para emitir alertas con decenas de horas de antelacion, gracias al indice de salud calibrado y al umbral de persistencia de 30 minutos.
- Integracion en SCADA o pasarela OT aislada: el artefacto de 2,89 KB en JSON se puede cargar con NumPy puro en controladores industriales sin GPU, sin cubernetes ML ni runtime de marcos de deep learning.
- Diagnostico de causa raiz por turnos de mantenimiento: la salida Top-3 de caracteristicas con porcentaje indica si la desviacion procede de RMS, curtosis, bandas FFT o armonicos de envolvente, sin necesidad de KernelSHAP.
- Priorizacion de parada ordenada: con 46,17 horas de aviso, el equipo de fiabilidad puede preparar rodamiento de repuesto, grua y ventana de mantenimiento antes del fallo catastrofico del rodamiento.
- Analisis retrospectivo de historicos CSV de vibracion: la inferencia de extremo a extremo procesa 982 instantaneas en 15,84 ms, lo que permite reanalizar registros completos de varios meses en segundos.
- Control de calidad de instalacion de acelerometros: el manifold simetrico sobre B1-B4 absorbe desplazamientos de montaje, de modo que un rebaseline no provoca falsos positivos masivos como ocurriria con un escalador rigido por canal.
- Validacion de umbrales antes de sustituir alarmas RMS: permite comparar la alarma estatica de 3x RMS (2,5 horas de aviso) frente al detector estadistico (46,17 horas) sobre datos historicos propios antes de decidir el despliegue.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Antelacion de aviso antes del fallo confirmado (Bearing 1, outer race) | 46,17 horas (1,92 dias) |
| Comparacion con alarma estatica 3x RMS | +43,67 horas de ventaja (18,5 veces mas temprana); 2,5 horas la alarma estatica |
| Falsas alarmas por semana en ventana sana bloqueada (10 dias, 1.440 instantaneas) | 0,0 |
| Precision de atribucion de causa raiz al rodamiento defectuoso | 70,98 % |
| Latencia de nucleo de puntuacion (982 instantaneas, CPU) | 0,65 ms |
| Latencia de extremo a extremo (lectura CSV, preprocesado, indice de salud, atribucion) | 15,84 ms |
| Tamano del artefacto | 2,89 KB (JSON/NumPy) |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval ni GSM8K, ya que el modelo no es un modelo de lenguaje. No se han detallado en la informacion disponible las puntuaciones individuales de las cuatro arquitecturas no supervisadas comparadas en la model card.

## Requisitos de hardware

- VRAM estimada: 0 GB; la inferencia se ejecuta integramente en CPU con NumPy.
- GPU recomendadas: no requiere GPU. Levantar el modelo a anaceleracion GPU no aporta beneficio medible dado el tamano de 2,89 KB y la latencia de 0,65 ms de nucleo.
- Cabe en cualquier hardware con Python y NumPy, incluidos dispositivos de borde y pasarelas industriales, por la ausencia de dependencias de deep learning.
- Opciones de despliegue: script Python o servicio Python cargando `model.json`; no proceden vLLM, llama.cpp, Ollama ni TGI porque no hay pesos en formatos GGUF ni safetensors ni un LLM que servir.
- Latencia y throughput: 0,65 ms por lote de 982 instantaneas en puntuacion de nucleo y 15,84 ms de extremo a extremo con lectura de CSV y preprocesado en CPU; throughput de fondo superior a 1.500 instantaneas/ms en la fase de puntuacion, limitado en produccion por la E/S de disco.

## Comparativa con modelos similares

| Modelo | Enfoque | Tamano | Antelacion de aviso | Falsas alarmas | Licencia | Despliegue |
|---|---|---|---|---|---|---|
| `nasa-ims-bearing-early-warning-mahalanobis` | Estadistico determinista (Mahalanobis ZCA, 44 caracteristicas fisicas) | 2,89 KB | 46,17 h | 0,0/semana en control de 10 dias | Apache 2.0 | CPU, JSON/NumPy, sin deep learning |
| Alarma estatica 3x RMS | Umbral fijo sobre RMS de banda ancha | No aplica | 2,5 h | No disponible | No disponible | SCADA convencional |
| Redes neuronales sobre forma de onda 20 kHz | Deep learning (segun referencia generica de la model card) | No disponible | No disponible | No disponible | No disponible | Requiere runtime de deep learning, mayor peso y despliegue complejo en OT |
| Otras arquitecturas no supervisadas comparadas en la model card | No disponible (se mencionan cuatro en el benchmark) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de los datos concretos de los modelos competidores en la informacion proporcionada, por lo que no se puede ampliar la comparativa con parametros y latencias de terceros.

## Limitaciones y advertencias

- Modelo especifico de un dataset: entrenado y calibrado sobre el NASA IMS Run-to-Failure con rodamientos Rexnord ZA-2115 a 2.000 RPM; las frecuencias de fallo (BPFO 236,4 Hz, BPFI 296,9 Hz, BSF 139,9 Hz) y los umbrales de salud solo son validos para esa geometria y regimen de giro. Usarlo en otras referencias exige recalibrar las frecuencias y volver a fijar los parametros del manifold.
- Rendimiento reportado con 0 descargas y 0 likes: no hay validacion independiente ni verificacion por terceros de los resultados publicados por el autor.
- Atribucion de causa raiz del 70,98 %: aproximadamente tres de cada diez alertas no apuntan al rodamiento correcto, lo que exige una verificacion fisica antes de sustituir componentes.
- No hay informacion sobre comportamiento con ruido de sensor, cambios de carga, regimenes variables de velocidad o rodamientos con dano en elementos distintos a los del manifold de entrenamiento.
- Al ser un detector estadistico sobre caracteristicas extraidas, no detecta fallos que no se materialicen en las 11 caracteristicas fisicas seleccionadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, con atribucion y sin garantias; no se indica restriccion adicional por region o sector.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe el de alerta espuria si la distribucion del ruido de fondo del rodamiento cambia sin que haya fallo real; el requisito de persistencia de 3 instantaneas y el enfriamiento de 6 horas mitigan el problema, no lo eliminan.
- La ficha no dispone de informacion sobre el conjunto completo de datos de entrenamiento, hiperparametros de las cuatro arquitecturas comparadas ni sobre validacion en plantas reales distintas del dataset IMS.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/arunjmisra2273/nasa-ims-bearing-early-warning-mahalanobis
- Repositorio de entrenamiento, EDA y reproducibilidad: https://github.com/arunjmisra2273/bearing-early-warning
- Dataset de referencia NASA IMS Run-to-Failure Bearing Dataset: no disponible enlace directo en la informacion proporcionada
