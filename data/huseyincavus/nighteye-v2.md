# huseyincavus/nighteye-v2

## Resumen

NightEye v2 es un detector de objetos basado en la arquitectura YOLO26s, especializado en la deteccion de personas en imagenes termicas captadas por drones (UAV) en misiones de busqueda y rescate con angulo cenital (nadir). Lo desarrolla el autor independiente huseyincavus y se distribuye bajo licencia MIT a traves de Hugging Face. El modelo resuelve un problema concreto: localizar personas en escenarios nocturnos o de baja visibilidad donde la imagen RGB no aporta informacion suficiente y la firma termica es la unica senal fiable.

Se trata de un modelo de vision por computador de un solo fotograma (single-frame), no un modelo de lenguaje: no procesa texto ni mantiene conversaciones. Su relevancia radica en que aborda un nicho poco cubierto, la deteccion termica de personas desde dron en angulo cenital, con un rendimiento interno declarado de aproximadamente 0,918 mAP50 y 0,556 mAP50-95 en validacion, y una mejora notable en el conjunto POP (de 0,136 a 0,522 mAP50) respecto a una linea base anterior.

El repositorio tiene un tamano de 0,0 GB y cero descargas en el momento de la consulta, lo que indica que es un modelo muy reciente y practicamente sin adopcion publica. La model card es escueta y no detalla el numero de parametros, la longitud de contexto (no aplica) ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (detector de objetos de la familia YOLO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | MIT |
| Formato de pesos | pesos PyTorch (best.pt) para Ultralytics |

## Arquitectura y entrenamiento

NightEye v2 emplea la arquitectura YOLO26s, un detector de objetos de una sola etapa de la familia YOLO, orientado a inferencia en tiempo real. La model card no especifica el numero de parametros, la resolucion de entrenamiento mas alla del `imgsz=640` usado en inferencia, ni detalles sobre la funcion de perdida o el regimen de aumentos de datos. El modelo se ejecuta mediante la libreria Ultralytics con la API estandar `YOLO("best.pt")`.

El entrenamiento combina tres fuentes de datos: HIT-UAV (licencia CC0), un conjunto termico privado denominado TFST con consentimiento vinculado y no redistribuido, y el conjunto externo POP, cuya licencia no esta documentada. Esta ultima circunstancia es relevante para el uso comercial, ya que la procedencia y los terminos de uno de los conjuntos de entrenamiento no estan claros. No se indica el numero de imagenes, el numero de epocas ni si se aplico destilacion, poda o alguna tecnica de aumentacion especifica.

## Capacidades

- Deteccion de personas en imagenes termicas captadas desde dron en angulo cenital (nadir).
- Deteccion de objetos en un unico fotograma; no incorpora seguimiento (tracking) entre frames.
- Inferencia en tiempo real mediante Ultralytics YOLO con parametros ajustables de tamano de imagen y umbral de confianza.
- Funciona sobre imagenes termicas, no sobre RGB convencional; la firma termica es la senal principal.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking), vision multimodal generativa, audio ni generacion de texto.

## Casos de uso

- Busqueda y rescate nocturno con dron: el modelo detecta personas en imagenes termicas cenitales, donde la camara RGB no distingue figuras por falta de luz; su entrenamiento especifico en nadir lo hace adecuado para vuelos verticales de reconocimiento.
- Vigilancia perimetral en condiciones de baja visibilidad: integrado en un pipeline de captura termica, permite alertar sobre presencia humana en zonas restringidas durante la noche o con niebla.
- Misiones de emergencia tras catastrofes: al procesar fotogramas termicos de un dron, ayuda a localizar victimas en escombros o terreno abierto donde el contraste termico es la unica pista.
- Analisis posterior de vuelos (post-flight): procesamiento por lotes de imagenes termicas grabadas para generar mapas de detecciones y priorizar zonas de intervencion.
- Prototipado rapido en investigacion UAV: al ser un modelo Ultralytics con licencia MIT, sirve como linea base reproducible para comparar detectores termicos en entornos academicos.
- Integracion en sistemas de alerta temprana: combinado con un modulo de georreferenciacion, las detecciones pueden convertirse en coordenadas para equipos de rescate en tierra.
- Evaluacion comparativa de detectores termicos: util como referencia en estudios que midan el rendimiento de YOLO frente a otras arquitecturas en el dominio termico UAV.

## Benchmarks y rendimiento

| Evaluacion | Metrica | Resultado |
|---|---|---|
| Validacion interna | mAP50 / mAP50-95 | ~0,918 / ~0,556 |
| Conjunto POP (test) | mAP50 | 0,136 → 0,522 |
| HIT-UAV (test, linea base v1) | mAP50 | 0,948 |

Los datos proceden exclusivamente de la model card. La cifra de POP se presenta como una mejora respecto a una version anterior (de 0,136 a 0,522 mAP50), no como un valor absoluto aislado. No se han publicado resultados comparativos con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un detector YOLO26s a 640 px se situa tipicamente en el rango de 1 a 4 GB en funcion del lote y la precision, aunque el autor no lo confirma.
- GPU recomendadas: no especificadas; por la familia del modelo, cabria esperar buen rendimiento en GPU de consumo como RTX 3060, RTX 4060 o RTX 4090, y en aceleradores de datacenter como A100 o H100 para procesamiento por lotes.
- Compatibilidad con GPU de consumo: probable por el tamano reducido del modelo (variante "s"), aunque no confirmada por el autor.
- Opciones de despliegue: Ultralytics (API Python), exportacion a formatos como ONNX o TensorRT mediante las utilidades de Ultralytics (no documentada en la model card), y despliegue en entornos edge para dron.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NightEye v2 | YOLO26s | no disponible | no aplica | ~0,918 mAP50 (val interna) | MIT | Hugging Face |
| YOLO26s generico | YOLO26s | no disponible | no aplica | no disponible | depende del release de Ultralytics | Ultralytics |
| Detectores termicos UAV (genericos) | varios (YOLO, Faster R-CNN) | no disponible | no aplica | no disponible | variable | variable |

No se dispone de datos publicados de modelos comparables especificos en el dominio termico UAV dentro de la informacion proporcionada; la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- Objetos pequenos a gran altitud: la deteccion se degrada cuando las personas ocupan pocos pixeles en la imagen.
- Oclusion: el rendimiento cae en escenarios con obstaculos parciales o totales sobre la persona.
- Cambios de polaridad termica: variaciones en el contraste termico (persona mas fria o mas caliente que el entorno) pueden afectar a la deteccion.
- Detector de un solo fotograma: no incorpora seguimiento temporal, por lo que no mantiene identidad entre frames.
- No apto para vuelo certificado: el autor indica explicitamente que no esta "flight-qualified", es decir, no validado para operacion aerea.
- Riesgo de licencia en datos: uno de los conjuntos de entrenamiento (POP) tiene licencia no documentada, lo que puede condicionar el uso comercial pese a que el modelo se distribuya como MIT.
- Datos privados no redistribuidos: el conjunto TFST esta sujeto a consentimiento y no se redistribuye, lo que limita la reproducibilidad completa del entrenamiento.
- Sesgos y alucinaciones: no se documentan sesgos conocidos; como todo detector, puede producir falsos positivos y falsos negativos, y su comportamiento fuera del dominio termico UAV no esta caracterizado.
- Adopcion nula: cero descargas y cero likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/huseyincavus/nighteye-v2
- Repositorio Ultralytics (framework de inferencia): https://github.com/ultralytics/ultralytics
- Conjunto HIT-UAV (CC0, citado en la model card): no disponible enlace directo en la informacion proporcionada
- Paper o blog del autor: no disponible
