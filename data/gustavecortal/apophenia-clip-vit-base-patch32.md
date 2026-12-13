# gustavecortal/apophenia-clip-vit-base-patch32

## Resumen

Apophenia-clip-vit-base-patch32 es un paquete de pesos ONNX derivados de CLIP ViT-B/32 de OpenAI, publicados por el desarrollador independiente gustavecortal para alimentar imagevolve, una herramienta web de busqueda evolutiva de transformaciones de imagen guiada por texto. No es un modelo nuevo entrenado desde cero: es una reexportacion cuantizada y parcialmente redimensionada del CLIP original, empaquetada para ejecutarse en el navegador mediante ONNX Runtime Web sobre WebGPU o WebAssembly.

El repositorio contiene el modelo de vision en dos variantes (q8a4 a 160 pixeles y q4f16 a 160 y 224 pixeles) y el modelo de texto en q4f16 con la tabla de tokens en int8. La innovacion practica esta en el despliegue: pesos de 4 y 8 bits, entradas reducidas a 160x160 y operadores estandar de ONNX que permiten puntuar unas 1.100 variantes de imagen por segundo en una GPU de gama media-alta.

Es relevante para quienes necesiten un codificador CLIP ligero y determinista para busqueda guiada por texto, filtrado semantico de imagenes o ranking de candidatos sin descenso de gradiente, ejecutable en cliente. El repositorio ocupa 0,3 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer dual (vision ViT-B/32 + texto CLIP), exportado a ONNX |
| Parametros totales | no disponible (heredados de CLIP ViT-B/32, aproximadamente 151 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens de texto (limite estandar de CLIP) |
| Tipos de cuantizacion | q4f16 (pesos 4 bits, activaciones fp16), q8a4 (pesos 8 bits MatMulNBits bloque 32 simetrico, computo int8 nivel 4), tabla de tokens en int8 con escala fp16 por fila |
| Idiomas soportados | no disponibles (CLIP es multilingue solo de forma indirecta; el modelo esta entrenado principalmente en pares imagen-texto en ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX (onnxruntime) |

## Arquitectura y entrenamiento

La arquitectura subyacente es CLIP ViT-B/32 de OpenAI: un codificador de imagen tipo Vision Transformer con parches de 32x32 y un codificador de texto transformer, alineados mediante contraste imagen-texto. Este repositorio no entrena ni ajusta el modelo; parte de la exportacion ONNX de Xenova (openai/clip-vit-base-patch32) y aplica dos modificaciones: la tabla de tokens del modelo de texto pasa a int8 (49.408 x 512 con escala fp16 por fila, reduciendo el fichero de 72,5 MB a 47,3 MB) y se genera una copia del modelo de vision que acepta imagenes de 160x160 en lugar de 224x224, con la rejilla de embeddings posicionales redimensionada de 7x7 a 5x5 por interpolacion bilineal y los reshapes ajustados a 26 tokens.

La variante de vision en 8 bits se construye desde la exportacion fp32 redimensionada a 160x160, con cada MatMul en 8 bits (MatMulNBits, bloque 32, simetrico) y computo en int8. No hay entrenamiento adicional, RLHF ni DPO. La fidelidad se documenta de forma cuantitativa: los embeddings de texto mantienen un coseno de 0,9998 o superior con el original en tres frases de prueba, y las puntuaciones de direccion sobre 3.600 fotografias transformadas y 16 frases correlacionan con el original con un minimo de 0,995. El modelo de vision de 8 bits correlaciona con el fp32 de 160 pixeles con 0,998 en la mediana y 0,994 en el peor caso, frente a 0,857 y 0,769 del q4f16.

## Capacidades

- Codificacion de imagenes en embeddings vectoriales (variantes de 160x160 y 224x224).
- Codificacion de texto en el mismo espacio latente, permitiendo similitud coseno imagen-texto.
- Puntuacion de ranking de imagenes o transformaciones respecto a una direccion semantica derivada de texto.
- Ejecucion en navegador mediante ONNX Runtime Web sobre WebGPU o WebAssembly.
- Inferencia por lotes con puntuaciones independientes del tamano de lote.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento, vision generativa, audio ni agentes multi-paso.
- No es un modelo generativo: no produce texto ni imagenes, solo embeddings y puntuaciones.

## Casos de uso

- Busqueda visual guiada por texto en el navegador: el modelo permite ordenar un conjunto de imagenes o variantes por su similitud con una frase, ejecutandose en el cliente sin enviar datos a un servidor.
- Edicion de imagen interactiva: imagevolve lo usa para puntuar programas de transformaciones deterministas (desplazamientos de mosaico, remolinos, recoloreados) y seleccionar los que acercan la imagen al texto objetivo, a unas 1.100 variantes por segundo en WebGPU.
- Filtrado semantico de miniaturas: integrado en una galeria web, permite descartar o priorizar imagenes segun una consulta textual con latencia de milisegundos por imagen.
- Moderacion o clasificacion ligera de contenido visual: comparando embeddings contra un conjunto de frases de referencia se puede etiquetar de forma aproximada el contenido de una imagen en el propio dispositivo.
- Prototipado de interfaces de busqueda multimodal: sirve como codificador de referencia para validar pipelines de recuperacion imagen-texto antes de invertir en modelos mayores.
- Demostraciones educativas de CLIP: al ser un paquete ONNX pequeno y con fidelidad documentada, es util para ensenar el funcionamiento del espacio latente compartido sin infraestructura de GPU dedicada.
- Preprocesado en pipelines de vision: puede generar embeddings de imagen en el cliente y enviar solo los vectores al backend, reduciendo ancho de banda y coste de computo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor documenta metricas de fidelidad y latencia especificas del despliegue:

| Metrica | Valor |
|---|---|
| Coseno de embeddings de texto frente al original | 0,9998 o superior (3 frases, Node y navegador, ambos backends) |
| Correlacion de puntuaciones de direccion con el original | 0,995 en el peor caso (3.600 imagenes, 16 frases) |
| Correlacion del vision q8a4 160 con fp32 160 | 0,998 mediana, 0,994 peor caso (80 imagenes, 3 frases, Node) |
| Correlacion del vision q4f16 160 con fp32 160 | 0,857 mediana, 0,769 peor caso |
| Correlacion del modelo de 160 pixeles con el de 224 | 0,79 mediana en puntuaciones de direccion |
| Preferencia de revisor ciego por el modelo de 160 pixeles | 4 de 6 casos, 1 empate (1.200 candidatos por fotografia) |
| Latencia WebGPU (Intel Arc A770) | 2,1 ms por imagen en lotes de 32 (q8a4) frente a 2,3 ms (q4f16) |
| Latencia WebAssembly (Intel i5-14400F, 8 hilos) | 24 ms por imagen (q8a4 reescrito a int8) frente a 44 ms |
| Latencia WebAssembly del modelo de 160 pixeles | 45 ms por imagen frente a 71 ms del de 224 (Edge, Intel i5-14400F) |
| Throughput en WebGPU | aproximadamente 1.100 variantes por segundo en una GPU de 350 USD |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 0,3 GB y los ficheros individuales son de decenas de MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el autor reporta pruebas en Intel Arc A770; cualquier GPU con soporte WebGPU (NVIDIA, AMD, Intel) es adecuada. En CPU se ejecuta via WebAssembly con varios hilos.
- Cabe en GPU consumer: si, incluidas integradas y moviles con WebGPU o WebAssembly.
- Opciones de despliegue: ONNX Runtime Web (WebGPU y WebAssembly), ONNX Runtime en Node; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 2,1 ms por imagen en WebGPU (lotes de 32), 24 ms por imagen en WebAssembly con 8 hilos, y aproximadamente 1.100 variantes por segundo en WebGPU en hardware de gama media-alta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| apophenia-clip-vit-base-patch32 | aproximadamente 151 M (heredados de CLIP ViT-B/32) | 77 tokens | ONNX q4f16 / q8a4 | MIT | Hugging Face |
| openai/clip-vit-base-patch32 | aproximadamente 151 M | 77 tokens | PyTorch (safetensors) | MIT | Hugging Face |
| Xenova/clip-vit-base-patch32 | aproximadamente 151 M | 77 tokens | ONNX (fp32 y q4f16) | MIT | Hugging Face |
| openai/clip-vit-large-patch14 | aproximadamente 428 M | 77 tokens | PyTorch | MIT | Hugging Face |

Frente a openai/clip-vit-base-patch32, este paquete anade cuantizacion agresiva, entrada reducida a 160 pixeles y optimizacion para navegador, a costa de una ligera perdida de fidelidad. Frente a Xenova/clip-vit-base-patch32, incorpora la tabla de tokens en int8 y la variante de 160 pixeles, con mejor correlacion que el q4f16 original. Frente a CLIP ViT-L/14, ofrece menor calidad semantica pero un coste de inferencia mucho menor y ejecucion en cliente.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings y puntuaciones de similitud; no genera texto ni imagenes.
- La ventana de texto esta limitada a 77 tokens, el limite estandar de CLIP.
- El modelo de 160 pixeles pierde fidelidad frente al de 224 (correlacion de 0,79 en la mediana); el autor lo justifica con preferencia humana en pruebas ciegas, pero no es equivalente.
- La variante q4f16 del modelo de vision muestra una correlacion notablemente menor (0,857 mediana, 0,769 peor caso) que la q8a4; para aplicaciones sensibles a la precision conviene usar la de 8 bits.
- CLIP hereda sesgos de sus datos de entrenamiento imagen-texto, principalmente en ingles, con posibles sesgos de genero, raza y cultura; no se documentan evaluaciones de sesgo en este repositorio.
- El soporte multilingue es limitado: las consultas en castellano pueden funcionar peor que en ingles al no haberse entrenado el modelo para ello.
- El rendimiento depende del backend: WebGPU y WebAssembly dan latencias muy distintas, y el autor solo reporta pruebas en hardware concreto (Intel Arc A770, Intel i5-14400F).
- Aunque la licencia es MIT, se heredan las condiciones del CLIP original de OpenAI, tambien MIT; no se documentan restricciones adicionales para uso comercial.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que carece de validacion por parte de la comunidad.
- La fecha de creacion indicada (2026) es posterior a la de actualizacion en algunos metadatos; conviene verificar la revision fijada que consume imagevolve.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gustavecortal/apophenia-clip-vit-base-patch32
- Proyecto imagevolve: https://gustavecortal.com/imagevolve/
- Exportacion ONNX de referencia: https://huggingface.co/Xenova/clip-vit-base-patch32
- CLIP original de OpenAI: https://huggingface.co/openai/clip-vit-base-patch32
- Repositorio de CLIP: https://github.com/openai/CLIP
