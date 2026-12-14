# davolu/mamba-116m-python-injection-deser

## Resumen

El modelo `davolu/mamba-116m-python-injection-deser` es un clasificador de seguridad de codigo Python basado en una arquitectura Mamba (state space model) de aproximadamente 116 millones de parametros, desarrollado por el usuario davolu. Su tarea es el analisis estatico a nivel de linea: lee cada linea de codigo junto con una ventana local de 6 lineas anteriores y posteriores, mas la firma de la funcion contenedora, y marca tres categorias concretas de vulnerabilidad: deserializacion insegura, inyeccion de comandos o shell, e inyeccion XSS o de plantillas.

Su relevancia practica reside en que ofrece deteccion de vulnerabilidades en Python ejecutable completamente en CPU, sin salida de codigo a la nube, con un fichero de pesos cuantizado a 4 bits de 63,0 MB y un consumo de RAM de entre 104 y 128 MB. Frente a herramientas clasicas como Bandit o Semgrep, el modelo declara una reduccion notable de falsos positivos: 12,8 falsas alarmas por cada 1.000 lineas limpias, frente a 147,6 de Bandit y 32,3 de Semgrep.

El modelo se distribuye con licencia Apache 2.0, esta orientado a Python y al dominio de codigo, y se enmarca en el pipeline de `text-classification`. El repositorio ocupa 0,1 GB y la model card reporta metricas detalladas tanto sobre un conjunto general de codigo Python como sobre un conjunto de correcciones reales de CVE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (state space model) |
| Parametros totales | 116 millones (segun el identificador del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana local de 6 lineas antes y 6 despues, mas la firma de la funcion contenedora (no se especifica en tokens) |
| Tipos de cuantizacion | 4-bit con grupos de 64 (`model3_int4g64.cr4`); tambien disponible en 4-bit para PyTorch |
| Idiomas soportados | codigo (Python) |
| Licencia | Apache 2.0 |
| Formato de pesos | fichero propietario `.cr4` para el runtime nativo `m3run`; pesos 4-bit para PyTorch |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mamba, es decir, un state space model con seleccion de estado dependiente de la entrada, en lugar de un transformer clasico. Esta eleccion encaja con la naturaleza de la tarea: clasificacion secuencial a nivel de linea con una ventana local acotada, donde el coste cuadratico de la atencion no aporta ventajas claras y si penaliza el rendimiento en CPU. El modelo se ejecuta con un runtime nativo propio, `m3run`, que implementa los pesos en 4 bits con grupos de 64 y logra entre 15,6 y 16,0 lineas por segundo con 4 hilos, frente a 1,47-1,48 lineas por segundo del modelo 4-bit en PyTorch sobre la misma CPU.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se documenta el proceso de evaluacion: se usaron dos conjuntos retenidos, `test_general` (19.383 lineas de codigo Python general etiquetadas por el etiquetador AST del proyecto) y `test_real_cve` (762 lineas de correcciones reales de CVE o advisories con licencias permisivas, con 55 lineas positivas). Los umbrales de decision (inyeccion de comandos 0,81, deserializacion insegura 0,92, XSS/plantillas 0,93) se fijaron sobre el split de validacion y se congelaron antes de evaluar en test. La paridad entre el runtime nativo 4-bit y la version PyTorch 4-bit es total: 0 discrepancias en 2.286 decisiones de umbral sobre `test_real_cve`.

## Capacidades

- Clasificacion a nivel de linea de codigo Python en tres categorias de vulnerabilidad: `unsafe_deser`, `cmd_injection` y `xss_template`.
- Deteccion de deserializacion insegura: `pickle`, `cPickle`, `dill`, `jsonpickle`, `marshal`, `yaml.load` sin loader seguro, `yaml.unsafe_load`, `torch.load` sin `weights_only` y `shelve.open` sobre entrada no literal. No marca loaders seguros como `yaml.safe_load`.
- Deteccion de inyeccion de comandos: `subprocess` con `shell=True`, `os.system`, `os.popen` y `commands.*` con comando no constante (parametro, CLI, dato contaminado, f-string, format o concatenacion). No marca llamadas seguras de `subprocess` con lista de argumentos.
- Deteccion de XSS e inyeccion de plantillas inline: `render_template_string`, `Template(var)`, `from_string(var)`, `Markup` o `mark_safe` sobre datos no constantes, `autoescape=False` y HTML crudo construido desde datos de peticion o parametros.
- Analisis con contexto local: ventana de 6 lineas antes y despues mas la firma de la funcion contenedora.
- Ejecucion completamente offline en CPU, sin envio de codigo a servicios externos.
- No dispone de tool calling, capacidades de agente, generacion de texto libre, vision ni audio: es un clasificador puro.

## Casos de uso

- Integracion en pipelines de CI/CD como paso de revision estatica: el modelo procesa cada fichero Python linea a linea a unas 15,6-16,0 lineas por segundo con 4 hilos y 104-128 MB de RAM, lo que permite ejecutarlo en runners modestos o contenedores sin GPU y bloquear merges cuando se supera un umbral de confianza.
- Revision de codigo en entornos con requisitos de confidencialidad: al ejecutarse completamente offline con un fichero de 63,0 MB, es adecuado para auditorias de codigo propietario donde no se permite enviar fuentes a servicios en la nube.
- Deteccion prioritaria de deserializacion insegura en bases de codigo heredadas: es la comprobacion mas fiable del modelo, con 0,997 de precision y 0,990 de recall en codigo general y 0,889/0,762 en CVE reales, lo que lo hace util para triaje rapido de llamadas a `pickle`, `yaml.load` o `torch.load`.
- Filtrado de falsos positivos sobre alertas de Bandit o Semgrep: con 12,8 falsas alarmas por 1.000 lineas limpias frente a 147,6 y 32,3 respectivamente, puede usarse como segunda opinion para reducir el ruido de herramientas basadas en reglas.
- Escaneo de notebooks y scripts de ciencia de datos: el caso de `torch.load` sin `weights_only` y `pickle.load` es frecuente en entornos de ML, y el modelo lo cubre de forma especifica.
- Pre-revision de plantillas y renderizado HTML en aplicaciones web Python: detecta construcciones inline peligrosas como `render_template_string` o `Markup` sobre datos no constantes, util como primera barrera antes de una revision manual.
- Analisis de parches y correcciones de seguridad: sobre el conjunto `test_real_cve` el modelo alcanza 0,917 de precision micro y 0,600 de recall micro, lo que permite usarlo para verificar que un parche elimina la construccion vulnerable en la linea afectada.

## Benchmarks y rendimiento

Resultados sobre `test_general` (19.383 lineas):

| Comprobacion | Este modelo (4-bit) | Bandit | Semgrep |
|---|---|---|---|
| Deserializacion insegura (2.028 positivos) | 0,997 P / 0,990 R (F0,5 0,996) | 0,948 P / 0,896 R (F0,5 0,937) | 0,875 P / 0,658 R (F0,5 0,821) |
| Inyeccion de comandos (2.305 positivos) | 0,924 P / 0,894 R (F0,5 0,918) | 0,529 P / 0,984 R (F0,5 0,583) | 0,815 P / 0,416 R (F0,5 0,684) |
| XSS / inyeccion de plantillas (244 positivos) | 0,932 P / 0,791 R (F0,5 0,900) | 0,711 P / 0,664 R (F0,5 0,701) | 0,640 P / 0,516 R (F0,5 0,610) |
| Global (micro) | 0,957 P / 0,931 R | 0,660 P / 0,928 R | 0,835 P / 0,529 R |
| Falsas alarmas por 1.000 lineas limpias | 12,8 | 147,6 | 32,3 |

Resultados sobre `test_real_cve` (762 lineas, 55 positivos):

| Comprobacion | Este modelo (4-bit) | Bandit | Semgrep |
|---|---|---|---|
| Inyeccion de comandos (12 positivos) | 0,923 P / 1,000 R (12/12) | 0,917 P / 0,917 R (11/12) | sin alertas / 0,000 R |
| Deserializacion insegura (21 positivos) | 0,889 P / 0,762 R (16/21) | 1,000 P / 0,857 R (18/21) | 1,000 P / 0,524 R (11/21) |
| XSS / inyeccion de plantillas (22 positivos) | 1,000 P / 0,227 R (5/22) | 1,000 P / 0,409 R (9/22) | 0,800 P / 0,364 R (8/22) |
| Global (micro) | 0,917 P / 0,600 R | 0,974 P / 0,691 R | 0,905 P / 0,345 R |
| Falsas alarmas por 1.000 lineas limpias | 4,2 | 1,4 | 2,8 |

Rendimiento del runtime nativo `m3run` con 4 hilos: 15,595 lineas/s sobre `test_general`, 15,979 lineas/s sobre `test_real_cve` y 15,692 lineas/s en caliente sobre `test_real_cve`; RAM pico de 103,9 a 127,7 MB; carga en caliente de 0,043 a 0,058 s. El modelo 4-bit en PyTorch sobre la misma CPU y 4 hilos rinde 1,474-1,484 lineas/s con 2.221-2.649 MB de RAM pico.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para ejecucion en CPU. El fichero de pesos 4-bit ocupa 63,0 MB (63.049.766 bytes).
- RAM estimada: 104-128 MB en pico con el runtime nativo `m3run`.
- GPU recomendadas: no se requiere GPU. No se documentan requisitos ni rendimiento en GPU.
- Cabe en cualquier equipo consumer: es un modelo de ejecucion en CPU con menos de 130 MB de RAM, apto para portatiles, contenedores y runners de CI sin acelerador.
- Opciones de despliegue: runtime nativo `m3run` (recomendado por rendimiento) y version 4-bit en PyTorch. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 15,6-16,0 lineas/s con 4 hilos en el runtime nativo; carga en caliente de 0,043-0,058 s.

## Comparativa con modelos similares

La model card compara el modelo con dos herramientas de analisis estatico basadas en reglas, no con otros modelos de lenguaje:

| Herramienta | Precision micro (test_general) | Recall micro (test_general) | Falsas alarmas / 1.000 lineas | Precision micro (test_real_cve) | Recall micro (test_real_cve) |
|---|---|---|---|---|---|
| Este modelo (Mamba 116M, 4-bit) | 0,957 | 0,931 | 12,8 | 0,917 | 0,600 |
| Bandit | 0,660 | 0,928 | 147,6 | 0,974 | 0,691 |
| Semgrep | 0,835 | 0,529 | 32,3 | 0,905 | 0,345 |

No se dispone de comparacion frente a otros modelos de clasificacion de codigo de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- `xss_template` es una comprobacion de alta precision pero de recall bajo en codigo real: 5 de 22 positivos en `test_real_cve` (22,7%). Muchos parches reales de XSS afectan a ficheros de plantilla o a codigo distribuido en varios puntos que la ventana de una linea no ve. Debe tratarse como una comprobacion inline precisa, no como un buscador completo de XSS.
- El analisis es exclusivamente a nivel de linea y solo para Python, sin flujo de datos entre ficheros.
- El conjunto `test_real_cve` es pequeno y esta concentrado en pocos repositorios (8 de los 12 positivos de inyeccion de comandos provienen de un solo repositorio), por lo que las cifras por comprobacion tienen intervalos de confianza amplios.
- En `test_real_cve`, el modelo obtiene un recall micro de 0,600, inferior al 0,691 de Bandit; en ese conjunto Bandit tiene ademas menos falsas alarmas (1,4 frente a 4,2 por 1.000 lineas limpias).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea (falsos positivos y falsos negativos) en codigo con patrones poco frecuentes o con envoltorios propios alrededor de APIs peligrosas.
- No se documentan sesgos especificos ni comportamiento fuera del dominio de Python.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantia; conviene revisar las obligaciones de la licencia en despliegues de producto.
- El proyecto tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica ausencia de validacion independiente por parte de la comunidad.
- El runtime nativo `m3run` utiliza un formato de pesos propio (`.cr4`); la portabilidad a otras herramientas de inferencia no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davolu/mamba-116m-python-injection-deser
- Fichero de metricas citado en la model card: `metrics_model3.json` (referenciado en el repositorio del modelo; no se proporciona URL directa)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
