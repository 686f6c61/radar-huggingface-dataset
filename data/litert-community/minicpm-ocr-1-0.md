# litert-community/MiniCPM-OCR-1.0

## Resumen
MiniCPM-OCR-1.0 es un modelo de vision-lenguaje de 1.3B parámetros especializado en OCR y parseo de documentos, desarrollado por OpenBMB. Se entrena sobre MiniCPM-V 4.6 y combina un codificador visual de 27 capas con un decodificador de texto híbrido estilo Qwen3.5 (18 capas GatedDeltaNet y 6 capas de atención). Es capaz de reconocer texto impreso y manuscrito, tablas, fórmulas matemáticas, sellos y gráficos, además de extraer campos con nombre. Esta versión, publicada por litert-community, son conversiones a formato LiteRT-LM (`.litertlm`) pensadas para inferencia on-device en smartphones, Mac y otros dispositivos con CPU/GPU.

La relevancia de esta publicación reside en llevar OCR de calidad documental a dispositivos de borde: el modelo cuantizado en int8 ocupa entre 1.55 y 2.00 GB, ejecuta sobre LiteRT-LM 0.18.1, 0.19.0 y 0.20, y en un Galaxy S26 procesa una región de 448×448 en aproximadamente 10 s por petición. El modelo base se publicó el 21 de octubre de 2026 bajo licencia Apache 2.0 y esta conversión el 29 de octubre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje: codificador visual de 27 capas + decodificador de texto híbrido GatedDeltaNet/atención (18 capas GatedDeltaNet + 6 de atención) |
| Parámetros totales | 1.3B (modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 (decodificador con cuantización dinámica por canal; embedding int8; adaptador fp16; codificador visual en fp16 o int8 dinámico) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) |
| Tamaño de cada fichero | 1.55–2.00 GB según variante |
| Tokenización de imagen | 448×448 → 256 image tokens; páginas grandes → vista general + hasta 9 recortes |
| Runtime | LiteRT-LM 0.18.1, 0.19.0 y 0.20 (variantes `gpu_composite_v0200`) |

## Arquitectura y entrenamiento
El modelo base es un vision-lenguaje de 1.3B parámetros con un codificador de visión de 27 capas acoplado a un decodificador de texto híbrido: 18 capas GatedDeltaNet (atención lineal recurrente) y 6 capas de atención estándar, un diseño similar al de la familia Qwen3.5. El procesador de imagen convierte una imagen de 448×448 en 256 tokens visuales; para páginas grandes genera una vista general más hasta 9 recortes adicionales.

No se han facilitado en la información disponible datos sobre el volumen de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO. La versión aquí documentada es una conversión a LiteRT-LM de openbmb/MiniCPM-OCR-1.0 realizada con la herramienta `hf-to-litertlm`, con cuantización int8 del decodificador (dejando en fp32 las proyecciones de compuerta y decaimiento de las 36 GatedDeltaNet), tabla de embeddings int8 y adaptador fp16. Las variantes `gpu_composite_v0200` reexportan el decodificador con operaciones compuestas para GPU en LiteRT-LM 0.20.

## Capacidades
- Reconocimiento de texto en documentos, recibos y regiones de imagen.
- Reconocimiento de tablas, fórmulas matemáticas en LaTeX, sellos y gráficos.
- Extracción de campos con nombre (named fields) a partir de documentos.
- Generación de salida en LaTeX para fórmulas (con posible espaciado no exacto en la variante int8 del codificador visual).
- Procesamiento multilingüe limitado a inglés y chino.
- Inferencia on-device en formato LiteRT-LM sin necesidad de GPU de servidor.
- Segmentación automática de páginas grandes en vista general más hasta 9 recortes.
- Pipeline image-text-to-text (entrada de imagen y texto, salida de texto).

## Casos de uso
- Digitalización de recibos y facturas en móvil: capturar una región o página, enviar al modelo on-device con LiteRT-LM y extraer campos con nombre y tablas sin salir del dispositivo; es adecuado por su tamaño de 1.55–2.00 GB y su ejecución en CPU.
- Parseo de documentos escaneados en Mac: usar la variante `MiniCPM-OCR-1.0-VL_int8.litertlm` con el codificador visual en GPU, con unos 20 s por página A4 en pruebas del autor.
- Extracción de fórmulas científicas: procesar recortes de ecuaciones y obtener LaTeX; útil en flujos de digitalización de apuntes o literatura técnica.
- Reconocimiento de tablas en informes: dividir la página en recortes de 448×448 y reconstruir la tabla a partir de la salida del modelo.
- Aplicaciones Android de accesibilidad: integrar LiteRT-LM en una app que lea carteles, etiquetas o menús en inglés o chino sin conexión.
- Pipeline de archivo documental con verificación humana: el modelo on-device realiza el primer parseo y un sistema posterior valida los campos extraídos.
- Detección de sellos y gráficos en certificados: procesar imágenes de documentos oficiales para localizar y transcribir sellos y diagramas.
- Integración en flujos de escritorio multiplataforma con LiteRT-LM como runtime ligero frente a servidores de inferencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

Datos de rendimiento de la conversión proporcionados por el autor:

