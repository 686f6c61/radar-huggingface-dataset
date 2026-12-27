# JasonYANG170/PCB-Color-Silk-RKNN

## Resumen

PCB-Color-Silk-RKNN es un paquete de inferencia para Rockchip NPU orientado a la selección automatica de composicion de ilustraciones destinadas a serigrafia (silkscreen) en placas de circuito impreso (PCB). Lo publica el usuario JasonYANG170 y forma parte de una familia junto a una version generica y una version para Intel NPU. El objetivo es resolver un problema muy concreto de EDA: dado un diseno de placa y una ilustracion de partida, calcular la region imprimible, encuadrar la imagen segun el contorno de la placa y esquivar pads, taladros, componentes y serigrafia preexistente, generando un PNG transparente importable en EasyEDA Pro (JLCEDA).

Tecnicamente no es un modelo de lenguaje ni un difusor, sino un modelo de regresion de layout: un unico ONNX (`models/layout.onnx`) del que se compilan dos variantes RKNN en FP16 para RK3576 y RK3588 con RKNN Toolkit2 2.3.2. El modelo devuelve 91 coeficientes de composicion que se ejecutan en el NPU; la extraccion de caracteristicas, el recorte y la verificacion de margenes se hacen en CPU. El repositorio ocupa 0.0 GB y esta marcado con el pipeline `image-to-image` y el idioma chino.

Es relevante ahora porque ejemplifica una tendencia practica: portar utilidades de EDA asistida por IA a NPUs de bajo consumo (RK3576/RK3588) para despliegue en placa ARM64, sin depender de GPU ni de servicios en la nube. Las cifras de validacion del autor indican una concordancia numerica alta con la referencia NumPy en simulador, aunque no hay aun verificacion en hardware fisico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de regresion de layout (ONNX) compilado a RKNN; devuelve 91 coeficientes de composicion |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada de imagen y datos de placa) |
| Tipos de cuantizacion | FP16 en los ficheros RKNN precompilados; ONNX de origen sin cuantizar |
| Idiomas soportados | chino (`zh`) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`models/layout.onnx`), RKNN (`layout.rknn` para RK3576 y RK3588), FP16 |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo de layout: solo documenta la interfaz de entrada y salida. La entrada es la top-view de una placa (convertida desde Gerber a JSON) y una ilustracion base; a partir de ahi el modelo predice 91 coeficientes de regresion que definen el encuadre. El ejecutable `run_device.py` calcula el area imprimible, aplica el encuadre respetando el contorno de la placa, evita pads, orificios, componentes y serigrafia existente, y emite un PNG transparente listo para importar en EasyEDA Pro. El NPU ejecuta solo esa regresion; el preprocesado, las caracteristicas y la revision de distancias se ejecutan en CPU.

El paquete se distribuye como dos `layout.rknn` FP16 compilados con RKNN Toolkit2 2.3.2 desde el mismo `layout.onnx`, con objetivos RK3576 y RK3588. En la validacion, ambos objetivos simulados se comparan sobre cinco conjuntos de entrada con un error absoluto maximo inferior a 0,00082, y el PNG generado coincide byte a byte con el resultado de NumPy en el mismo entorno. El autor indica explicitamente que no hay pruebas en placa real, por lo que no se garantizan cifras de latencia o memoria en dispositivo. El repositorio tambien incluye un flujo opcional de generacion texto-a-imagen en ARM64 sobre CPU con FLUX.2 Klein, Qwen3 y VAE descargables por separado, ajenos al modelo RKNN.

## Capacidades

- Regresion de composicion para serigrafia sobre PCB: predice 91 coeficientes de encuadre.
- Calculo del area imprimible a partir de datos de placa y contorno de board frame.
- Evitacion de zonas prohibidas: pads, orificios, componentes y serigrafia preexistente.
- Generacion de PNG transparente importable en EasyEDA Pro.
- Seleccion automatica del chip segun device tree (`rk3576` o `rk3588`), con seleccion manual por parametro.
- Flujo con soporte para placas personalizadas (`--board my-board.json`) y arte de entrada propio.
- Flujo opcional de texto-a-imagen en ARM64 sobre CPU con modelos descargables aparte.
- No incluye tool calling, agentes, razonamiento multi-paso, vision general ni dialogo; su ambito es exclusivamente el encuadre de arte sobre PCB.

## Casos de uso

- Serigrafia decorativa de placas: a partir de una ilustracion y del contorno de la placa, el modelo calcula un encuadre que maximiza el area visible sin invadir zonas de soldadura, lo que acelera la produccion de placas personalizadas con branding o arte.
- Prototipado rapido con EasyEDA Pro: el PNG transparente generado se importa directamente en el editor, evitando el retoque manual del encuadre en cada iteracion de diseno.
- Verificacion de cumplimiento de distancias: la revision de margen posterior en CPU (revision de espaciado) permite detectar si el encuadre entra en conflicto con pads u orificios antes de mandar a fabricar.
- Despliegue en placa ARM64 sin GPU: RK3576 y RK3588 son SoCs habituales en equipos embebidos y SBC; ejecutar la regresion en su NPU permite usar la herramienta en laboratorio o taller sin dependencia de un PC con GPU.
- Automatizacion de lineas de variantes: procesar en lote varias placas y varias ilustraciones (los ejemplos documentados incluyen seis grupos tematicos como el paisaje de montanas) para generar rapidamente previsualizaciones de serigrafia.
- Integracion en pipelines de fabricacion: si se automatiza la conversion Gerber a JSON, el modelo puede formar parte de un pipeline que produzca arte final listo para fabricacion, con el encuadre recalcuado por placa.
- Escenarios educativos y de demostracion de NPU: el proyecto sirve como ejemplo practico de despliegue de un modelo ONNX sobre RKNN Toolkit2 en ARM64, con scripts de auxilio (`run_device.py`, `--layout-device`) y comparativa frente a referencia NumPy.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica publicada corresponde a validacion numerica interna: error absoluto maximo inferior a 0,00082 sobre cinco conjuntos de entrada en los simuladores RK3576 y RK3588, y coincidencia byte a byte del PNG generado frente a la referencia NumPy en el mismo entorno (datos en `models/rockchip/validation.json` y `docs/device_metrics.json`). No hay datos de latencia, throughput ni memoria en placa fisica.

