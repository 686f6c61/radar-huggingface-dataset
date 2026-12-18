# frerejeremy/tibetan-ocr-GGUF

## Resumen

Tibetan OCR (Yigdzin 1) — GGUF es la conversion a formato GGUF del modelo BDRC/tibetan-ocr ("Yigdzin 1"), un sistema de OCR para escritura tibetana desarrollado por el Buddhist Digital Resource Center (BDRC) y derivado de PaddleOCR-VL-1.6. El modelo resuelve la digitalizacion de texto tibetano (prosa, mantras y escritura dbu med) a partir de imagenes, y esta empaquetado especificamente para su uso con llama.cpp.

La ficha corresponde a la conversion publicada por frerejeremy, no a una version oficial de BDRC. El modelo base tiene 375.395.328 parametros y se distribuye en dos componentes: un decodificador de texto cuantizado a Q4_K_M (224 MB) y un codificador visual en f16 (880 MB) o Q8_0 con tensores ffn_down en F32 (865 MB). El repositorio ocupa 2,0 GB.

Su relevancia practica radica en que permite ejecutar OCR tibetano en local con llama.cpp y un parche especifico que anade el modo secuencial de posiciones de tokens de imagen, necesario para mantener la tasa de error de caracteres en torno al 3,9 % en capturas de pantalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language derivada de PaddleOCR-VL-1.6 (encoder visual + decodificador de texto) |
| Parametros totales | 375.395.328 |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (configuracion recomendada en llama-server) |
| Tipos de cuantizacion | Decodificador Q4_K_M; encoder visual f16 o Q8_0 con ffn_down en F32 |
| Idiomas soportados | Tibetano (bo) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue el esquema de PaddleOCR-VL-1.6: un codificador visual que procesa la imagen y un decodificador de texto que genera la transcripcion. La conversion a GGUF se realizo con `convert_hf_to_gguf.py` de llama.cpp a partir de la revision `50506eb6d8` de BDRC/tibetan-ocr, y posteriormente se cuantizo con `llama-quantize`. Los pesos no se reentrenaron ni se ajustaron finamente.

La innovacion tecnica relevante de esta conversion es el modo secuencial de posiciones de tokens de imagen. El modelo original fue entrenado con posiciones secuenciales, pero llama.cpp estandar lo ejecuta en regimen de rejilla (grid), como hace con PaddleOCR-VL, lo que eleva la tasa de error de caracteres de aproximadamente 3,9 % a 6,3 % en el conjunto de prueba (cerca del 11 % en dbu med y mantras). El parche que anade el modo secuencial consiste en unas 15 lineas en `tools/mtmd/mtmd.cpp` y se distribuye junto con el commit fijado de llama.cpp en el repositorio de la aplicacion Tibetan Screen OCR. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Reconocimiento optico de caracteres en escritura tibetana (prosa, mantras y dbu med).
- Generacion de texto a partir de imagen (pipeline image-text-to-text).
- Preservacion de saltos de linea mediante el prompt `Extract all Tibetan text. Preserve line breaks.`.
- Decodificacion greedy con guarda anti-bucle DRY (dry_multiplier 0.8, dry_base 1.75, dry_allowed_length 12, dry_penalty_last_n 8192).
- Modo conversacional (etiqueta conversational en el Hub) con plantilla de chat incluida en el GGUF.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas distintos del tibetano.

## Casos de uso

- Digitalizacion de capturas de pantalla: la aplicacion Tibetan Screen OCR convierte una region seleccionada de la pantalla en texto tibetano en el portapapeles; el modelo esta optimizado para lineas de unos 40 px de altura y para capturas en modo oscuro invertidas y reescaladas.
- Transcripcion de documentos tibetanos escaneados: el modelo base BDRC/tibetan-ocr esta orientado a pechas y material escaneado, por lo que puede emplearse en pipelines de digitalizacion de fondos bibliotecarios.
- Procesamiento de mantras y textos rituales: el modelo cubre escritura dbu med y mantras, aunque con mayor tasa de error (en torno al 11 % en el conjunto de prueba citado).
- Integracion en aplicaciones de escritorio: al distribuirse en GGUF con manifiesto de descarga (manifest.json con tamanos y SHA-256), puede embeberse en apps que descarguen el modelo en el primer arranque.
- OCR en local sin conexion: al ejecutarse con llama.cpp no requiere servicios en la nube, lo que resulta adecuado para material con restricciones de privacidad o para entornos sin red.
- Investigacion en filologia tibetana: permite extraer texto de imagenes para su posterior analisis linguistico o indexacion, con la posibilidad de ajustar el prompt y la decodificacion.

