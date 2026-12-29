# JasonYANG170/Qwen3.5-2B-EasyEDA-RKNN-RKLLM

## Resumen

Qwen3.5-2B-EasyEDA-RKNN-RKLLM es una conversión del modelo multimodal Qwen3.5-2B-EasyEDA (2.000 millones de parámetros) a los formatos RKNN y RKLLM de Rockchip, pensada para ejecutarse en las NPU integradas en los SoC RK3576 y RK3588 de placas Linux ARM64 con drivers RKNPU. El autor es JasonYANG170 y el modelo base deriva de la familia Qwen3.5, ajustada mediante LoRA en las capas de lenguaje sobre 16.097 ejemplos de tareas de ingeniería electrónica EasyEDA (identificación de pines, extracción de dimensiones de huellas, lectura de planos mecánicos y selección de propuestas de PCB).

La relevancia de esta variante es su empaquetado: separa el codificador visual en un modelo RKNN y el modelo de lenguaje en un RKLLM cuantizado (W4A16_G128 en RK3576 con 2 núcleos NPU, W4A8 en RK3588 con 3 núcleos NPU), lo que permite ejecutar inferencia multimodal local sin GPU. Incluye un runner en Python (`run_rk.py`), librerías nativas ARM64 y archivos de configuración. No obstante, el autor advierte de que los ficheros convertidos aún no se han validado con inferencia end-to-end sobre placas físicas, por lo que las métricas y precisiones mostradas corresponden al modelo BF16 original, no a esta conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text: codificador visual RKNN + modelo de lenguaje RKLLM (transformers, transformado desde Qwen3.5 para Rockchip) |
| Parámetros totales | 2B (derivado de Qwen3.5-2B) |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | 2048 tokens por defecto (máxima indicada en configuración de inferencia) |
| Tipos de cuantización | RK3576: W4A16_G128; RK3588: W4A8 (pesos 4 bits, activaciones 16 o 8 bits) |
| Idiomas soportados | No disponible (no se declara el conjunto de idiomas; prompts de ejemplo en chino) |
| Licencia | Apache-2.0 (con componentes de Rockchip sujetos a LICENSE.rockchip) |
| Formato de pesos | RKLLM y RKNN (binarios nativos de Rockchip), no safetensors ni GGUF |
| Plataformas de destino | SoC RK3576 y RK3588, Linux ARM64 con driver RKNPU |
| Toolkits de conversión | RKLLM-Toolkit 2.0.0 y RKNN-Toolkit2 2.5.0 |
| Generación máxima por defecto | 256 tokens (configurable) |
| Preprocesado de imagen | Escalado proporcional con relleno (padding) a 448 × 448 |
| Tamaño del repositorio | 5,5 GB (incluye las dos variantes por chip, runtime y ejemplos) |

## Arquitectura y entrenamiento

El modelo es una variante multimodal de Qwen3.5-2B con el codificador visual congelado y un LoRA entrenado conjuntamente sobre las capas de lenguaje para cuatro familias de tareas: `symbol`, `footprint`, `callouts`, `dual/quad/small` y las tareas de selección `layout`, `route`, `layer`, `pair`, `via` y `style`. El entrenamiento partió independientemente de cada checkpoint base de Qwen3.5, sumó 16.097 ejemplos (con preguntas distintas sobre la misma imagen y aumentos de datos) y se realizó con el modo de razonamiento desactivado (etiquetas think desactivadas). Las imágenes se escalaron manteniendo la relación de aspecto con relleno a 448 × 448. Los detalles de frecuencias por tarea y versión de base están en `training.json` del repositorio.

La conversión a Rockchip mantiene la arquitectura completa pero compila dos binarios: uno para el codificador visual (RKNN) y otro para el modelo de lenguaje (RKLLM) cuantizado a 4 bits. Las variantes por chip difieren en la cuantización de activaciones (16 bits en RK3576, 8 bits en RK3588) y en el número de núcleos NPU utilizados. El runner `run_rk.py` gestiona el preprocesado, la orquestación imagen-texto y la decodificación. El autor indica que la conversión no ha sido probada end-to-end en placa física.

