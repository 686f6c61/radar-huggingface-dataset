# Carbon787/coilstellaration-per-coil-cvae8-huber-lm10-retry-10

## Resumen

Coilstellaration per-coil CVAE8 es un modelo generativo condicional especializado en el diseno de bobinas para reactores de fusion de tipo stellarator. Lo desarrolla el usuario Carbon787 y se distribuye bajo licencia MIT en formato ONNX. No es un modelo de lenguaje: es un VAE condicional (CVAE) que predice coeficientes de Fourier e intensidades de corriente de bobinas a partir de una frontera de plasma, requisitos de ingenieria, periodicidad de campo y numero de bobinas.

El modelo forma parte del ecosistema CoilStellaration impulsado por Proxima Fusion, que publico la representacion por bobina, los datos de entrenamiento y el benchmark de evaluacion. La relevancia actual reside en que automatiza una etapa costosa del diseno de stellarators: la generacion de geometrias de bobina que satisfagan simultaneamente error de campo, curvatura y holguras fisicas, sustituyendo busquedas manuales por generacion aprendida mas refinamiento numerico.

La variante concreta combina el CVAE con un solver Levenberg-Marquardt que intenta hasta 11 juegos de bobinas generados con semillas PCG64 fijas, aplicando como maximo diez actualizaciones LM por arranque (110 en total por caso). El checkpoint liberado (43.000) se selecciono por energia de validacion sobre 145.164 disenos de entrenamiento de forma variable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE condicional (CVAE) con decodificador compartido para coeficientes de Fourier y corrientes |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX) |
| Idiomas soportados | no aplica |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un VAE condicional con decodificador compartido que mapea una representacion condicional (frontera de plasma, requisitos de ingenieria, periodicidad de campo y numero de bobinas) junto con un latente gaussiano estandar de ocho dimensiones por ranura de bobina hacia coeficientes de Fourier e intensidades de corriente. El refinamiento utiliza modos de Fourier de -6 a +6 y normaliza las corrientes activas a media absoluta unitaria.

El entrenamiento se realizo sobre 145.164 disenos de forma variable del dataset proxima-fusion/coilstellaration, con funcion de perdida Huber (umbral de una unidad estandarizada) y peso KL de dos. El checkpoint 43.000 se selecciono por energia de validacion, y la seleccion de hiperparametros empleo un panel de desarrollo de 51 casos sobre fronteras del lado de entrenamiento. La innovacion practica es el acoplamiento con un solver Levenberg-Marquardt que evalua hasta 11 arranques con semillas PCG64 deterministas (87032 y 93417-93426), con comprobacion densa de error de campo, curvatura y dos holguras, deteniendose cuando la peor relacion de restriccion estimada es menor o igual a uno.

## Capacidades

- Generacion de geometrias de bobina (coeficientes de Fourier) e intensidades de corriente condicionadas a una frontera de plasma dada.
- Soporte de configuracion de forma fija y variable con el mismo modelo.
- Manejo de numero variable de bobinas y periodicidad de campo como entradas de condicionamiento.
- Refinamiento numerico integrado mediante Levenberg-Marquardt con comprobaciones densas de restricciones fisicas.
- Generacion multi-arranque determinista (11 semillas fijas) con criterio de parada por relacion de restriccion.
- No soporta tool calling, agentes, razonamiento multi-paso en lenguaje natural ni capacidades multilingues.

## Casos de uso

- Diseno automatizado de bobinas en stellarators: dado un contorno de plasma objetivo, el modelo genera candidatos de bobina que el solver refina hasta cumplir error de campo, curvatura y holguras, reduciendo el ciclo iterativo manual.
- Exploracion de espacio de diseno: las 11 semillas deterministas permiten barridos reproducibles sobre configuraciones de periodicidad y numero de bobinas para estudiar sensibilidad.
- Generacion de datasets sinteticos de bobinas: sirve como generador para aumentar corpus de entrenamiento de otros modelos de ingenieria de fusion.
- Validacion de requisitos de ingenieria: integrable en pipelines que verifiquen holguras y curvatura antes de simulaciones magnetohidrodinamicas costosas.
- Prototipado rapido en investigacion: al estar en ONNX y con licencia MIT, se puede desplegar en entornos de laboratorio sin dependencias propietarias.
- Benchmarking reproducible: util para comparar estrategias de generacion y refinamiento contra el benchmark CoilStellaration de Proxima Fusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repo es 0,0 GB y no se detalla el numero de parametros).
- GPU recomendadas: no disponible; al ser un CVAE de tamano moderado es probable que quepa en GPU consumer, pero no hay datos confirmados.
- Cabe en consumer GPU: no confirmado.
- Opciones de despliegue: ONNX Runtime (formato nativo); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; el coste dominante es el solver LM (hasta 110 actualizaciones por caso).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carbon787/coilstellaration-per-coil-cvae8-huber-lm10-retry-10 | CVAE + LM | no disponible | no aplica | MIT | ONNX en HF |
| a-hernandez/coilstellaration-net-lm | Red + LM (base del solver) | no disponible | no aplica | MIT | HF |
| Modelos de Proxima Fusion (representacion per-coil) | no disponible | no disponible | no aplica | no disponible | benchmark/datos |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de dominio muy especifico (fusion/stellarators); no es util fuera de ese ambito.
- El rendimiento depende del solver LM y de las 11 semillas fijas; casos fuera de la distribucion de entrenamiento pueden no alcanzar relacion de restriccion menor o igual a uno.
- Si todos los arranques fallan, devuelve el endpoint con la menor relacion, que puede seguir violando restricciones.
- Sin datos publicados de benchmarks ni de sesgos; riesgo de sobreajuste a las fronteras del panel de desarrollo (51 casos).
- La licencia MIT permite uso comercial, pero el modelo hereda dependencias del solver CoilStellaration Net LM (tambien MIT); verificar atribuciones.
- No apto para produccion sin validacion fisica externa: las geometrias generadas deben verificarse con simulaciones de campo y ingenieria reales.

## Enlaces

- Hugging Face: https://huggingface.co/Carbon787/coilstellaration-per-coil-cvae8-huber-lm10-retry-10
- Checkpoint base (one-retry): https://huggingface.co/Carbon787/coilstellaration-per-coil-cvae8-huber-lm-240-180-retry-1/tree/4c8a7768a6a6594ba42539054bc1eb9f440a10ab
- Solver CoilStellaration Net LM: https://huggingface.co/a-hernandez/coilstellaration-net-lm/tree/f731426d0018617d100332691b1054d390c74c20
- Dataset: proxima-fusion/coilstellaration (referenciado en la model card)
