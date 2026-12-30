# fastforks/parseq

## Resumen

PARSeq (fastforks) es un modelo de reconocimiento de texto en escena (scene text recognition) empaquetado para la librería fastforks. Implementa la arquitectura PARSeq descrita por Bautista y Atienza en ECCV 2022: un encoder ViT sobre recortes de palabra de 32 x 128 píxeles y una capa de decoder Transformer de doble flujo entrenada con modelado autoregresivo permutado. Es un reconocedor puro: lee un único recorte de palabra o línea corta (94 caracteres: letras latinas, dígitos y puntuación ASCII, sin espacio).

El repositorio de Hugging Face es solo una model card: no aloja pesos. La librería fastforks descarga los checkpoints originales de los autores desde GitHub Releases y los verifica contra hashes SHA-256. Se ofrecen dos variantes (`parseq@1` y `parseq-tiny@1`), con backends `portable` y `kernels`, y una integración de OCR completa que empareja un detector (por ejemplo `ppocrv5-mobile`) con este reconocedor para páginas completas.

Es relevante para desarrolladores que necesitan OCR rápido y desplegable en GPU de consumo: en una RTX 5060 Ti 16 GB, la variante `parseq` procesa un recorte de 32 x 128 en 1,64 ms con el backend `kernels`, frente a 15,9 ms en fp32 original, con un pico de memoria de 114 MiB asignados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ViT sobre recorte 32x128 + capa decoder Transformer de doble flujo (permuted autoregressive sequence modelling) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen; imagenes de cualquier H x W >= 32, rellenadas a multiplo de 32) |
| Tipos de cuantizacion | no disponible (se reportan fp16, fp32 y TensorRT fp16) |
| Idiomas soportados | no disponibles (alfabeto de 94 caracteres: letras latinas, digitos y puntuacion ASCII, sin espacio) |
| Licencia | Codigo: Apache-2.0. Pesos: sin licencia separada declarada por los autores; la model card asume Apache-2.0 para uso comercial |
| Formato de pesos | Checkpoints PyTorch (.pt) descargados de GitHub Releases; compatibilidad GGUF no disponible |

## Arquitectura y entrenamiento

PARSeq combina un encoder ViT que procesa el recorte de imagen (32 x 128) con una única capa de decoder Transformer de doble flujo. El entrenamiento emplea modelado autoregresivo permutado, lo que permite que el decoder refine una hipótesis inicial en una segunda pasada; la decodificacion es autoregresiva voraz seguida de una pasada de refinamiento, como en el `read.py` original. La variante `parseq-tiny` reduce el coste computacional manteniendo la misma interfaz.

Los datos de entrenamiento de los checkpoints liberados no se detallan en el README. Segun la model card, los mejores modelos del paper usan la union de datos reales del articulo: COCO-Text, RCTW17, Uber-Text, ArT, LSVT, MLT19, ReCTS, TextOCR y OpenVINO. No se reporta RLHF ni DPO; es un modelo supervisado de reconocimiento de secuencias.

## Capacidades

- Reconocimiento de texto en recortes de palabra o línea corta (un único cuadrilátero por imagen).
- Salida de líneas de texto con cuadrilátero `[N, 4, 2]`, texto y confianza `[N]` cuando se combina con un detector.
- Decodificacion autoregresiva voraz con una pasada de refinamiento.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al alfabeto de 94 caracteres (letras latinas, dígitos, puntuación ASCII, sin espacio).
- Sin modo thinking, visión general, audio ni otras modalidades fuera del OCR.
- Integrándose con un detector como `ppocrv5-mobile`, procesa páginas completas y devuelve líneas en orden de lectura.

## Casos de uso

- Digitalización de documentos escaneados: combinado con un detector de cajas de texto, extrae líneas de facturas, formularios o contratos y devuelve texto y confianza por línea para pipelines de OCR batch.
- Lectura de matrículas y rótulos: el modelo reconoce recortes cortos con alta precisión (98,37 % en IIIT5K con `parseq`), útil en sistemas de control de acceso o inventario.
- Extracción de texto en capturas de pantalla: el backend `kernels` procesa recortes en 1,64 ms, adecuado para procesar lotes grandes de capturas en una GPU de consumo.
- Automatización de entrada de datos en back-office: con la salida `boxes`/`texts`/`scores`, permite validar manualmente solo las líneas con baja confianza.
- Indexación de bibliotecas de imágenes: un pipeline de detección + reconocimiento puede extraer texto de fotos de archivo para buscadores internos.
- Preprocesamiento para RAG sobre documentos escaneados: convierte páginas en texto limpio antes de fragmentar y generar embeddings.
- Procesamiento en tiempo real en edge: la variante `parseq-tiny` reduce el coste (1,44 ms con `kernels` y picos de 78 MiB asignados) para dispositivos con GPU limitada.

## Benchmarks y rendimiento

Datos disponibles de accuracy sobre IIIT5K (recortes oficiales de test, sin lexicon, exactitud y similitud de edición normalizada):

