# jiaheng0815/Swift-Bonsai-2-NInfer-Port

## Resumen

Swift-Bonsai-2-NInfer-Port es un paquete de inferencia completo, no un modelo nuevo, publicado por el usuario jiaheng0815 en Hugging Face. Empaqueta el modelo Swift Bonsai 2 27B de UkisAI —una variante de eficiencia de razonamiento del modelo ternario Ternary Bonsai 2 27B de PrismML, a su vez basado en Qwen3.8-27B— junto con el motor NInfer en una distribución lista para ejecutar en Windows sobre GPUs NVIDIA Blackwell (sm_120a). El objetivo es ofrecer inferencia de un modelo de 27B con cuantización ternaria de 1.58 bits y una ventana de contexto de 262.144 tokens en una única tarjeta de 16 GB, algo que en precisión convencional requeriría mucha más VRAM.

El aporte original del proyecto es la poda de vocabulario (de 248.320 a 208.030 tokens, sin pérdida de tokenización en chino e inglés) y un proceso de verificación byte a byte del artefacto convertido, además de ser la primera medición pública de un Swift completo con 262.144 tokens de contexto en una GPU Blackwell de 16 GB. El repositorio ocupa 14,2 GB e incluye el ejecutable del motor, DLLs, el modelo ya podado, la herramienta de recorte de vocabulario y scripts de arranque.

Se trata de un port comunitario sin afiliación con PrismML, UkisAI, Qwen ni CraneBW, orientado a usuarios que quieran probar el modelo sin montar un entorno de compilación ni resolver dependencias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.8-27B), pesos ternarios 1.58 bits |
| Parámetros totales | 27B (según denominación del modelo base) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (KV en nvfp4, 16 KiB/token) |
| Tipos de cuantización | Ternaria 1.58 bits (formato PQ2_0 del GGUF original); KV cache en nvfp4 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Artefacto propietario del motor NInfer (derivado byte a byte del GGUF oficial `Swift-Bonsai-2-PQ2_0.gguf`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de 27B parámetros con pesos cuantizados de forma ternaria (1.58 bits), lo que reduce drásticamente el espacio de almacenamiento y el ancho de banda de memoria necesario en inferencia. Swift Bonsai 2 es un ajuste fino de eficiencia sobre Ternary Bonsai 2 27B orientado a reducir la longitud de las cadenas de razonamiento: el autor original reporta una mediana de −39,8 % en tokens de pensamiento medida sobre GPQA-Diamond. El modelo conserva capacidades multimodales, ya que la model card indica pruebas de visión con gráficos, escenas, pares de imágenes y vídeo.

El port no reentrena ni recuantiza: convierte el GGUF oficial a un artefacto NInfer mediante un empaquetado byte a byte, sin desquantizar y volver a cuantizar, y valida el resultado con cuatro comprobaciones (disposición de la carga útil, tabla de símbolos, orden de filas y ensamblaje completo, 15/15). Después aplica una poda de vocabulario de 248.320 a 208.030 entradas con una auditoría de reconstrucción exacta y pérdida de tokenización de 0,0000 % en chino e inglés, reduciendo el artefacto de 7,736 GiB a 7,629 GiB. El motor NInfer emplea decodificación especulativa multi-token (MTP) con K=3 y caché de prefijo.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) heredado del modelo base.
- Comprensión de imágenes: gráficos, fotografías de escenas, comparación de dos imágenes y entrada de vídeo, según las pruebas del autor.
- Contexto largo real: recuperación correcta en una prueba de aguja en un pajar con 144.975 tokens.
- Soporte de chino e inglés; el vocabulario podado está optimizado para ambos idiomas.
- Servidor compatible con la API de OpenAI (`/v1/models` en `http://127.0.0.1:8080`), lo que facilita integrarlo con clientes existentes.
- Caché de prefijo para acelerar peticiones repetidas sobre el mismo contexto.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Análisis de documentos largos en local: con 262.144 tokens de contexto se pueden cargar informes completos, expedientes o bases de código medianas en una sola petición sin fragmentar, usando una RTX 5060 Ti de 16 GB.
- Asistente de razonamiento con presupuesto de tokens ajustado: el ajuste de Swift reduce la mediana de tokens de pensamiento un 39,8 % en tareas de razonamiento largo, lo que abarata el coste por respuesta en despliegues con muchas consultas.
- Procesamiento de documentación técnica bilingüe chino-inglés: la poda de vocabulario preserva la tokenización de ambos idiomas, por lo que es adecuado para traducción, resumen y extracción de datos en pares zh-en.
- Inspección de gráficos y capturas: la capacidad de visión permite extraer datos de diagramas, tablas en imagen o comparar capturas de interfaz en flujos de control de calidad.
- Despliegue de escritorio sin dependencias: el paquete incluye ejecutable, DLLs de FFmpeg y runtime de VC++, de modo que se puede distribuir una estación de trabajo Windows con inferencia local sin instalar CUDA ni Python.
- Prototipado e investigación sobre cuantización ternaria: sirve como banco de pruebas reproducible para medir perplejidad (4,9912 frente a 4,9895 de la línea base con KV fp8) y throughput en hardware Blackwell de gama consumer.
- Servicio interno con API compatible con OpenAI: al exponer `/v1/models`, se puede conectar a herramientas que ya hablan el protocolo de OpenAI sin adaptadores adicionales.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX 5060 Ti de 16 GB con Windows 11:

