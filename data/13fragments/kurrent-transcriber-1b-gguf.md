# 13fragments/kurrent-transcriber-1b-GGUF

## Resumen

Kurrent Transcriber 1B GGUF es la version cuantizada en formato GGUF de Kurrent Transcriber 1B v1.2, un modelo multimodal de vision y lenguaje especializado en reconocimiento de escritura manuscrita historica alemana (Kurrent, Sütterlin y manos relacionadas). Lo desarrolla el usuario 13fragments y deriva del modelo base LightOnOCR-3-1B, adaptado para transcripcion diplomatica de paginas completas de archivo, incluyendo registros tabulares con marcado HTML `<table>`.

El modelo resuelve un problema muy concreto: transcribir documentos historicos alemanes sin necesidad de PyTorch ni de infraestructura GPU, ejecutandose en `llama.cpp` sobre CPU, Apple Silicon, Vulkan o CUDA. La distribucion GGUF ocupa 1,09 GB en su configuracion por defecto (`text-q8_0.gguf` de 639 MB mas `mmproj-q8_0.gguf` de 449 MB) y 1,47 GB si se usa el proyector de vision sin cuantizar en BF16. Con 596.049.920 parametros totales y una resolucion de imagen de 1540 px en el cabezal de vision, esta pensado para digitalizacion masiva de fondos archivisticos en entornos sin GPU dedicada.

