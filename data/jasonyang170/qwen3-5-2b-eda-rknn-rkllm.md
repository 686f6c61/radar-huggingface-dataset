# JasonYANG170/Qwen3.5-2B-EDA-RKNN-RKLLM

## Resumen

Qwen3.5-2B-EDA-RKNN-RKLLM es un paquete de inferencia multimodal (image-text-to-text) derivado del modelo ajustado JasonYANG170/Qwen3.5-2B-EDA y adaptado para ejecutarse en los NPU Rockchip RK3576 y RK3588 sobre Linux ARM64. Lo publica el usuario JasonYANG170 y no se trata de un modelo nuevo, sino de los pesos convertidos al formato nativo de Rockchip: un codificador visual RKNN independiente, un modelo de lenguaje RKLLM y un programa de ejecución en Python. La licencia declarada es Apache 2.0.

El interés es de nicho y muy concreto: permite llevar a placas SBC con NPU (RK3588, RK3576) tareas de diseño electrónico asistido (EDA), como leer nombres de pines de un componente, medir huellas de soldadura (footprint) a partir de dibujos de recomendación, transcribir cotas con líneas de referencia o comparar dos opciones de trazado de PCB. El autor advierte de que las conversiones ya están generadas, pero no se han validado con inferencia de extremo a extremo sobre placa física, ni con una evaluación de precisión independiente. Dimensiones, mapa de memoria, cuantización y contexto se detallan en la model card en chino; el resto de parámetros no está publicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text; codificador visual (RKNN) independiente + modelo de lenguaje (RKLLM); base declarada Qwen3.5-2B-EDA |
| Parámetros totales | No disponible en la model card del paquete convertido (el nombre del repositorio indica 2B para la base; no se detalla el desglose) |
| Parámetros activos | No aplicable (no consta que sea MoE) |
| Longitud de contexto | Máximo 2048 tokens (por defecto, según la model card) |
| Tipos de cuantización | W4A16_G128 en RK3576 (2 núcleos NPU); W4A8 en RK3588 (3 núcleos NPU) |
| Idiomas soportados | No disponible (la model card no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (codificador visual RKLLM-adjunto) y RKLLM (lenguaje); runtime RKNN/RKLLM de Rockchip con librería puente Linux ARM64 y fuente incluida |

Tamaño del repositorio: 5,5 GB. Tamaño de los archivos de modelo por chip: 2,75 GB en RK3576 y 2,69 GB en RK3588 (la model card aclara que el tamaño de archivo no equivale al uso real de memoria, que además requiere espacio para sistema, KV cache y librerías).

## Arquitectura y entrenamiento

El paquete corresponde a un sistema multimodal estándar de dos torres: un codificador visual convertido a RKNN (entrada de imagen redimensionada con proporción preservada y relleno a 448 × 448) y una torre de lenguaje en RKLLM que consume los tokens de imagen y texto. El modelo base de la familia Qwen3.5 no se describe en la model card salvo por su nombre; no se dan detalles de arquitectura interna (número de capas, tipo de atención, etc.). El contexto máximo operativo en esta conversión es de 2048 tokens y la generación por defecto está limitada a 256 tokens de salida. En la propia model card de base se mencionan etiquetas think desactivadas durante el entrenamiento.

En cuanto al ajuste, el autor indica que cada variante de tamaño de la familia Qwen3.5 partió de su check point general y se entrenó de forma independiente. Se congeló el codificador visual y se aplicó un LoRA conjunto sobre las capas de lenguaje para cuatro tareas EDA: lectura de nombres de pines (`symbol`), huellas de soldadura (`footprint`), transcripción de cotas (`callouts`) y lectura de dimensiones mecánicas (`dual`, `quad`, `small`), más tareas de selección de candidatos de PCB (`layout`, `route`, `layer`, `pair`, `via`, `style`). El conjunto de entrenamiento tiene 16.097 muestras, con imágenes de la misma instantánea y preguntas distintas, y ampliaciones de datos; las imágenes se redimensionan con proporción y rellenado a 448 × 448. Los detalles de frecuencia y versión del modelo base por tarea están en `training.json` del repositorio. No se documenta en la model card disponible composición completa del dataset ni métodos de alineación (RLHF/DPO).

## Capacidades

- Generación de texto y diálogo multimodal imagen-texto en formato de respuestas cortas y estructuradas (JSON) cuando el prompt lo pide; sin imagen funciona como chat de texto.
- Lectura de diagramas de circuitos: extrae nombres de pines en `symbol` como JSON ordenado por número de pin.
- Medición de huellas: cuenta y dimensiona almohadillas (separación en fila, separación entre filas, anchura y longitud) en `footprint`.
- Transcripción de cotas con líneas de referencia en `callouts`, distinguiendo distancias internas, externas y centrales.
- Lectura de dimensiones mecánicas (`dual`, `quad`, `small`) con salida JSON en milímetros.
- Tareas de decisión sobre PCB: elige entre opciones A y B (permitiendo C o no-elección según el caso) para `layout`, `route`, `layer`, `pair`, `via` y `style`.
- El paquete incluye el programa `run_rk.py` para ejecutar las tareas con `--platform` y `--prompt` y una preprocesización documentada de imagen a 448 × 448.

No se documentan en la información disponible capacidades de tool calling, agentes, multi-paso, idiomas concretos ni modos de pensamiento alternativos.

## Casos de uso

- Revisión automática de esquemáticos en placa local: con un RK3588 o RK3576 se puede pasar un diagrama de símbolo y obtener el listado de pines en JSON (`symbol`), que luego se valida contra la hoja de datos; útil en entornos de laboratorio sin conexión.
- Verificación de huellas (footprint): el modelo mide una imagen de recomendación de soldadura y devuelve número de almohadillas, separación y dimensiones en milímetros; se compara con la biblioteca de footprints y se marca discrepancia antes del DRC.
- Extracción de cotas en documentación mecánica: a partir de un dibujo de dimensiones con líneas de referencia, obtiene las cotas (`callouts`) y separa distancias internas, externas y centrales para alimentar una hoja de cálculo de validación.
- Ubicación de componentes en taller: en una placa ARM64 sin acceso a internet, el técnico toma una imagen del componente y pide su lectura en JSON (`dual`, `quad`, `small`) para no teclear las medidas manualmente.
- Selección de candidatos de trazado: en tareas de diseño comparativo, se muestran dos opciones A/B de camino, capa o vía (`route`, `layer`, `pair`, `via`) y el modelo da una elección rápida como primer filtro antes de simulación.
- Asistente visual de texto en placa: al no ser necesaria la imagen, el mismo ejecutable sirve como chat de texto para consultas rápidas con contexto de 2048 tokens en el dispositivo.
- Prototipado de pipelines EDA sobre NPU: el repositorio incluye la librería puente y el código de ejecución, de modo que un equipo puede integrar la conversión y ajustar el promt en sus propios flujos antes de apostar por hardware Rockchip.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del paquete convertido no incluye evaluación de precisión independiente ni resultados de velocidad o latencia.

## Requisitos de hardware

- Placas objetivo: Rockchip RK3588 (3 núcleos NPU, cuantización W4A8) y RK3576 (2 núcleos NPU, cuantización W4A16_G128), ambas sobre Linux ARM64 con controlador RKNPU.
- Archivos de modelo: 2,69 GB para RK3588 y 2,75 GB para RK3576, más el espacio del sistema, KV cache y librerías; la model card advierte de que el tamaño en disco no es el consumo real de memoria.
- GPU dedicada: no aplica; el paquete está pensado para NPU Rockchip. No se indica compatibilidad con A100, H100, RTX 4090 u otras GPU.
- Despliegue: el ejecutable incluido es `run_rk.py` (Python con Pillow >= 9.1 y numpy). Librerías del SDK: RKLLM-Toolkit 2.0.0 y RKNN-Toolkit2 2.5.0; runtime tomado de airockchip/rknn-llm (commit fb810a5e). En la placa hacen falta libstdc++6 y libgomp1. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada (la model card indica que la conversión no se ha probado de extremo a extremo en placa física).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización/formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-EDA-RKNN-RKLLM (este paquete) | Base de 2B según nombre; desglose no disponible | 2048 | RKNN + RKLLM; W4A16_G128 (RK3576), W4A8 (RK3588) | Apache 2.0 | Hugging Face (repo de 5,5 GB) |
| Qwen3.5-2B-EDA (modelo base ajustado) | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face: JasonYANG170/Qwen3.5-2B-EDA |
| Modelos EDA de visión general (por ejemplo, clases tipo Qwen2.5-VL o InternVL usados en EDA) | No disponible | No disponible | Safetensors/GGUF según variante | Varía (habitualmente Apache 2.0 u otras) | No verificado en la información disponible |

La model card no incluye comparativa con otros modelos; los datos de las filas de alternativas no constan en la información proporcionada y se omiten por no inventar valores.

## Limitaciones y advertencias

- No hay evaluación de precisión independiente sobre las tareas EDA ni pruebas de extremo a extremo sobre placa física; los pesos convertidos no están validados en hardware real según la propia model card.
- Las salidas deben contrastarse con la hoja de datos del fabricante y con DRC: el autor pide expresamente la revisión de valores y pines.
- Las tareas de PCB son de selección entre candidatos dados; no generan un fichero PCB completo. Las tareas mecánicas devuelven lecturas, no modelos tridimensionales.
- No se pueden mezclar los archivos de conversión entre RK3576 y RK3588; hay que descargar solo el directorio del chip objetivo y el runtime.
- Sesgo y alucinación no están documentados; por el tipo de tarea (lectura de imágenes y JSON), cabe esperar errores de transcripción en imágenes de baja calidad o símbolos poco habituales.
- El contexto máximo de 2048 tokens y la salida por defecto de 256 tokens limitan diálogos largos y respuestas extensas.
- Idiomas soportados no documentados; la model card está en chino y no se declara soporte del castellano ni de otros idiomas.
- El runtime RKNN/RKLLM de Rockchip se distribuye con su propia licencia y avisos de terceros (`LICENSE.rockchip`), que deben conservarse.
- Licencia del modelo Apache 2.0, pero la dependencia del SDK propietario de Rockchip y de controladores NPU condiciona el uso en producción; no se garantiza la portabilidad fuera de las placas soportadas.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EDA-RKNN-RKLLM
- Modelo base ajustado: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EDA
- Runtime RKNN-LLM de Rockchip (commit fb810a5e): https://github.com/airockchip/rknn-llm/tree/fb810a5e1233222602a9e54611b9897cfb98de5b
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
