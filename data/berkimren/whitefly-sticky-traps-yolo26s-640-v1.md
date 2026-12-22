# berkimren/whitefly-sticky-traps-yolo26s-640-v1

## Resumen

`whitefly-sticky-traps-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, desarrollado por el usuario `berkimren`, entrenado para localizar y clasificar tres clases de insectos sobre trampas cromotropicas amarillas: mosca blanca (*whitefly*) y dos depredadores beneficiosos, *Macrolophus* y *Nesidiocoris*. El modelo parte de pesos preentrenados en COCO y se ajusta a 640 px durante un maximo de 100 epocas sobre una unica GPU.

El problema que aborda es el recuento automatizado de plagas y fauna auxiliar en invernadero, una tarea hasta ahora dependiente de inspeccion visual manual. Al detectar simultaneamente la plaga y sus depredadores naturales, permite estimar el equilibrio biologico de la parcela y decidir si es necesario aplicar tratamiento. Es relevante porque reduce el coste de muestreo y aporta datos cuantitativos para control biologico integrado.

Se trata de un modelo de vision por computador compacto (variante "s" de la familia YOLO26) con licencia AGPL-3.0 heredada de Ultralytics, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics, familia YOLO, deteccion de objetos en una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`.pt`, `best.pt`) |

## Arquitectura y entrenamiento

YOLO26S es un detector de objetos en una sola etapa de la familia Ultralytics YOLO, con backbone y cabeza de deteccion densa que predicen cajas y clases directamente sobre la imagen. El modelo se inicializa desde pesos preentrenados en COCO y se ajusta fino con imagenes de trampas amarillas a resolucion de trabajo de 640 px, durante hasta 100 epocas en una sola GPU.

El conjunto de datos de entrenamiento es `berkimren/whitefly-sticky-traps-yolo` (CC BY 4.0), con 227 imagenes de entrenamiento y 57 de validacion, originalmente capturadas a 5184x3456 px y derivadas del trabajo de Nieuwenhuizen et al. (2019, CC0) con anotaciones revisadas. El particionado sigue el del articulo fuente. El entrenamiento se realizo en la plataforma EVREN. No se documenta en la informacion disponible el uso de tecnicas como RLHF, DPO o aumentos de datos especificos.

## Capacidades

- Deteccion de objetos en imagenes de trampas cromotropicas amarillas con tres clases: `Whitefly`, `Macrolophus` y `Nesidiocoris`.
- Localizacion con cajas delimitadoras (bounding boxes) y clasificacion por clase en una sola pasada.
- Inferencia a 640 px de resolucion de entrada, adecuada para imagenes de campo de alta resolucion reescaladas.
- Distincion entre plaga (mosca blanca) y depredadores beneficiosos, lo que permite recuento separado por clase.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision.
- No se documentan modos especiales (thinking, vision adicional, audio) mas alla de la deteccion de objetos.

## Casos de uso

- **Monitoreo automatico de invernaderos**: el modelo procesa fotografias periodicas de trampas amarillas y devuelve el numero de moscas blancas y de depredadores por trampa, sustituyendo el conteo manual y permitiendo series temporales de infestacion.
- **Control biologico integrado**: al cuantificar por separado *Macrolophus* y *Nesidiocoris* frente a *whitefly*, el agricultor puede evaluar si la poblacion de auxiliares es suficiente antes de aplicar un fitosanitario.
- **Sistemas de alerta temprana**: integrado en un pipeline que capture imagenes con una camara fija o dron, el modelo puede disparar alertas cuando el recuento de mosca blanca supera un umbral configurable.
- **Trazabilidad y auditoria de parcelas**: el registro de detecciones por fecha y trampa genera evidencia documental para certificaciones de produccion integrada o ecologica.
- **Investigacion agronomica**: permite procesar grandes volumenes de imagenes de ensayos de campo y obtener metricas de densidad de poblacion de forma reproducible, con menor esfuerzo que la anotacion manual.
- **Prototipado rapido en edge**: al ser un modelo YOLO "s" de 640 px, puede desplegarse en dispositivos con GPU modesta o en mini-PC con aceleracion, ejecutando inferencia local en el invernadero sin enviar imagenes a la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,80871 (80,9 %) |
| box mAP@50-95 | 0,34609 (34,6 %) |

Metricas adicionales de validacion reportadas en la model card:

| Metrica global | Valor |
|---|---|
| Precision | 79,8 % |
| Recall | 74,7 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Nesidiocoris | 90,9 % | 75,3 % | 96,3 % |
| Macrolophus | 77,4 % | 77,5 % | 72,8 % |
| Whitefly | 74,0 % | 86,8 % | 54,3 % |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de la variante "s" de YOLO a 640 px, es un modelo ligero que cabe holgadamente en GPU de consumo.
- GPU recomendadas: no especificadas por el autor. El entrenamiento se realizo en una unica GPU (modelo no indicado).
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano reducido de la variante "s", aunque no se aportan cifras concretas de VRAM ni latencia.
- Opciones de despliegue: Ultralytics (libreria `ultralytics`, carga de `best.pt`), exportacion a formatos compatibles con Ultralytics (ONNX, TensorRT, etc., segun lo permita la version instalada); no se documentan despliegues especificos con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| whitefly-sticky-traps-yolo26s-640-v1 | Detector YOLO26S | no disponible | 640 px | mAP@50 80,9 %, mAP@50-95 34,6 % | AGPL-3.0 | Hugging Face |
| Modelos YOLO26 preentrenados en COCO | Detector generico | no disponible | 640 px | no disponible | AGPL-3.0 | Ultralytics |
| Otros detectores de plagas en trampas | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de comparativas con modelos equivalentes especificos para deteccion de mosca blanca en trampas amarillas.

## Limitaciones y advertencias

- **Licencia AGPL-3.0**: los pesos se produjeron con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Es un caveat critico para despliegues en produccion.
- **Dataset pequeno**: 227 imagenes de entrenamiento y 57 de validacion, lo que limita la generalizacion a condiciones de iluminacion, fondo y camaras distintas a las del conjunto original.
- **Recall bajo en la clase Whitefly (54,3 %)**: el modelo tiende a omitir moscas blancas, lo que puede infraestimar la infestacion; conviene ajustar el umbral de confianza o complementar con revision manual.
- **mAP@50-95 moderado (34,6 %)**: la localizacion precisa de cajas no es alta, lo que puede afectar a conteos en imagenes con insectos muy proximos o solapados.
- **Riesgo de alucinacion / falsos positivos**: como todo detector, puede generar detecciones espurias ante manchas, suciedad o restos en la trampa; se recomienda validacion con umbral de confianza.
- **Dominio restringido**: entrenado especificamente para trampas amarillas en invernadero; no se garantiza su rendimiento en otros colores de trampa, cultivos o especies.
- **Sin datos de sesgo**: no se documentan analisis de sesgo por condiciones de captura ni por variedad de insectos.
- **Metricas no verificadas**: los resultados del model-index figuran con `verified: false`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/whitefly-sticky-traps-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/whitefly-sticky-traps-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.23891420
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/sari-yapiskan-tuzaklarda-beyaz-sinek-ve-yarar-yolo26s