| Escenario | Dispositivo | Configuración | Tiempo |
|---|---|---|---|
| Región 448×448 | Galaxy S26 | `VL_int8vis` en CPU | ~10 s por petición |
| Región 448×448 | Galaxy S26 | `VL_int8vis` (segundo mejor) | ~11 s |
| Página A4 | Galaxy S26 | `VL_int8vis` | 25–26 s (siguiente mejor: 34 s) |
| Región 448×448 | Mac | `VL_int8vis` en CPU | 12.9 s (frente a 14.7 s de `VL_int8`) |
| Página A4 | Mac | `VL_int8` con visión en GPU | 20.0 s (frente a 22.2 s) |

En el Galaxy S26 el modelo usa como máximo 2.9 GB de memoria. En las pruebas del autor (2026-10-29), el modelo leyó las diez regiones de prueba con respuesta conocida sin errores.

## Requisitos de hardware
- VRAM/RAM estimada: entre 1.55 GB y 2.00 GB de pesos cuantizados, más memoria de runtime; el autor reporta un pico de 2.9 GB en Galaxy S26 con `VL_int8vis` en CPU.
- GPU recomendadas: no se especifican modelos concretos de escritorio; se mencionan GPU de Mac y GPU de Pixel 11 Pro con LiteRT-LM 0.20.2 (build Android).
- Compatibilidad con GPU de consumidor: el despliegue es on-device (smartphones Android, Mac), no orientado a GPU de escritorio tipo RTX.
- Opciones de despliegue: LiteRT-LM (obligatorio, versión 0.18.1, 0.19.0 o 0.20.1+ según variante). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 10 s por región 448×448 en Galaxy S26; 25–26 s por página A4; en Mac 12.9 s por región y 20.0 s por página en las configuraciones indicadas.
- Selección de fichero por dispositivo:
  - Mac con GPU: `MiniCPM-OCR-1.0-VL_int8_gpu_composite_v0200.litertlm` (1.95 GB).
  - Pixel 11 Pro con GPU: `MiniCPM-OCR-1.0-VL_int8vis_gpu_composite_v0200.litertlm` (1.55 GB).
  - Otras CPU de móvil o de ordenador: `MiniCPM-OCR-1.0-VL_int8vis.litertlm` (1.59 GB).
  - `VL_int8` (2.00 GB) preferible si el codificador visual va en GPU o si se requiere LaTeX con el espaciado original exacto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| litert-community/MiniCPM-OCR-1.0 | 1.3B | no disponible | LiteRT-LM int8 (1.55–2.00 GB) | Apache 2.0 | Conversión on-device para móvil/Mac |
| openbmb/MiniCPM-OCR-1.0 | 1.3B | no disponible | pesos del modelo base | Apache 2.0 | Modelo original; misma arquitectura |
| MiniCPM-V 4.6 | no disponible | no disponible | no disponible | no disponible | Base sobre la que se entrena MiniCPM-OCR-1.0 |

No se dispone de datos de rendimiento comparativos con otras alternativas OCR en la información proporcionada.

## Limitaciones y advertencias
- El runtime redimensiona cada imagen a 448×448 sin mantener la relación de aspecto y sin aplicar la orientación EXIF: es obligatorio preparar las imágenes (región centrada en un cuadrado blanco o página fragmentada según la rejilla del procesador del modelo).
- Una fórmula de prueba sale con espacios adicionales en LaTeX (`\frac{n (n + 1) (2 n + 1)}{6}`); el LaTeX es equivalente, pero no idéntico al original.
- En la GPU de Mac con directorio de caché, el codificador visual de `VL_int8vis` respondió `[Non-Text]`; el autor recomienda mantener ese codificador en CPU.
- `VL_int8vis` y `VL_int8vis_gpu_composite_v0200` comparten codificador visual, por lo que la limitación anterior aplica también a la variante GPU con visión int8.
- Idiomas soportados limitados a inglés y chino; no se documenta cobertura de otros idiomas.
- No se han publicado métricas de sesgo, tasa de alucinación ni benchmarks estándar.
- La latencia de 10 s por región y 25–26 s por página puede ser insuficiente para aplicaciones de tiempo real.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan restricciones adicionales del autor; conviene revisar la card del modelo base por si añade condiciones.
- Las variantes `v0200` requieren LiteRT-LM 0.20.1 o superior; las demás están hechas para 0.18.1 y 0.19.0.
- No se dispone de información sobre códigos de error o comportamiento ante entradas corruptas más allá del caso `[Non-Text]` documentado.

## Enlaces
- Hugging Face (esta conversión): https://huggingface.co/litert-community/MiniCPM-OCR-1.0
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Herramienta hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Ficheros de la conversión:
  - `MiniCPM-OCR-1.0-VL_int8_gpu_composite_v0200.litertlm`: https://huggingface.co/litert-community/MiniCPM-OCR-1.0/blob/main/MiniCPM-OCR-1.0-VL_int8_gpu_composite_v0200.litertlm
  - `MiniCPM-OCR-1.0-VL_int8vis_gpu_composite_v0200.litertlm`: https://huggingface.co/litert-community/MiniCPM-OCR-1.0/blob/main/MiniCPM-OCR-1.0-VL_int8vis_gpu_composite_v0200.litertlm
  - `MiniCPM-OCR-1.0-VL_int8vis.litertlm`: https://huggingface.co/litert-community/MiniCPM-OCR-1.0/blob/main/MiniCPM-OCR-1.0-VL_int8vis.litertlm