Su relevancia actual radica en que ofrece una alternativa offline y ligera frente a pipelines OCR basados en modelos de vision-lenguaje de mayor tamano, con soporte explicito para salida diplomatica (`--raw`), preservacion de la ese larga y tablas de registros parroquiales (Kirchenbucher). No obstante, el propio autor advierte que la salida es un borrador que debe revisarse linea a linea contra el escaneo y que no existen puntuaciones selladas de benchmark para la version 1.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-lenguaje (encoder de vision + modelo de lenguaje transformer), derivada de LightOnOCR-3-1B |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (modelo de texto y proyector de vision por defecto), BF16 (proyector de vision opcional) |
| Idiomas soportados | Aleman (de) |
| Licencia | CC BY-SA 4.0 (pesos); Apache-2.0 (modelo base LightOnOCR-3-1B y script `transcribe.py`) |
| Formato de pesos | GGUF (`text-q8_0.gguf`, `mmproj-q8_0.gguf`, `mmproj-bf16.gguf`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal de tipo vision-lenguaje: un encoder de vision procesa la imagen de la pagina (con `clip.vision.image_size=1540` en los proyectores distribuidos) y proyecta las representaciones visuales a un modelo de lenguaje que genera la transcripcion token a token. El modelo base declarado es LightOnOCR-3-1B, sobre el que se ha realizado un ajuste especifico para escritura manuscrita historica alemana. La cuantizacion a GGUF se realizo con `convert_hf_to_gguf.py` de `llama.cpp` (build `b12651`, commit `f5e6915c2`), y el proyector `mmproj-q8_0.gguf` se cuantizo de forma determinista desde `mmproj-bf16.gguf` (170 de 222 tensores cuantizados, RMS relativo mediano 0,00546, maximo 0,00887). Los tres ficheros se verificaron como bit-exactos entre dos builds independientes.

La version 1.2 actualiza 465 de 532 tensores BF16 almacenados respecto a v1.1.1 (200 de 222 de vision y 265 de 310 del modelo de lenguaje; 67 identicos; 477 de 532 difieren respecto a v1.0). El proyector de vision se distribuye en BF16 como opcion porque la tarjeta de LightOnOCR-HGH reporta desbordamiento del encoder de vision en `f16` sobre CUDA. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Transcripcion de paginas completas de escritura manuscrita Kurrent, Sütterlin y manos alemanas relacionadas, linea a linea tal como aparece escrita, sin modernizacion silenciosa.
- Salida diplomatica opcional (`--raw` / `raw_text`) que preserva la ese larga y las marcas originales.
- Generacion de marcado HTML `<table>` para registros archivisticos tabulares, con soporte de tablas de Kirchenbuch.
- Soporte multi-escala para material de archivo y tablas de registros parroquiales (anadido en v1.2.1).
- Procesamiento offline en CPU, Apple Silicon, Vulkan o CUDA mediante `llama.cpp`, sin PyTorch.
- Cliente `transcribe.py` (version 1.3.2) con soporte de carpetas locales, PDF, `--crop-edges` y avisos de borrado catastrofico (`lg-v2.1`).
- No soporta: texto no aleman, recortes de linea individual, dobles paginas sin dividir, ni decisiones archivisticas o legales sin revision.

## Casos de uso

- Digitalizacion masiva de fondos parroquiales: el modelo transcribe paginas completas de Kirchenbucher a HTML `<table>`, lo que permite volcar registros de bautismos, matrimonios y defunciones a bases de datos estructuradas sin GPU dedicada, ejecutando `llama.cpp` en CPU de servidor.
- Procesamiento offline en archivos con requisitos de confidencialidad: al no requerir PyTorch ni conexion a servicios externos, puede desplegarse en estaciones de trabajo aisladas de la red, algo habitual en archivos historicos con restricciones de acceso.
- Transcripcion diplomatica para investigacion filologica: la salida `--raw` preserva la ese larga y las marcas originales, lo que resulta adecuado para ediciones criticas que necesitan fidelidad grafica al documento.
- Digitalizacion en Apple Silicon sin infraestructura GPU: con 8,2 s/pagina medidos en un M1 Pro (smoke test de v1.1 sobre la misma arquitectura Q8_0 de 1,09 GB), es viable procesar lotes de cientos de paginas en un portatil.
- Extraccion de tablas de registros civiles: el soporte de `<table>` permite generar salidas parseables directamente por scripts posteriores de normalizacion y carga en bases de datos.
- Revision asistida en proyectos de historia local: el modelo actua como primer transcriptor de borradores que un investigador revisa contra el escaneo, reduciendo el tiempo de transcripcion manual.
- Despliegue en servidor Vulkan de bajo coste: con 3,4 s/pagina medidos en Vulkan (sobre la pareja v1.1 de misma arquitectura), permite montar un servicio de transcripcion por lotes en hardware grafico de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que ni la version BF16 de v1.2 ni los ficheros GGUF tienen puntuacion en Kurrent Pages Benchmark, y que los registros historicos de versiones anteriores (v1.1 y v1.0) permanecen archivados en el repositorio principal. Se reportan, eso si, medidas de rendimiento de inferencia sobre la pareja Q8_0 de 1,09 GB de misma arquitectura que v1.1 (con `llama.cpp` b12651 y 2,99 GB de RSS):

| Entorno | Velocidad |
|---|---|
| Apple M1 Pro | 8,2 s/pagina (smoke v1.1) |
| CPU x86, 8 nucleos | 21,9 s/pagina |
| CPU x86, 4 nucleos | 37,9 s/pagina |
| Vulkan | 3,4 s/pagina |

En cuanto a fidelidad estructural, se reportan 6/6 en POPP, 6/10 en Kirchenbucher y 0/20 tablas de prosa espurias a 1540/4096. El autor senala que las cuatro configuraciones GGUF probadas no superaron dos puertas de paridad pre-registradas frente a BF16 (CER de `HisClima_8` y `bsb00003360_00016`), por lo que no se sostienen afirmaciones de paridad estricta en tablas ni de precision verificada a nivel de celda.

## Requisitos de hardware

- VRAM/RAM: la pareja por defecto ocupa 1,09 GB en disco (639 MB de modelo de texto Q8_0 + 449 MB de proyector de vision Q8_0); el consumo medido en CPU es de 2,99 GB de RSS con `llama.cpp` b12651. La pareja opcional con `mmproj-bf16.gguf` ocupa 1,47 GB.
- GPU recomendadas: no se especifican modelos concretos; el modelo funciona en CUDA, Vulkan, Apple Silicon y CPU. El autor recomienda BF16 para el proyector de vision en CUDA por el desbordamiento en `f16` reportado en la tarjeta de LightOnOCR-HGH.
- Cabe en GPU de consumo: si, por el tamano reducido (1,09-1,47 GB de pesos), aunque no se enumeran modelos concretos de GPU de consumo en la informacion disponible.
- Opciones de despliegue: `llama.cpp` (con `--ngl 0` para CPU pura), servidor local `llama-server` autoarrancado por `transcribe.py`, y cliente `kurrent-transcribe 1.4.1`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 8,2 s/pagina en Apple M1 Pro; 21,9 s/pagina en CPU x86 de 8 nucleos; 37,9 s/pagina en CPU de 4 nucleos; 3,4 s/pagina en Vulkan.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos en la informacion proporcionada. El unico punto de referencia interno es la propia familia Kurrent Transcriber 1B en BF16 (repositorio principal), de la que estos GGUF derivan y frente a la cual el autor advierte que no hay paridad estricta en tablas.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kurrent Transcriber 1B GGUF (este) | 596 M | No disponible | CC BY-SA 4.0 | GGUF | Version cuantizada Q8_0/BF16 para `llama.cpp` |
| Kurrent Transcriber 1B v1.2 (BF16) | 596 M | No disponible | CC BY-SA 4.0 | safetensors | Modelo base del que derivan estos GGUF |
| LightOnOCR-3-1B | No disponible | No disponible | Apache-2.0 | No disponible | Modelo base original; el autor reporta desbordamiento en `f16` sobre CUDA |

## Limitaciones y advertencias

- La salida es un borrador: el autor indica explicitamente que debe revisarse cada linea contra el escaneo antes de cualquier uso.
- Sin puntuacion de benchmark sellada para v1.2 ni para los GGUF; los registros historicos solo existen para v1.1 y v1.0.
- Sin paridad estricta con BF16 en tablas: las cuatro configuraciones GGUF probadas fallaron dos puertas de paridad pre-registradas (CER de `HisClima_8` y `bsb00003360_00016`).
- Sin afirmaciones verificadas de precision a nivel de celda en tablas.
- Fuera de alcance: recortes de linea individual, dobles paginas sin dividir, texto no aleman y decisiones archivisticas o legales sin revision.
- El proyector de vision en `f16` sobre CUDA presenta desbordamiento segun la tarjeta de LightOnOCR-HGH; usar BF16 en ese caso.
- Licencia CC BY-SA 4.0 en los pesos: implica obligaciones de atribucion y compartir-al-igual para obras derivadas, lo que debe evaluarse antes de uso comercial o de redistribucion de transcripciones derivadas.
- El proyecto `mmproj-q8_0-2044.gguf` (2044 px) esta diferido en v1.2 por falta de checksum de release y de recibo de reproducibilidad independiente, y por mantener las dos fallas de paridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/13fragments/kurrent-transcriber-1b-GGUF
- Modelo base BF16: https://huggingface.co/13fragments/kurrent-transcriber-1b
- Script de transcripcion: https://huggingface.co/13fragments/kurrent-transcriber-1b-GGUF/resolve/main/transcribe.py
- Checksums: https://huggingface.co/13fragments/kurrent-transcriber-1b-GGUF/blob/main/SHA256SUMS
