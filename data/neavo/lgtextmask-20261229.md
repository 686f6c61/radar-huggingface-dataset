# neavo/LGTextMask-20261229

## Resumen

LGTextMask-20261229 es un modelo de segmentacion de mascaras de texto guiado por prompt, desarrollado por neavo para la plataforma de traduccion de manga LinguaGacha. Con 7,617 millones de parametros, recibe un recorte RGB local junto con una caja gruesa de OCR como prompt y produce en una sola pasada tres mapas de probabilidad a nivel de pixel: cobertura de borrado (erase), nucleo de glifo (core) y trazo solido visible (stroke). Esto lo hace util para pipelines de traduccion e inpintado de comics, manga, webtoons y UI de juegos, donde es necesario eliminar texto original y posteriormente muestrear colores de primer plano y contorno.

El modelo emplea una arquitectura TextMaskUNet basada en MobileNetV4-Conv-Medium como codificador, con un diseno compacto que ocupa apenas 28,98 MB en ONNX FP32 dinamico. Se entrena desde cero partiendo de pesos de ImageNet bajo un esquema estricto de firewall de fugas cero sobre 920 paginas de evaluacion, combinando datos sinteticos de siete sistemas de escritura con destilacion de 10.798 paginas reales de comics estadounidenses, webtoons coreanos y manga japones en color y blanco y negro.

Su relevancia actual reside en que resuelve de forma especifica y precisa un paso critico del pipeline de traduccion de comics: separar la region de texto del fondo y preservar los colores originales de glifos y contornos sin ambiguedad, con una tasa de falsos positivos de trazo del 1,6% en globos blancos de manga real en blanco y negro. Se integra junto con su modelo hermano LGLayout-20261229.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TextMaskUNet (codificador MobileNetV4-Conv-Medium + LightPPM 1/32 + Detail-Skip 1/1 + decodificador DualHeadUp1) |
| Parametros totales | 7,617M (codificador 7,203M + decodificador 0,413M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible; se distribuye en FP32 (ONNX dinamico y safetensors) |
| Idiomas soportados | zh (simplificado y tradicional), ja, en, ko, ru, fr, de, es |
| Licencia | No disponible |
| Formato de pesos | safetensors (29,38 MB), ONNX FP32 dinamico (28,98 MB) |

## Arquitectura y entrenamiento

TextMaskUNet utiliza un codificador MobileNetV4-Conv-Medium de cinco etapas con un stem de cuatro canales, donde los pesos del canal de prompt OCR se inicializan a cero. La entrada es un tensor float32 de forma [1, 4, H, W]: los canales 0 a 2 contienen el RGB en rango [0, 1] con reflect-padding hasta multiplo de 32, y el canal 3 es la caja binaria de prompt OCR con zero-padding. El decodificador incorpora un LightPPM a 1/32 (192 canales, mid=112), un Detail-Skip a resolucion completa 1/1, bloques UpFuse con convoluciones separables en profundidad (160/96/64/40) y un DualHeadUp1 desacoplado con cabeza de 16 canales para erase y de 24 canales para core/stroke. La salida es [1, 3, H, W] con sigmoide integrada en ONNX.

El entrenamiento consta de dos etapas desde inicializacion ImageNet (36k + 18k pasos), seguido de EMA SWA tardio (0,4 x 16k + 0,6 x 18k) y calibracion BN de 320 pasos a 10 escalas. La funcion de perdida combina BCE ponderada por frontera, Dice por muestra y Focal al 0,15 (1,20 L_erase + 0,85 L_core + 1,00 L_stroke), con ponderacion 3,0x para el anillo exterior de trazo de 1 a 4 px y penalizacion 1,5x por exclusion mutua entre core y stroke. Los datos de entrenamiento siguen una mezcla equilibrada de dos vias: en etapa 1, 66% sintetico y 34% destilado, pasando a 60%/40% en etapa 2. El motor sintetico cubre siete sistemas de escritura con manga B/N (20%), comic en color US/KR y CG (34%), UI de fidelidad y mates transparentes (18%), y UI de efectos intensos con neon y extrusion 3D (28%). La destilacion real abarca 10.798 paginas de cinco dominios: manga B/N (4.331), manga en color (1.127), comics US (1.947), webtoons coreanos (1.611) y manga japones en color/CG (1.782), con fuga cero frente a las 920 paginas de evaluacion.

## Capacidades

- Segmentacion de texto guiada por prompt OCR en una sola pasada directa.
- Produccion simultanea de tres mapas de probabilidad: erase (para inpintado de fondo), core (muestreo de color de glifos) y stroke (deteccion de contorno y muestreo de color de trazo).
- Manejo de halos de neon, sombras 3D, glow suave y furigana adyacente en la mascara de borrado (cierre de agujeros de 192 px o menos).
- Preservacion de contadores de glifos y exclusion mutua entre core y stroke.
- Preservacion de lineas finas de 1 px mientras rechaza sombras suaves, glow de neon y trazos invisibles que coinciden con el fondo.
- Cobertura multi-escritura: japones, chino simplificado y tradicional, ingles y latin extendido, y coreano.
- Integracion directa con el pipeline LinguaGacha y con el modelo hermano LGLayout-20261229.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes al ser un modelo puramente de segmentacion visual.

## Casos de uso

- Traduccion automatizada de manga y webtoons: el modelo genera la mascara de borrado completa (incluyendo glow y furigana) para eliminar el texto original con herramientas de inpintado como lama-manga, antes de sustituirlo por texto traducido.
- Deteccion y muestreo de color de glifos: con el mapa core se muestrean los colores exactos del texto original, permitiendo mantener la paleta visual en las traducciones sin degradar la estetica de la obra.
- Reconstruccion de contornos y trazos: el mapa stroke permite identificar y conservar bordes y contornos del texto para aplicar efectos de contorno coherentes al texto traducido, o para reconstruir trazos tras el inpintado.
- Limpieza de UI de juegos y simuladores: borrado limpio de etiquetas de interfaz con efectos intensos (neon, extrusion 3D) manteniendo la legibilidad de la UI y la coherencia con el estilo del juego.
- Localizacion de comics estadounidenses y europeos: el modelo cubre latin extendido, frances, aleman, russo y espanol, lo que permite procesar comics occidentales con el mismo pipeline sin modelos adicionales.
- Preprocesamiento para OCR en produccion: la mascara core afilada por exclusion mutua con stroke sirve como entrada limpia para motores OCR posteriores, reduciendo el ruido de bordes anti-aliasing en el reconocimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, mIoU, etc.) en la informacion disponible. La model card cita metricas especificas de su tarea: 0,00 delta E de mediana en precision de color de primer plano y trazo, 100% de recall de trazo en manga B/N y UI de fidelidad, y 1,6% de tasa de falsos positivos de trazo en globos blancos de manga B/N real, pero no se proporcionan tablas comparativas contra modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 debido a los 7,617M de parametros y al tamano de 29,38 MB de pesos; en la practica, el consumo dependera de la resolucion de entrada (tensores [1, 4, H, W] y [1, 3, H, W]).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3050 o superior) es suficiente; tambien modelos de gama alta como A100 o H100, si bien el modelo esta sobredimensionado para ellas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para tareas por lotes de baja latencia.
- Opciones de despliegue: ONNX Runtime (formato principal, FP32 dinamico), PyTorch con safetensors, y cualquier runtime compatible con ONNX (TensorRT, OpenVINO) previa conversion.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; dependera del hardware y de la resolucion del recorte de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LGTextMask-20261229 | 7,617M | Segmentacion de texto guiada por prompt | Entrada variable, multiplo de 32 | No disponible | Hugging Face (neavo) |
| LGLayout-20261229 | No disponible | Layout de paginas (modelo hermano) | No disponible | No disponible | Hugging Face (neavo) |
| Modelos OCR/segmentacion generales | No disponible | OCR / deteccion de texto | No disponible | Variable | No disponible en esta ficha |