| Métrica | Valor |
|---|---|
| Contexto máximo | 262.144 tokens (KV nvfp4, 16 KiB/token) |
| Prefilling | 654 tok/s (entrada de ~20k) / 484 tok/s (131k) |
| Decodificación | 64 tok/s (texto corrido) / 82 tok/s (profundidad 131k, MTP K=3) |
| TTFT con caché de prefijo | 79 ms (15k) / 825 ms (131k) |
| Perplejidad (PPL) | 4,9912 (línea base 4,9895, mismo corpus con KV fp8) |
| Recuperación en contexto largo | correcta con 144.975 tokens |
| Verificación del artefacto | 15/15 en las cuatro comprobaciones; auditoría de poda ALL PASSED |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica que la reducción del 39,8 % de tokens de pensamiento se midió en GPQA-Diamond y que en tareas cortas no observó diferencias significativas en su comparación A/B local.

## Requisitos de hardware

- GPU NVIDIA Blackwell con sm_120a (serie RTX 50); el paquete no funciona en arquitecturas anteriores.
- VRAM mínima: 16 GB, suficiente para el modelo podado y 262.144 tokens de KV en nvfp4.
- Sistema operativo: Windows 10 u 11 de 64 bits.
- CUDA enlazado estáticamente; no requiere instalación de CUDA, FFmpeg ni VC++ (se incluyen en el paquete).
- Despliegue mediante el script `launch\launch_windows.bat` y el motor NInfer incluido; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta distribución.
- Throughput de referencia: 64-82 tok/s de decodificación y 484-654 tok/s de prefilling según profundidad de contexto.
- Ajustes recomendados en `docs/TUNING.md`: chunk 8192, MTP K=3, kv-capacity 262144.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Bonsai-2-NInfer-Port (este) | 27B | 262.144 | Ternaria 1.58 bits | Apache-2.0 | Paquete Windows/Blackwell en HF, ModelScope, GitHub y Gitee |
| Swift Bonsai 2 (UkisAI) | 27B | no disponible en la información | GGUF (PQ2_0) | Apache-2.0 | Hugging Face |
| Ternary Bonsai 2 27B (PrismML) | 27B | no disponible en la información | Ternaria 1.58 bits (GGUF) | Apache-2.0 | Hugging Face |
| Qwen3.8-27B (Qwen) | 27B | no disponible en la información | Precisión completa y cuantizaciones habituales | no disponible en la información | Hugging Face |

La comparación se limita a la cadena de derivación del propio modelo; no se dispone de datos de rendimiento de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en GPUs NVIDIA Blackwell sm_120a y Windows 10/11 de 64 bits; no hay soporte para Linux, macOS ni GPUs anteriores.
- El artefacto usa un formato propietario del motor NInfer, no safetensors ni GGUF estándar; queda atado al ejecutable incluido.
- Idiomas limitados a chino e inglés; el vocabulario podado puede degradar la tokenización en otros idiomas.
- La cuantización ternaria introduce pérdida de precisión; la PPL medida (4,9912) es ligeramente superior a la línea base (4,9895).
- Riesgo de alucinación inherente a un modelo de 27B con razonamiento extendido; no se han publicado evaluaciones de fidelidad factual.
- No se documenta soporte de tool calling ni de uso agéntico con llamadas a funciones.
- Es un port comunitario sin respaldo de PrismML, UkisAI, Qwen ni CraneBW; la licencia Apache-2.0 cubre los pesos y las herramientas, pero el paquete redistribuye FFmpeg (LGPL/GPL) y el runtime de VC++, con obligaciones propias.
- La reducción del 39,8 % de tokens de pensamiento no se reprodujo en tareas cortas según el propio autor.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; no hay validación independiente de las mediciones.

## Enlaces

- Hugging Face: https://huggingface.co/jiaheng0815/Swift-Bonsai-2-NInfer-Port
- ModelScope: https://www.modelscope.cn/models/jiaheng0815/Swift-Bonsai-2-NInfer-Port
- GitHub: https://github.com/jiaheng0815/Swift-Bonsai-2-NInfer-Port
- Gitee: https://gitee.com/fengjiaheng123/swift-bonsai-2-ninfer-port
- Modelo base (Swift Bonsai 2, UkisAI): https://huggingface.co/ukisai/Swift-Bonsai-2-GGUF
- Modelo ternario original (PrismML): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Motor NInfer base (CraneBW): https://github.com/CraneBW/ninfer-ternary-bonsai-ada
