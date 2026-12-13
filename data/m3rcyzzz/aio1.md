# M3rcyzzz/AIO1

## Resumen

AIO1 es una red neuronal preentrenada de aproximadamente 131 millones de parametros desarrollada por el usuario M3rcyzzz, orientada al control avanzado de procesos multivariable (advanced process control, APC). El modelo no es un modelo de lenguaje: su funcion es mapear historiales normalizados de instrumentacion de planta hacia incrementos de variables manipuladas, es decir, actua como una politica de control que decide cuanto mover cada actuador en cada ciclo de control. Se distribuye bajo licencia MIT y en formato safetensors con implementacion en PyTorch.

La relevancia del modelo reside en su enfoque: en lugar de emplear controladores clasicos basados en modelos lineales (MPC, PID) o en identificacion de procesos, AIO1 propone una red entrenada mediante aprendizaje por refuerzo que aprende la politica de control directamente a partir de simulaciones de proceso. El paquete incluye un helper `encode` que construye el paquete de entrada a partir de las medidas, consignas, comandos previos y limites operativos, y una clase `Controller` que produce los incrementos de consigna.

La model card indica que la evaluacion se realiza mediante simulaciones de proceso y que el helper publico soporta entre 1 y 12 variables controladas y entre 1 y 5 variables manipuladas. No se especifican datos sobre el corpus de entrenamiento, el numero de tokens o episodios, ni los idiomas soportados, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red neuronal preentrenada para control de procesos; la model card no detalla capas ni tipo de bloque) |
| Parametros totales | 131.005.519 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera por pasos de control con historiales de instrumentacion) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF, INT8 ni FP8) |
| Idiomas soportados | No disponible (modelo no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La model card describe AIO1 como una red neuronal preentrenada de aproximadamente 131M de parametros cuyo proposito es el control avanzado de procesos multivariable. La entrada es un paquete construido por el helper `encode` que incluye valores actuales y previos de las variables controladas, consignas actuales y previas, escalas, limites inferior y superior, flags de tracking, comando actual y previo, limites de las variables manipuladas, slew rate, emparejamiento (pairing) entre variables, tiempo de muestreo `dt` y signo de la accion de control. La salida de `Controller.step` es un vector de incrementos que se suma al comando previo y se recorta a los limites operativos.

El modelo se presenta con la etiqueta de pipeline `reinforcement-learning`, lo que sugiere que la politica se obtuvo mediante aprendizaje por refuerzo sobre simulaciones de proceso. No se detalla en la informacion disponible el numero de episodios de entrenamiento, la composicion del dataset, el algoritmo de RL empleado (PPO, SAC, DDPG u otro), ni si hubo etapas de ajuste supervisado. Tampoco se documentan innovaciones tecnicas como atencion lineal o decodificacion especulativa, que no aplican al dominio de control. La evaluacion se realiza, segun el autor, mediante simulaciones de proceso, sin que se publiquen curvas de aprendizaje ni metricas de seguimiento de consigna.

## Capacidades

- Generacion de acciones de control multivariable: produce incrementos de variables manipuladas a partir de historiales de instrumentacion normalizados.
- Soporte de 1 a 12 variables controladas y de 1 a 5 variables manipuladas por instancia de controlador.
- Manejo de restricciones operativas: limites inferior y superior de consigna, limites de actuador (`u_low`, `u_high`), slew rate (`du_max`) y signo de accion.
- Soporte de emparejamiento (pairing) entre variables controladas y manipuladas, lo que permite configurar que actuador afecta a que medida.
- Control multi-paso: el controlador puede reutilizarse en pasos sucesivos aportando medidas, consignas y comandos previos.
- Parametrizacion por tiempo de muestreo (`dt`) explicito en el paquete de entrada.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento, al no ser un modelo de lenguaje.

## Casos de uso

- Control de columnas de destilacion: el modelo puede gestionar la relacion entre temperaturas de platos, reflujo y rehervidor usando hasta 12 variables controladas y 5 manipuladas, respetando limites de valvula y slew rate para evitar movimientos bruscos.
- Regulacion de reactores quimicos: con el emparejamiento configurable y los limites operativos, AIO1 puede mantener temperatura y presion dentro de banda ajustando caudales de refrigerante y alimentacion en cada ciclo de 60 s.
- Control de hornos y calderas: el soporte de `tracking` y de limites de consigna permite seguir rampas de temperatura con saturacion de actuadores y proteccion frente a sobreoscilacion.
- Bombas y sistemas de bombeo: la politica puede coordinar varias bombas (hasta 5 manipuladas) para mantener presion y nivel, con recorte de comandos a rango [0, 1] y slew rate configurable.
- Prototipado e investigacion en APC: al ser un modelo pequeno (131M parametros, repo de 3,7 GB) y con licencia MIT, sirve como base para experimentar con control por RL en simuladores como AIOGym2 antes de desplegar en planta.
- Benchmarking de controladores: el modelo puede emplearse como referencia en comparativas frente a MPC o PID sobre las mismas simulaciones de proceso, reutilizando el mismo paquete de entrada.
- Educacion y formacion: el ejemplo de uso incluido en la model card permite montar un lazo de control completo en CPU en pocas lineas, util para cursos de control de procesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica unicamente que la evaluacion se realiza mediante simulaciones de proceso, sin cifras de seguimiento de consigna, error estacionario, tiempo de establecimiento ni comparativas con controladores clasicos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 131M parametros en FP32, los pesos ocupan aproximadamente 0,52 GB; en FP16, unos 0,26 GB. El repo completo pesa 3,7 GB, por lo que el espacio en disco debe contemplarse aparte.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; una RTX 3060, RTX 4090, A100 o H100 cubren el modelo con holgura. El ejemplo de la model card se ejecuta en CPU (`device="cpu"`).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante), e incluso en CPU para inferencia por pasos.
- Opciones de despliegue: el autor proporciona `modeling_aio` con `M.load` y `M.Controller`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo. La dependencia es PyTorch, NumPy, safetensors y huggingface_hub.
- Latencia y throughput: no disponibles. Al ser un controlador por pasos con `dt` configurable (60 s en el ejemplo), la latencia por inferencia es irrelevante frente al periodo de muestreo del proceso.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada modelos publicos comparables de control avanzado de procesos multivariable con pesos abiertos y licencia permisiva. Las alternativas habituales en el dominio (MPC basado en modelo, PID, controladores de fabricante) no son redes neuronales preentrenadas y no permiten una comparacion directa de parametros, contexto o licencia.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado en simulaciones de proceso; no se documenta validacion en planta real, por lo que su uso en produccion requiere pruebas piloto y supervision de ingenieria de control.
- No se especifican los procesos, rangos de operacion ni condiciones de entrenamiento, lo que impide conocer el dominio de validez de la politica.
- No hay informacion sobre sesgos, pero al ser un modelo de control, el riesgo principal es la extrapolacion fuera de la region de entrenamiento, que puede producir acciones erroneas o inestabilidad del lazo.
- El helper `encode` limita a 12 variables controladas y 5 manipuladas; configuraciones mayores no estan soportadas por la interfaz publica.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad de seguridad del proceso recae en el integrador.
- No se documentan cuantizaciones ni formatos alternativos a safetensors, lo que limita el despliegue en entornos sin PyTorch.
- El modelo no procesa lenguaje natural ni imagenes; cualquier expectativa de uso como LLM o modelo multimodal es incorrecta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/M3rcyzzz/AIO1
- Modelo en ModelScope: https://www.modelscope.cn/models/M3rcyzzz/AIO1
- Repositorio AIOGym2: https://github.com/M3rcyzzz/AIOGym2
- Repositorio Hflash: https://github.com/M3rcyzzz/Hflash
- Progreso en vivo: https://m3rcyzzz.club/aio/
