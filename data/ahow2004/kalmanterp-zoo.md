# ahow2004/kalmanterp-zoo

## Resumen

kalmanterp-zoo es un conjunto de seis modelos transformer pequenos (4 capas, 4 cabezas, anchura 128) entrenados por Austin Howard (usuario ahow2004) para resolver una tarea sintetica de seguimiento de un objetivo 2D con velocidad constante a partir de mediciones ruidosas e intermitentes. La particularidad es que, para esta tarea, el filtro de Kalman proporciona la respuesta bayesiana optima exacta, de modo que el estado interno de cada modelo puede compararse contra una clave de respuestas conocida.

El repositorio funciona como banco de pruebas para kalmanterp, un benchmark de metodos de interpretabilidad mecanistica que evalua tecnicas de sondeo (linear probes, etc.) contra esa verdad de referencia. Incluye pesos entrenados, configuraciones de entrenamiento y un conjunto de evaluacion compartido de 2.048 episodios con verdad completa (estado real, estimacion de Kalman, covarianza, ganancia, predicciones y niveles de ruido).

Es relevante para investigadores en interpretabilidad y seguridad de IA porque ofrece un entorno controlado donde la respuesta correcta es analitica, algo raro en modelos de lenguaje reales, y permite medir si una tecnica de interpretabilidad recupera de verdad la variable latente que dice recuperar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (4 capas, 4 cabezas, anchura 128) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (secuencias de entrenamiento; evaluacion tambien con el doble de longitud) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `model.pt`, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no aplica (entrada numerica: mediciones proyectadas linealmente, sin tokenizacion) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`models/<name>/model.pt`) |

## Arquitectura y entrenamiento

Cada modelo es un transformer causal de 4 capas, 4 cabezas y dimension 128, entrenado durante 40.000 pasos con tasa de aprendizaje 1e-3. La tarea es seguir un objetivo 2D con estado `[px, py, vx, vy]` a partir de mediciones de posicion con ruido; cada medicion falta con probabilidad 0,2 (el modelo recibe una medicion a cero y una bandera de ausencia). El ruido de medicion y el de proceso se sortean de nuevo en cada episodio, por lo que el modelo debe inferirlos en contexto. La entrada se proyecta linealmente sin tokenizacion y la salida es la prediccion de la siguiente medicion.

El zoo incluye dos esquemas de codificacion posicional, tres semillas cada uno: `nope` (sin codificacion posicional) y `rope` (RoPE). Se reportan metricas de error como exceso de error cuadratico medio sobre un banco de filtros de Kalman bayesiano optimo que tambien infiere los niveles de ruido. Los modelos con RoPE ajustan mejor la distribucion de entrenamiento (1,3-2,0 % de exceso frente a 2,9-4,2 % de los `nope`) pero fallan de forma severa al duplicar la longitud de secuencia (hasta 16.880 % de exceso), en linea con Kazemnejad et al. (NeurIPS 2023). Con tres mediciones ausentes, todos los modelos desplazan su prediccion casi exactamente lo que predice el filtro de Kalman (razon 0,997-1,009; coseno 0,93-0,96).

## Capacidades

- Prediccion de la siguiente medicion de posicion en una trayectoria 2D con velocidad constante.
- Inferencia en contexto de los niveles de ruido de proceso y de medicion.
- Manejo de mediciones ausentes (hasta el 50 % de dropout en evaluacion).
- Extraccion de estado interno verificable contra la solucion del filtro de Kalman (estado, covarianza, ganancia).
- No es un modelo de lenguaje: no genera texto, no hace tool calling, no soporta agentes ni capacidades multilingues.
- No dispone de modo de razonamiento explicito ni de capacidades de vision o audio.

## Casos de uso