## Requisitos de hardware

- VRAM o memoria: no disponible. Los ficheros RKNN se ejecutan en NPU y el repo ocupa 0.0 GB; el peso exacto del modelo y su uso de memoria no se documentan.
- GPU: no aplica para los ficheros RKNN. El modelo esta compilado para NPU integrada en Rockchip RK3576 y RK3588, y existe una variante para Intel NPU en otro repositorio.
- Cabe en SoC de bajo consumo: si, disenado para RK3576 y RK3588 (ARM64). No se garantiza ni se promete memoria o velocidad en dispositivo.
- Opciones de despliegue: `rknn-toolkit-lite2==2.3.2` con `librknnrt.so` y driver RKNPU del sistema, Python 3.11 en Linux ARM64 mediante `requirements-rk.txt` y `run_device.py`. Para validacion en escritorio, RKNN Toolkit2 en simulador.
- Flujo opcional texto-a-imagen en ARM64 sobre CPU con FLUX.2 Klein, Qwen3 y VAE descargables aparte; requiere mas recursos que la regresion de layout, pero el repositorio no publica cifras.
- Latencia y throughput: no disponible. El autor advierte explicitamente que no ofrece compromisos de velocidad ni de memoria en placa.

## Comparativa con modelos similares

| Aspecto | PCB-Color-Silk-RKNN | PCB-Color-Silk (generica) | PCB-Color-Silk-Intel-NPU |
|---|---|---|---|
| Objetivo | Rockchip RK3576/RK3588 (NPU) | Version generica | NPU Intel |
| Formato | ONNX + RKNN FP16 | no disponible en la informacion | no disponible en la informacion |
| Tarea | Regresion de layout para serigrafia en PCB | Igual | Igual |
| Entrada/salida | Placa + ilustracion -> PNG transparente para EasyEDA Pro | Igual (mismo proyecto) | Igual (mismo proyecto) |
| Licencia | no disponible | no disponible | no disponible |
| Validacion | Simulador RKNN Toolkit2 2.3.2; error max < 0,00082; sin prueba en placa | no disponible | no disponible |

El repositorio enlaza tambien al proyecto general y al ejemplo de seis grupos tematicos; no se han localizado modelos comparables de terceros para esta tarea concreta de layout de serigrafia sobre PCB.

## Limitaciones y advertencias

- No verificado en hardware fisico: el autor senala que las pruebas son en simulador RKNN Toolkit2 2.3.2 y no en placa; no hay compromisos de rendimiento ni memoria.
- Ambito muy restringido: solo regresion de composicion (91 coeficientes); no es un modelo generativo ni de vision general.
- Idioma y dataset: etiqueta de idioma `zh`; la documentacion y los ejemplos estan en chino. No se documentan datos de entrenamiento, composicion del dataset ni metodologia.
- Licencia no disponible: no se puede determinar si permite uso comercial; hay que consultar al autor antes de usarlo en produccion.
- Sesgos: no documentados; al ser un modelo de regresion geometrica el riesgo principal es un encuadre incorrecto sobre placas no representadas en entrenamiento.
- Riesgo de alucinacion: no aplica en sentido generativo, pero un encuadre erroneo podria superponerse a zonas prohibidas si falla la revision CPU posterior; conviene validar visualmente el PNG antes de fabricar.
- Requiere dependencias ARM64 especificas (Python 3.11, `librknnrt.so`, driver RKNPU compatible y RKNN Toolkit Lite2 2.3.2) y la conversion previa de Gerber a JSON en escritorio.
- La generacion texto-a-imagen opcional en CPU exige descargar modelos externos (FLUX.2 Klein, Qwen3, VAE) y no forma parte de los ficheros RKNN.
- Repositorio recien creado (27/12/2026) con 0 descargas y 0 likes: sin comunidad ni soporte contrastado.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/JasonYANG170/PCB-Color-Silk-RKNN)
- [Version generica](https://huggingface.co/JasonYANG170/PCB-Color-Silk)
- [Version para Intel NPU](https://huggingface.co/JasonYANG170/PCB-Color-Silk-Intel-NPU)
- Ejemplos y documentacion en el repositorio: `examples.md`, `docs/rockchip.md`, `docs/board-format.md`, `docs/arm64.md`, `docs/device_metrics.json`, `GUIDE.md`
- Ficheros de modelo: `models/layout.onnx`, `models/rockchip/rk3576/layout.rknn`, `models/rockchip/rk3588/layout.rknn`, `models/rockchip/validation.json`
- Scripts: `run_device.py`, `requirements-rk.txt`
- Paper, blog o demo publicos: no disponible
