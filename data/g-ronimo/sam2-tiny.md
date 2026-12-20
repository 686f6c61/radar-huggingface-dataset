# g-ronimo/sam2-tiny

## Resumen

`g-ronimo/sam2-tiny` es una conversión a ONNX Runtime del modelo de segmentación de imágenes `facebook/sam2-hiera-tiny`, parte de la familia SAM 2 (Segment Anything Model 2) de Meta. Lo publica el usuario g-ronimo (Gero Geri) como modelo derivado con licencia Apache 2.0, orientado a la tarea `mask-generation` (generación de máscaras de segmentación).

El aporte principal no es un modelo nuevo, sino un empaquetado ligero (repo de 0,2 GB) con pesos en FP16 y sesgos, normas y embeddings en FP32, pensado para ejecutarse en el runtime WebGPU/WASM del proyecto `next-sam` del mismo autor. Esto permite llevar SAM 2 a navegador y a entornos sin PyTorch, algo relevante para demos interactivas y aplicaciones de segmentación en cliente.

El modelo hereda la arquitectura Hiera-tiny de SAM 2, un backbone jerárquico de visión con codificador de prompts y decodificador de máscaras. No es un modelo de lenguaje: no genera texto ni procesa instrucciones, solo produce máscaras de segmentación a partir de una imagen y prompts (puntos, cajas o máscaras).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2 (Segment Anything Model 2) con backbone Hiera-tiny; codificador de imagen + codificador de prompt + decodificador de máscaras |
| Parametros totales | no disponible (el modelo base `facebook/sam2-hiera-tiny` es de la variante tiny de SAM 2; no se indica cifra exacta en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 para pesos principales; FP32 para sesgos, normas y embeddings |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX Runtime (fichero `sam2_hiera_tiny_fp16.bin`); repo de 0,2 GB |
| Libreria | sam2 |
| Pipeline | mask-generation |
| Modelo base | facebook/sam2-hiera-tiny |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SAM 2, presentada por Meta en 2024 como evolución de SAM para segmentación de imágenes y vídeo. Consta de un codificador de imagen con backbone jerárquico Hiera (variante tiny), un codificador de prompts que acepta puntos, cajas o máscaras previas, y un decodificador de máscaras que produce las máscaras finales. La conversión a ONNX Runtime mantiene la estructura del modelo base, pero cambia el formato de pesos y el runtime de ejecución.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens o imágenes, ni sobre si hubo etapas de ajuste específicas. El autor solo documenta el proceso de conversión a ONNX mediante un notebook público (`SAM2-to-ONNX.ipynb` en el repositorio `geronimi73/next-sam`). La innovación destacable de este paquete es la separación de precisión: pesos en FP16 y componentes sensibles (sesgos, normas, embeddings) en FP32, una práctica habitual para reducir tamaño y mantener estabilidad numérica en runtime WebGPU/WASM.

## Capacidades

- Segmentación de imágenes a partir de prompts: puntos, cajas delimitadoras o máscaras previas.
- Generación de máscaras de segmentación (pipeline `mask-generation`).
- Ejecución en navegador mediante WebGPU/WASM a través del runtime de `next-sam`.
- Ejecución en ONNX Runtime, sin dependencia de PyTorch en inferencia.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (es un modelo de visión).
- No dispone de modo thinking, visión multimodal ni audio.

## Casos de uso

- Segmentación interactiva en navegador: el modelo puede cargarse en una demo web con WebGPU/WASM y generar máscaras a partir de clics del usuario, gracias al empaquetado ONNX FP16 de 0,2 GB.
- Anotación asistida de datasets: en pipelines de etiquetado, el modelo propone máscaras iniciales que un anotador corrige, reduciendo el tiempo de etiquetado de imágenes.
- Recorte de objetos en aplicaciones de edición: integrado en herramientas de edición de imagen en cliente, permite seleccionar objetos con un punto o una caja y obtener la máscara correspondiente.
- Segmentación en dispositivos sin GPU dedicada: al ejecutarse en ONNX Runtime con FP16 y FP32 selectivo, es adecuado para entornos con CPU o GPU integrada donde no se quiere instalar PyTorch.
- Preprocesado para visión por computador: generar máscaras de objetos como paso previo a tareas de conteo, medición o clasificación en pipelines de análisis de imagen.
- Demos y prototipos educativos: el tamaño reducido del repo (0,2 GB) y la licencia Apache 2.0 facilitan su uso en talleres y pruebas de concepto sobre segmentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 0,2 GB y los pesos están en FP16, por lo que la huella de memoria es reducida, pero no se indica cifra exacta de VRAM.
- GPU recomendadas: no disponible; el autor orienta el paquete a WebGPU/WASM, lo que sugiere ejecución en navegadores con GPU compatible con WebGPU.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; el tamaño reducido del modelo base (variante tiny) sugiere que cabe en GPU de consumo, pero no se confirma en la información.
- Opciones de despliegue: ONNX Runtime; runtime WebGPU/WASM de `next-sam`; el notebook de conversión permite regenerar los pesos ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| g-ronimo/sam2-tiny | no disponible (base tiny) | no aplica | mask-generation | Apache 2.0 | Hugging Face, ONNX |
| facebook/sam2-hiera-tiny | no disponible (base tiny) | no aplica | mask-generation | Apache 2.0 | Hugging Face, PyTorch |
| SAM 2 (otras variantes, p. ej. large) | no disponible | no aplica | mask-generation | Apache 2.0 | Hugging Face, PyTorch |
| SAM (v1) | no disponible | no aplica | mask-generation | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes de la misma familia SAM/SAM 2; no se dispone de datos de rendimiento ni de parámetros exactos en la información proporcionada para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Es un modelo de visión: no procesa texto ni instrucciones lingüísticas, por lo que no debe evaluarse con métricas de LLM.
- No se documentan sesgos específicos, pero al ser un derivado de SAM 2 hereda las limitaciones del modelo base en cuanto a objetos poco comunes, imágenes de baja calidad o dominios muy especializados.
- Riesgo de máscaras imprecisas en objetos ambiguos, ocluidos o de gran tamaño; no se han publicado métricas de calidad en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `facebook/sam2-hiera-tiny` y de los datos de entrenamiento originales.
- El paquete está optimizado para el runtime WebGPU/WASM de `next-sam`; usarlo en otros runtimes ONNX puede requerir ajustes.
- No hay información sobre idiomas ni sobre soporte multilingüe porque no aplica a un modelo de segmentación.
- El número de descargas es 0 y el modelo tiene 6 likes, lo que indica un uso muy incipiente; no hay evidencia de validación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/g-ronimo/sam2-tiny
- Modelo base: https://huggingface.co/facebook/sam2-hiera-tiny
- Notebook de conversión: https://github.com/geronimi73/next-sam/blob/main/notebooks/SAM2-to-ONNX.ipynb
- Runtime next-sam: https://github.com/geronimi73/next-sam
- Demo: https://sam2-seven.vercel.app
