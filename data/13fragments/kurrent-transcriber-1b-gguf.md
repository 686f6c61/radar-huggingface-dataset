# 13fragments/kurrent-transcriber-1b-GGUF

## Resumen

Kurrent Transcriber 1B GGUF es la distribucion cuantizada en formato GGUF de Kurrent Transcriber 1B v1.2, un modelo multimodal de tipo image-text-to-text especializado en reconocimiento de texto manuscrito (HTR) y OCR de documentos historicos alemanes, en particular escritura Kurrent y Sütterlin. Lo desarrolla el usuario 13fragments y se publica bajo licencia CC BY-SA 4.0, con 596.049.920 parametros de pesos completos en el modelo base.

El modelo transcribe paginas completas linea por linea tal como estan escritas, sin modernizacion silenciosa, y produce marcado HTML `<table>` para registros tabulares de archivo. Su relevancia practica es que funciona offline con `llama.cpp` en CPU, Apple Silicon, Vulkan o CUDA sin necesidad de PyTorch, con un paquete por defecto de 1,09 GB (`text-q8_0.gguf` + `mmproj-q8_0.gguf`) a una resolucion de imagen de 1540 px.

La version 1.2.1 (18 de diciembre de 2026) es un parche de fiabilidad del cliente sobre los mismos pesos GGUF de v1.2, y anade soporte para tablas de archivo a multiples escalas y de libros parroquiales (*Kirchenbuch*). El autor advierte explicitamente de que la salida es un borrador que debe revisarse linea a linea contra el escaneo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text (codificador de vision + modelo de lenguaje) derivada de LightOnOCR-3-1B; pesos en GGUF |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente; el pipeline de inferencia usa 1540/4096 (resolucion/contexto) |
| Tipos de cuantizacion | Q8_0 (texto y proyector de vision), BF16 (proyector de vision opcional) |
| Idiomas soportados | Aleman (`de`) |
| Licencia | CC BY-SA 4.0 (pesos); Apache-2.0 (base LightOnOCR-3-1B y `transcribe.py`) |
| Formato de pesos | GGUF (`text-q8_0.gguf`, `mmproj-q8_0.gguf`, `mmproj-bf16.gguf`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal de dos componentes: un modelo de lenguaje cuantizado en `text-q8_0.gguf` y un proyector de vision (`mmproj-q8_0.gguf` o `mmproj-bf16.gguf`) con cabecera `clip.vision.image_size=1540`. La arquitextura base es la de LightOnOCR-3-1B, adaptada y entrenada para transcripcion de escritura historica alemana a nivel de pagina.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni el uso de RLHF o DPO. La informacion publicada indica que v1.2 actualiza 465 de 532 tensores BF16 respecto a v1.1.1 (200 de 222 tensores de vision y 265 de 310 del modelo de lenguaje) y que los GGUF se convirtieron desde `model.safetensors` con `convert_hf_to_gguf.py` (build b12651) y se verificaron bit-exactos en dos compilaciones independientes. El proyector Q8_0 se cuantizo de forma determinista desde `mmproj-bf16.gguf` (170 de 222 tensores cuantizados, median relative RMS 0,00546).

## Capacidades

- Transcripcion de paginas completas de escritura Kurrent, Sütterlin y manuscritos alemanes relacionados, linea por linea y tal como estan escritas.
- Modo diplomatico (`--raw` / `raw_text`, version `lg-v2`) que preserva la `ſ` larga y las marcas originales.
- Generacion de marcado HTML `<table>` para registros tabulares y libros parroquiales (*Kirchenbuch*).
- Soporte de multiples escalas de imagen para documentos de archivo.
- Procesamiento offline sin PyTorch mediante `llama.cpp` en CPU, Apple Silicon, Vulkan o CUDA.
- Conversacional (`conversational` en metadatos) y compatible con endpoints.
- Soporte de carpetas locales y PDF como entrada valida mediante `transcribe.py`.
- No soporta tool calling ni agentes multi-paso documentados; no hay modo vision general ni audio.

## Casos de uso

- Digitalizacion de registros parroquiales: el modelo genera `<table>` HTML para libros *Kirchenbuch* con precision de celda no verificada, siendo adecuado como borrador inicial que un archivista revisa linea a linea.
- Transcripcion de expedientes historicos alemanes escaneados en lote: `transcribe.py` acepta una carpeta local o PDF y produce texto diplomatico con `ſ` larga, util para alimentar motores de busqueda documental.
- Preservacion digital en archivos locales sin GPU: funciona en CPU (21,9 s/pagina con 8 nucleos, 37,9 s/pagina con 4 nucleos) o Apple M1 Pro (8,2 s/pagina), sin dependencias de PyTorch.
- Investigacion historica sobre fuentes manuscritas alemanas: la salida diplomatica preserva ortografia original, necesaria para estudios filologicos y paleograficos.
- Extraccion de datos de registros civiles y padrones tabulares: genera tablas HTML que pueden post-procesarse a CSV o JSON tras revision humana.
- Despliegue en servidor Vulkan barato: 3,4 s/pagina medido en Vulkan con el par de 1,09 GB, adecuado para volumen medio sin hardware dedicado.
- Pipelines de revision asistida: al ser un borrador verificable, encaja en flujos donde un humano valida cada linea contra el escaneo antes de publicar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que ni v1.2 BF16 ni estos GGUF tienen puntuacion en el Kurrent Pages Benchmark; los registros de releases anteriores permanecen archivados en las etiquetas `v1.1` y `v1.0` del repositorio principal.

Datos de rendimiento publicados (medidos sobre la arquitectura identica v1.1 de 1,09 GB, `llama.cpp` b12651, RSS 2,99 GB):

| Entorno | Velocidad |
|---|---|
| Apple M1 Pro | 8,2 s/pagina |
| CPU x86 8 nucleos | 21,9 s/pagina |
| CPU x86 4 nucleos | 37,9 s/pagina |
| Vulkan | 3,4 s/pagina |

Compatibilidad cualitativa con tablas y texto diplomatico: 6/6 `POPP`, 6/10 *Kirchenbucher*, 0/20 tablas de prosa espurias a 1540/4096. El autor senala que las cuatro configuraciones GGUF probadas incumplieron dos puertas de paridad BF16 pre-registradas.

## Requisitos de hardware

- VRAM/RAM: el par por defecto (`text-q8_0.gguf` + `mmproj-q8_0.gguf`) ocupa 1,09 GB en disco; el RSS medido en inferencia es de 2,99 GB.
- El par opcional con `mmproj-bf16.gguf` ocupa 1,47 GB.
- GPU: admite CUDA, Vulkan, Apple Silicon (M1 Pro probado) y CPU pura (`--ngl 0`). No hay GPUs recomendadas especificas documentadas.
- Cabe en cualquier GPU de consumo con mas de ~3 GB de memoria; no hay requisito de A100/H100.
- Despliegue: `llama.cpp` (auto-arranca `llama-server` local), `transcribe.py`, `kurrent-transcribe` 1.4.1, y el paquete `uv run` del repositorio. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: 8,2 s/pagina en M1 Pro, 3,4 s/pagina en Vulkan, 21,9 s/pagina en 8 nucleos x86.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados comparativos con modelos de HTR como Kraken, TrOCR o LightOnOCR-3, mas alla de citar a LightOnOCR-3-1B como base de la arquitectura.

## Limitaciones y advertencias

- La salida es un borrador; debe revisarse cada linea contra el escaneo antes de cualquier uso.
- No hay puntuacion de benchmark oficial para v1.2 BF16 ni para estos GGUF; no se pueden hacer afirmaciones de rendimiento selladas.
- Paridad BF16 en tablas no garantizada: las cuatro configuraciones GGUF probadas incumplieron dos puertas de paridad pre-registradas (`HisClima_8` CER y `bsb00003360_00016`).
- Precisión de celda en tablas no verificada.
- Fuera de alcance: recortes de una sola linea, dobles paginas sin separar, texto no aleman, y decisiones legales o de archivo sin revision.
- El proyector de vision sin cuantizar se distribuye en BF16 porque el codificador de vision de LightOnOCR-HGH presenta desbordamiento en `f16` sobre CUDA.
- Licencia CC BY-SA 4.0 para los pesos, lo que implica obligaciones de comparticion bajo la misma licencia en obra derivada; el script `transcribe.py` y la base LightOnOCR-3-1B son Apache-2.0.
- No se documentan sesgos especificos, pero el modelo solo esta entrenado en aleman.
- Riesgo de alucinacion inherente a modelos de transcripcion: el autor recomienda `--raw` y advierte de "catastrophic-deletion warnings" en `lg-v2.1`.

## Enlaces

- Modelo GGUF: https://huggingface.co/13fragments/kurrent-transcriber-1b-GGUF
- Modelo base: https://huggingface.co/13fragments/kurrent-transcriber-1b
- Script de transcripcion: https://huggingface.co/13fragments/kurrent-transcriber-1b-GGUF/resolve/main/transcribe.py
- Checksums: https://huggingface.co/13fragments/kurrent-transcriber-1b-GGUF/blob/main/SHA256SUMS
- LightOnOCR-3 (base de la arquitectura, referenciado en la model card): no disponible como enlace directo en la informacion proporcionada.