## Benchmarks y rendimiento

| Conjunto de prueba | Metrica | Resultado |
|---|---|---|
| 120 capturas de pantalla sinteticas (26 fuentes tibetanas; prosa, mantras, dbu med; variantes en modo oscuro y baja resolucion), preprocesadas | Tasa de error de caracteres media, Q4_K_M + encoder f16 | 3,9 % |
| Mismo conjunto | Tasa de error de caracteres media, modelo original via transformers | 4,0 % |
| Mismo conjunto, llama.cpp estandar (regimen grid) | Tasa de error de caracteres | 6,3 % (aprox. 11 % en dbu med y mantras) |

El conjunto de prueba mide capturas de pantalla, no escaneos de pechas; para escaneos se remite al benchmark de BDRC en la model card original. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,1 GB para el decodificador Q4_K_M (224 MB) mas el encoder visual f16 (880 MB); unos 1,09 GB con el encoder Q8_0/F32 (865 MB). El repositorio completo ocupa 2,0 GB en disco.
- GPU recomendadas: no se especifican modelos concretos; la configuracion de referencia usa `-ngl 99`, es decir, descarga de todas las capas en GPU.
- Cabe en GPU de consumo: si, dado el tamano reducido del modelo; no se detallan modelos concretos en la informacion disponible.
- Opciones de despliegue: llama.cpp (llama-server) con el parche de modo secuencial; no se documentan vLLM, Ollama ni TGI para esta conversion.
- Latencia y throughput: no disponibles. Se indica que el encoder Q8_0/F32 es unas seis veces mas rapido que el f16 en procesadores x86 sin F16C (Intel anteriores a Ivy Bridge y AMD anteriores a Piledriver, ambos de 2012), y que en el resto de casos el f16 es mas rapido, con la misma precision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OCR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| frerejeremy/tibetan-ocr-GGUF (esta ficha) | 375.395.328 | 8192 | 3,9 % CER en capturas sinteticas (con parche secuencial) | Apache-2.0 | GGUF en Hugging Face |
| BDRC/tibetan-ocr (Yigdzin 1) | 375.395.328 | no disponible | 4,0 % CER en el mismo conjunto via transformers | Apache-2.0 | Pesos originales en Hugging Face |
| PaddleOCR-VL-1.6 | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita al modelo base y a su ascendiente PaddleOCR-VL-1.6, unicos referenciados en la informacion proporcionada; no se dispone de datos de otros modelos de OCR tibetano.

## Limitaciones y advertencias

- La conversion no es una release oficial de BDRC; se publica con su acuerdo, pero las incidencias deben contrastarse con el modelo original.
- llama.cpp estandar ejecuta el modelo en regimen grid, lo que degrada la precision (de 3,9 % a 6,3 % de CER, y cerca del 11 % en dbu med y mantras); es necesario aplicar el parche de modo secuencial.
- El modelo solo soporta tibetano (bo); no se documentan otros idiomas.
- El rendimiento medido corresponde a capturas de pantalla sinteticas, no a escaneos reales de pechas; para escaneos debe consultarse el benchmark de BDRC.
- Requiere decodificacion greedy (temperature 0) y la guarda DRY anti-bucle para evitar repeticiones; llama-server necesita un `dry_sequence_breakers` no vacio.
- La precision depende del preprocesado: lineas de unos 40 px de altura, inversion de capturas en modo oscuro y reescalado de imagenes pequenas.
- En x86 sin F16C el encoder f16 se ejecuta en software y es unas seis veces mas lento que la variante Q8_0/F32.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible.
- Licencia Apache-2.0, permisiva para uso comercial, con obligaciones de atribucion segun LICENSE y NOTICE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frerejeremy/tibetan-ocr-GGUF
- Modelo base: https://huggingface.co/BDRC/tibetan-ocr
- PaddleOCR-VL-1.6: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6
- Buddhist Digital Resource Center: https://bdrc.io
- Aplicacion Tibetan Screen OCR: https://github.com/jerefrer/tibetan-screen-ocr
- Parche y commit fijado de llama.cpp: https://github.com/jerefrer/tibetan-screen-ocr/tree/main/third_party/llama.cpp
- llama.cpp: https://github.com/ggml-org/llama.cpp
