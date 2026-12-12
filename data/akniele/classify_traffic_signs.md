# akniele/classify_traffic_signs

## Resumen

`classify_traffic_signs` es un modelo de clasificación de imágenes desarrollado por el usuario akniele que identifica señales de tráfico neerlandesas a partir de recortes de imagen. Se trata de la segunda etapa de un pipeline de cuatro pasos orientado al análisis automatizado de señalización viaria a partir de imágenes de la plataforma Panoramax. El modelo está construido sobre la arquitectura YOLO26s-cls de Ultralytics, partiendo de pesos preentrenados en ImageNet y afinados durante 30 épocas sobre 19.374 imágenes de entrenamiento y 4.760 de validación.

La relevancia del modelo radica en su especialización: clasifica las señales según el código RVV 1990 neerlandés (por ejemplo, A1 para una señal de límite de velocidad), con 170 clases que cubren señales de advertencia, prioridad, aparcamiento, velocidad y algunas señales náuticas o elementos detectados como señales por el modelo de detección previo. Es un componente de un sistema mayor, no un modelo de propósito general.

El repositorio tiene un tamaño de 0.0 GB y no registra descargas ni likes en el momento de la consulta, lo que sugiere un modelo reciente o de uso interno. La licencia CC-BY-SA-4.0 permite uso comercial con atribución y compartir bajo la misma licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO26s-cls (Ultralytics) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (clasificación de señales, sin texto) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | no disponible (repo de 0.0 GB) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26s-cls de Ultralytics, una red de clasificación de imágenes derivada de la familia YOLO. Parte del checkpoint `yolo26s-cls.pt` preentrenado en ImageNet y se afina durante 30 épocas sobre recortes de señales de tráfico. La entrada es de 224 × 224 píxeles y la salida es una distribución sobre 170 clases.

Los datos de entrenamiento provienen de recortes de señales extraídos de la plataforma Panoramax, un servicio de imágenes geolocalizadas. El conjunto consta de 19.374 imágenes de entrenamiento y 4.760 de validación. No se especifica en la información disponible el número de tokens (no aplica), la composición detallada del dataset, ni si se aplicaron técnicas de aumento de datos, balanceo de clases o validación cruzada. Tampoco se documenta el uso de RLHF/DPO, algo no aplicable a un clasificador visual.

## Capacidades

- Clasificación de señales de tráfico neerlandesas en 170 clases según el código RVV 1990.
- Identificación de señales de advertencia (peligro), prioridad, aparcamiento, límites de velocidad y prohibiciones.
- Reconocimiento de señales de velocidad con valores específicos (5, 10, 15, 20, 25, 30, 40, 50, 60, 70, 80, 90, 100, 120 km/h) y sus variantes de fin de limitación.
- Clasificación de señales de carril, direcciones permitidas y sentidos de circulación.
- Detección de elementos no estrictamente viarios pero detectados como señales: bocas de riego para bomberos (*droge blusleidingen*), chevrones (*bochtschilden*), paneles canalizadores (*geleidebakens*) y algunas señales náuticas.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No es un modelo multilingüe ni generativo; su ámbito es exclusivamente visual y geográficamente limitado a los Países Bajos.

## Casos de uso

- Inventario automatizado de señalización viaria: integrado en un pipeline con el detector `Panoramax/detect_face_plate_sign`, permite clasificar señales a partir de imágenes de Panoramax para construir mapas de inventario y detectar señales deterioradas o ausentes.
- Mantenimiento predictivo de infraestructura: clasificar recortes de señales para priorizar inspecciones en campo según el tipo de señal y su criticidad (por ejemplo, señales de peligro o límites de velocidad).
- Análisis de cumplimiento normativo: verificar que las señales instaladas corresponden al código RVV 1990 esperado en cada ubicación, comparando la clasificación con la base de datos oficial.
- Generación de datasets etiquetados: usar el modelo para preetiquetar recortes de señales y acelerar la anotación manual en proyectos de visión artificial.
- Navegación asistida y mapas enriquecidos: alimentar bases de datos de mapas con información semántica de señales (velocidad, prohibiciones, prioridad) a partir de imágenes de street-level.
- Investigación en visión artificial: servir como baseline especializado en un dominio acotado para experimentos de clasificación fine-grained con 170 clases y desbalanceo potencial.
- Auditoría de accesibilidad viaria: identificar señales de aparcamiento, prioridad ciclista o zonas residenciales para estudios de movilidad urbana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión, recall, F1, matriz de confusión ni comparación con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; al tratarse de un modelo de clasificación YOLO26s con entrada de 224 × 224 px, es probable que quepa en GPUs consumer de gama media, pero no se confirma en la información.
- GPU recomendadas: no disponible. Por el tamaño del modelo (YOLO26s-cls), cabría esperar compatibilidad con RTX 3060, RTX 4090, A100 o H100, pero no se especifica.
- Cabe en GPU consumer: probablemente sí, pero no confirmado.
- Opciones de despliegue: no disponible. Al ser un modelo Ultralytics, podría desplegarse con la librería `ultralytics`, pero no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de clasificación de señales de tráfico neerlandesas con 170 clases y arquitectura YOLO26s-cls.

## Limitaciones y advertencias

- Ámbito geográfico restringido: solo cubre señales de los Países Bajos según el código RVV 1990; no es aplicable a otros países.
- Dependencia del pipeline: requiere que el detector previo (`Panoramax/detect_face_plate_sign`) localice correctamente el recorte de la señal; errores de detección degradan la clasificación.
- Clases heterogéneas: incluye elementos no estrictamente viarios (bocas de bomberos, chevrones, señales náuticas), lo que puede introducir confusión en dominios no previstos.
- Riesgo de sesgo: los datos provienen de Panoramax, lo que puede infundir sesgos de cobertura geográfica, condiciones de iluminación, calidad de imagen y tipos de vía representados.
- Riesgo de alucinación: en clasificación, se traduce en falsos positivos o confusiones entre clases visualmente similares (por ejemplo, límites de velocidad próximos o variantes de fin de limitación).
- Sin métricas publicadas: no hay evidencia cuantitativa de precisión, recall ni robustez ante condiciones adversas (lluvia, oclusión, ángulos extremos).
- Licencia CC-BY-SA-4.0: permite uso comercial, pero exige atribución y que las obras derivadas se compartan bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- Repositorio de 0.0 GB: no se confirma la disponibilidad de pesos en el momento de la consulta; conviene verificar los archivos antes de integrarlo en producción.
- Sin soporte de texto ni multilingüe: no es adecuado para tareas de generación, razonamiento o interacción conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akniele/classify_traffic_signs
- Detector previo del pipeline: https://huggingface.co/Panoramax/detect_face_plate_sign
- Plataforma Panoramax: https://panoramax.fr
- Ultralytics (framework YOLO): no disponible en la información proporcionada