## Capacidades

- Generación de texto e interacción conversacional multimodal imagen-texto (el script permite usar solo texto si se omite la imagen).
- Reconocimiento de pines y generación de JSON con los nombres en orden de patilla a partir de un esquema de símbolo de componente.
- Extracción de parámetros de huella (número de pad, paso dentro de fila, separación entre filas, ancho y longitud).
- Lectura de cotas a partir de figuras con líneas de dimensión, distinguiendo entre distancias internas, externas y al centro.
- Extracción de dimensiones mecánicas (en milímetros) de dibujos de encapsulados DIP, QFP o similares (`dual`, `quad`, `small`).
- Selección entre propuestas candidatas de PCB A/B (con opción C de rechazo en tareas que lo permiten) para decisiones de enrutado, capas, pares y vías.
- Salida estructurada tipo JSON por tarea en las tareas de lectura y opción única en las de selección.
- Cuantización 4 bits para ejecución en NPU Rockchip; no tiene funcionalidades de tool calling, audio o video documentadas.

## Casos de uso

- Validación automática de símbolos esquemáticos en EasyEDA: el modelo recibe la imagen del símbolo y devuelve un JSON con los nombres de pin en orden, que puede compararse contra la librería de huellas para detectar errores de patillaje antes de exportar el netlist.
- Extracción rápida de parámetros de footprint en librerías de componentes: a partir de una captura del encapsulado recomendado se obtienen pad count, pitch y dimensiones, lo que acelera la revisión de librerías antes de PCBA.
- Generación de cotas de verificación desde planos mecánicos de encapsulados: útil para contrastar valores publicados frente al datasheet del fabricante en procesos de inbound inspection.
- Selección asistida de topologías de PCB: la función de selección A/B/C sirve como segunda opinión en revisiones de layout (stackup, vías, pareado de líneas) cuando otras herramientas o ingenieros proponen alternativas.
- Asistente de incorporación para técnicos de electrónica: ejecutado localmente en una placa RK3588 o RK3576 sin conexión, permite consultar sobre partes de un esquema ya convertidas a imagen.
- Demos y pruebas de concepto de IA en el borde para electrónica: la ventana corta (2048 tokens) y el preprocesado a 448 × 448 lo hacen apto para prototipos que caben en 2,7-2,8 GB de disco y se ejecutan sin GPU, como un puesto de banco de trabajo.
- Catalogación de documentación técnica: combinando las capacidades de lectura y las tareas de selección, puede servir como paso inicial de un pipeline que extraiga metadatos de hojas de datos y haga preguntas de validación sobre la imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica en la model card resultados de exactitud del modelo BF16 original Qwen3.5-2B-EasyEDA sobre 2.084 preguntas de test propias, así como una comparación entre base y fine-tuning; esas cifras no corresponden a esta conversión RKNN/RKLLM. En la model card se menciona además un caso concreto de error: un valor de longitud de patilla leído como 0,72 mm frente a 0,835 mm de referencia, con una desviación de 0,115 mm por encima de la tolerancia de ±0,1 mm. No hay números publicados del RKNN/RKLLM (precisión, latencia ni throughput).

## Requisitos de hardware

