# manako/Detect-Person-winner

## Resumen

Detect-Person-winner es un modelo de deteccion de personas en imagenes exportado en formato ONNX y empaquetado como elemento de libreria dentro del ecosistema Bittensor (subnet "winner"). El modelo original procede del repositorio `luckai22/person-v15d` (revision `78f13d645dd10ac0692a46e0d7f8a229236279e7`) y ha sido publicado por el puente de subnet con identificador `5cad999e904319e33944e83e7bc28ea6c1e7b14d` bajo el manifiesto `manak0/Detect-Person`.

Se trata de un detector de objetos de una sola clase (persona) de aproximadamente 9,9 MB de peso, con un rendimiento declarado de mAP@0.5 de 0,798 y un valor E de 0,0806 en el benchmark sintetico registrado el 15 de diciembre de 2026. Su relevancia es limitada fuera del contexto de la subnet: es un artefacto derivado de una competicion de mineros, sin model card tecnica detallada, sin licencia declarada y con un pipeline de Hugging Face no especificado.

El modelo no es un modelo generativo ni un LLM: es un detector visual compacto pensado para ejecutarse mediante ONNX Runtime en tareas de localizacion de personas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector de objetos de una clase, exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no secuencial) |
| Tipos de cuantizacion | no disponible (peso del artefacto ~9,9 MB) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | no disponible |
| Formato de pesos | ONNX (runtime: onnxruntime) |

Datos adicionales del manifiesto:

| Campo | Valor |
|---|---|
| Tipo de elemento | Detect |
| Objeto detectado | person |
| Repositorio fuente | luckai22/person-v15d |
| Revision fuente | 78f13d645dd10ac0692a46e0d7f8a229236279e7 |
| Bridge SHA | 5cad999e904319e33944e83e7bc28ea6c1e7b14d |
| Tamano del repo | 0,3 GB |
| Descargas | 2 |
| Likes | 0 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del detector (familia de red, backbone, cabeza de deteccion, resolucion de entrada o estrategia de anclas). El unico dato estructural disponible es que el modelo se ejecuta con ONNX Runtime y que su artefacto pesa aproximadamente 9,9 MB, lo que sugiere una red compacta orientada a inferencia en CPU o GPU de gama baja.

Tampoco se documentan los datos de entrenamiento: no hay informacion sobre el numero de imagenes, la composicion del dataset, el uso de tecnicas de aumento de datos, ni si se aplico destilacion, poda o cuantizacion. El modelo es el resultado de un flujo de mineria de la subnet "winner", donde el repositorio `luckai22/person-v15d` obtuvo la mejor puntuacion segun el manifiesto, y fue convertido posteriormente en elemento de libreria mediante el puente de subnet.

## Capacidades

- Deteccion de personas en imagenes: el modelo devuelve localizaciones de la clase "person" con una precision declarada de mAP@0.5 de 0,798.
- Inferencia mediante ONNX Runtime, lo que permite despliegue portable en CPU, GPU y entornos embebidos.
- Ejecucion como elemento de libreria dentro del manifiesto `manak0/Detect-Person`.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, por tratarse de un detector visual.
- No se documentan capacidades de segmentacion, estimacion de pose, clasificacion de atributos ni deteccion de clases distintas a "person".

## Casos de uso

- Conteo de personas en imagenes fijas: el modelo localiza instancias de la clase "person" y permite contar ocupantes en una escena, util en analitica de aforo o auditoria de imagenes.
- Filtrado previo en pipelines de vision: al ser un detector ligero (~9,9 MB) en ONNX, puede ejecutarse como etapa de preprocesado para recortar regiones de persona antes de pasar a un modelo mas pesado de reconocimiento o atributos.
- Monitorizacion en dispositivos de borde: su tamano reducido y el runtime ONNX permiten desplegarlo en Raspberry Pi, Jetson Nano o CPUs sin GPU para tareas de presencia.
- Validacion de pipelines de deteccion en entornos Bittensor: sirve como referencia para comparar el rendimiento de mineros de la subnet "winner" frente al benchmark sintetico fijo.
- Automatizacion de revision de imagenes en control de accesos: deteccion de presencia humana en capturas de camara para disparar alertas o registros.
- Prototipado rapido de aplicaciones de vision: al estar exportado a ONNX, se integra en scripts Python con `onnxruntime` sin dependencias de frameworks de entrenamiento.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen del manifiesto del modelo y corresponden a un benchmark sintetico fijo ejecutado el 15 de diciembre de 2026:

| Metrica | Valor |
|---|---|
| mAP@0.5 | 0,7981 |
| E | 0,0806 |
| Tamano del artefacto | 9,90 MB |
| Tipo de benchmark | synthetic_fixed |
| Fecha de ejecucion | 2026-12-15T12:04:56Z |

No se han publicado resultados de benchmarks estandar (COCO, CrowdHuman, etc.) en la informacion disponible, ni comparaciones con detectores de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con un artefacto de ~9,9 MB en ONNX, el consumo de memoria es muy bajo y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo esta pensado para ONNX Runtime, por lo que es compatible con CPU y con GPU NVIDIA/AMD via los execution providers de ONNX.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con soporte ONNX Runtime (GTX 1050 en adelante), aunque no hay datos oficiales de latencia.
- Opciones de despliegue: ONNX Runtime (unico runtime declarado en los tags). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector visual.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa rigurosa con detectores de personas de referencia (por ejemplo, variantes de YOLO o modelos de CrowdHuman), ya que no se documentan arquitectura, resolucion de entrada ni metricas en datasets publicos. La comparativa queda como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Detect-Person-winner | no disponible | no aplica | mAP@0.5 0,798 (benchmark sintetico) | no disponible | Hugging Face (2 descargas) |
| Alternativas de deteccion de personas | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: no hay informacion sobre permisos de uso comercial, lo que supone un riesgo legal para produccion.
- Ausencia de model card tecnica: no se documentan arquitectura, datos de entrenamiento, resolucion de entrada ni umbrales recomendados.
- Rendimiento medido solo en un benchmark sintetico fijo (`synthetic_fixed`), no en datasets publicos como COCO o CrowdHuman, por lo que la generalizacion a escenas reales es incierta.
- Detector de una sola clase ("person"): no cubre otras categorias ni atributos.
- Riesgo de falsos positivos y negativos en escenas con oclusiones, multitudes o condiciones de iluminacion adversas, no cuantificado en la informacion disponible.
- Repositorio con muy baja adopcion (2 descargas, 0 likes) y sin pipeline declarado en Hugging Face, lo que limita la confianza en su mantenimiento.
- El modelo procede de un flujo de mineria de subnet, por lo que su proposito original es competitivo y no necesariamente orientado a produccion general.

## Enlaces

- Hugging Face: https://huggingface.co/manako/Detect-Person-winner
- Repositorio fuente del ganador: https://huggingface.co/luckai22/person-v15d
- Manifiesto de elemento: `manak0/Detect-Person`
- Revision fuente: `78f13d645dd10ac0692a46e0d7f8a229236279e7`
- Bridge SHA: `5cad999e904319e33944e83e7bc28ea6c1e7b14d`