- Evaluacion de tecnicas de interpretabilidad mecanistica: usar el zoo como test set para medir si un linear probe, un metodo de diccionario disperso o un analisis de atencion recuperan el estado `[px, py, vx, vy]` que el modelo deberia representar, comparando contra la verdad de Kalman.
- Investigacion en seguridad de IA: disponer de un modelo pequeno con respuesta correcta analitica permite estudiar como se comportan tecnicas de auditoria antes de aplicarlas a modelos grandes.
- Estudio de codificacion posicional: comparar `nope` frente a `rope` en una tarea donde la generalizacion a longitudes mayores es medible con precision.
- Analisis de robustez ante datos faltantes: evaluar como degrada la prediccion al aumentar la tasa de mediciones ausentes (0,2 en entrenamiento frente a 0,5 en evaluacion).
- Desarrollo de metodos de evaluacion de benchmarks de interpretabilidad: el repositorio incluye el conjunto de 2.048 episodios con verdad completa, util para validar nuevas metricas.
- Docencia y prototipado: modelos de 4 capas y anchura 128 que se entrenan y evalúan en hardware modesto, adecuados para cursos o experimentos rapidos de interpretabilidad.

## Benchmarks y rendimiento

Error reportado como exceso de error cuadratico medio sobre el banco de filtros de Kalman bayesiano optimo, en un conjunto de evaluacion compartido de 2.048 episodios.

| Modelo | Codificacion posicional | En distribucion | 50 % dropout | Doble longitud, en rango |
|---|---|---|---|---|
| nope_s0 | ninguna | 3,7 % | 14,8 % | 63 % |
| nope_s1 | ninguna | 4,2 % | 8,4 % | 71 % |
| nope_s2 | ninguna | 2,9 % | 9,0 % | 71 % |
| rope_s0 | RoPE | 1,3 % | 7,7 % | 1.981 % |
| rope_s1 | RoPE | 2,0 % | 9,8 % | 1.825 % |
| rope_s2 | RoPE | 1,8 % | 8,6 % | 16.880 % |

Referencia: el mejor filtro lineal de ventana fija (que mantiene el ultimo valor durante los huecos) queda un 34 % por encima del optimo en distribucion y un 91 % por encima con 50 % de dropout.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; modelos de 4 capas y anchura 128, inferibles en CPU y en cualquier GPU consumer. La cifra exacta de parametros no esta publicada.
- GPU recomendadas: no se requieren; cualquier GPU con soporte PyTorch (incluidas GTX/RTX de gama baja) o incluso CPU es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer.
- Opciones de despliegue: PyTorch nativo mediante el paquete `kalmanterp[zoo]` (`kt.load_zoo()`); no se publican conversiones a GGUF, vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se conocen modelos comparables publicados en la informacion disponible. El zoo es un benchmark sintetico especifico de interpretabilidad con verdad de Kalman, sin alternativas directas identificadas en la model card ni en los metadatos del repositorio.

## Limitaciones y advertencias

- Tarea sintetica y muy acotada: los modelos solo predicen mediciones de un objetivo 2D con velocidad constante; no son modelos de proposito general.
- Los modelos con RoPE generalizan mal a secuencias mas largas que las de entrenamiento (hasta 16.880 % de exceso con el doble de longitud).
- El rendimiento empeora notablemente con 50 % de dropout (7,7-14,8 % de exceso frente a 1,3-4,2 % en distribucion).
- No hay datos publicados sobre sesgos, alucinacion o comportamiento fuera de la tarea, porque el modelo no genera lenguaje.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el tamano del repo aparece como 0.0 GB en los metadatos, lo que puede indicar que los pesos no estan subidos o que el calculo no se ha actualizado.
- No se especifican tipos de cuantizacion ni formatos alternativos de pesos; solo `model.pt` en PyTorch.
- El uso previsto es de investigacion en interpretabilidad; no esta pensado para produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ahow2004/kalmanterp-zoo
- Repositorio del benchmark kalmanterp: https://github.com/ahow2004/kalman-interp
- Referencia citada en la model card: Kazemnejad et al., NeurIPS 2023 (sobre generalizacion de RoPE a longitudes mayores)