- Plataforma de destino: solo SoC Rockchip RK3576 y RK3588 (Linux ARM64 con driver RKNPU).
- Tamaño de ficheros: 2,75 GB para RK3576 (W4A16_G128, 2 núcleos NPU) y 2,69 GB para RK3588 (W4A8, 3 núcleos NPU); el consu m de memoria es superior porque se añaden sistema, KV cache y librerías.
- NPU: 2 núcleos en RK3576, 3 núcleos en RK3588.
- Sin soporte documentado para GPU de consumo (RTX, A100, etc.) ni para CPU x86; este repositorio no incluye los formatos safetensors/GGUF/ONNX del modelo (existen repos hermanos para CPU/GPU, ONNX e Intel NPU).
- Despliegue: runner `run_rk.py` del repositorio (con `Pillow>=9.1` y `numpy`), librerías ARM64 de Rockchip RKLLM/RKNN. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el autor no ha hecho medidas sobre placa física.
- Dependencias en placa: libstdc++6 y libgomp1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Plataforma de ejecución | Formato de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-2B-EasyEDA-RKNN-RKLLM (este) | 2B | 2048 tokens | RK3576 / RK3588 NPU | RKNN + RKLLM (4 bits) | Apache-2.0 | Hugging Face, conversión sin validar en placa |
| Qwen3.5-2B-EasyEDA (base) | 2B | No disponible | CPU / GPU | safetensors (BF16) | Apache-2.0 | Hugging Face |
| Qwen3.5-2B-EasyEDA-ONNX | 2B | No disponible | CPU / GPU | ONNX | Apache-2.0 | Hugging Face |
| Qwen3.5-2B-EasyEDA-Intel-NPU | 2B | No disponible | Intel NPU | Formato Intel | Apache-2.0 | Hugging Face |
| Qwen3.5-4B-EasyEDA-RKNN-RKLLM | 4B | No disponible | RK3576 / RK3588 NPU | RKNN + RKLLM | Apache-2.0 | Hugging Face |

El modelo base Qwen3.5-2B-EasyEDA y sus variantes comparten las mismas tareas EasyEDA y licencia; cambian el formato de despliegue'. No se han encontrado comparativas contra otros modelos específicos para lectura de documentación electrónica.

## Limitaciones y advertencias

- La conversión RKNN/RKLLM no ha sido validada con inferencia end-to-end en placa física; la precisión real y la latencia no están medidas.
- Los archivos de conversión por chip no son intercambiables: no mezclar los directorios de RK3576 y RK3588.
- La salida de las tareas mecánicas puede contener errores: la model card recoge un caso real con desviación de 0,115 mm, fuera de la tolerancia de ±0,1 mm; conviene contrastar con el datasheet del fabricante.
- Las tareas de PCB eligen entre propuestas candidatas ya dadas; no generan ficheros PCB completos ni esquemáticos.
- El modelo no ejecuta DRC; cualquier dato extraído debe pasar por un DRC antes de fabricar.
- La longitud de contexto es corta (2048 tokens) y la generación por defecto se limita a 256 tokens, lo que restringe el análisis de documentos extensos en una sola consulta.
- No se documenta la cobertura de idiomas; los ejemplos y prompts están en chino. La calidad en otros idiomas no está garantizada.
- La cuantización a 4 bits introduce degradación de precisión no cuantificada; los resultados mostrados corresponden al modelo BF16 original.
- La licencia Apache-2.0 exige conservar avisos de copyright; parte del runtime de Rockchip está bajo LICENSE.rockchip con sus propios términos y terceros, que deben respetarse.
- El modo de razonamiento (etiquetas think) se desactiva en entrenamiento; el modelo no es un asistente de razonamiento paso a paso.
- No es un modelo de propósito general validado: las capacidades descritas son las del ajuste en tareas EasyEDA; el uso fuera de esas tareas no está evaluado.
- En inferencia por defecto solo se procesa una imagen a 448 × 448; planos muy detallados pueden perder legibilidad.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA-RKNN-RKLLM
- Modelo base 2B: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA
- Variante ONNX 2B: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA-ONNX
- Variante Intel NPU 2B: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA-Intel-NPU
- Variante RKNN+RKLLM 4B: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA-RKNN-RKLLM
- Ejemplos por tarea: `examples/symbol.png`, `examples/footprint.png`, `examples/dual.png`, `examples/route.png`, `examples/outputs.json` (en el repositorio)
- Repositorio Rockchip RKLLM: https://github.com/airockchip/rknn-llm/tree/fb810a5e1233222602a9e54611b9897cfb98de5b