| Variante | Dataset | Original fp32 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `parseq` | IIIT5K word crops, accuracy / similitud % | 98.37 / 99.62 | 98.37 / 99.62 | 98.37 / 99.62 | 98.37 / 99.62 |
| `parseq-tiny` | IIIT5K word crops, accuracy / similitud % | 97.67 / 99.45 | no disponible | 97.67 / 99.45 | no disponible |

Datos de velocidad y memoria (sintético, 32x128, RTX 5060 Ti 16 GB, sm_120):

| Modelo | Time (ms): original fp32 | Original | Portable | Kernels | Pico asignado / reservado (MiB): portable |
|---|---|---|---|---|---|
| `parseq` | 15.9 | 19.6 | 2.60 | 1.64 | 114 / 202 |
| `parseq-tiny` | 14.6 | 18.0 | 1.69 | 1.44 | 78 / 116 |

Con `torch.compile` y TensorRT se reportan 8,80 ms y 1,67 ms respectivamente para `parseq` en 32x128; el build de TensorRT consume 114 s. Carga del modelo: 0,27 s (portable) para `parseq` y 0,25 s para `parseq-tiny`.

## Requisitos de hardware

- VRAM estimada: menos de 1 GiB en todas las configuraciones; el pico medido es de 114 MiB asignados (202 MiB reservados) para `parseq` en 32x128 y 78 MiB (116 MiB reservados) para `parseq-tiny`.
- GPU recomendadas: RTX 5060 Ti 16 GB es la referencia medida; cualquier GPU CUDA con soporte fp16 debería funcionar. A100, H100 y RTX 4090 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo sin problemas; incluso las variantes de entrada de gama con pocos GiB de VRAM son suficientes.
- Entradas grandes: se ha probado hasta 3000x4000 con 0,3 GiB de pico asignado (portable, fp16) en ambas variantes.
- Opciones de despliegue: librería fastforks con backends `portable` y `kernels`; exportación a ONNX + TensorRT; `torch.compile`. vLLM, llama.cpp, Ollama y TGI no son aplicables porque el modelo es de imagen a texto, no un LLM.
- Latencia y throughput: 1,64 ms por recorte 32x128 con `kernels` en `parseq` (9,7x frente a fp32 original); primera llamada de 0,43 s con `kernels`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PARSeq (fastforks) | Reconocedor OCR (ViT + Transformer) | no disponible | Recorte 32x128; H x W >= 32 | 98,37 % en IIIT5K | Codigo Apache-2.0; pesos sin licencia separada | Pesos via GitHub Releases, wrapper fastforks |
| PARSeq original (baudm) | Reconocedor OCR | no disponible | Recorte 32x128 | 98,37 % en IIIT5K (fp32) | Apache-2.0 (codigo) | Repositorio GitHub con pesos y codigo |
| `ppocrv5-mobile` | Detector OCR | no disponible | Imagenes de pagina | no disponible | no disponible | Usado por fastforks como detector complementario |
| OCR de propósito general (p. ej. Tesseract) | OCR clasico | no disponible | Paginas completas | no disponible en esta informacion | no disponible | Disponible |

La informacion proporcionada no incluye benchmarks comparativos frente a PP-OCR, TrOCR o Tesseract; la comparativa anterior se limita a caracteristicas documentadas.

## Limitaciones y advertencias

- Es un reconocedor, no un detector: la imagen completa se interpreta como una única línea (un cuadrilátero). Para páginas completas hay que emparejarlo con un detector.
- Alfabeto limitado a 94 caracteres: letras latinas, dígitos y puntuación ASCII; no reconoce espacios ni alfabetos no latinos.
- El README no especifica los datos de entrenamiento exactos de los checkpoints liberados.
- La licencia de los pesos no está declarada por los autores; la model card asume Apache-2.0 por extensión del código, lo que debe verificarse antes de uso comercial.
- Tier experimental en la librería fastforks: la API y los backends pueden cambiar.
- Diferencias de rendimiento entre backends: `torch.compile` empeora la latencia en `parseq` (8,80 ms frente a 2,60 ms de `portable`) por el coste de compilación y la forma de la grafo.
- El repositorio de Hugging Face no contiene pesos; sin conexión a GitHub Releases no se puede cargar el modelo.
- Riesgo de alucinación en reconocimiento: las salidas incluyen `scores` por línea que deben usarse para filtrar predicciones de baja confianza.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/parseq
- Codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernel-libs
- Codigo original PARSeq: https://github.com/baudm/parseq (commit `1902db043c02`)
- Licencia original: https://github.com/baudm/parseq/blob/1902db043c029a7e03a3818c616c06600af574be/LICENSE
- Pesos `parseq@1`: https://github.com/baudm/parseq/releases/download/v1.0.0/parseq-bb5792a6.pt
- Pesos `parseq-tiny@1`: https://github.com/baudm/parseq/releases/download/v1.0.0/parseq_tiny-e7a21b54.pt
- Metodologia de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Card TOML con hashes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/ocr/models/parseq/card.toml
- Paper: Bautista y Atienza, ECCV 2022 (no se proporciona URL en la informacion disponible)
