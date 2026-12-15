# matoaka/PaddleOCR-VL-1.8-int8-ov

## Resumen

PaddleOCR-VL-1.8-int8-ov es una conversión a OpenVINO con cuantización int8 del modelo PaddleOCR-VL-1.8 de PaddlePaddle (Baidu), preparada por el usuario matoaka para OCR en local de documentos de oficina en indonesio. El modelo original es un modelo visión-lenguaje de 0,9B parámetros que combina un codificador visual de estilo NaViT de 27 capas con un decodificador ERNIE-4.5-0.3B de 18 capas, orientado a tareas de reconocimiento de texto, tablas, fórmulas, gráficos, sellos y localización de texto en imágenes.

La relevancia de esta versión concreta reside en su despliegue en hardware Intel: los tres grafos (codificador visual, embeddings y decodificador) almacenan pesos de 8 bits con cuantización asimétrica por canal, lo que reduce el tamaño en disco de 1,8 GB (fp16) a 0,9 GB. El autor reporta que el modelo procesa una página A4 escaneada en 8,5 segundos con el codificador visual en la GPU integrada y el decodificador en CPU a 4 hilos, con un consumo de 2,0 GiB de RSS y 2,8 GiB de memoria GPU, lo que lo hace viable en portátiles con Intel Core Ultra.