No se dispone de datos comparativos detallados de parametros, contexto ni rendimiento frente a alternativas de la misma categoria en la informacion proporcionada; la comparativa se limita al modelo hermano citado en la model card.

## Limitaciones y advertencias

- Licencia no especificada en la model card: no se puede garantizar el uso comercial sin consultar al autor.
- No es un modelo de lenguaje ni de razonamiento: no genera texto, codigo ni mantiene conversaciones; su unico proposito es la segmentacion de mascaras.
- Depende de un prompt OCR de caja gruesa aguas arriba; la calidad de la mascara puede degradarse si la caja de prompt es imprecisa o si el texto no esta correctamente localizado.
- Los sesgos conocidos no estan documentados en la informacion disponible; el entrenamiento con datos de comics y manga podria introducir sesgos de dominio hacia esos estilos visuales.
- Riesgo de alucinacion no aplica en el sentido de texto generado, pero si puede haber falsos positivos de mascara en fondos complejos o texturas que imitan texto.
- Restricciones de contexto o idioma: cubre zh, ja, en, ko, ru, fr, de y es; otros sistemas de escritura no estan garantizados.
- Caveat de produccion: el modelo se presenta como parte del pipeline LinguaGacha y su uso optimo requiere el modelo hermano LGLayout-20261229 y un motor de inpintado como lama-manga para el flujo completo.
- Los datos de rendimiento disponibles son autorreportados en la model card y no han sido verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/neavo/LGTextMask-20261229
- Modelo hermano LGLayout-20261229: https://huggingface.co/neavo/LGLayout-20261229
- Repositorio LinguaGacha: https://github.com/neavo/LinguaGacha
- Perfil del autor: https://huggingface.co/neavo
