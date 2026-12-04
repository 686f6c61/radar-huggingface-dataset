# ainergiz/veacom-ear-finder

## Resumen

VEAcom research ear finder (OtoLocate-Head v5) es una red neuronal convolucional 3D exportada a ONNX que localiza automaticamente ambas cocleas en tomografias computarizadas (TC) de cabeza completa o de ambos huesos temporales. Lo desarrolla el proyecto VEAcom, una herramienta de visualizacion 3D de oido interno, y se distribuye como un grafo ONNX autocontenido que puede ejecutarse en el navegador mediante onnxruntime-web, de modo que la imagen del paciente nunca abandona el dispositivo.

El modelo resuelve un problema concreto de preprocesado: antes de que el modelo de segmentacion de oido interno de VEAcom pueda delinear una coclea, hace falta saber donde esta. Esta red recibe un cubo de 128³ vóxeles de 2 mm de lado (256 mm por arista) y devuelve mapas de calor y desplazamientos de refinamiento para las cocleas izquierda y derecha. Es un componente de investigacion, no un producto clinico, y su interes actual reside en que ejemplifica el patron de despliegue de IA medica en local (ONNX, fp16, navegador) con un protocolo de validacion cruzada espejo bastante estricto.

Se trata de un modelo pequeno y especializado: no es un modelo de lenguaje ni un modelo fundacional, sino una cabeza de deteccion entrenada sobre un conjunto limitado de TC de cabeza y cuello. Su relevancia practica es acotada pero clara para quien construya visores radiologicos o pipelines de segmentacion anatomica que necesiten un paso de localizacion robusto y ejecutable en el cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional 3D (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de `[1, 1, 128, 128, 128]` |
| Tipos de cuantizacion | Pesos en fp16 (`otolocate_head_v5_ccby_fp16.onnx`); no se documentan otras variantes |
| Idiomas soportados | no aplica (modelo de imagen medica) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (un unico archivo) |

## Arquitectura y entrenamiento

El modelo es una red convolucional 3D que opera sobre un unico canal de entrada: un cubo de 128³ vóxeles con resolucion de 2 mm, orientado segun los ejes superior, anterior y derecha del paciente, con valores HU recortados al rango -1024 a 3071 y reescalados a -1..1. La salida tiene forma `[1, 8, 64, 64, 64]`: ocho canales que combinan mapas de calor (heat-map) por coclea y offsets de refinamiento de posicion. La reduccion espacial de 128 a 64 sugiere una salida a media resolucion con refinamiento posterior mediante los offsets. No se detalla el numero de capas, el tipo de bloques (residuales, U-Net, etc.) ni el numero de parametros.

El entrenamiento combina dos fuentes. Por un lado, 35 TC de planificacion de radioterapia de 34 pacientes del conjunto head and neck de DeepMind sobre TCIA (Nikolov et al. 2018), con cada coclea delineada; el split es por paciente: 16 para entrenamiento, 6 para monitorizacion y 13 reservados para test. Por otro, 200 TC de cabeza y cuello de TotalSegmentator-CT-Lite (Wasserthal et al. 2023) sin marcar, usados en preentrenamiento, y 153 de ellos reutilizados en una segunda ronda con las propias respuestas confiadas de la red (autoentrenamiento o pseudoetiquetado). No se documenta el uso de RLHF ni de tecnicas de alineacion, logicamente fuera de lugar en este dominio.

La innovacion operativa no esta en la arquitectura sino en el protocolo de inferencia que VEAcom impone alrededor del grafo: enmarca el cubo sobre el craneo, procesa la imagen y su reflejo especular, y solo acepta el par de cocleas si cumple restricciones anatomicas (separacion de 50 a 115 mm, coclea derecha al menos 40 mm a la derecha de la izquierda, alturas dentro de 35 mm) y de confianza (pico de 0,65 o mas por coclea y coincidencia dentro de 3,5 mm en la imagen espejo). Si no se cumplen, se pide al usuario que recorte manualmente alrededor de un oido.

## Capacidades

- Localizacion automatica de ambas cocleas en TC de cabeza completa o de ambos huesos temporales, devolviendo mapas de calor y offsets de refinamiento.
- Deteccion con validacion por simetria especular: la prediccion se contrasta con la obtenida sobre la imagen reflejada.
- Filtrado de plausibilidad anatomica integrado en el flujo de VEAcom (distancias, alturas y separacion minima entre cocleas).
- Ejecucion en el navegador mediante onnxruntime-web, sin envio de datos a servidores.
- Ejecucion en el equipo local del radiologo, con el archivo ONNX fijado por version y rechazo de cualquier otra variante.
- Entrada estrictamente fija (128³ vóxeles a 2 mm); no admite otras resoluciones ni tamanos de cubo sin reescalado externo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de vision medica de proposito unico.

## Casos de uso

- Visores radiologicos de oido interno: integrar el grafo ONNX como paso previo de localizacion antes de ejecutar un modelo de segmentacion de coclea, de modo que el usuario no tenga que recortar manualmente la region de interes.
- Herramientas de escritorio con privacidad estricta: al ejecutarse en local o en el navegador, permite procesar TC sin subirlos a la nube, lo que encaja en entornos con requisitos de proteccion de datos sanitarios.
- Investigacion en segmentacion anatomica: usar el finder como baseline de localizacion de coclea para comparar con otros detectores o para generar candidatos iniciales en pipelines de anotacion semiautomatica.
- Preprocesado en estudios de planificacion de radioterapia de cabeza y cuello: localizar ambas cocleas para restringir el volumen de tratamiento o para verificar delimitaciones existentes.
- Prototipos de docencia en imagen medica: demostrar en un navegador el flujo completo de inferencia ONNX sobre volumenes 3D sin infraestructura de GPU.
- Validacion de calidad de anotaciones: contrastar las delineaciones de un oncologo o radiologo con la localizacion predicha y detectar desplazamientos superiores a unos pocos milimetros.
- Filtro de admision en pipelines de segmentacion: descartar automaticamente estudios que no contienen ambas cocleas o cuya calidad no permite una localizacion fiable, evitando ejecutar el modelo de delineacion sobre entradas invalidas.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del test sobre 13 pacientes reservados (26 oidos):

| Metrica | Resultado |
|---|---|
| Error mediano de localizacion respecto al centro de la delineacion revisada por oncologo | 1,22 mm |
| Error maximo de localizacion | 2,28 mm |
| Diferencia mediana entre delineaciones de radiologos sobre las mismas exploraciones | 0,55 mm |
| Pares plausibles en el test | 13 de 13 |
| Pico medio de confianza en el test | 0,94 |
| Falso positivo en cubo de cerebro sin oidos (TotalSegmentator) | par plausible con picos de 0,31 y 0,17 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el grafo opera sobre un volumen de 128³ vóxeles en fp16 y el repositorio ocupa 0,0 GB, por lo que la huella es muy reducida y cabe holgadamente en cualquier GPU consumer reciente.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime (CUDA o DirectML) o incluso CPU es suficiente para un unico volumen por inferencia.
- GPU consumer: si, el modelo esta disenado para ejecutarse en el equipo del usuario, incluido el navegador.
- Opciones de despliegue: onnxruntime-web (navegador), ONNX Runtime nativo (CPU o GPU), y cualquier runtime compatible con ONNX; VEAcom fija el archivo exacto y rechaza otras variantes.
- Latencia y throughput: no disponibles. Al procesarse un solo cubo por estudio y requerirse dos pasadas (imagen y espejo), la latencia esperada es de segundos en CPU y menor en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| VEAcom ear finder (OtoLocate-Head v5) | CNN 3D de localizacion de coclea | Cubo 128³ a 2 mm | CC BY 4.0 | ONNX publico en Hugging Face |
| TotalSegmentator | Segmentacion multi-organo (incluye oido interno) | TC completo | CC BY 4.0 (pesos) | Codigo y pesos publicos |
| Modelo de oido interno de VEAcom | Segmentacion de coclea | Region recortada | no disponible | No publicado en este repositorio |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo exclusivamente de investigacion: no esta validado para uso clinico y la model card lo declara explicitamente.
- Test limitado a 13 pacientes de un unico conjunto de TC de cancer de cabeza y cuello; no se ha probado en ninos, en TC de hueso temporal de corte fino ni en TC tras cirugia de oido.
- Puede producir un par de cocleas plausible en estudios sin ambos oidos: en un cubo de cerebro extraido de TotalSegmentator genero una pareja con picos de 0,31 y 0,17, motivo por el que VEAcom exige umbrales de confianza y coincidencia especular.
- El modelo de oido interno de VEAcom aun no ha delineado ningun oido a partir de este finder sobre un TC real; el unico TC de cabeza completa probado tenia 1,5 mm de corte, demasiado grueso para ese modelo.
- VEAcom solo lo ejecuta en exploraciones de 120 mm o mas en el eje derecha-izquierda del paciente.
- Entrada fija de 128³ vóxeles a 2 mm: resoluciones distintas requieren reescalado externo, lo que puede degradar la precision.
- El codigo de entrenamiento no esta publicado, lo que dificulta la reproducibilidad y la auditoria del modelo.
- Los TC de TCIA usados para las exploraciones marcadas estan actualmente bajo licencia restringida (diciembre de 2026), con acuerdo firmado; ni el repositorio ni VEAcom distribuyen esas imagenes, pero conviene tenerlo en cuenta al reutilizar el modelo.
- Licencia CC BY 4.0: permite uso comercial con atribucion al proyecto VEAcom, a Nikolov et al. 2018, a TCIA (Head-Neck Cetuximab, Bosch et al. 2015; TCGA-HNSC, Zuley et al. 2016) y a Wasserthal et al. 2023.
- Riesgo de falsos positivos en estudios atipicos o con anatomias alteradas; el protocolo de VEAcom mitiga pero no elimina este riesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ainergiz/veacom-ear-finder
- Repositorio de VEAcom: https://github.com/veacom-viewer/veacom
- Conjunto de TC de DeepMind sobre TCIA: https://github.com/google-deepmind/tcia-ct-scan-dataset
- TotalSegmentator-CT-Lite: https://huggingface.co/datasets/YongchengYAO/TotalSegmentator-CT-Lite