El modelo está pensado para flujos de OCR on-premise donde no se quiere depender de servicios en la nube, con licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Visión-lenguaje: codificador visual NaViT (27 capas) + decodificador ERNIE-4.5-0.3B (18 capas) |
| Parametros totales | 0,9B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 asimétrica, una escala por canal de salida (pesos); activaciones en precisión por defecto del dispositivo |
| Idiomas soportados | indonesio (según etiquetas del autor); no se detallan otros |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`) para tres grafos: `vision`, `llm_embd`, `llm_stateful` |

## Arquitectura y entrenamiento

El modelo sigue un esquema visión-lenguaje: un codificador visual de estilo NaViT de 27 capas con un proyector que produce un embedding de 1.024 dimensiones por cada parche fusionado, y un decodificador ERNIE-4.5-0.3B de 18 capas. Las imágenes se redimensionan a un rango de entre 112.896 y 1.003.520 píxeles, se dividen en parches de 14 px y se fusionan en bloques de 2 × 2 antes de entrar al codificador visual. El decodificador mantiene la caché KV como estado de OpenVINO (`llm_stateful`) y devuelve solo los logits del último token.

Esta versión concreta no ha sido reentrenada: es una conversión de formato y cuantización. Los grafos fp16 provienen del script oficial de conversión de OpenVINO para PaddleOCR-VL (`notebooks/paddleocr_vl/ov_paddleocr_vl.py` en `openvino_notebooks`), ejecutado sin cambios. Después, NNCF comprimió los pesos de cada grafo con `nncf.compress_weights` en modo `INT8_ASYM` sin datos de calibración. Las herramientas empleadas fueron Python 3.12, openvino 2026.4.1 y nncf 3.5.0, y el proceso es reproducible de forma byte a byte. No se dispone de información sobre los datos de entrenamiento originales, el número de tokens vistos ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento de texto en imágenes mediante el prompt `OCR:`.
- Reconocimiento de tablas mediante el prompt `Table Recognition:`.
- Reconocimiento de fórmulas mediante el prompt `Formula Recognition:`.
- Reconocimiento de gráficos mediante el prompt `Chart Recognition:`.
- Localización de texto (spotting) mediante el prompt `Spotting:`.
- Reconocimiento de sellos mediante el prompt `Seal Recognition:`.
- Generación de texto condicionada a imagen (pipeline `image-text-to-text`) con decodificación autorregresiva y caché KV en estado de OpenVINO.
- Soporte de plantilla de chat (`chat_template.jinja`) para conversaciones de un turno con imagen.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas distintos del indonesio.

## Casos de uso

- Digitalización de documentos legales indonesios: el modelo reconoce texto en escaneos A4 de normativa pública con una tasa de error de caracteres del 1,52 % en las pruebas del autor, lo que permite indexar y buscar contenido en un repositorio documental sin salida a la nube.
- Extracción de tablas en informes administrativos: usando el prompt `Table Recognition:`, el modelo convierte tablas escaneadas en texto estructurado, útil para migrar formularios y registros de oficina a bases de datos.
- Procesado de documentos fotografiados con móvil: el autor reporta un CER del 1,48 % en páginas con daño simulado de foto de teléfono, por lo que el modelo es adecuado para capturas de campo donde la calidad de imagen es variable.
- Reconocimiento de sellos y firmas en documentos oficiales: el prompt `Seal Recognition:` permite detectar y transcribir sellos, relevante para verificación documental en trámites administrativos.
- OCR en portátiles con Intel Core Ultra sin GPU dedicada: con el codificador visual en la GPU integrada Arc y el decodificador en CPU a 4 hilos, el modelo procesa una página A4 en 8,5 segundos con 2,8 GiB de memoria GPU, lo que lo hace viable en equipos de oficina estándar.
- Digitalización de fórmulas y gráficos técnicos: los prompts `Formula Recognition:` y `Chart Recognition:` permiten extraer expresiones matemáticas y descripciones de gráficos en documentación técnica o académica.
- Búsqueda documental on-premise: el modelo puede alimentar un pipeline de indexación local en oficinas que no pueden enviar documentos a servicios externos, con la licencia Apache-2.0 permitiendo uso comercial.

## Benchmarks y rendimiento

El autor publica una evaluación propia sobre 40 páginas de normativa pública indonesia (10 limpias y 10 con cada uno de tres daños simulados: fotocopia, foto de móvil y sello), comparando esta copia int8 con la copia fp16 y con el GGUF oficial ejecutado en llama.cpp. La métrica es la tasa de error de caracteres (CER, %) con prompt `OCR:` y decodificación greedy:

| Páginas | Esta copia int8 | Copia fp16 | GGUF oficial (llama.cpp) |
|---|---|---|---|
| Limpias | 1,51 | 1,50 | 1,51 |
| Fotocopia | 1,54 | 1,54 | 1,57 |
| Foto de móvil | 1,48 | 1,50 | 1,48 |
| Sello | 1,55 | 1,54 | 1,54 |
| Todas (40) | 1,52 | 1,52 | 1,53 |

El autor advierte que estos resultados son sobre sus propias páginas y no constituyen un benchmark general; para los benchmarks publicados del modelo original remite a la model card de PaddlePaddle/PaddleOCR-VL-1.8.

En cuanto a fidelidad, en una página pública de ley indonesia (escaneo A4, 1.245 tokens de prompt) la decodificación greedy produjo exactamente los mismos 421 tokens que el modelo original en transformers 5.25.0 (fp32, CPU). Sobre 40 páginas frente a la copia fp16, 24 dieron tokens idénticos, 11 difirieron solo en espaciado o saltos de línea, y 5 difirieron entre 1 y 4 caracteres (3 más cerca y 2 más lejos de la verdad de referencia).

Rendimiento medido en un Intel Core Ultra X9 378H (4 núcleos P a 4 hilos y GPU Arc integrada):
- Codificador visual en GPU y decodificador en CPU a 4 hilos: 8,5 s por página A4 (mediana de 40; p90 de 10,1 s). El codificador visual tarda unos 1 s en GPU y la decodificación corre a unos 118 tokens/s en CPU. Consumo: 2,0 GiB de RSS y 2,8 GiB de memoria GPU.
- Todo en CPU a 4 hilos: 16,9 s en la página de prueba, 2,9 GiB de RSS. La copia fp16 tarda 25,1 s en la misma página.
- Todo en GPU: 9,9 s en la página de prueba, más lento que el reparto GPU/CPU.

## Requisitos de hardware

- VRAM: no se reporta VRAM para GPU dedicada; el autor midió 2,8 GiB de memoria GPU con el codificador visual en la GPU integrada Arc del Core Ultra X9 378H.
- RAM: 2,0 GiB de RSS con el reparto GPU/CPU y 2,9 GiB de RSS con todo en CPU.
- GPU recomendadas: no se especifican GPU dedicadas; el autor valida el despliegue en Intel Core Ultra X9 378H con GPU Arc integrada. No hay datos para A100, H100 ni RTX 4090.
- Cabe en hardware consumer: sí, en un portátil con Intel Core Ultra y GPU integrada, con 0,9 GB de pesos en disco.
- Opciones de despliegue: OpenVINO (runtime `openvino` 2026.4.1) con la clase `OVPaddleOCRVLForCausalLM` del notebook de `openvino_notebooks`; no se documentan vLLM, llama.cpp, Ollama ni TGI para esta copia concreta.
- Latencia y throughput: 8,5 s por página A4 con reparto GPU/CPU y 16,9 s con todo en CPU a 4 hilos; decodificación a unos 118 tokens/s en CPU a 4 hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (40 páginas, autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-int8-ov (esta copia) | 0,9B | no disponible | 1,52 % | Apache-2.0 | OpenVINO IR int8, 0,9 GB |
| PaddleOCR-VL-1.8-fp16-ov | 0,9B | no disponible | 1,52 % | Apache-2.0 | OpenVINO IR fp16, 1,8 GB |
| PaddleOCR-VL-1.8 GGUF oficial (llama.cpp) | 0,9B | no disponible | 1,53 % | Apache-2.0 | GGUF |

No se dispone de datos de otros modelos de OCR visión-lenguaje comparables en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks publicados son evaluaciones propias del autor sobre 40 páginas de normativa indonesia; no son un benchmark general y pueden no extrapolarse a otros dominios o idiomas.
- El modelo está orientado y etiquetado para indonesio; no se documenta el rendimiento en castellano ni en otros idiomas.
- La cuantización int8 puede introducir diferencias de 1 a 4 caracteres en algunas páginas respecto a la copia fp16 (5 de 40 páginas en la evaluación del autor).
- El modelo base es un OCR especializado: no se documentan capacidades de razonamiento general, tool calling ni agentes, por lo que no debe usarse como modelo conversacional generalista.
- La longitud de contexto no está documentada; el ejemplo del autor usa 1.245 tokens de prompt, pero no se especifica el límite máximo.
- El archivo `generation_config.json` original no se incluye porque fija `use_cache: false`; en transformers es necesario activar la caché para decodificar (no cambia la salida greedy).
- La carga requiere la clase `OVPaddleOCRVLForCausalLM` del notebook de `openvino_notebooks` y la plantilla `chat_template.jinja` de la carpeta; no es un pipeline estándar de transformers.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-15; es una conversión reciente sin validación comunitaria amplia.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda citar el trabajo original de PaddlePaddle según indica el autor.

## Enlaces

- Hugging Face: https://huggingface.co/matoaka/PaddleOCR-VL-1.8-int8-ov
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Copia fp16 del autor: https://huggingface.co/matoaka/PaddleOCR-VL-1.8-fp16-ov
- Repositorio de notebooks de OpenVINO: https://github.com/openvinotoolkit/openvino_notebooks
